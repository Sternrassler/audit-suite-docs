# Support Policy

## Support Channels

- **Lite Edition (Modrinth / Hangar):** Community support via [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) (Best-Effort, no guaranteed response time).
- **Pro Edition (BuiltByBit):** Direct support for verified buyers via **BuiltByBit Conversations** or email at `audit-support@sternrassler.de` (target response time: 24–48 hours on business days).

## Support Scope

**Supported:**
- Official release JARs from Modrinth, Hangar, or BuiltByBit
- Paper and Folia `1.21+`
- Reproducible issues accompanied by `/audit debug` output and relevant `[ERR-XX]` log lines

**Not Supported:**
- Self-compiled or modified JARs
- Unsupported server software (Spigot, CraftBukkit, hybrid servers) or forks if the issue cannot be reproduced on stock Paper/Folia
- Third-party plugin conflicts without a minimal reproduction
- Unlicensed or leaked Pro copies

## Refunds (Pro)

Digital goods on BuiltByBit are non-refundable after download, except in the case of a verified, reproducible technical defect on a supported Paper/Folia version that cannot be resolved within a reasonable timeframe.

## Commands

- `/audit status` — Shows plugin version and active mode.
- `/audit debug` — Outputs an allowlisted diagnostic summary. All secrets, database URIs, webhooks, and IP addresses are automatically redacted (`<REDACTED>` / `<REDACTED_IP>`).

## Bug Reports

Every bug report **must** include:
1. Server type and version (e.g. Paper `1.21.11` or Folia `26.3`)
2. The anonymized output of `/audit debug`
3. Relevant `[ERR-XX]` log lines
