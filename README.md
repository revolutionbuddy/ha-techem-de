<img src="https://raw.githubusercontent.com/revolutionbuddy/ha-techem-de/main/custom_components/techem_de/brand/icon@2x.png" alt="Logo: Techem Mieterportal für Home Assistant" width="128" align="right">

# Techem Mieterportal für Home Assistant (Techem DE)

[![HACS / Marketplace](https://img.shields.io/badge/HACS%20%2F%20Marketplace-Custom-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=revolutionbuddy&repository=ha-techem-de&category=integration)
[![GitHub Release](https://img.shields.io/github/v/release/revolutionbuddy/ha-techem-de)](https://github.com/revolutionbuddy/ha-techem-de/releases)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.11%2B-18BCF2.svg)](https://www.home-assistant.io)
[![License: MIT](https://img.shields.io/github/license/revolutionbuddy/ha-techem-de)](LICENSE)

Inoffizielle Home-Assistant-Integration für das deutsche [Techem Mieterportal](https://mieter.techem.de): Holt die monatliche Verbrauchsinformation (Heizung, Warmwasser, Kaltwasser) mit deinem Mieterportal-Login nach Home Assistant – inklusive der **kompletten Verbrauchshistorie im Energie-Dashboard**, jeder Monat korrekt datiert.

**English:** Unofficial Home Assistant custom integration for the German Techem tenant portal (mieter.techem.de). Imports your monthly heating and hot water consumption, including the full history, into the Home Assistant Energy dashboard. Installable via HACS or the Home Assistant Marketplace.

## Funktionen

- Einrichtung über die Oberfläche mit E-Mail und Passwort des Mieterportals, Property-ID wird automatisch erkannt
- Komplette im Portal verfügbare Monatshistorie (bis zu 36 Monate) als Langzeitstatistik fürs Energie-Dashboard – rückwirkend und im richtigen Monat gebucht; ältere Monate bleiben in Home Assistant erhalten
- Automatische Aktualisierung; neue Monate und nachträgliche Korrekturen von Techem werden übernommen
- Sensoren für Heizung (kWh, Heizkostenverteiler-Einheiten), Warmwasser/Kaltwasser (kWh, m³) und den Techem-Vergleichswert
- Erneute Anmeldung nach Passwortänderung und "Neu konfigurieren" für neue Zugangsdaten
- Deutsche und englische Oberfläche

> Diese Integration ist kein Produkt der Techem GmbH und steht in keiner Verbindung zu ihr.

## Voraussetzungen

- Home Assistant 2025.11.0 oder neuer
- HACS bzw. ab Home Assistant 2026.11 der eingebaute Marketplace (für einfache Installation)
- Techem Mieterportal Zugangsdaten (E-Mail + Passwort)
- Property-ID wird **automatisch erkannt** (optional manuell konfigurierbar)

## Installation

### Option 1: HACS / Marketplace (empfohlen)

[![Repository in HACS bzw. Marketplace öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=revolutionbuddy&repository=ha-techem-de&category=integration)

Oder das Repository von Hand hinzufügen:

1. Benutzerdefinierte Repositories öffnen:
   - **Ab HA 2026.11:** Einstellungen → Marketplace → ⋮ → Benutzerdefinierte Repositories (der Marketplace muss dafür mit GitHub verbunden sein)
   - **Ältere Versionen:** HACS → ⋮ → Benutzerdefinierte Repositories
2. Repository-URL: `https://github.com/revolutionbuddy/ha-techem-de`, Typ: `Integration`
3. "Techem DE Mieterportal" installieren und Home Assistant neu starten
4. Einstellungen → Geräte & Dienste → Integration hinzufügen → "Techem DE" suchen

### Option 2: Manuell

1. Den Ordner `custom_components/techem_de` nach `/config/custom_components/techem_de` kopieren
2. Home Assistant neu starten
3. Integration über die UI einrichten

## Einrichtung

### Integration konfigurieren

1. Home Assistant → Einstellungen → Geräte & Dienste
2. "Integration hinzufügen" → "Techem DE Mieterportal"
3. E-Mail und Passwort eingeben
4. Property-ID wird automatisch aus dem Login-Token erkannt – das Feld kann leer bleiben
5. Aktualisierungsintervall wählen (Standard: 360 Min = 6 Stunden, erlaubt 60–1440 Min; später nur durch Neueinrichten änderbar)

### Zugangsdaten ändern

- **Automatisch:** Lehnt Techem die gespeicherten Zugangsdaten ab (z. B. nach einer Passwortänderung), stoppt die Integration die Anmeldeversuche. Unter Einstellungen → Geräte & Dienste erscheint "Erneute Authentifizierung erforderlich" – dort das neue Passwort eingeben.
- **Manuell:** Einstellungen → Geräte & Dienste → Techem DE Mieterportal → ⋮ → **Neu konfigurieren** → E-Mail und Passwort ändern.

Die Zugangsdaten werden vor dem Speichern geprüft. Wohnung (Property-ID), Verbrauchsdaten und Energie-Dashboard bleiben unverändert.

### Property-ID manuell ermitteln (Fallback)

Falls die automatische Erkennung nicht funktioniert, findest du deine Property-ID in der URL nach dem Login auf mieter.techem.de:
```
https://mieter.techem.de/de/PRUN:HZ3:DEU01:XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX/consumptions
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                              Das ist deine Property-ID
```

## Sensoren

| Sensor | Beschreibung | Einheit |
|--------|-------------|---------|
| Techem Heizung | Verbrauch des zuletzt veröffentlichten Monats (Attribut `history`: alle Monatswerte) | kWh |
| Techem Heizung Energieverbrauch (Dashboard) | Kumulierter Gesamtverbrauch, nur zur Anzeige | kWh |
| Techem Heizung Gebäudedurchschnitt | Vergleichswert von Techem für denselben Monat | kWh |
| Techem Heizung HCU | Heizkostenverteiler-Einheiten des Monats (Attribut `history`) | HCU |
| Techem Warmwasser Volumen | Warmwasserverbrauch des Monats (falls vorhanden) | m³ |

Für Warmwasser, Kaltwasser und Kühlung entstehen die entsprechenden Sensoren, sofern Techem dafür Werte liefert (z. B. "Techem Warmwasser" in kWh oder "Techem Kaltwasser Volumen" in m³).

### Energie-Dashboard

Die Monatsverbräuche werden als externe Langzeitstatistik importiert (`techem_de:heating_energy`, Name **"Techem Heizung Energieverbrauch"**; für Warmwasser in kWh entsprechend `techem_de:hot_water_energy`):

1. Einstellungen → Dashboards → Energie
2. **Gasverbrauch** → Quelle hinzufügen
3. Die Statistik `Techem Heizung Energieverbrauch` auswählen

Die Statistik wird beim Start und danach in jedem Aktualisierungsintervall (Standard: alle 6 Stunden) **automatisch** importiert. Ein manueller Import ist nicht nötig. Der Sensor **"Techem Heizung Energieverbrauch (Dashboard)"** zeigt nur den kumulierten Gesamtverbrauch an und ist im Energie-Dashboard nicht auswählbar. Den Sensor **"Techem Heizung"** (Monatswert) dort nicht auswählen: Er enthält nur den Verbrauch des letzten Monats und keinen fortlaufenden Zählerstand.

Der erste importierte Monat zählt voll: Home Assistant rechnet den Verbrauch der ersten Statistikzeile gegen 0, es gibt also weder einen fehlenden ersten Monat noch einen Ausreißer.

### Automatischer Statistik-Import

Die Verbrauchsdaten werden **automatisch** in jedem Aktualisierungsintervall (Standard: alle 6 Stunden) als Langzeitstatistik ins Energie-Dashboard importiert. Neue Monate werden hinzugefügt, bestehende Einträge aktualisiert (z. B. nachträgliche Korrekturen von Techem) – ohne die vorhandenen Daten zu löschen. Monate, die Techem nicht mehr liefert (abgefragt werden die letzten 36 Monate), bleiben in Home Assistant erhalten, und die Summe läuft lückenlos weiter.

### Manueller Neuimport

Falls die Statistiken inkonsistent sind oder ein sauberer Neuimport gewünscht ist:

1. Entwicklerwerkzeuge → Aktionen
2. Aktion `techem_de.import_history` auswählen
3. "Aktion ausführen" klicken

> **Hinweis:** Der manuelle Import **löscht** zuerst alle bisherigen Statistikdaten und importiert dann alles sauber neu (bis zu 36 Monate, abhängig von der Verfügbarkeit bei Techem). Monate, die älter sind und von Techem nicht mehr geliefert werden, sind danach **unwiderruflich weg**.

### Historische Daten löschen

Um die importierten Langzeitstatistiken zu entfernen:

1. Entwicklerwerkzeuge → Aktionen
2. Aktion `techem_de.clear_history` auswählen
3. "Aktion ausführen" klicken

> **Hinweis:** Solange die Integration aktiv ist, wird die Statistik beim nächsten Update (spätestens nach einem Aktualisierungsintervall oder beim Neustart) automatisch wieder importiert.

## Bekannte Einschränkungen

- **Azure AD B2C**: Die Authentifizierung nutzt den programmatischen Login-Flow. Falls Techem CAPTCHA aktiviert, kann der Login fehlschlagen.
- **Keine offizielle API**: Diese Integration basiert auf Reverse Engineering des Web-Portals. Endpunkte können sich bei Updates ändern.
- **Aktualisierungsintervall**: 60–1440 Minuten, wird bei der Einrichtung festgelegt.
- **Ein Konto pro Home Assistant**: Mehrere Techem-Konten bzw. Wohnungen würden sich dieselben Statistik-IDs (`techem_de:heating_energy` …) teilen.
- **Wasser in m³**: wird als Sensor angezeigt, aber nicht als Langzeitstatistik importiert.
- **Kosten**: Für importierte (externe) Statistiken bietet das Energie-Dashboard weder einen festen Preis noch eine Preis-Entität an.
- **Monatliche Auflösung**: Techem liefert Verbrauchsdaten nur monatlich. Der Dashboard-Sensor aktualisiert sich erst wenn ein neuer Monat in der API erscheint.
- **Datumszuordnung**: Techem stellt die Verbrauchsdaten eines Monats erst ca. am 4.–5. des Folgemonats bereit. Die Daten werden trotzdem auf den **letzten Tag des jeweiligen Verbrauchsmonats** gebucht. Beispiel: Die Mai-Daten erscheinen Anfang Juni in der API, werden aber auf den 31. Mai gebucht – so wird der Verbrauch im Energie-Dashboard dem korrekten Monat zugeordnet.

## Troubleshooting

### "Authentifizierung fehlgeschlagen"
- Prüfe E-Mail und Passwort
- Teste ob du dich manuell auf https://mieter.techem.de einloggen kannst
- Azure AD B2C könnte CAPTCHA erfordern → Logge dich erst manuell ein
- Neue Zugangsdaten eintragen: siehe [Zugangsdaten ändern](#zugangsdaten-ändern)

### Logs aktivieren
```yaml
logger:
  default: warning
  logs:
    custom_components.techem_de: debug
```

## Projektstruktur

```
├── custom_components/techem_de/
│   ├── __init__.py          # Integration Setup, DataUpdateCoordinator, Statistik-Import
│   ├── config_flow.py       # Einrichtung, erneute Anmeldung, Neu konfigurieren
│   ├── const.py             # Konstanten (B2C Config, API Pfade)
│   ├── manifest.json        # HA Manifest
│   ├── sensor.py            # Sensor-Entitäten
│   ├── services.yaml        # Aktionen import_history / clear_history
│   ├── techem_api.py        # API Client (Auth via requests + API via aiohttp)
│   ├── brand/               # Icon (icon.png, icon@2x.png)
│   └── translations/        # de.json, en.json
├── docs/architecture.md     # Technischer Aufbau (Login, API, Statistik)
├── scripts/
│   ├── test_auth.py             # Standalone Auth-Test
│   ├── test_data_structure.py   # Datenstruktur-Test
│   └── test_integration.py      # End-to-End Integrationstest
├── hacs.json                # HACS/Marketplace-Metadaten
└── LICENSE
```

Die Skripte lesen die Zugangsdaten aus Umgebungsvariablen (`TECHEM_EMAIL`, `TECHEM_PASSWORD`, `TECHEM_PROPERTY_ID`) bzw. Parametern – bitte keine echten Zugangsdaten ins Repository schreiben.

## Lizenz

MIT – siehe [LICENSE](LICENSE)
