"""Diagnostics download (codes are never included)."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN
from .helpers import sensor_candidates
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
        "log": (m.store.runtime.get("log") or [])[:150],
    }
