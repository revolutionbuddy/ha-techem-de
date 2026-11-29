<img src="https://raw.githubusercontent.com/revolutionbuddy/ha-techem-de/main/custom_components/techem_de/brand/icon@2x.png" alt="Logo: Techem Mieterportal für Home Assistant" width="128" align="right">

# Techem Mieterportal für Home Assistant (Techem DE)

[![HACS / Marketplace](https://img.shields.io/badge/HACS%20%2F%20Marketplace-Custom-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=revolutionbuddy&repository=ha-techem-de&category=integration)
[![GitHub Release](https://img.shields.io/github/v/release/revolutionbuddy/ha-techem-de)](https://github.com/revolutionbuddy/ha-techem-de/releases)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.11%2B-18BCF2.svg)](https://www.home-assistant.io)
[![License: MIT](https://img.shields.io/github/license/revolutionbuddy/ha-techem-de)](LICENSE)

Holt deine monatliche Verbrauchsinformation aus dem [Techem Mieterportal](https://mieter.techem.de) – Heizung, Warmwasser und Kaltwasser – nach Home Assistant, inklusive der **kompletten Verbrauchshistorie im Energie-Dashboard**.

![Energie-Dashboard in Home Assistant: Heizverbrauch 2025 aus dem Techem Mieterportal](https://raw.githubusercontent.com/revolutionbuddy/ha-techem-de/main/docs/images/energie-dashboard.png)

*Energie-Dashboard in Home Assistant: der Heizverbrauch 2025, rückwirkend aus dem Techem Mieterportal importiert.*

## Was du bekommst – und was nicht

**Du bekommst**

- die komplette Verbrauchshistorie aus dem Portal (bis zu 36 Monate) im Energie-Dashboard – rückwirkend, jeder Wert im richtigen Monat
- jeden neuen Monat automatisch, inklusive nachträglicher Korrekturen von Techem; ältere Monate bleiben in Home Assistant erhalten
- Sensoren für Heizung (kWh und Heizkostenverteiler-Einheiten), Warm- und Kaltwasser (kWh, m³) und den Techem-Vergleichswert
- eine Einrichtung nur mit E-Mail und Passwort – deine Wohnung wird automatisch erkannt

**Du bekommst nicht**

- Live- oder Tageswerte: Techem stellt nur Monatswerte bereit
- den laufenden Monat: Ein Monat erscheint erst etwa am 5. des Folgemonats
- Kosten oder deine Heizkostenabrechnung – nur Verbrauchswerte

## Installation

Voraussetzungen: Home Assistant 2025.11 oder neuer und ein Zugang zum [Techem Mieterportal](https://mieter.techem.de).

[![Repository in HACS bzw. Marketplace öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=revolutionbuddy&repository=ha-techem-de&category=integration)

1. Auf den Button klicken – oder das Repository von Hand hinzufügen:
   - **ab HA 2026.11:** Einstellungen → Marketplace → ⋮ → Benutzerdefinierte Repositories (der Marketplace muss mit GitHub verbunden sein)
   - **ältere Versionen:** HACS → ⋮ → Benutzerdefinierte Repositories

   URL `https://github.com/revolutionbuddy/ha-techem-de`, Typ `Integration`
2. "Techem DE Mieterportal" installieren und Home Assistant neu starten

<details>
<summary>Ohne HACS / Marketplace installieren</summary>

Den Ordner `custom_components/techem_de` nach `/config/custom_components/techem_de` kopieren und Home Assistant neu starten.

</details>

## Einrichtung

1. Einstellungen → Geräte & Dienste → **Integration hinzufügen** → "Techem DE Mieterportal"
2. E-Mail und Passwort des Mieterportals eingeben – fertig. Das Feld Property-ID bleibt leer, deine Wohnung wird automatisch erkannt.

Das Aktualisierungsintervall (Standard: 6 Stunden, erlaubt 60–1440 Minuten) lässt sich nur bei der Einrichtung festlegen.

Dein Passwort bleibt in deinem Home Assistant gespeichert und wird nur für die Anmeldung an Techem verwendet.

## Ins Energie-Dashboard

1. Einstellungen → Dashboards → **Energie**
2. Bei **Gasverbrauch** "Quelle hinzufügen"
3. **"Techem Heizung Energieverbrauch"** auswählen – die ganze Historie ist sofort da

Für Warmwasser in kWh gibt es entsprechend "Techem Warmwasser Energieverbrauch".

Nicht den Sensor "Techem Heizung" auswählen: Er zeigt nur den Wert des letzten Monats.

## Häufige Fragen

**Warum zeigt "Heute" oder "Dieser Monat" 0 kWh?**

Techem liefert nur Monatswerte, und ein Monat erscheint erst Anfang des Folgemonats. Er wird dann auf den letzten Tag des Verbrauchsmonats gebucht. Im Energie-Dashboard die Ansicht "Jahr" oder einen vergangenen Monat wählen.

**Wann kommt der neue Monat?**

Meist um den 4.–5. des Folgemonats. Die Integration fragt regelmäßig nach (Standard: alle 6 Stunden) und übernimmt ihn automatisch.

**Kann ich Kosten sehen?**

Nicht im Energie-Dashboard: Für importierte Statistiken bietet Home Assistant dort weder einen festen Preis noch eine Preis-Entität an.

**Warum weichen die Werte von meiner Heizkostenabrechnung ab?**

Die monatliche Verbrauchsinformation ist eine Vorabinformation. Techem rechnet die kWh aus den Einheiten der Heizkostenverteiler um, und der Umrechnungsfaktor kann sich je Abrechnungsjahr ändern. Maßgeblich ist die Jahresabrechnung.

**Gehen alte Monate verloren, wenn Techem sie nicht mehr anzeigt?**

Nein. Was einmal importiert ist, bleibt in Home Assistant, und die Summe läuft lückenlos weiter – außer du startest einen manuellen Neuimport (siehe [Erweitert](#erweitert)).

## Probleme lösen

**Passwort geändert oder Login abgelehnt**

Lehnt Techem die gespeicherten Zugangsdaten ab, pausiert die Integration die Anmeldeversuche, und unter Einstellungen → Geräte & Dienste erscheint "Erneute Authentifizierung erforderlich". Dort das neue Passwort eingeben.

Zugangsdaten jederzeit selbst ändern: Einstellungen → Geräte & Dienste → Techem DE Mieterportal → ⋮ → **Neu konfigurieren**. Wohnung, Verbrauchsdaten und Energie-Dashboard bleiben dabei erhalten.

**Anmeldung schlägt fehl, obwohl das Passwort stimmt**

Den Login direkt auf [mieter.techem.de](https://mieter.techem.de) testen. Verlangt Techem dort eine Bestätigung (z. B. neue Nutzungsbedingungen) oder ein CAPTCHA, das einmal im Browser erledigen.

**Logs für eine Fehlermeldung**

```yaml
logger:
  default: warning
  logs:
    custom_components.techem_de: debug
```

Fehler oder Ideen gern als [Issue](https://github.com/revolutionbuddy/ha-techem-de/issues) melden.

## Erweitert

<details>
<summary>Sensoren</summary>

| Sensor | Beschreibung | Einheit |
|--------|-------------|---------|
| Techem Heizung | Verbrauch des zuletzt veröffentlichten Monats (Attribut `history`: alle Monatswerte) | kWh |
| Techem Heizung Energieverbrauch (Dashboard) | Kumulierter Gesamtverbrauch, nur zur Anzeige | kWh |
| Techem Heizung Gebäudedurchschnitt | Vergleichswert von Techem für denselben Monat | kWh |
| Techem Heizung HCU | Heizkostenverteiler-Einheiten des Monats (Attribut `history`) | HCU |
| Techem Warmwasser Volumen | Warmwasserverbrauch des Monats (falls vorhanden) | m³ |

Für Warmwasser, Kaltwasser und Kühlung entstehen die entsprechenden Sensoren, sofern Techem dafür Werte liefert (z. B. "Techem Warmwasser" in kWh oder "Techem Kaltwasser Volumen" in m³).

</details>

<details>
<summary>Statistik fürs Energie-Dashboard</summary>

- Externe Langzeitstatistiken `techem_de:heating_energy` (Heizung) und `techem_de:hot_water_energy` (Warmwasser), jeweils in kWh
- Import beim Start und in jedem Aktualisierungsintervall; neue Monate kommen hinzu, geänderte werden aktualisiert
- Jeder Monat wird auf den letzten Tag des Verbrauchsmonats gebucht; auch der erste importierte Monat zählt voll
- Abgefragt werden die letzten 36 Monate. Ältere, bereits importierte Monate bleiben erhalten, die Summe läuft lückenlos weiter

</details>

<details>
<summary>Manueller Neuimport und Löschen der Statistik</summary>

Beide Aktionen unter Entwicklerwerkzeuge → Aktionen:

- `techem_de.import_history` löscht die Statistik und importiert alles neu, was Techem aktuell liefert (bis zu 36 Monate). **Ältere Monate, die Techem nicht mehr liefert, sind danach unwiderruflich weg.**
- `techem_de.clear_history` löscht die Statistik. Solange die Integration aktiv ist, wird sie beim nächsten Update (spätestens nach einem Aktualisierungsintervall oder beim Neustart) wieder importiert.

</details>

<details>
<summary>Property-ID von Hand ermitteln</summary>

Falls die automatische Erkennung nicht klappt, steht die Property-ID nach dem Login auf mieter.techem.de in der Adresszeile:

```
https://mieter.techem.de/de/PRUN:HZ3:DEU01:XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX/consumptions
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                              Das ist deine Property-ID
```

</details>

## Bekannte Einschränkungen

- **Keine offizielle Schnittstelle:** Die Integration nutzt das Web-Portal. Ändert Techem das Portal, kann sie bis zu einem Update ausfallen.
- **Ein Konto pro Home Assistant:** Mehrere Techem-Konten bzw. Wohnungen würden sich dieselbe Statistik teilen.
- **Wasser in m³:** wird als Sensor angezeigt, aber nicht als Statistik fürs Energie-Dashboard importiert.

## English

Unofficial Home Assistant custom integration for the German Techem tenant portal (mieter.techem.de). It imports your monthly heating and hot water consumption, including the full history, into the Home Assistant Energy dashboard. Install it via HACS or the Home Assistant Marketplace as a custom repository, then add "Techem DE Mieterportal" and log in with your portal email and password. Techem only publishes monthly values, a few days after the month has ended.

## Für Entwickler

Aufbau, Login-Ablauf, API, Projektstruktur und Testskripte: [docs/architecture.md](docs/architecture.md).

## Lizenz

MIT – siehe [LICENSE](LICENSE). Diese Integration ist kein Produkt der Techem GmbH und steht in keiner Verbindung zu ihr.
