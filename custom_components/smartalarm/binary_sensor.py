"""Helper binary sensors: danger (smoke/heat/CO/water) and 'everything closed'."""
from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.dispatcher import async_dispatcher_connect

from .alarm_control_panel import device_info
from .const import DOMAIN, SIGNAL_UPDATE


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities) -> None:
    m = hass.data[DOMAIN]["manager"]
    async_add_entities([DangerSensor(m), OpenSensor(m)])


class _Base(BinarySensorEntity):
    _attr_should_poll = False
    _attr_has_entity_name = True

    def __init__(self, manager) -> None:
        self.manager = manager
        self._attr_device_info = device_info()

    async def async_added_to_hass(self) -> None:
        @callback
        def _upd() -> None:
            self.async_write_ha_state()
        self.async_on_remove(async_dispatcher_connect(self.hass, SIGNAL_UPDATE, _upd))


class DangerSensor(_Base):
    _attr_unique_id = "smartalarm_danger"
    _attr_translation_key = "danger"
    _attr_device_class = BinarySensorDeviceClass.SAFETY

    @property
    def is_on(self) -> bool:
        return bool(self.manager.dangers)

    @property
    def extra_state_attributes(self) -> dict:
        return {"sensors": sorted(self.manager.dangers),
                "types": sorted({d["type"] for d in self.manager.dangers.values()})}


class OpenSensor(_Base):
    """On when a door or window is open."""
    _attr_unique_id = "smartalarm_open"
    _attr_translation_key = "open"
    _attr_device_class = BinarySensorDeviceClass.OPENING

    def _open(self) -> list[str]:
        ids = self.manager.open_ids()
        return sorted(s.entity_id for s in self.manager.sensors() if s.type in ("door", "window") and s.entity_id in ids)

    @property
    def is_on(self) -> bool:
        return bool(self._open())

    @property
    def extra_state_attributes(self) -> dict:
        return {"open": self._open(), "names": [self.manager.label(e) for e in self._open()]}
