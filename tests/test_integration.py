"""Integration tests against a real Home Assistant core."""
from datetime import timedelta

import pytest
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import area_registry as ar
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_fire_time_changed

from custom_components.smartalarm.const import DOMAIN


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    yield


SENSORS = {
    "binary_sensor.haustuer": ("door", "mqtt", "Haustür Kontakt"),
    "binary_sensor.kueche_fenster": ("window", "mqtt", "Küche Fenster"),
    "binary_sensor.flur_bewegung": ("motion", "mqtt", "Flur Bewegung"),
    "binary_sensor.rauchmelder_wohnzimmer_smoke": ("smoke", "mqtt", "Rauchmelder Wohnzimmer"),
    "binary_sensor.rauchmelder_wohnzimmer_cloud": ("smoke", "xsense", "X-Sense Rauchmelder Wohnzimmer"),
    "binary_sensor.bad_wasser": ("moisture", "mqtt", "Bad Wasser"),
}


@pytest.fixture
async def setup(hass: HomeAssistant, hass_ws_client):
    area = ar.async_get(hass).async_create("Vorraum")
    reg, dreg = er.async_get(hass), dr.async_get(hass)
    cfg = MockConfigEntry(domain="test")
    cfg.add_to_hass(hass)
    for eid, (dc, platform, dev) in SENSORS.items():
        d = dreg.async_get_or_create(config_entry_id=cfg.entry_id, identifiers={(platform, eid)}, name=dev)
        e = reg.async_get_or_create("binary_sensor", platform, eid, suggested_object_id=eid.split(".")[1], device_id=d.id)
        if eid == "binary_sensor.haustuer":
            reg.async_update_entity(e.entity_id, area_id=area.id)
        hass.states.async_set(eid, "off", {"device_class": "moisture" if dc == "moisture" else dc, "friendly_name": dev})
    hass.states.async_set("person.stefan", "home", {"friendly_name": "Stefan"})
    hass.states.async_set("person.sina", "home", {"friendly_name": "Sina"})
    hass.states.async_set("lock.haustuer", "unlocked", {"friendly_name": "Haustür"})
    hass.states.async_set("light.flur", "off", {"friendly_name": "Flur"})

    calls = []

    async def _svc(call: ServiceCall):
        calls.append((call.domain, call.service, dict(call.data)))
        if call.domain == "lock" and call.service == "lock":
            hass.states.async_set("lock.haustuer", "locked")

    for dom, srv in (("notify", "mobile_app_stefan"), ("notify", "mobile_app_sina"), ("lock", "lock"), ("lock", "unlock"),
                     ("light", "turn_on"), ("light", "turn_off"), ("xsense", "trigger_sos"), ("xsense", "cancel_sos")):
        hass.services.async_register(dom, srv, _svc)

    assert await async_setup_component(hass, "http", {})
    entry = MockConfigEntry(domain=DOMAIN, data={})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    client = await hass_ws_client(hass)
    return calls, client, hass_ws_client


async def ws(client, _id, **msg):
    await client.send_json({"id": _id, **msg})
    return await client.receive_json()


def fire(hass, freezer, seconds):
    freezer.tick(timedelta(seconds=seconds))
    async_fire_time_changed(hass)


