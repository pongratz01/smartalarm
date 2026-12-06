"""WebSocket API used by the SmartAlarm panel."""
from __future__ import annotations

import voluptuous as vol
from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.dispatcher import async_dispatcher_connect

from .const import (
    DEFAULT_SETTINGS,
    DOMAIN,
    MODE_LABEL,
    MODES,
    NOTIFY_EVENT_LABEL,
    SIGNAL_UPDATE,
    TYPE_DEFAULTS,
    TYPE_LABEL,
    TYPES,
)
from .engine import SensorCfg
from .helpers import entity_options, sensor_candidates

VERSION = "0.1.0"


def _mgr(hass: HomeAssistant):
    return hass.data[DOMAIN]["manager"]


def async_register_websocket(hass: HomeAssistant) -> None:
    for cmd in (ws_config, ws_candidates, ws_status, ws_subscribe, ws_arm, ws_disarm, ws_silence,
                ws_save_settings, ws_save_sensors, ws_save_users, ws_notify_test):
        websocket_api.async_register_command(hass, cmd)


async def _user_name(hass, connection) -> str | None:
    user = connection.user
    if user is None:
        return None
    for st in hass.states.async_all("person"):
        if st.attributes.get("user_id") == user.id:
            return st.name
    return user.name


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/config"})
@callback
def ws_config(hass, connection, msg):
    m = _mgr(hass)
    sensors = [{**SensorCfg.from_dict(d).__dict__} for d in (m.store.sensors or [])]
    connection.send_result(msg["id"], {
        "settings": m.store.settings, "sensors": sensors, "users": m.users_public(), "version": VERSION,
        "modes": MODES, "mode_label": MODE_LABEL, "types": TYPES, "type_label": TYPE_LABEL,
        "type_defaults": TYPE_DEFAULTS, "notify_events": NOTIFY_EVENT_LABEL, "default_settings": DEFAULT_SETTINGS,
    })


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/candidates"})
@callback
def ws_candidates(hass, connection, msg):
    connection.send_result(msg["id"], {"sensors": sensor_candidates(hass), "options": entity_options(hass)})


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/status"})
@callback
def ws_status(hass, connection, msg):
    connection.send_result(msg["id"], _mgr(hass).status())


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/subscribe"})
@callback
def ws_subscribe(hass, connection, msg):
    @callback
    def _forward() -> None:
        connection.send_message(websocket_api.event_message(msg["id"], {"status": _mgr(hass).status()}))

    connection.subscriptions[msg["id"]] = async_dispatcher_connect(hass, SIGNAL_UPDATE, _forward)
    connection.send_result(msg["id"])


def _err(connection, msg, err: Exception) -> None:
    connection.send_error(msg["id"], "invalid", str(err))


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/arm", vol.Required("mode"): vol.In(MODES),
                                  vol.Optional("code"): vol.Any(str, None), vol.Optional("force", default=False): bool})
@websocket_api.async_response
async def ws_arm(hass, connection, msg):
    try:
        res = await _mgr(hass).async_arm(msg["mode"], msg.get("code"), by=await _user_name(hass, connection),
                                         force=msg["force"])
    except ServiceValidationError as err:
        _err(connection, msg, err)
        return
    connection.send_result(msg["id"], res)


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/disarm", vol.Optional("code"): vol.Any(str, None)})
@websocket_api.async_response
async def ws_disarm(hass, connection, msg):
    try:
        await _mgr(hass).async_disarm(msg.get("code"), by=await _user_name(hass, connection))
    except ServiceValidationError as err:
        _err(connection, msg, err)
        return
    connection.send_result(msg["id"], {"ok": True})


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/silence"})
@websocket_api.async_response
async def ws_silence(hass, connection, msg):
    m = _mgr(hass)
    await m._sirens(False)
    m.log("silence", f"Sirene abgeschaltet von {await _user_name(hass, connection) or 'Panel'}")
    m._update()
    connection.send_result(msg["id"], {"ok": True})


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/settings/save", vol.Required("settings"): dict})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_save_settings(hass, connection, msg):
    s = msg["settings"]
    unknown = [k for k in s if k not in DEFAULT_SETTINGS]
    if unknown:
        connection.send_error(msg["id"], "invalid", f"Unbekannte Einstellung: {', '.join(unknown)}")
        return
    for m_, cfg in (s.get("modes") or {}).items():
        if m_ not in MODES:
            connection.send_error(msg["id"], "invalid", f"Unbekannter Modus {m_}")
            return
        for k in ("exit_delay", "entry_delay", "trigger_time"):
            if k in cfg and not (0 <= int(cfg[k]) <= 3600):
                connection.send_error(msg["id"], "invalid", "Zeiten müssen zwischen 0 und 3600 s liegen")
                return
    await _mgr(hass).async_save_settings(s)
    connection.send_result(msg["id"], _mgr(hass).store.settings)


SENSOR_SCHEMA = vol.Schema({
    vol.Required("entity_id"): str, vol.Required("type"): vol.In(TYPES), vol.Optional("name"): vol.Any(str, None),
    vol.Optional("modes"): [vol.In(MODES)], vol.Optional("delay"): bool, vol.Optional("allow_open"): bool,
    vol.Optional("enabled"): bool,
}, extra=vol.REMOVE_EXTRA)


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/sensors/save", vol.Required("sensors"): list})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_save_sensors(hass, connection, msg):
    try:
        sensors = [SENSOR_SCHEMA(s) for s in msg["sensors"]]
    except vol.Invalid as err:
        _err(connection, msg, err)
        return
    seen, out = set(), []
    for s in sensors:
        if s["entity_id"] not in seen:
            seen.add(s["entity_id"])
            out.append(s)
    await _mgr(hass).async_save_sensors(out)
    connection.send_result(msg["id"], {"ok": True})


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/users/save", vol.Required("users"): list})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_save_users(hass, connection, msg):
    try:
        await _mgr(hass).async_save_users(msg["users"])
    except ServiceValidationError as err:
        _err(connection, msg, err)
        return
    connection.send_result(msg["id"], _mgr(hass).users_public())


@websocket_api.websocket_command({vol.Required("type"): "smartalarm/notify/test", vol.Optional("critical", default=False): bool})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_notify_test(hass, connection, msg):
    m = _mgr(hass)
    n = await m.notify("triggered" if msg["critical"] else "armed", "SmartAlarm Test",
                       "Kritische Test-Nachricht – so kommt ein Alarm an." if msg["critical"] else "Test-Nachricht von SmartAlarm.",
                       tag="test", critical=msg["critical"], force=True)
    connection.send_result(msg["id"], {"sent": n, "targets": m.targets()})
