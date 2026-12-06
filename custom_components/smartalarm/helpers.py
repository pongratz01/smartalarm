"""Find sensors and devices that SmartAlarm can use."""
from __future__ import annotations

import re

from homeassistant.core import HomeAssistant
from homeassistant.helpers import area_registry as ar
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from .const import DEVICE_CLASS_TYPE, DOMAIN

# integrations whose sensors we know: MQTT (Zigbee2MQTT, X-Sense MQTT), X-Sense cloud, Nuki
CLOUD_XSENSE = "xsense"


def _norm(name: str | None) -> str:
    """Device name without brand words, for matching the same X-Sense device in two integrations."""
    s = (name or "").lower()
    s = re.sub(r"x-?sense|xsense|mqtt|cloud", " ", s)
    return re.sub(r"[^a-z0-9äöüß]+", "", s)


def guess_type(device_class: str | None, entity_id: str, name: str) -> str | None:
    if device_class in DEVICE_CLASS_TYPE:
        return DEVICE_CLASS_TYPE[device_class]
    text = f"{entity_id} {name}".lower()
    for words, t in ((("smoke", "rauch"), "smoke"), (("carbon", "co_", "kohlenmon"), "co"),
                     (("heat_alarm", "hitze"), "heat"), (("leak", "water", "wasser"), "water"),
                     (("vibration", "erschütter"), "vibration"), (("contact", "kontakt", "tür", "door"), "door")):
        if any(w in text for w in words):
            return t
    return None


def sensor_candidates(hass: HomeAssistant) -> list[dict]:
    """All binary sensors with a known alarm type, with device + battery info."""
    ent_reg, dev_reg, area_reg = er.async_get(hass), dr.async_get(hass), ar.async_get(hass)
    batteries: dict[str, str] = {}
    for e in ent_reg.entities.values():
        if e.domain == "sensor" and e.device_id and (e.device_class or e.original_device_class) == "battery":
            batteries.setdefault(e.device_id, e.entity_id)
    out = []
    for eid in sorted(hass.states.async_entity_ids("binary_sensor")):
        st = hass.states.get(eid)
        entry = ent_reg.async_get(eid)
        if entry and (entry.disabled_by or entry.platform == DOMAIN or entry.entity_category):
            continue
        dc = st.attributes.get("device_class") if st else None
        name = (st.attributes.get("friendly_name") if st else None) or eid
        t = guess_type(dc, eid, name)
        if t is None:
            continue
        dev = dev_reg.async_get(entry.device_id) if entry and entry.device_id else None
        area_id = (entry.area_id if entry else None) or (dev.area_id if dev else None)
        area = area_reg.async_get_area(area_id) if area_id else None
        out.append({
            "entity_id": eid, "name": name, "device_class": dc, "type": t,
            "platform": entry.platform if entry else None,
            "device_id": dev.id if dev else None,
            "device_name": (dev.name_by_user or dev.name) if dev else None,
            "manufacturer": dev.manufacturer if dev else None, "model": dev.model if dev else None,
            "area_id": area_id, "area": area.name if area else None,
            "battery": batteries.get(dev.id) if dev else None,
        })
    _mark_duplicates(out)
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
