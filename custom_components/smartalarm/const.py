"""Constants for SmartAlarm."""
from __future__ import annotations

DOMAIN = "smartalarm"
NAME = "SmartAlarm"
STORAGE_KEY = "smartalarm.config"
RUNTIME_KEY = "smartalarm.runtime"
STORAGE_VERSION = 1

PANEL_URL = "smartalarm"
PANEL_JS = "smartalarm-panel.js"
STATIC_URL = "/smartalarm_static"

SIGNAL_UPDATE = "smartalarm_update"
EVENT = "smartalarm_event"

# ---------------------------------------------------------------- states
DISARMED = "disarmed"
ARMING = "arming"
ARMED = "armed"          # combined with a mode
PENDING = "pending"
TRIGGERED = "triggered"

MODES = ("away", "night", "vacation")
MODE_LABEL = {"away": "Abwesend", "night": "Nacht", "vacation": "Urlaub"}

# ---------------------------------------------------------------- sensor types
# intrusion types only count while armed, danger types are watched around the clock
INTRUSION_TYPES = ("door", "window", "vibration", "motion", "presence", "tamper")
DANGER_TYPES = ("smoke", "heat", "co", "water")
TYPES = INTRUSION_TYPES + DANGER_TYPES + ("other",)
TYPE_LABEL = {
    "door": "Tür", "window": "Fenster", "vibration": "Erschütterung", "motion": "Bewegung",
    "presence": "Präsenz", "tamper": "Sabotage", "smoke": "Rauch", "heat": "Hitze",
    "co": "Kohlenmonoxid", "water": "Wasser", "other": "Sonstiges",
}
# binary_sensor device_class -> our type
DEVICE_CLASS_TYPE = {
    "door": "door", "garage_door": "door", "opening": "window", "window": "window",
    "vibration": "vibration", "motion": "motion", "occupancy": "presence", "presence": "presence",
    "tamper": "tamper", "smoke": "smoke", "heat": "heat", "carbon_monoxide": "co",
    "gas": "co", "moisture": "water",
}

# defaults per type: modes in which the sensor is armed, entry delay, may be open when arming
TYPE_DEFAULTS = {
    "door": {"modes": ["away", "night", "vacation"], "delay": True, "allow_open": False},
    "window": {"modes": ["away", "night", "vacation"], "delay": False, "allow_open": True},
    "vibration": {"modes": ["away", "night", "vacation"], "delay": False, "allow_open": True},
    "motion": {"modes": ["away", "vacation"], "delay": False, "allow_open": True},
    "presence": {"modes": ["away", "vacation"], "delay": False, "allow_open": True},
    "tamper": {"modes": ["away", "night", "vacation"], "delay": False, "allow_open": True},
    "other": {"modes": ["away", "vacation"], "delay": False, "allow_open": True},
}

DEFAULT_MODES = {
    "away": {"enabled": True, "exit_delay": 60, "entry_delay": 30, "trigger_time": 180},
    "night": {"enabled": True, "exit_delay": 0, "entry_delay": 30, "trigger_time": 180},
    "vacation": {"enabled": True, "exit_delay": 60, "entry_delay": 30, "trigger_time": 300},
}

DEFAULT_SETTINGS: dict = {
    "modes": DEFAULT_MODES,
    # codes
    "code_arm_required": False,
    "code_disarm_required": True,
    "keypad_trust_xsense": True,          # X-Sense only sends codes it accepted itself
    "keypad_home_mode": "night",          # X-Sense keypad "Home" button -> our mode
    # automation
    "persons": [],                        # empty = all person.* entities
    "auto_arm": True,
    "auto_arm_minutes": 5,
    "auto_disarm": True,
    "auto_disarm_modes": ["away", "vacation"],
    "vacation_entity": "",                # input_boolean / switch for vacation -> arm "vacation"
    "night_arrival_grace": 10,            # min: someone comes home in night mode -> doors with delay free
    # alarm actions
    "notify_targets": [],                 # notify services, empty = all mobile_app_*
    "notify_events": ["triggered", "pending", "armed", "disarmed", "arm_failed", "danger", "problem"],
    "push_disarm_button": True,
    "sirens": [],                         # siren.*, switch.*, alarm_control_panel.* (X-Sense SOS), button.*
    "lights": [],
    "lights_restore": True,
    "locks": [],                          # lock.* to lock on intrusion alarm
    "lock_on_arm": False,                 # lock the locks when arming away/vacation
    "scripts": [],                        # script.* run on alarm with variables
    "disarm_after_trigger": False,
    # danger (smoke/heat/co/water)
    "danger_lights": True,                # switch the alarm lights on for fire/CO at night
    "danger_unlock": False,               # unlock the front door on fire/CO (escape route)
    "water_valve": "",                    # switch/valve to close on water alarm
    "danger_sirens": False,               # also sound the sirens for fire/CO
    # monitoring
    "battery_min": 15,
    "unavailable_minutes": 30,
}

NOTIFY_EVENT_LABEL = {
    "triggered": "Einbruchsalarm",
    "pending": "Eingangsverzögerung läuft",
    "armed": "Scharf geschaltet",
    "disarmed": "Unscharf geschaltet",
    "arm_failed": "Scharfschalten nicht möglich",
    "danger": "Rauch, Hitze, CO, Wasser",
    "problem": "Sensor offline / Batterie leer",
}
CRITICAL_EVENTS = {"triggered", "danger"}

ACTION_DISARM = "SMARTALARM_DISARM"
ACTION_SILENCE = "SMARTALARM_SILENCE"
