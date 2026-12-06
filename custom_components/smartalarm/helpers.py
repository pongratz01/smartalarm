"""Find sensors and devices that SmartAlarm can use.

One physical detector usually has several entities (X-Sense via MQTT: Smoke Status, Battery Status,
Online Status, Smoke Fault Status, End of Life). Every entity gets a *role*: the one that reports the
alarm is the "main" sensor, the others describe the health of the same device (battery, online,
fault, end of life). SmartAlarm works with the main sensors and reads the rest from the same device.
"""
from __future__ import annotations

import re

from homeassistant.core import HomeAssistant
from homeassistant.helpers import area_registry as ar
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from .const import DANGER_TYPES, DEVICE_CLASS_TYPE, DOMAIN

CLOUD_XSENSE = "xsense"
AUX_ROLES = ("battery", "battery_pct", "online", "fault", "eol")

# words in entity id / name that mark a health entity, checked before the main-sensor guess
_AUX_WORDS = (
    (("end of life", "end_of_life", "endoflife", "lifetime", "lebensdauer", "eol"), "eol"),
    (("battery", "batterie", "akku"), "battery"),
    (("online", "connectivity", "verbindung", "erreichbar"), "online"),
    (("fault", "störung", "stoerung", "fehler", "problem", "malfunction"), "fault"),
)
# entities that look like a sensor by name but are not one
_IGNORE_WORDS = ("debug", "test", "mute", "silence", "stumm", "klingel", "doorbell", "türglocke", "tuerglocke",
                 "update", "firmware", "signal", "rssi", "linkquality")
# name fallback for entities without device_class – only detector types, never doors (too many false hits)
_MAIN_WORDS = ((("smoke", "rauch"), "smoke"), (("carbon", "co_status", "co status", "kohlenmon"), "co"),
               (("heat", "hitze"), "heat"), (("leak", "water", "wasser"), "water"))

TYPE_DEVICE = {"smoke": "Rauchmelder", "heat": "Hitzemelder", "co": "CO-Melder", "water": "Wassermelder",
               "door": "Tür", "window": "Fenster", "vibration": "Erschütterungssensor", "motion": "Bewegungsmelder",
               "presence": "Präsenzmelder", "tamper": "Sabotagekontakt", "other": "Sensor"}


def _norm(name: str | None) -> str:
    """Device name without brand words, for matching the same X-Sense device in two integrations."""
    s = (name or "").lower()
    s = re.sub(r"x-?sense|xsense|mqtt|cloud", " ", s)
    return re.sub(r"[^a-z0-9äöüß]+", "", s)


def classify(domain: str, device_class: str | None, entity_id: str, name: str) -> tuple[str, str | None]:
    """Return (role, type). role is 'main', one of AUX_ROLES or 'ignore'."""
    text = f"{entity_id} {name}".lower().replace("_", " ")
    if domain == "sensor":
        return ("battery_pct", None) if device_class == "battery" else ("ignore", None)
    if device_class == "battery":
        return "battery", None
    if device_class == "connectivity":
        return "online", None
    if device_class == "problem":
        return ("eol", None) if any(w in text for w in _AUX_WORDS[0][0]) else ("fault", None)
    # health words win over a device_class (e.g. "Smoke Fault Status" published as device_class smoke)
    for words, role in _AUX_WORDS:
        if any(w in text for w in words):
            return role, None
    if any(w in text for w in _IGNORE_WORDS):
        return "ignore", None
    if device_class in DEVICE_CLASS_TYPE:
        return "main", DEVICE_CLASS_TYPE[device_class]
    if device_class:
        return "ignore", None
    for words, t in _MAIN_WORDS:
        if any(w in text for w in words):
            return "main", t
    return "ignore", None


def guess_type(device_class: str | None, entity_id: str, name: str) -> str | None:
    role, t = classify("binary_sensor", device_class, entity_id, name)
    return t if role == "main" else None


def auto_name(c: dict) -> str:
    """Readable name for a sensor without a name of its own."""
    if c.get("device_user_name"):
        return c["device_user_name"]
    t = c.get("type")
    if t in DANGER_TYPES:
        base = TYPE_DEVICE.get(t, "Melder")
        if c.get("area"):
            return f"{base} {c['area']}"
        m = re.search(r"_0*(\d+)\)?\s*$", c.get("device_name") or "") or re.search(r"_0*(\d+)\)", c.get("name") or "")
        if m:
            return f"{base} {m.group(1)}"
    name = c.get("name") or c["entity_id"]
    dev = c.get("device_name")
    # "Smoke Alarm(…) Smoke Status" -> device name is enough when the rest only repeats the type
    if dev and name.startswith(dev) and len(name) > len(dev):
        rest = name[len(dev):].strip(" -:")
        if rest.lower() in ("smoke status", "heat status", "co status", "water status", "leak", "contact", "status", ""):
            return dev
    return name


def _area_of(entry, dev, area_reg):
    area_id = (entry.area_id if entry else None) or (dev.area_id if dev else None)
    area = area_reg.async_get_area(area_id) if area_id else None
    return area_id, area.name if area else None


