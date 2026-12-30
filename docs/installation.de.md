# Installation

## Voraussetzungen

- **Server:** Paper oder Folia `1.21.11+` (vorwärtskompatibel bis `26.x`)
- **Java:** Java 21 oder neuer
- **Netzwerk:** Nicht erforderlich (100 % offline, kein `bStats`, kein Phone-Home)

## Schritte

1. `audit-suite-lite-<version>.jar` (oder `audit-suite-pro-<version>.jar`) herunterladen.
2. JAR in den Ordner `plugins/` des Servers legen.
3. Server einmal starten. Audit Suite erzeugt automatisch:
   - `plugins/AuditSuiteLite/config.yml` (bzw. `AuditSuitePro/config.yml`)
   - `secrets.key` (256-Bit-HMAC-Schlüssel — **niemals** löschen oder teilen; im Cluster auf allen Nodes identisch halten)
   - `state.meta` (monotone Zeit-Lease-Datei)
   - Lokale H2-Datenbank (Default) und `wal/`-Spool-Ordner
4. In der Konsole mit `/audit status` prüfen.
