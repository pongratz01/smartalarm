"""Diagnostics download (codes are never included)."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN
from homeassistant.helpers import entity_registry as er

from .helpers import classify, sensor_candidates
from .websocket import VERSION


async def async_get_config_entry_diagnostics(hass: HomeAssistant, entry: ConfigEntry) -> dict:
    m = hass.data[DOMAIN]["manager"]
    return {
        "version": VERSION,
        "settings": m.store.settings,
        "sensors": m.store.sensors,
        "users": m.users_public(),
        "status": m.status(),
        "candidates": sensor_candidates(hass),
        "roles": _roles(hass),
        "log": (m.store.runtime.get("log") or [])[:150],
    }


def _roles(hass: HomeAssistant) -> list[dict]:
    """How every binary sensor was understood (main sensor, battery, online, fault, end of life, ignored)."""
    reg = er.async_get(hass)
    out = []
    for st in hass.states.async_all("binary_sensor"):
        e = reg.async_get(st.entity_id)
        dc = st.attributes.get("device_class") or (e.original_device_class if e else None)
        role, t = classify("binary_sensor", dc, st.entity_id, st.attributes.get("friendly_name") or st.entity_id)
        if role != "ignore" or dc:
            out.append({"entity_id": st.entity_id, "name": st.attributes.get("friendly_name"), "device_class": dc,
                        "platform": e.platform if e else None, "category": e.entity_category if e else None,
                        "role": role, "type": t, "state": st.state})
    return out
