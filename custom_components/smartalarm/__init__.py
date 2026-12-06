"""SmartAlarm – alarm system for Home Assistant (companion of SmartHeat)."""
from __future__ import annotations

from pathlib import Path

import voluptuous as vol
from homeassistant.components import frontend, panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import config_validation as cv

from .const import DOMAIN, MODES, PANEL_JS, PANEL_URL, STATIC_URL
from .manager import SmartAlarmManager
from .websocket import async_register_websocket

PLATFORMS = [Platform.ALARM_CONTROL_PANEL, Platform.BINARY_SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    manager = SmartAlarmManager(hass, entry)
    hass.data.setdefault(DOMAIN, {})["manager"] = manager
    await manager.async_start()

    if not hass.data[DOMAIN].get("static_registered"):
        await hass.http.async_register_static_paths([
            StaticPathConfig(STATIC_URL, str(Path(__file__).parent / "frontend"), cache_headers=False)
        ])
        async_register_websocket(hass)
        _register_services(hass)
        hass.data[DOMAIN]["static_registered"] = True

    await panel_custom.async_register_panel(
        hass,
        frontend_url_path=PANEL_URL,
        webcomponent_name="smartalarm-panel",
        module_url=f"{STATIC_URL}/{PANEL_JS}?v={_file_version()}",
        sidebar_title="Alarmanlage",
        sidebar_icon="mdi:shield-home",
        require_admin=False,
        config={},
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


def _register_services(hass: HomeAssistant) -> None:
    def m() -> SmartAlarmManager:
        return hass.data[DOMAIN]["manager"]

    async def arm(call: ServiceCall) -> None:
        await m().async_arm(call.data["mode"], by=call.data.get("by") or "Aktion", force=call.data["force"],
                            skip_delay=call.data["skip_delay"], check_code=False)

    async def disarm(call: ServiceCall) -> None:
        await m().async_disarm(by=call.data.get("by") or "Aktion", check_code=False)

    async def silence(call: ServiceCall) -> None:
        await m()._sirens(False)

    async def panic(call: ServiceCall) -> None:
        await m().async_trigger(call.data.get("by") or "Panik-Aktion")

    hass.services.async_register(DOMAIN, "arm", arm, vol.Schema({
        vol.Required("mode"): vol.In(MODES), vol.Optional("force", default=False): cv.boolean,
        vol.Optional("skip_delay", default=False): cv.boolean, vol.Optional("by"): cv.string}))
    hass.services.async_register(DOMAIN, "disarm", disarm, vol.Schema({vol.Optional("by"): cv.string}))
    hass.services.async_register(DOMAIN, "silence", silence, vol.Schema({}))
    hass.services.async_register(DOMAIN, "panic", panic, vol.Schema({vol.Optional("by"): cv.string}))


def _file_version(name: str = PANEL_JS) -> str:
    try:
        return str(int((Path(__file__).parent / "frontend" / name).stat().st_mtime))
    except OSError:
        return "0"


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    manager: SmartAlarmManager = hass.data[DOMAIN].pop("manager")
    await manager.async_stop()
    frontend.async_remove_panel(hass, PANEL_URL)
    return ok
