"""Alarm state machine – pure Python, no Home Assistant imports (unit-testable)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta

from .const import (
    ARMED,
    ARMING,
    DANGER_TYPES,
    DEFAULT_MODES,
    DISARMED,
    INTRUSION_TYPES,
    MODES,
    PENDING,
    TRIGGERED,
    TYPE_DEFAULTS,
)

# types that a person coming in through the entry door walks past – ignored during the entry delay
FOLLOW_TYPES = ("motion", "presence")


@dataclass
class SensorCfg:
    entity_id: str
    type: str
    name: str = ""
    modes: list[str] = field(default_factory=list)
    delay: bool = False
    allow_open: bool = True
    enabled: bool = True

    @classmethod
    def from_dict(cls, d: dict) -> "SensorCfg":
        t = d.get("type") or "other"
        base = TYPE_DEFAULTS.get(t, TYPE_DEFAULTS["other"])
        return cls(
            entity_id=d["entity_id"], type=t, name=d.get("name") or "",
            modes=list(d["modes"]) if d.get("modes") is not None else list(base["modes"]),
            delay=bool(d["delay"]) if d.get("delay") is not None else base["delay"],
            allow_open=bool(d["allow_open"]) if d.get("allow_open") is not None else base["allow_open"],
            enabled=d.get("enabled", True) is not False,
        )

    @property
    def intrusion(self) -> bool:
        return self.type in INTRUSION_TYPES or self.type == "other"

    @property
    def danger(self) -> bool:
        return self.type in DANGER_TYPES

    def armed_in(self, mode: str | None) -> bool:
        return self.enabled and self.intrusion and mode in self.modes


@dataclass
class ArmCheck:
    ok: bool
    blocking: list[str]      # open sensors that prevent arming
    bypass: list[str]        # open sensors that will be ignored while armed


class AlarmEngine:
    def __init__(self, modes: dict | None = None) -> None:
        self.modes = {m: {**DEFAULT_MODES[m], **((modes or {}).get(m) or {})} for m in MODES}
        self.state = DISARMED
        self.mode: str | None = None
        self.since: datetime | None = None
        self.until: datetime | None = None
        self.bypassed: set[str] = set()
        self.triggered_by: str | None = None
        self.grace_until: datetime | None = None
        self.by: str | None = None           # who armed/disarmed (user, keypad, auto …)

    # ------------------------------------------------------------ helpers
    def mcfg(self, mode: str | None = None) -> dict:
        return self.modes.get(mode or self.mode or "away", DEFAULT_MODES["away"])

    @property
    def armed(self) -> bool:
        return self.state in (ARMED, PENDING, TRIGGERED)

    @property
    def active(self) -> bool:
        """Armed or on the way there."""
        return self.state != DISARMED

    def ha_state(self) -> str:
        """State string for the alarm_control_panel entity."""
        if self.state == ARMED:
            return f"armed_{self.mode}"
        return self.state

    # ------------------------------------------------------------ arming
    def check_arm(self, mode: str, sensors: list[SensorCfg], open_ids: set[str], force: bool = False) -> ArmCheck:
        blocking, bypass = [], []
        for s in sensors:
            if not s.armed_in(mode) or s.entity_id not in open_ids:
                continue
            (bypass if s.allow_open or force else blocking).append(s.entity_id)
        return ArmCheck(not blocking, blocking, bypass)

    def arm(self, mode: str, now: datetime, bypass: list[str] | None = None, by: str | None = None,
            skip_delay: bool = False) -> str:
        if mode not in MODES:
            raise ValueError(mode)
        delay = 0 if skip_delay else int(self.mcfg(mode).get("exit_delay") or 0)
        self.mode, self.by, self.since = mode, by, now
        self.bypassed = set(bypass or [])
        self.triggered_by, self.grace_until = None, None
        if delay > 0:
            self.state, self.until = ARMING, now + timedelta(seconds=delay)
            return ARMING
        self.state, self.until = ARMED, None
        return ARMED

    def disarm(self, now: datetime, by: str | None = None) -> None:
        self.state, self.mode, self.until, self.since, self.by = DISARMED, None, None, now, by
        self.bypassed, self.triggered_by, self.grace_until = set(), None, None

    def start_grace(self, now: datetime, minutes: float) -> None:
        if self.state in (ARMED, ARMING) and minutes > 0:
            self.grace_until = now + timedelta(minutes=minutes)

    # ------------------------------------------------------------ events
    def on_open(self, s: SensorCfg, now: datetime) -> str | None:
        """A sensor went to 'on'. Returns 'pending' / 'triggered' when the state changed."""
        if not s.armed_in(self.mode) or s.entity_id in self.bypassed:
            return None
        if self.state == ARMED:
            if s.delay and self.grace_until and now < self.grace_until:
                return None
            entry = int(self.mcfg().get("entry_delay") or 0)
            if s.delay and entry > 0:
                self.state, self.until, self.triggered_by = PENDING, now + timedelta(seconds=entry), s.entity_id
                return PENDING
            return self._trigger(s.entity_id, now)
        if self.state == PENDING:
            if s.delay or s.type in FOLLOW_TYPES:
                return None
            return self._trigger(s.entity_id, now)
        return None

    def _trigger(self, entity_id: str, now: datetime) -> str:
        self.state, self.triggered_by = TRIGGERED, entity_id
        t = int(self.mcfg().get("trigger_time") or 0)
        self.until = now + timedelta(seconds=t) if t > 0 else None
        return TRIGGERED

    def trigger_now(self, now: datetime, source: str) -> str:
        """Panic / manual trigger."""
        if self.mode is None:
            self.mode = "away"
        return self._trigger(source, now)

    def tick(self, now: datetime, sensors: list[SensorCfg], open_ids: set[str],
             disarm_after_trigger: bool = False) -> list[str]:
        """Handle expired timers. Returns the events that happened."""
        events: list[str] = []
        if self.grace_until and now >= self.grace_until:
            self.grace_until = None
        if self.until is None or now < self.until:
            return events
        if self.state == ARMING:
            self.state, self.until = ARMED, None
            events.append("armed")
            # a sensor that must be closed is still open after the exit delay -> treat as opened now
            still_open = [s for s in sensors if s.armed_in(self.mode) and s.entity_id in open_ids
                          and s.entity_id not in self.bypassed]
            self.bypassed |= {s.entity_id for s in still_open if s.allow_open}
            for s in still_open:
                if not s.allow_open:
                    res = self.on_open(s, now)
                    if res:
                        events.append(res)
                        break
        elif self.state == PENDING:
            events.append(self._trigger(self.triggered_by or "", now))
        elif self.state == TRIGGERED:
            events.append("trigger_end")
            if disarm_after_trigger:
                self.disarm(now, "auto")
                events.append("disarmed")
            else:
                # back to armed – sensors that are still open would retrigger forever, so skip them
                self.state, self.until = ARMED, None
                for s in sensors:
                    if s.armed_in(self.mode) and s.entity_id in open_ids:
                        self.bypassed.add(s.entity_id)
                events.append("rearmed")
        return events

    # ------------------------------------------------------------ persistence
    def to_dict(self) -> dict:
        iso = lambda d: d.isoformat() if d else None  # noqa: E731
        return {"state": self.state, "mode": self.mode, "since": iso(self.since), "until": iso(self.until),
                "bypassed": sorted(self.bypassed), "triggered_by": self.triggered_by,
                "grace_until": iso(self.grace_until), "by": self.by}

    def restore(self, d: dict, parse) -> None:
        """Restore after a restart. Running delays end as 'armed' – never as an alarm."""
        state, mode = d.get("state") or DISARMED, d.get("mode")
        if state == DISARMED or mode not in MODES:
            return
        self.mode, self.by = mode, d.get("by")
        self.since = parse(d.get("since")) if d.get("since") else None
        self.bypassed = set(d.get("bypassed") or [])
        self.state, self.until = ARMED, None
