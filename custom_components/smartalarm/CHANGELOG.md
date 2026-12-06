# Änderungen

## 0.1.0
- Erste Version: Alarmanlage mit den Modi Abwesend, Nacht und Urlaub, Ausgangs- und Eingangsverzögerung, Alarmzeit
- Sensoren werden automatisch erkannt (Tür, Fenster, Erschütterung, Bewegung, Präsenz, Sabotage, Rauch, Hitze, CO, Wasser) – X-Sense über MQTT bevorzugt, doppelte Cloud-Sensoren werden markiert
- Rauch-, Hitze-, CO- und Wassermelder rund um die Uhr: kritische Push, Licht an, auf Wunsch Haustür öffnen und Wasserventil schließen
- Automatik: scharf, wenn alle weg sind (Urlaub, wenn der Urlaubs-Schalter an ist), unscharf beim Heimkommen; im Nachtmodus dürfen Heimkehrer 10 Minuten durch die Eingangstür
- X-Sense-Keypad (über die Cloud-Integration): Away / Home / Disarmed
- Alarm: kritische Push mit Knöpfen „Unscharf schalten“ und „Sirene aus“, X-Sense-Basisstation als Sirene (SOS), Lichter an (danach wieder aus), Nuki versperren, eigene Skripte
- Benutzer mit Codes, Verlauf, Hinweise zu offenen Fenstern, Sensoren offline und leeren Batterien
