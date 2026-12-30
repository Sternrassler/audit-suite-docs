# Support-Richtlinie

## Befehle

- `/audit status` — Zeigt Plugin-Version und aktiven Modus.
- `/audit debug` — Gibt eine Allowlist-Diagnose aus. Alle Secrets, Datenbank-URIs, Webhooks und IP-Adressen werden automatisch geschwärzt (`<REDACTED>` / `<REDACTED_IP>`).

## Bug-Reports

Jeder Bug-Report **muss** enthalten:
1. Server-Typ und -Version (z. B. Paper `1.21.11` oder Folia `26.3`)
2. Den anonymisierten Output von `/audit debug`
3. Relevante `[ERR-XX]`-Logzeilen