async def test_setup_suggestions_and_alarm(hass, setup, freezer):
    calls, client, factory = setup
    cfg = (await ws(client, 1, type="smartalarm/config"))["result"]
    ids = [s["entity_id"] for s in cfg["sensors"]]
    # cloud duplicate of the MQTT smoke detector is not suggested
    assert "binary_sensor.rauchmelder_wohnzimmer_smoke" in ids and "binary_sensor.rauchmelder_wohnzimmer_cloud" not in ids
    cand = (await ws(client, 2, type="smartalarm/candidates"))["result"]
    dup = next(c for c in cand["sensors"] if c["entity_id"].endswith("_cloud"))
    assert dup["duplicate"] is True

    res = await ws(client, 3, type="smartalarm/settings/save", settings={
        "locks": ["lock.haustuer"], "lights": ["light.flur"], "sirens": ["alarm_control_panel.xsense_sbs50"]})
    assert res["success"], res

    # arm away: window open is fine (bypassed), exit delay 60 s
    hass.states.async_set("binary_sensor.kueche_fenster", "on", {"device_class": "window"})
    res = (await ws(client, 4, type="smartalarm/arm", mode="away"))["result"]
    assert res["ok"] and res["state"] == "arming" and res["bypass"] == ["binary_sensor.kueche_fenster"]
    assert hass.states.get("alarm_control_panel.smartalarm").state == "arming"
    fire(hass, freezer, 61)
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "armed_away"

    # door opens -> pending, then triggered after 30 s
    hass.states.async_set("binary_sensor.haustuer", "on", {"device_class": "door"})
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "pending"
    fire(hass, freezer, 31)
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "triggered"
    svc = [(d, s) for d, s, _ in calls]
    assert ("xsense", "trigger_sos") in svc and ("lock", "lock") in svc and ("light", "turn_on") in svc
    push = [c for c in calls if c[0] == "notify" and "Einbruch" in c[2]["title"]]
    assert len(push) == 2 and push[0][2]["data"]["push"]["interruption-level"] == "critical"
    assert "(Vorraum)" in push[0][2]["message"]

    # disarm via push button
    hass.bus.async_fire("mobile_app_notification_action", {"action": "SMARTALARM_DISARM"})
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "disarmed"
    svc = [(d, s) for d, s, _ in calls]
    assert ("xsense", "cancel_sos") in svc and ("light", "turn_off") in svc
    client = await factory(hass)   # the frozen clock closes the old connection
    st = (await ws(client, 5, type="smartalarm/status"))["result"]
    assert st["log"][0]["kind"] == "disarmed" and "Push" in st["log"][0]["text"]


async def test_codes_keypad_presence_danger(hass, setup, freezer):
    calls, client, factory = setup
    res = await ws(client, 1, type="smartalarm/users/save", users=[{"name": "Stefan", "code": "1234"}])
    assert res["success"] and res["result"][0]["has_code"]
    assert hass.states.get("alarm_control_panel.smartalarm").attributes["code_format"] == "number"

    await ws(client, 2, type="smartalarm/arm", mode="night")
    assert hass.states.get("alarm_control_panel.smartalarm").state == "armed_night"
    bad = await ws(client, 3, type="smartalarm/disarm", code="0000")
    assert not bad["success"]
    ok = await ws(client, 4, type="smartalarm/disarm", code="1234")
    assert ok["success"]
    assert hass.states.get("alarm_control_panel.smartalarm").state == "disarmed"

    # X-Sense keypad Away -> armed (arming)
    hass.bus.async_fire("xsense_keypad_code", {"keypad_code": "1234", "safe_mode_aim": "Away"})
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "arming"
    hass.bus.async_fire("xsense_keypad_code", {"keypad_code": "1234", "safe_mode_aim": "Disarmed"})
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "disarmed"

    # everybody leaves -> auto arm after 5 min, coming home disarms
    hass.states.async_set("person.stefan", "not_home")
    hass.states.async_set("person.sina", "not_home")
    await hass.async_block_till_done()
    for _ in range(6):
        fire(hass, freezer, 60)
        await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state in ("arming", "armed_away")
    hass.states.async_set("person.sina", "home")
    await hass.async_block_till_done()
    assert hass.states.get("alarm_control_panel.smartalarm").state == "disarmed"

    # smoke detector: critical push, danger sensor on, works while disarmed
    hass.states.async_set("binary_sensor.rauchmelder_wohnzimmer_smoke", "on", {"device_class": "smoke"})
    await hass.async_block_till_done()
    assert hass.states.get("binary_sensor.smartalarm_danger_smoke_heat_co_water").state == "on"
    smoke = [c for c in calls if c[0] == "notify" and "Rauch" in c[2]["title"]]
    assert smoke and smoke[0][2]["data"]["push"]["sound"]["critical"] == 1
    hass.states.async_set("binary_sensor.rauchmelder_wohnzimmer_smoke", "off", {"device_class": "smoke"})
    await hass.async_block_till_done()
    assert hass.states.get("binary_sensor.smartalarm_danger_smoke_heat_co_water").state == "off"


async def test_arm_blocked_by_open_door(hass, setup):
    calls, client, factory = setup
    hass.states.async_set("binary_sensor.haustuer", "on", {"device_class": "door"})
    res = (await ws(client, 1, type="smartalarm/arm", mode="away"))["result"]
    assert not res["ok"] and res["blocking"] == ["binary_sensor.haustuer"]
    assert hass.states.get("alarm_control_panel.smartalarm").state == "disarmed"
    res = (await ws(client, 2, type="smartalarm/arm", mode="away", force=True))["result"]
    assert res["ok"]
    await hass.services.async_call(DOMAIN, "disarm", {}, blocking=True)
    assert hass.states.get("alarm_control_panel.smartalarm").state == "disarmed"
