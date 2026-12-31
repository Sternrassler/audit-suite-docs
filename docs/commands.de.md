# Befehle & Berechtigungen

## Befehle

| Befehl | Edition | Ab Version | Beschreibung |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | Zeigt Plugin-Version, aktiven Modus, Node-ID und Doku-URL. |
| `/audit debug` | Lite & Pro | `v0.1.0` | Gibt einen Secret- und IP-geschwärzten Diagnose-Dump für Support-Tickets aus. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | Listet letzte Dupe- und Economy-Anomalien im Chat oder in der Konsole (Standard `10`, max. `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | Lädt die `config.yml` atomar ohne Server-Neustart neu. |
| `/audit help` | Lite & Pro | `v0.1.1` | Zeigt alle verfügbaren `/audit`-Unterbefehle (auch bei unbekannten Befehlen). |
| `/audit list` | Pro | `v0.1.1` | Listet offene Soft-Quarantäne-Einträge mit ID, Ziel, Zeitstempel und Grund. |
| `/audit restore <id>` | Pro | `v0.1.1` | Stellt ein gesichertes Item oder Inventar aus der Soft-Quarantäne wieder her. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | Zeigt die forensische Ereignis- und Transaktionskette zu einem Spieler oder einer ID. |
| `/audit mode <mode>` | Pro | `v0.1.1` | Schaltet den Betriebsmodus im laufenden Betrieb um (`OBSERVE_ONLY` oder `SOFT_QUARANTINE`). |
| `/audit reconcile` | Pro | `v0.1.1` | Prüft und bereinigt offene oder hängengebliebene Quarantäne-Zustände. |

## Berechtigungen

| Berechtigung | Edition | Ab Version | Beschreibung |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | Zugriff auf `/audit`-Administrationsbefehle (Standard: OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | Erhält rate-limitierte In-Game-Meldungen bei neu erkannten Anomalien. |