def sensor_candidates(hass: HomeAssistant) -> list[dict]:
    """Main sensors (one per detector function) with the health entities of the same device."""
    ent_reg, dev_reg, area_reg = er.async_get(hass), dr.async_get(hass), ar.async_get(hass)
    aux: dict[str, dict[str, str]] = {}
    mains: list[dict] = []
    for eid in sorted(hass.states.async_entity_ids("binary_sensor") + hass.states.async_entity_ids("sensor")):
        domain = eid.split(".")[0]
        st = hass.states.get(eid)
        entry = ent_reg.async_get(eid)
        if entry and (entry.disabled_by or entry.platform == DOMAIN):
            continue
        dc = (st.attributes.get("device_class") if st else None) or (entry.device_class or entry.original_device_class if entry else None)
        name = (st.attributes.get("friendly_name") if st else None) or eid
        role, t = classify(domain, dc, eid, name)
        if role == "ignore":
            continue
        dev = dev_reg.async_get(entry.device_id) if entry and entry.device_id else None
        if role != "main":
            if dev:
                aux.setdefault(dev.id, {}).setdefault(role, eid)
            continue
        if domain != "binary_sensor" or (entry and entry.entity_category):
            continue
        area_id, area = _area_of(entry, dev, area_reg)
        mains.append({
            "entity_id": eid, "name": name, "device_class": dc, "type": t,
            "platform": entry.platform if entry else None,
            "device_id": dev.id if dev else None,
            "device_name": dev.name if dev else None, "device_user_name": dev.name_by_user if dev else None,
            "manufacturer": dev.manufacturer if dev else None, "model": dev.model if dev else None,
            "area_id": area_id, "area": area,
        })
    for c in mains:
        a = aux.get(c["device_id"] or "", {})
        c["aux"] = {r: a[r] for r in AUX_ROLES if r in a}
        c["battery"] = a.get("battery_pct") or a.get("battery")
        c["auto_name"] = auto_name(c)
    _mark_duplicates(mains)
    return mains


def aux_entity_ids(hass: HomeAssistant) -> set[str]:
    """All entities that are health entities of a device (never a sensor of their own)."""
    ent_reg = er.async_get(hass)
    out = set()
    for eid in hass.states.async_entity_ids("binary_sensor"):
        st = hass.states.get(eid)
        entry = ent_reg.async_get(eid)
        dc = (st.attributes.get("device_class") if st else None) or (entry.original_device_class if entry else None)
        role, _ = classify("binary_sensor", dc, eid, (st.attributes.get("friendly_name") if st else None) or eid)
        if role in AUX_ROLES:
            out.add(eid)
    return out


def _mark_duplicates(cands: list[dict]) -> None:
    """X-Sense devices can come twice (MQTT + cloud). Prefer MQTT, mark the cloud copy."""
    mqtt = {(_norm(c["device_name"]), c["type"]) for c in cands if c["platform"] == "mqtt"}
    mqtt_types = {c["type"] for c in cands if c["platform"] == "mqtt"}
    for c in cands:
        c["duplicate"] = False
        if c["platform"] != CLOUD_XSENSE:
            continue
        key = (_norm(c["device_name"]), c["type"])
        if key in mqtt or (c["type"] in mqtt_types and not _norm(c["device_name"])):
            c["duplicate"] = True


def suggested_sensors(cands: list[dict]) -> list[dict]:
    """Starting set: everything except cloud duplicates."""
    return [{"entity_id": c["entity_id"], "type": c["type"]} for c in cands if not c["duplicate"]]


def entity_options(hass: HomeAssistant) -> dict:
    """Entities for the action pickers."""
    ent_reg = er.async_get(hass)

    def lst(*domains, flt=None):
        res = []
        for d in domains:
            for eid in sorted(hass.states.async_entity_ids(d)):
                e = ent_reg.async_get(eid)
                if e and (e.disabled_by or e.platform == DOMAIN):
                    continue
                st = hass.states.get(eid)
                item = {"entity_id": eid, "name": st.attributes.get("friendly_name") or eid,
                        "platform": e.platform if e else None}
                if flt is None or flt(item):
                    res.append(item)
        return res

    xsense_station = lambda i: i["platform"] == CLOUD_XSENSE  # noqa: E731
    drill = lambda i: i["platform"] == CLOUD_XSENSE and any(  # noqa: E731
        k in i["entity_id"] for k in ("fire_drill", "co_drill", "gas_drill"))
    return {
        "sirens": lst("siren") + lst("alarm_control_panel", flt=xsense_station) + lst("button", flt=drill) + lst("switch"),
        "lights": lst("light") + lst("switch"),
        "locks": lst("lock"),
        "scripts": lst("script"),
        "persons": lst("person"),
        "vacation": lst("input_boolean") + lst("switch") + lst("binary_sensor"),
        "valves": lst("valve") + lst("switch"),
        "notify": sorted(hass.services.async_services().get("notify", {}).keys()),
    }
