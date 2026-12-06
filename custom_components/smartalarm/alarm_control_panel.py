"""The SmartAlarm alarm panel entity."""
from __future__ import annotations

from homeassistant.components.alarm_control_panel import (
    AlarmControlPanelEntity,
    AlarmControlPanelEntityFeature,
    AlarmControlPanelState,
    CodeFormat,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect

from .const import DOMAIN, MODE_LABEL, NAME, SIGNAL_UPDATE


def device_info() -> DeviceInfo:
    return DeviceInfo(identifiers={(DOMAIN, "house")}, name=NAME, manufacturer=NAME,
                      model="Alarmanlage", entry_type=DeviceEntryType.SERVICE)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities) -> None:
    async_add_entities([SmartAlarmPanel(hass.data[DOMAIN]["manager"])])


class SmartAlarmPanel(AlarmControlPanelEntity):
    _attr_should_poll = False
    _attr_has_entity_name = True
    _attr_name = None
    _attr_unique_id = "smartalarm_panel"
    _attr_translation_key = "panel"

    def __init__(self, manager) -> None:
        self.manager = manager
        self._attr_device_info = device_info()

    async def async_added_to_hass(self) -> None:
        @callback
        def _upd() -> None:
            self.async_write_ha_state()
        self.async_on_remove(async_dispatcher_connect(self.hass, SIGNAL_UPDATE, _upd))

    @property
    def supported_features(self) -> AlarmControlPanelEntityFeature:
        f = AlarmControlPanelEntityFeature.TRIGGER
        modes = self.manager.store.settings["modes"]
        for m, flag in (("away", AlarmControlPanelEntityFeature.ARM_AWAY),
                        ("night", AlarmControlPanelEntityFeature.ARM_NIGHT),
                        ("vacation", AlarmControlPanelEntityFeature.ARM_VACATION)):
            if modes.get(m, {}).get("enabled", True):
                f |= flag
        return f

    @property
    def alarm_state(self) -> AlarmControlPanelState:
        return AlarmControlPanelState(self.manager.engine.ha_state())

    @property
    def code_format(self) -> CodeFormat | None:
        m = self.manager
        return CodeFormat.NUMBER if m.code_needed("disarm") or m.code_needed("arm") else None

    @property
    def code_arm_required(self) -> bool:
        return self.manager.code_needed("arm")

    @property
    def changed_by(self) -> str | None:
        return self.manager.engine.by

    @property
    def extra_state_attributes(self) -> dict:
        e = self.manager.engine
        return {
            "mode": e.mode, "mode_label": MODE_LABEL.get(e.mode or ""),
            "until": e.until.isoformat() if e.until else None,
            "triggered_by": e.triggered_by, "bypassed": sorted(e.bypassed),
            "open_sensors": sorted(self.manager.open_ids()),
        }

    async def async_alarm_disarm(self, code: str | None = None) -> None:
        await self.manager.async_disarm(code)

    async def async_alarm_arm_away(self, code: str | None = None) -> None:
        await self.manager.async_arm("away", code)

    async def async_alarm_arm_night(self, code: str | None = None) -> None:
        await self.manager.async_arm("night", code)

    async def async_alarm_arm_vacation(self, code: str | None = None) -> None:
        await self.manager.async_arm("vacation", code)

    async def async_alarm_trigger(self, code: str | None = None) -> None:
        await self.manager.async_trigger("Alarm-Entität")
