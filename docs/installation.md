# Installation

## Requirements

- **Server:** Paper or Folia `1.21.11+` (forward-compatible up to `26.x`)
- **Java:** Java 21 or newer
- **Network:** None required (100% offline, zero `bStats` or phone-home)

## Steps

1. Download `audit-suite-lite-<version>.jar` (or `audit-suite-pro-<version>.jar`).
2. Place the JAR into your server's `plugins/` directory.
3. Start the server once. Audit Suite generates:
   - `plugins/AuditSuiteLite/config.yml` (or `AuditSuitePro/config.yml`)
   - `secrets.key` (256-bit HMAC key — **never delete or share**; in a multi-server cluster, copy the identical `secrets.key` to all nodes)
   - `state.meta` (monotonic time-lease file)
   - Local H2 database (default) and `wal/` spool directory
4. Verify with `/audit status` in the console.
