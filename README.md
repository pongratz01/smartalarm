# SmartAlarm

Alarmanlage für Home Assistant – das Gegenstück zu [SmartHeat](https://github.com/pongratz01/smartheat), mit derselben Bedienung.
Angelehnt an [Alarmo](https://github.com/nielsfaber/alarmo), aber auf Türkontakte, Bewegungs- und Präsenzmelder, Rauch-/Hitze-/CO-/Wassermelder und Smart Locks zugeschnitten.

![Übersicht](https://raw.githubusercontent.com/pongratz01/smartalarm/main/docs/screenshots/uebersicht.png)

## Funktionen

- **Modi Abwesend, Nacht und Urlaub** mit Ausgangsverzögerung, Eingangsverzögerung und Alarmdauer je Modus
- **Sensoren werden automatisch gefunden** (Tür, Fenster, Erschütterung, Bewegung, Präsenz, Sabotage, Rauch, Hitze, CO, Wasser). Je Sensor: in welchen Modi er zählt, ob die Eingangsverzögerung läuft (Haustür) und ob er beim Scharfschalten offen sein darf
- **X-Sense doppelt eingebunden?** Melder kommen bevorzugt über MQTT; dieselben Geräte aus der X-Sense-Cloud-Integration werden als „doppelt“ markiert und nicht verwendet. Aus der Cloud nimmt SmartAlarm nur, was MQTT nicht liefert: Keypad-Eingaben und die SOS-Sirene der Basisstation
- **Rauch, Hitze, Kohlenmonoxid, Wasser – rund um die Uhr**: kritische Push an alle, Licht an, auf Wunsch Haustür entsperren (Fluchtweg) und Wasserventil zu
- **Bei Einbruch**: kritische Push mit den Knöpfen „Unscharf schalten“ und „Sirene aus“, X-Sense-Basisstation als Sirene, Lichter an (danach wieder aus), Nuki versperren, eigene Skripte
- **Automatik**: scharf, wenn alle weg sind (Urlaub, wenn der Urlaubs-Schalter an ist), unscharf beim Heimkommen. Im Nachtmodus dürfen Heimkehrer eine Weile durch die Haustür, ohne dass der Alarm losgeht
- **X-Sense-Keypad**: Away, Home (wählbarer Modus) und Disarmed
- **Benutzer mit Codes** (gespeichert wird nur ein Prüfwert), Verlauf, Hinweise zu offenen Fenstern, offline gegangenen Sensoren und leeren Batterien

| Alarm | Handy | Sensoren |
|---|---|---|
| ![Alarm](https://raw.githubusercontent.com/pongratz01/smartalarm/main/docs/screenshots/alarm.png) | ![Handy](https://raw.githubusercontent.com/pongratz01/smartalarm/main/docs/screenshots/handy.png) | ![Sensoren](https://raw.githubusercontent.com/pongratz01/smartalarm/main/docs/screenshots/sensoren.png) |

## Installation

1. HACS → Integrationen → ⋮ → Benutzerdefinierte Repositories → `https://github.com/pongratz01/smartalarm` (Kategorie Integration)
2. „SmartAlarm“ installieren, Home Assistant neu starten
3. Einstellungen → Geräte & Dienste → Integration hinzufügen → SmartAlarm
4. In der Seitenleiste „Alarmanlage“ öffnen → Einstellungen → Sensoren prüfen

## Entitäten und Aktionen

- `alarm_control_panel.smartalarm` – für die Alarm-Karte, Sprachassistenten und Automationen
- `binary_sensor.smartalarm_…_gefahr` – an bei Rauch, Hitze, CO oder Wasser
- `binary_sensor.smartalarm_…_offen` – an, wenn eine Tür oder ein Fenster offen ist
- Aktionen `smartalarm.arm`, `smartalarm.disarm`, `smartalarm.silence`, `smartalarm.panic`
- Ereignis `smartalarm_event` (`armed`, `arming`, `pending`, `triggered`, `disarmed`, `danger`, `danger_end`)

## Entwicklung

Entwickelt zusammen mit Claude (Anthropic). Tests: `pip install -r requirements_test.txt && pytest`.

## Lizenz

MIT
