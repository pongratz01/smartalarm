"""Unit tests for the pure-Python alarm engine."""
from datetime import datetime, timedelta

from custom_components.smartalarm.engine import AlarmEngine, SensorCfg

T0 = datetime(2026, 12, 6, 12, 0, 0)
DOOR = SensorCfg.from_dict({"entity_id": "binary_sensor.haustuer", "type": "door"})
WIN = SensorCfg.from_dict({"entity_id": "binary_sensor.fenster", "type": "window"})
PIR = SensorCfg.from_dict({"entity_id": "binary_sensor.flur", "type": "motion"})
SENS = [DOOR, WIN, PIR]


def test_defaults_per_type():
    assert DOOR.delay and not DOOR.allow_open and DOOR.modes == ["away", "night", "vacation"]
    assert WIN.allow_open and not WIN.delay
    assert PIR.modes == ["away", "vacation"]


def test_exit_entry_trigger_cycle():
    e = AlarmEngine()
    assert e.arm("away", T0) == "arming"
    assert e.ha_state() == "arming"
    assert e.on_open(DOOR, T0 + timedelta(seconds=10)) is None          # leaving through the door
    assert e.tick(T0 + timedelta(seconds=60), SENS, set()) == ["armed"]
    assert e.ha_state() == "armed_away"
    assert e.on_open(DOOR, T0 + timedelta(minutes=5)) == "pending"
    assert e.on_open(PIR, T0 + timedelta(minutes=5, seconds=3)) is None  # walking in
    assert e.tick(T0 + timedelta(minutes=5, seconds=30), SENS, set()) == ["triggered"]
    assert e.triggered_by == DOOR.entity_id
    ev = e.tick(T0 + timedelta(minutes=8, seconds=30), SENS, {DOOR.entity_id})
    assert ev == ["trigger_end", "rearmed"] and DOOR.entity_id in e.bypassed


def test_window_triggers_immediately_and_during_pending():
    e = AlarmEngine()
    e.arm("away", T0, skip_delay=True)
    assert e.on_open(WIN, T0) == "triggered"
    e.disarm(T0)
    e.arm("away", T0, skip_delay=True)
    e.on_open(DOOR, T0)
    assert e.on_open(WIN, T0 + timedelta(seconds=2)) == "triggered"


def test_night_ignores_motion_and_grace():
    e = AlarmEngine()
    e.arm("night", T0)
    assert e.state == "armed"            # night: no exit delay
    assert e.on_open(PIR, T0) is None
    e.start_grace(T0, 10)
    assert e.on_open(DOOR, T0 + timedelta(minutes=5)) is None
    assert e.on_open(DOOR, T0 + timedelta(minutes=11)) == "pending"


def test_arm_check_and_door_left_open():
    e = AlarmEngine()
    chk = e.check_arm("away", SENS, {WIN.entity_id, DOOR.entity_id})
    assert not chk.ok and chk.blocking == [DOOR.entity_id] and chk.bypass == [WIN.entity_id]
    assert e.check_arm("away", SENS, {DOOR.entity_id}, force=True).ok
    # door still open after the exit delay -> entry delay starts
    e.arm("away", T0)
    ev = e.tick(T0 + timedelta(seconds=60), SENS, {DOOR.entity_id, WIN.entity_id})
    assert ev == ["armed", "pending"] and WIN.entity_id in e.bypassed


def test_disabled_and_restore():
    e = AlarmEngine()
    off = SensorCfg.from_dict({"entity_id": "binary_sensor.x", "type": "window", "enabled": False})
    e.arm("away", T0, skip_delay=True)
    assert e.on_open(off, T0) is None
    e.on_open(DOOR, T0)
    d = e.to_dict()
    e2 = AlarmEngine()
    e2.restore(d, datetime.fromisoformat)
    assert e2.ha_state() == "armed_away"   # restart during entry delay -> armed, never an alarm


def test_version_consistent():
    import json
    import re
    from pathlib import Path
    base = Path(__file__).parent.parent / "custom_components" / "smartalarm"
    v = json.loads((base / "manifest.json").read_text())["version"]
    ws = re.search(r'VERSION = "([^"]+)"', (base / "websocket.py").read_text()).group(1)
    cl = re.search(r"^## (\S+)", (base / "CHANGELOG.md").read_text(), re.M).group(1)
    assert v == ws == cl
