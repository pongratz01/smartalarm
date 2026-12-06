"""Persistent storage: configuration (settings, sensors, users) and runtime state."""
from __future__ import annotations

import copy

from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store

from .const import DEFAULT_SETTINGS, RUNTIME_KEY, STORAGE_KEY, STORAGE_VERSION


def merged_settings(data: dict | None) -> dict:
    s = copy.deepcopy(DEFAULT_SETTINGS)
    for k, v in (data or {}).items():
        if k == "modes" and isinstance(v, dict):
            for m, cfg in v.items():
                s["modes"].setdefault(m, {}).update(cfg or {})
        else:
            s[k] = v
    return s


class SmartAlarmStore:
    def __init__(self, hass: HomeAssistant) -> None:
        self._config = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self._runtime = Store(hass, STORAGE_VERSION, RUNTIME_KEY)
        self.settings: dict = merged_settings(None)
        self.sensors: list[dict] | None = None     # None = never configured -> suggestions
        self.users: list[dict] = []
        self.runtime: dict = {}

    async def async_load(self) -> None:
        data = await self._config.async_load() or {}
        self.settings = merged_settings(data.get("settings"))
        self.sensors = data.get("sensors")
        self.users = data.get("users") or []
        self.runtime = await self._runtime.async_load() or {}

    async def async_save(self) -> None:
        await self._config.async_save({"settings": self.settings, "sensors": self.sensors, "users": self.users})

    def save_runtime(self) -> None:
        self._runtime.async_delay_save(lambda: self.runtime, 2)
