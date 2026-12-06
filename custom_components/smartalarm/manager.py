"""SmartAlarm manager – connects the alarm engine with Home Assistant."""
from __future__ import annotations

import hashlib
import logging
import secrets
from datetime import datetime, timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.event import (
    async_track_point_in_time,
    async_track_state_change_event,
    async_track_time_interval,
)
from homeassistant.util import dt as dt_util

from .const import (
    ACTION_DISARM,
    ACTION_SILENCE,
    ARMED,
    ARMING,
    CRITICAL_EVENTS,
    DISARMED,
    DOMAIN,
    EVENT,
    MODE_LABEL,
    MODES,
    NAME,
    PENDING,
    SIGNAL_UPDATE,
    TRIGGERED,
    TYPE_LABEL,
)
from .engine import AlarmEngine, SensorCfg
from .helpers import aux_entity_ids, sensor_candidates, suggested_sensors
from .store import SmartAlarmStore

_LOGGER = logging.getLogger(__name__)

KEYPAD_EVENT = "xsense_keypad_code"
CRITICAL_DATA = {
    "push": {"sound": {"name": "default", "critical": 1, "volume": 1.0}, "interruption-level": "critical"},
    "ttl": 0, "priority": "high", "channel": "alarm_stream",
}
DANGER_TEXT = {
    "smoke": ("🔥 Rauch erkannt", "Rauchmelder {name} schlägt Alarm{area}! Bitte sofort nachsehen."),
    "heat": ("🔥 Hitzealarm", "Hitzemelder {name} schlägt Alarm{area}! Bitte sofort nachsehen."),
    "co": ("☠️ Kohlenmonoxid!", "CO-Melder {name} schlägt Alarm{area}! Fenster öffnen, Haus verlassen."),
    "water": ("💧 Wasser erkannt", "Wassersensor {name} meldet Wasser{area}."),
}
LOG_MAX = 300


def hash_code(code: str, salt: str) -> str:
    return hashlib.sha256(f"{salt}:{code}".encode()).hexdigest()


