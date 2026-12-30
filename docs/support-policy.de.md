# Support-Richtlinie

## Support-Kanäle

- **Lite-Edition (Modrinth / Hangar):** Community-Support über [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) (Best-Effort, keine garantierte Reaktionszeit).
- **Pro-Edition (BuiltByBit):** Direkter Support für verifizierte Käufer über **BuiltByBit Conversations** oder per E-Mail an `audit-support@sternrassler.de` (Ziel-Reaktionszeit: 24–48 Stunden werktags).

## Support-Umfang

**Unterstützt:**
- Offizielle Release-JARs von Modrinth, Hangar oder BuiltByBit
- Paper und Folia `1.21+`
- Reproduzierbare Fehler mit `/audit debug`-Output und relevanten `[ERR-XX]`-Logzeilen

**Nicht unterstützt:**
- Selbst kompilierte oder modifizierte JARs
- Nicht unterstützte Server-Software (Spigot, CraftBukkit, Hybrid-Server) oder Forks, sofern sich der Fehler auf reinem Paper/Folia nicht reproduzieren lässt
- Konflikte mit Dritt-Plugins ohne minimale Reproduktion
- Unlizenzierte oder geleakte Pro-Kopien

## Rückerstattungen (Pro)

Digitale Güter auf BuiltByBit sind nach dem Download grundsätzlich vom Umtausch ausgeschlossen, außer bei einem nachgewiesenen, reproduzierbaren technischen Defekt auf einer unterstützten Paper/Folia-Version, der nicht innerhalb angemessener Frist behoben werden kann.

## Befehle

- `/audit status` — Zeigt Plugin-Version und aktiven Modus.
- `/audit debug` — Gibt eine Allowlist-Diagnose aus. Alle Secrets, Datenbank-URIs, Webhooks und IP-Adressen werden automatisch geschwärzt (`<REDACTED>` / `<REDACTED_IP>`).

## Bug-Reports

Jeder Bug-Report **muss** enthalten:
1. Server-Typ und -Version (z. B. Paper `1.21.11` oder Folia `26.3`)
2. Den anonymisierten Output von `/audit debug`
3. Relevante `[ERR-XX]`-Logzeilen
