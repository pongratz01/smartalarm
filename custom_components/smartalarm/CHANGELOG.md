# Änderungen

## 0.2.0
- **Ein Melder = ein Eintrag:** Die Entitäten eines Geräts werden zusammengefasst. Nur die Alarm-Entität (z. B. X-Sense „Smoke Status“) löst aus; Batterie, Online, Störung und Lebensdauer desselben Melders werden als Zustand angezeigt und gemeldet
- Bisher fälschlich als eigene Rauchmelder gespeicherte Batterie-, Online-, Störungs- und Lebensdauer-Entitäten werden beim Start automatisch entfernt (dadurch auch kein falscher Rauchalarm mehr durch „Online Status“)
- Meldungen „Batterie fast leer“, „Melder offline“, „Störung“ und „Lebensdauer abgelaufen – Melder tauschen“
- Lesbare Namen: Name des Geräts in Home Assistant, sonst „Rauchmelder Wohnzimmer“ (Bereich) bzw. „Rauchmelder 1“ (X-Sense-Nummer); eigener Name je Sensor einstellbar
- Entitäten mit „Debug“, „Test“, „Türglocke“ usw. im Namen werden nicht mehr als Sensor erkannt; Türen nur noch über die Geräteklasse
- Diagnose enthält, wie jede Entität erkannt wurde (`roles`)

## 0.1.0
- Erste Version: Alarmanlage mit den Modi Abwesend, Nacht und Urlaub, Ausgangs- und Eingangsverzögerung, Alarmzeit
- Sensoren werden automatisch erkannt (Tür, Fenster, Erschütterung, Bewegung, Präsenz, Sabotage, Rauch, Hitze, CO, Wasser) – X-Sense über MQTT bevorzugt, doppelte Cloud-Sensoren werden markiert
- Rauch-, Hitze-, CO- und Wassermelder rund um die Uhr: kritische Push, Licht an, auf Wunsch Haustür öffnen und Wasserventil schließen
- Automatik: scharf, wenn alle weg sind (Urlaub, wenn der Urlaubs-Schalter an ist), unscharf beim Heimkommen; im Nachtmodus dürfen Heimkehrer 10 Minuten durch die Eingangstür
- X-Sense-Keypad (über die Cloud-Integration): Away / Home / Disarmed
- Alarm: kritische Push mit Knöpfen „Unscharf schalten“ und „Sirene aus“, X-Sense-Basisstation als Sirene (SOS), Lichter an (danach wieder aus), Nuki versperren, eigene Skripte
- Benutzer mit Codes, Verlauf, Hinweise zu offenen Fenstern, Sensoren offline und leeren Batterien
