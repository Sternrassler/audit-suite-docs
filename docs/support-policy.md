# Support Policy

## Commands

- `/audit status` — Shows plugin version and active mode.
- `/audit debug` — Outputs an allowlisted diagnostic summary. All secrets, database URIs, webhooks, and IP addresses are automatically redacted (`<REDACTED>` / `<REDACTED_IP>`).

## Bug Reports

Every bug report **must** include:
1. Server type and version (e.g. Paper `1.21.11` or Folia `26.3`)
2. The anonymized output of `/audit debug`
3. Relevant `[ERR-XX]` log lines