class SmartAlarmManager:
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        self.hass = hass
        self.entry = entry
        self.store = SmartAlarmStore(hass)
        self.engine = AlarmEngine()
        self._unsubs: list = []
        self._sensor_unsubs: list = []
        self._timer = None
        self.dangers: dict[str, dict] = {}         # entity_id -> {type, since}
        self._away_since: datetime | None = None
        self._problems: dict[str, dict] = {}
        self._problem_sent: set[str] = set()
        self._unavail_since: dict[str, datetime] = {}
        self._sirens_on = False
        self._cands: dict[str, dict] = {}

    # ================================================================ setup
    async def async_start(self) -> None:
        await self.store.async_load()
        self.engine = AlarmEngine(self.store.settings["modes"])
        self.refresh_candidates()
        if self.store.sensors is None:
            self.store.sensors = suggested_sensors(list(self._cands.values()))
        else:
            await self._migrate_sensors()
        self.engine.restore(self.store.runtime.get("engine") or {}, dt_util.parse_datetime)
        self._track_sensors()
        self._unsubs += [
            self.hass.bus.async_listen(KEYPAD_EVENT, self._on_keypad),
            self.hass.bus.async_listen("mobile_app_notification_action", self._on_push_action),
            async_track_time_interval(self.hass, self._minute, timedelta(minutes=1)),
        ]
        # dangers active right now (e.g. after a restart)
        for s in self.sensors():
            st = self.hass.states.get(s.entity_id)
            if s.danger and s.enabled and st and st.state == "on":
                self.dangers[s.entity_id] = {"type": s.type, "since": dt_util.now().isoformat()}
        self._schedule()
        self._update()

    async def async_stop(self) -> None:
        for u in self._unsubs + self._sensor_unsubs:
            u()
        self._unsubs, self._sensor_unsubs = [], []
        if self._timer:
            self._timer()
            self._timer = None

    def refresh_candidates(self) -> list[dict]:
        cands = sensor_candidates(self.hass)
        self._cands = {c["entity_id"]: c for c in cands}
        return cands

    async def _migrate_sensors(self) -> None:
        """0.1.0 took every entity of a detector as its own sensor (battery, online, fault …) – drop those."""
        aux = aux_entity_ids(self.hass)
        keep = [d for d in self.store.sensors if d.get("entity_id") not in aux]
        if len(keep) != len(self.store.sensors):
            _LOGGER.info("SmartAlarm: %d Batterie-/Status-Entitäten aus den Sensoren entfernt",
                         len(self.store.sensors) - len(keep))
            self.store.sensors = keep
            await self.store.async_save()

    def aux_of(self, entity_id: str) -> dict:
        return (self._cands.get(entity_id) or {}).get("aux") or {}

    def health(self, entity_id: str) -> dict:
        """Battery / online / fault / end of life of the device a sensor belongs to."""
        out: dict = {}
        aux = self.aux_of(entity_id)
        for role, eid in aux.items():
            st = self.hass.states.get(eid)
            if st is None or st.state in ("unknown",):
                continue
            if st.state == "unavailable":
                if role == "online":
                    out["online"] = False
                continue
            if role == "battery_pct":
                try:
                    out["battery_level"] = float(st.state)
                except ValueError:
                    pass
            elif role == "battery":
                out["battery_low"] = st.state == "on"
            elif role == "online":
                out["online"] = st.state == "on"
            elif role == "fault":
                out["fault"] = st.state == "on"
            elif role == "eol":
                out["eol"] = st.state == "on"
        return out

    @callback
    def _track_sensors(self) -> None:
        for u in self._sensor_unsubs:
            u()
        s = self.store.settings
        ids = [x.entity_id for x in self.sensors() if x.enabled]
        self._sensor_unsubs = []
        if ids:
            self._sensor_unsubs.append(async_track_state_change_event(self.hass, ids, self._on_sensor))
        watch = list(self.persons()) + ([s["vacation_entity"]] if s.get("vacation_entity") else [])
        watch += list(s.get("locks") or [])
        watch += [a for x in self.sensors() if x.enabled for a in self.aux_of(x.entity_id).values()]
        if watch:
            self._sensor_unsubs.append(async_track_state_change_event(self.hass, watch, self._on_watch))

    # ================================================================ config helpers
    def sensors(self) -> list[SensorCfg]:
        return [SensorCfg.from_dict(d) for d in (self.store.sensors or [])]

    def sensor(self, entity_id: str) -> SensorCfg | None:
        return next((s for s in self.sensors() if s.entity_id == entity_id), None)

    def persons(self) -> list[str]:
        return self.store.settings.get("persons") or sorted(self.hass.states.async_entity_ids("person"))

    def label(self, entity_id: str | None) -> str:
        if not entity_id:
            return "?"
        s = self.sensor(entity_id)
        if s and s.name:
            return s.name
        c = self._cands.get(entity_id)
        if c and c.get("auto_name"):
            return c["auto_name"]
        st = self.hass.states.get(entity_id)
        return (st.attributes.get("friendly_name") if st else None) or entity_id

    def open_ids(self) -> set[str]:
        return {s.entity_id for s in self.sensors()
                if (st := self.hass.states.get(s.entity_id)) is not None and st.state == "on"}

    def code_needed(self, action: str) -> bool:
        if not any(u.get("code_hash") for u in self.store.users):
            return False
        key = "code_arm_required" if action == "arm" else "code_disarm_required"
        return bool(self.store.settings.get(key))

    def user_for_code(self, code: str | None, action: str) -> dict | None:
        if not code:
            return None
        for u in self.store.users:
            if u.get("code_hash") and hash_code(str(code), u.get("salt", "")) == u["code_hash"]:
                if action == "disarm" and u.get("can_disarm") is False:
                    continue
                if action == "arm" and u.get("can_arm") is False:
                    continue
                return u
        return None

    # ================================================================ arming
    async def async_arm(self, mode: str, code: str | None = None, by: str | None = None, force: bool = False,
                        skip_delay: bool = False, check_code: bool = True) -> dict:
        if mode not in MODES or not self.store.settings["modes"].get(mode, {}).get("enabled", True):
            raise ServiceValidationError(f"Modus {mode} ist nicht verfügbar.")
        if check_code and self.code_needed("arm"):
            user = self.user_for_code(code, "arm")
            if not user:
                self.log("code_wrong", "Falscher Code beim Scharfschalten")
                raise ServiceValidationError("Falscher Code.")
            by = by or user["name"]
        now = dt_util.now()
        res = self.engine.check_arm(mode, self.sensors(), self.open_ids(), force)
        if not res.ok:
            names = ", ".join(self.label(e) for e in res.blocking)
            self.log("arm_failed", f"{MODE_LABEL[mode]} nicht scharf geschaltet – offen: {names}")
            await self.notify("arm_failed", "SmartAlarm nicht scharf", f"{MODE_LABEL[mode]}: {names} ist offen.")
            self._update()
            return {"ok": False, "blocking": res.blocking, "bypass": res.bypass}
        if self.store.settings.get("lock_on_arm") and mode in ("away", "vacation"):
            await self._lock_all()
        state = self.engine.arm(mode, now, res.bypass, by, skip_delay)
        extra = f" – ignoriert: {', '.join(self.label(e) for e in res.bypass)}" if res.bypass else ""
        who = f" von {by}" if by else ""
        if state == ARMING:
            self.log("arming", f"{MODE_LABEL[mode]} wird scharf geschaltet{who} (in {self.engine.mcfg()['exit_delay']} s){extra}")
        else:
            self.log("armed", f"{MODE_LABEL[mode]} scharf{who}{extra}")
            await self.notify("armed", f"SmartAlarm: {MODE_LABEL[mode]}", f"Scharf geschaltet{who}.{extra}")
        self._fire("arming" if state == ARMING else "armed")
        self._schedule()
        self._persist()
        return {"ok": True, "state": state, "bypass": res.bypass}

    async def async_disarm(self, code: str | None = None, by: str | None = None, check_code: bool = True) -> None:
        if check_code and self.code_needed("disarm"):
            user = self.user_for_code(code, "disarm")
            if not user:
                self.log("code_wrong", "Falscher Code beim Unscharfschalten")
                raise ServiceValidationError("Falscher Code.")
            by = by or user["name"]
        was = self.engine.state
        if was == DISARMED:
            return
        await self._alarm_stop(restore=True)
        self.engine.disarm(dt_util.now(), by)
        self._schedule()
        who = f" von {by}" if by else ""
        self.log("disarmed", f"Unscharf{who}")
        await self.notify("disarmed", "SmartAlarm unscharf", f"Unscharf geschaltet{who}.",
                          critical=False, tag="triggered" if was == TRIGGERED else None)
        self._fire("disarmed")
        self._persist()

    async def async_trigger(self, source: str = "Panik") -> None:
        self.engine.trigger_now(dt_util.now(), source)
        await self._on_triggered()
        self._persist()

    # ================================================================ events
    @callback
    def _on_sensor(self, event: Event) -> None:
        eid = event.data["entity_id"]
        new, old = event.data.get("new_state"), event.data.get("old_state")
        s = self.sensor(eid)
        if s is None or new is None:
            return
        if new.state in ("unavailable", "unknown"):
            self._unavail_since.setdefault(eid, dt_util.now())
            return
        self._unavail_since.pop(eid, None)
        if old is not None and old.state == new.state:
            return
        if s.danger:
            self.hass.async_create_task(self._on_danger(s, new.state == "on"))
            return
        if new.state != "on":
            self._update()
            return
        if s.type == "tamper" and not self.engine.armed:
            self.log("tamper", f"Sabotage: {self.label(eid)}")
            self.hass.async_create_task(self.notify("problem", "SmartAlarm: Sabotage", f"{self.label(eid)} meldet Sabotage."))
        res = self.engine.on_open(s, dt_util.now())
        if res == PENDING:
            self.log("pending", f"{self.label(eid)} geöffnet – Eingangsverzögerung {self.engine.mcfg()['entry_delay']} s")
            self.hass.async_create_task(self.notify(
                "pending", "SmartAlarm: Eingangsverzögerung",
                f"{self.label(eid)} wurde geöffnet – bitte unscharf schalten.", actions=self._actions()))
            self._fire("pending")
            self._schedule()
            self._persist()
        elif res == TRIGGERED:
            self.hass.async_create_task(self._on_triggered())
            self._persist()
        elif self.engine.armed:
            self.log("sensor", f"{self.label(eid)} ausgelöst (ignoriert)")
        self._update()

    async def _on_triggered(self) -> None:
        eid = self.engine.triggered_by
        s = self.sensor(eid) if eid else None
        area = self._area_text(eid)
        what = f"{self.label(eid)}{area}" if s else (eid or "Alarm")
        self.log("triggered", f"ALARM – {what}")
        self._fire("triggered")
        self._schedule()
        self._update()
        await self._alarm_start(what)

    async def _on_danger(self, s: SensorCfg, on: bool) -> None:
        set_ = self.store.settings
        if on:
            if s.entity_id in self.dangers:
                return
            self.dangers[s.entity_id] = {"type": s.type, "since": dt_util.now().isoformat()}
            title, text = DANGER_TEXT[s.type]
            msg = text.format(name=self.label(s.entity_id), area=self._area_text(s.entity_id))
            self.log("danger", f"{title}: {self.label(s.entity_id)}")
            self._fire("danger", sensor=s.entity_id, kind=s.type)
            self._update()
            await self.notify("danger", title, msg, tag=f"danger_{s.entity_id}")
            if s.type in ("smoke", "heat", "co"):
                if set_.get("danger_lights") and set_.get("lights"):
                    await self._lights_on()
                if set_.get("danger_unlock"):
                    for lock in set_.get("locks") or []:
                        await self._call("lock", "unlock", {"entity_id": lock})
                if set_.get("danger_sirens"):
                    await self._sirens(True)
            if s.type == "water" and set_.get("water_valve"):
                v = set_["water_valve"]
                dom = v.split(".")[0]
                await self._call(dom, "close_valve" if dom == "valve" else "turn_off", {"entity_id": v})
        else:
            if self.dangers.pop(s.entity_id, None) is None:
                return
            self.log("danger_end", f"Entwarnung: {self.label(s.entity_id)}")
            self._fire("danger_end", sensor=s.entity_id, kind=s.type)
            self._update()
            await self.notify("danger", "SmartAlarm: Entwarnung", f"{self.label(s.entity_id)} meldet wieder normal.",
                              tag=f"danger_{s.entity_id}", critical=False)
            if not self.dangers and self._sirens_on and not self.engine.state == TRIGGERED:
                await self._sirens(False)

    @callback
    def _on_watch(self, event: Event) -> None:
        eid = event.data["entity_id"]
        new, old = event.data.get("new_state"), event.data.get("old_state")
        if eid.startswith("person.") and new is not None:
            arrived = new.state == "home" and (old is None or old.state != "home")
            if arrived:
                self.hass.async_create_task(self._on_arrival(new.name))
        if not eid.startswith(("person.", "lock.")):
            self.hass.async_create_task(self._check_problems())
        self._check_presence()
        self._update()

    async def _on_arrival(self, name: str) -> None:
        s = self.store.settings
        if not self.engine.active:
            return
        if self.engine.mode == "night":
            minutes = float(s.get("night_arrival_grace") or 0)
            if minutes > 0:
                self.engine.start_grace(dt_util.now(), minutes)
                self.log("grace", f"{name} kommt heim – Eingangstüren {int(minutes)} min frei")
                self._persist()
            return
        if s.get("auto_disarm") and self.engine.mode in (s.get("auto_disarm_modes") or []):
            await self.async_disarm(by=f"{name} (heimgekommen)", check_code=False)

    @callback
    def _check_presence(self) -> None:
        s = self.store.settings
        states = [self.hass.states.get(p) for p in self.persons()]
        states = [x for x in states if x is not None]
        if not states:
            self._away_since = None
            return
        nobody = all(x.state != "home" for x in states)
        if not nobody:
            self._away_since = None
            return
        now = dt_util.now()
        self._away_since = self._away_since or now
        if (s.get("auto_arm") and self.engine.state == DISARMED
                and now - self._away_since >= timedelta(minutes=float(s.get("auto_arm_minutes") or 0))):
            ve = s.get("vacation_entity")
            vst = self.hass.states.get(ve) if ve else None
            mode = "vacation" if vst is not None and vst.state == "on" else "away"
            self._away_since = None
            self.hass.async_create_task(self.async_arm(mode, by="Automatik (alle weg)", force=True, check_code=False))

    async def _on_keypad(self, event: Event) -> None:
        d = event.data or {}
        aim = str(d.get("safe_mode_aim") or "")
        code = d.get("keypad_code")
        user = self.user_for_code(code, "disarm" if aim == "Disarmed" else "arm")
        trust = self.store.settings.get("keypad_trust_xsense", True)
        if not user and not trust:
            self.log("code_wrong", "Keypad: unbekannter Code")
            await self.notify("problem", "SmartAlarm: Keypad", "Am Keypad wurde ein unbekannter Code eingegeben.")
            return
        who = f"{user['name']} (Keypad)" if user else "Keypad"
        if aim == "Disarmed":
            await self.async_disarm(by=who, check_code=False)
        elif aim in ("Away", "Home"):
            mode = "away" if aim == "Away" else self.store.settings.get("keypad_home_mode", "night")
            await self.async_arm(mode, by=who, check_code=False)

    async def _on_push_action(self, event: Event) -> None:
        action = (event.data or {}).get("action")
        if action == ACTION_DISARM and self.store.settings.get("push_disarm_button", True):
            await self.async_disarm(by="Push-Nachricht", check_code=False)
        elif action == ACTION_SILENCE:
            await self._sirens(False)
            self.log("silence", "Sirene über Push-Nachricht abgeschaltet")
            self._update()

    # ================================================================ timers
    @callback
    def _schedule(self) -> None:
        if self._timer:
            self._timer()
            self._timer = None
        if self.engine.until:
            self._timer = async_track_point_in_time(self.hass, self._on_timer, self.engine.until)

    async def _on_timer(self, _now=None) -> None:
        self._timer = None
        now = dt_util.now()
        if self.engine.until and now < self.engine.until:
            now = self.engine.until        # timer fired a few ms early
        events = self.engine.tick(now, self.sensors(), self.open_ids(), self.store.settings.get("disarm_after_trigger"))
        for ev in events:
            if ev == "armed":
                bp = [self.label(e) for e in self.engine.bypassed]
                extra = f" – ignoriert: {', '.join(bp)}" if bp else ""
                who = f" von {self.engine.by}" if self.engine.by else ""
                self.log("armed", f"{MODE_LABEL[self.engine.mode]} scharf{who}{extra}")
                await self.notify("armed", f"SmartAlarm: {MODE_LABEL[self.engine.mode]}", f"Scharf geschaltet{who}.{extra}")
                self._fire("armed")
            elif ev == "pending":
                self.log("pending", f"{self.label(self.engine.triggered_by)} offen – Eingangsverzögerung")
                self._fire("pending")
            elif ev == TRIGGERED:
                await self._on_triggered()
            elif ev == "trigger_end":
                await self._sirens(False)
                self.log("trigger_end", "Alarmzeit abgelaufen – Sirene aus")
            elif ev == "rearmed":
                self.log("armed", f"Wieder scharf ({MODE_LABEL[self.engine.mode]})")
                self._fire("armed")
            elif ev == "disarmed":
                await self._alarm_stop(restore=True)
                self.log("disarmed", "Nach dem Alarm automatisch unscharf")
                self._fire("disarmed")
        self._schedule()
        self._persist()
        self._update()

    async def _minute(self, _now=None) -> None:
        if self.engine.grace_until and dt_util.now() >= self.engine.grace_until:
            self.engine.grace_until = None
            self._persist()
        self._check_presence()
        self.refresh_candidates()
        await self._check_problems()
        self._update()

    async def _check_problems(self) -> None:
        s = self.store.settings
        now = dt_util.now()
        probs: dict[str, dict] = {}
        limit = timedelta(minutes=float(s.get("unavailable_minutes") or 30))
        bat_min = float(s.get("battery_min") or 15)
        for sc in self.sensors():
            if not sc.enabled:
                continue
            name = self.label(sc.entity_id)
            h = self.health(sc.entity_id)
            st = self.hass.states.get(sc.entity_id)
            offline = st is None or st.state in ("unavailable", "unknown") or h.get("online") is False
            if offline:
                since = self._unavail_since.setdefault(sc.entity_id, now)
                if now - since >= limit:
                    probs[f"offline:{sc.entity_id}"] = {"kind": "offline", "entity_id": sc.entity_id,
                                                        "text": f"{name} ist nicht erreichbar"}
            else:
                self._unavail_since.pop(sc.entity_id, None)
            level = h.get("battery_level")
            if h.get("battery_low") or (level is not None and level < bat_min):
                txt = f"{name}: Batterie {int(level)} %" if level is not None else f"{name}: Batterie fast leer"
                probs[f"battery:{sc.entity_id}"] = {"kind": "battery", "entity_id": sc.entity_id, "level": level, "text": txt}
            if h.get("fault"):
                probs[f"fault:{sc.entity_id}"] = {"kind": "fault", "entity_id": sc.entity_id,
                                                  "text": f"{name} meldet eine Störung"}
            if h.get("eol"):
                probs[f"eol:{sc.entity_id}"] = {"kind": "eol", "entity_id": sc.entity_id,
                                                "text": f"{name}: Lebensdauer abgelaufen – Melder tauschen"}
        for key, p in probs.items():
            if key not in self._problem_sent:
                self._problem_sent.add(key)
                self.log("problem", p["text"])
                title = {"battery": "SmartAlarm: Batterie", "offline": "SmartAlarm: Melder offline",
                         "fault": "SmartAlarm: Störung", "eol": "SmartAlarm: Melder tauschen"}.get(p["kind"], "SmartAlarm")
                await self.notify("problem", title, p["text"], tag=f"problem_{key}")
        self._problem_sent &= set(probs)
        self._problems = probs

    # ================================================================ actions
    def _actions(self) -> list[dict]:
        acts = []
        if self.store.settings.get("push_disarm_button", True):
            acts.append({"action": ACTION_DISARM, "title": "Unscharf schalten", "authenticationRequired": True})
        return acts

    async def _alarm_start(self, what: str) -> None:
        s = self.store.settings
        mode = MODE_LABEL.get(self.engine.mode or "", "")
        await self.notify("triggered", "🚨 Einbruchsalarm!", f"{what} hat ausgelöst (Modus {mode}).",
                          actions=self._actions() + [{"action": ACTION_SILENCE, "title": "Sirene aus"}])
        await self._sirens(True)
        await self._lights_on()
        await self._lock_all()
        for script in s.get("scripts") or []:
            await self._call("script", "turn_on", {"entity_id": script, "variables": {
                "event": "triggered", "sensor": self.engine.triggered_by, "name": what, "mode": self.engine.mode}})

    async def _alarm_stop(self, restore: bool) -> None:
        await self._sirens(False)
        snap = self.store.runtime.pop("lights_snapshot", None)
        if restore and snap and self.store.settings.get("lights_restore", True) and not self.dangers:
            for eid in snap:
                await self._call(eid.split(".")[0], "turn_off", {"entity_id": eid})
        self._persist()

    async def _sirens(self, on: bool) -> None:
        sirens = self.store.settings.get("sirens") or []
        if not on and not self._sirens_on:
            return
        self._sirens_on = on
        for eid in sirens:
            dom = eid.split(".")[0]
            if dom == "alarm_control_panel":           # X-Sense SBS50 base station
                await self._call("xsense", "trigger_sos" if on else "cancel_sos", {"entity_id": eid})
            elif dom == "button":
                if on:
                    await self._call("button", "press", {"entity_id": eid})
            elif dom in ("siren", "switch", "light", "input_boolean"):
                await self._call(dom, "turn_on" if on else "turn_off", {"entity_id": eid})

    async def _lights_on(self) -> None:
        lights = self.store.settings.get("lights") or []
        if not lights:
            return
        if "lights_snapshot" not in self.store.runtime:
            self.store.runtime["lights_snapshot"] = [
                e for e in lights if (st := self.hass.states.get(e)) is not None and st.state == "off"]
        for eid in lights:
            await self._call(eid.split(".")[0], "turn_on", {"entity_id": eid})

    async def _lock_all(self) -> None:
        for lock in self.store.settings.get("locks") or []:
            st = self.hass.states.get(lock)
            if st is not None and st.state != "locked":
                await self._call("lock", "lock", {"entity_id": lock})

    async def _call(self, domain: str, service: str, data: dict) -> None:
        if not self.hass.services.has_service(domain, service):
            _LOGGER.warning("SmartAlarm: Aktion %s.%s nicht vorhanden", domain, service)
            return
        try:
            await self.hass.services.async_call(domain, service, data, blocking=False)
        except Exception as err:  # noqa: BLE001
            _LOGGER.warning("SmartAlarm: %s.%s fehlgeschlagen: %s", domain, service, err)

    # ================================================================ notify
    def targets(self) -> list[str]:
        chosen = self.store.settings.get("notify_targets") or []
        if chosen:
            return [t.removeprefix("notify.") for t in chosen]
        return sorted(s for s in self.hass.services.async_services().get("notify", {}) if s.startswith("mobile_app_"))

    async def notify(self, kind: str, title: str, text: str, actions: list[dict] | None = None,
                     tag: str | None = None, critical: bool | None = None, force: bool = False) -> int:
        s = self.store.settings
        if not force and kind not in (s.get("notify_events") or []) and kind not in CRITICAL_EVENTS:
            return 0
        critical = kind in CRITICAL_EVENTS if critical is None else critical
        sent = 0
        for service in self.targets():
            if not self.hass.services.has_service("notify", service):
                continue
            data = {"title": title, "message": text}
            if service.startswith("mobile_app_"):
                extra = {"group": DOMAIN, "tag": f"{DOMAIN}_{tag or kind}"}
                if actions:
                    extra["actions"] = actions
                if critical:
                    extra.update(CRITICAL_DATA)
                data["data"] = extra
            try:
                await self.hass.services.async_call("notify", service, data, blocking=False)
                sent += 1
            except Exception as err:  # noqa: BLE001
                _LOGGER.warning("SmartAlarm: Benachrichtigung an %s fehlgeschlagen: %s", service, err)
        return sent

    # ================================================================ settings
    async def async_save_settings(self, settings: dict) -> None:
        from .store import merged_settings  # noqa: PLC0415
        self.store.settings = merged_settings({**self.store.settings, **settings})
        self.engine.modes = AlarmEngine(self.store.settings["modes"]).modes
        await self.store.async_save()
        self._track_sensors()
        self._update()

    async def async_save_sensors(self, sensors: list[dict]) -> None:
        aux = aux_entity_ids(self.hass)
        self.store.sensors = [x for x in sensors if x["entity_id"] not in aux]
        await self.store.async_save()
        self._track_sensors()
        self._update()

    async def async_save_users(self, users: list[dict]) -> None:
        old = {u["id"]: u for u in self.store.users if u.get("id")}
        out = []
        for u in users:
            uid = u.get("id") or secrets.token_hex(4)
            prev = old.get(uid, {})
            item = {"id": uid, "name": (u.get("name") or "").strip() or "Benutzer",
                    "can_arm": u.get("can_arm", True) is not False, "can_disarm": u.get("can_disarm", True) is not False,
                    "salt": prev.get("salt"), "code_hash": prev.get("code_hash")}
            code = str(u.get("code") or "").strip()
            if code:
                if not code.isdigit() or len(code) < 4:
                    raise ServiceValidationError("Der Code muss mindestens 4 Ziffern haben.")
                item["salt"] = secrets.token_hex(8)
                item["code_hash"] = hash_code(code, item["salt"])
            elif u.get("clear_code"):
                item["salt"], item["code_hash"] = None, None
            out.append(item)
        self.store.users = out
        await self.store.async_save()
        self._update()

    def users_public(self) -> list[dict]:
        return [{"id": u["id"], "name": u["name"], "can_arm": u.get("can_arm", True),
                 "can_disarm": u.get("can_disarm", True), "has_code": bool(u.get("code_hash"))} for u in self.store.users]

    # ================================================================ status
    def log(self, kind: str, text: str) -> None:
        log = self.store.runtime.setdefault("log", [])
        log.insert(0, {"at": dt_util.now().isoformat(), "kind": kind, "text": text})
        del log[LOG_MAX:]
        self.store.save_runtime()

    def _area_text(self, eid: str | None) -> str:
        if not eid:
            return ""
        from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er  # noqa: PLC0415
        e = er.async_get(self.hass).async_get(eid)
        if not e:
            return ""
        area_id = e.area_id
        if not area_id and e.device_id:
            dev = dr.async_get(self.hass).async_get(e.device_id)
            area_id = dev.area_id if dev else None
        area = ar.async_get(self.hass).async_get_area(area_id) if area_id else None
        return f" ({area.name})" if area else ""

    def _fire(self, event: str, **extra) -> None:
        self.hass.bus.async_fire(EVENT, {"event": event, "state": self.engine.ha_state(), "mode": self.engine.mode,
                                         "sensor": self.engine.triggered_by, "by": self.engine.by, **extra})

    def _persist(self) -> None:
        self.store.runtime["engine"] = self.engine.to_dict()
        self.store.save_runtime()
        self._update()

    @callback
    def _update(self) -> None:
        async_dispatcher_send(self.hass, SIGNAL_UPDATE)

    def status(self) -> dict:
        e = self.engine
        now = dt_util.now()
        open_ids = self.open_ids()
        sensors = []
        for s in self.sensors():
            st = self.hass.states.get(s.entity_id)
            sensors.append({
                "entity_id": s.entity_id, "type": s.type, "name": self.label(s.entity_id),
                "state": st.state if st else "unavailable", "changed": st.last_changed.isoformat() if st else None,
                "armed": e.active and s.armed_in(e.mode), "bypassed": s.entity_id in e.bypassed, "enabled": s.enabled,
                "health": self.health(s.entity_id),
                "area": (self._cands.get(s.entity_id) or {}).get("area"),
            })
        persons = []
        for p in self.persons():
            st = self.hass.states.get(p)
            if st:
                persons.append({"entity_id": p, "name": st.name, "home": st.state == "home", "state": st.state})
        locks = []
        for lk in self.store.settings.get("locks") or []:
            st = self.hass.states.get(lk)
            locks.append({"entity_id": lk, "name": st.name if st else lk, "state": st.state if st else "unavailable"})
        check = {m: self.engine.check_arm(m, self.sensors(), open_ids) for m in MODES}
        return {
            "state": e.state, "ha_state": e.ha_state(), "mode": e.mode, "since": e.since.isoformat() if e.since else None,
            "until": e.until.isoformat() if e.until else None, "by": e.by, "triggered_by": e.triggered_by,
            "triggered_name": self.label(e.triggered_by) if e.triggered_by else None,
            "bypassed": sorted(e.bypassed), "grace_until": e.grace_until.isoformat() if e.grace_until else None,
            "now": now.isoformat(), "sensors": sensors, "persons": persons, "locks": locks,
            "dangers": [{"entity_id": k, "name": self.label(k), **v} for k, v in self.dangers.items()],
            "problems": list(self._problems.values()), "sirens_on": self._sirens_on,
            "away_since": self._away_since.isoformat() if self._away_since else None,
            "arm_check": {m: {"ok": c.ok, "blocking": c.blocking, "bypass": c.bypass} for m, c in check.items()},
            "code_arm": self.code_needed("arm"), "code_disarm": self.code_needed("disarm"),
            "log": (self.store.runtime.get("log") or [])[:60],
        }

    @property
    def title(self) -> str:
        return NAME

    def type_label(self, t: str) -> str:
        return TYPE_LABEL.get(t, t)
