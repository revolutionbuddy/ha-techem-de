# Techem DE Mieterportal – Home Assistant Integration

## Architektur-Übersicht

### Authentifizierung

Das deutsche Techem Mieterportal (mieter.techem.de) verwendet Azure AD B2C für die Benutzerauthentifizierung:

- **B2C Tenant**: `techemtenantportal.b2clogin.com`
- **Policy**: `b2c_1a_signin`
- **Client ID**: `e2c8cff8-17bc-41c7-89b6-5bee13c7f556`
- **Scope**: `https://techemtenantportal.onmicrosoft.com/eedo-be-consumption-service/access_as_user openid profile offline_access`
- **Response Type**: `code` (Authorization Code + PKCE)
- **Redirect URI**: `https://mieter.techem.de/auth`

### Auth Flow (programmatisch)

```
1. GET  /authorize          → Login-Seite laden, CSRF + TransID extrahieren
2. POST /SelfAsserted       → Credentials senden (Form-POST)
3. GET  /confirmed          → Auth Code im Redirect-Fragment erhalten
4. POST /oauth2/v2.0/token  → Access Token + Refresh Token erhalten
```

**Hinweis**: Die Authentifizierung läuft synchron via `requests` in einem Thread-Executor,
da aiohttp mit dem B2C SelfAsserted-Endpoint inkompatibel ist (HTTP 400 bei POST).
Dies ist ein übliches Muster in HA-Integrationen mit komplexem OAuth.

### Abgelehnte Zugangsdaten

- Antwortet `/SelfAsserted` mit einem Fehler (z. B. "Invalid username or password."),
  wirft der Client `TechemInvalidCredentialsError`. Der Coordinator meldet das als
  `ConfigEntryAuthFailed`: HA plant keine weiteren Abrufe mehr und startet den
  Reauth-Flow (`reauth_confirm`), der neue Zugangsdaten abfragt.
- Andere Fehler beim Login (Techem nicht erreichbar, CAPTCHA, fehlender Redirect)
  bleiben `TechemAuthError` → `UpdateFailed`; HA versucht es beim nächsten Intervall erneut.
- Manuell lassen sich die Zugangsdaten über "Neu konfigurieren" (`reconfigure`) ändern.
  Beide Flows prüfen den Login und übernehmen nur E-Mail und Passwort; die Property-ID
  bleibt unverändert.

### Consumption API

Base URL: `https://mieter.techem.de/api`

| Endpoint | Beschreibung |
|----------|-------------|
| `GET /v1/consumptions/residential-units/{id}/consumptions/periods?limit=60` | Verfügbare Abrechnungsperioden |
| `GET /v1/consumptions/residential-units/{id}/consumptions/{YYYY-MM}` | Verbrauchsdaten einer Periode |
| `GET /v1/consumptions/statistics/residential-units/{id}/consumptions/{period}/average` | Gebäudedurchschnitt |
| `GET /v1/consumptions/residential-units/{id}/consumptions?service=HEATING&unitOfMeasure=KWH&limit=36` | Verbrauchshistorie |

- Property-ID Format: `PRUN:HZ3:DEU01:<GUID>`
- Services: `HEATING`, `HOT_WATER`, `COLD_WATER`, `COOLING`
- Einheiten: `KWH`, `HCU`, `M3`

### Sensoren

Die Integration erstellt folgende Sensoren (je nach verfügbaren Daten):

| Sensor | Beschreibung | Einheit |
|--------|-------------|---------|
| `sensor.techem_heizung` | Verbrauch des letzten Monats (Attribut `history`: Monatswerte) | kWh |
| `sensor.techem_heizung_energieverbrauch_dashboard` | Kumulierter Gesamtverbrauch (nur Anzeige) | kWh |
| `sensor.techem_heizung_gebaudedurchschnitt` | Gebäudedurchschnitt Heizung | kWh |
| `sensor.techem_heizung_hcu` | Heizkostenverteiler-Einheiten | HCU |
| `sensor.techem_warmwasser_volumen` | Warmwasserverbrauch (falls vorhanden) | m³ |

Ablesestatus und Qualität stehen als Attribute am Verbrauchssensor.

### Langzeitstatistik (Energie-Dashboard)

Die Monatswerte (`kwh_history`) werden als externe Statistik `techem_de:<service>_energy`
(z. B. `techem_de:heating_energy`) importiert – beim Start und nach jedem Update:

- Zeitstempel: letzter Tag des Verbrauchsmonats, 00:00 UTC
- `sum` = kumulierte Summe; die erste Zeile enthält den Wert des ersten Monats,
  sodass Home Assistant ihn als Verbrauch gegen 0 rechnet
- Fällt ein Monat aus dem 36-Monats-Fenster der API, setzt der Import die Summe
  an der zuletzt gespeicherten Zeile davor fort

### Technologie-Stack

- Home Assistant ab 2025.11 (Statistik-Metadaten mit `mean_type` und `unit_class`)
- `requests` für Auth (Azure AD B2C, via Executor)
- `aiohttp` für API-Datenabrufe (async)
- HACS-kompatible Custom Integration
- Config Flow für Einrichtung über die HA-UI

### Projektstruktur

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
├── docs/
│   ├── architecture.md      # Dieses Dokument
│   └── images/              # Screenshot fürs README
├── scripts/
│   ├── test_auth.py             # Standalone Auth-Test
│   ├── test_data_structure.py   # Datenstruktur-Test
│   └── test_integration.py      # End-to-End Integrationstest
├── hacs.json                # HACS/Marketplace-Metadaten
└── LICENSE
```

### Testskripte

Die Skripte unter `scripts/` lesen die Zugangsdaten aus Umgebungsvariablen
(`TECHEM_EMAIL`, `TECHEM_PASSWORD`, `TECHEM_PROPERTY_ID`) bzw. aus Parametern
(`test_auth.py --email … --password …`). Bitte keine echten Zugangsdaten ins
Repository schreiben.
