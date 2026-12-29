# AGENTS.md — audit-suite-docs

## Regeln für dieses öffentliche Repository

1. **Vertrauensgrenze:** Dieses Repository ist für die öffentliche Auslieferung bestimmt. Niemals proprietären Code aus `audit-suite` (`:dist-pro`), Kundendaten, Server-IPs oder Secrets hier ablegen.
2. **Fehlercodes synchron halten:** Jeder im Code eingeführte `[ERR-XX]`-Fehlercode erhält in `docs/error-codes.md` Ursache und Lösungsschritt.
3. **Support-Gate:** Bug-Reports erfordern zwingend den anonymisierten Output von `/audit debug`.
