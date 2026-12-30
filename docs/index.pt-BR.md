# Documentação do Audit Suite

**Audit Suite** é um plugin forense anti-dupe e de auditoria econômica para **Paper** e **Folia** (`1.21+` a `26.x`, Java 21+), sem NMS, sem telemetria e 100% offline.

## Edições

- **Lite Edition** (Modrinth / Hangar, gratuita): modo `OBSERVE_ONLY`, assinatura PDC HMAC-SHA256 (`auditsuite:fp`) para itens não empilháveis, invariância de fluxo e saldo para empilháveis, persistência local H2 / PostgreSQL / MariaDB e spool WAL Fail-Open de 64 MB.
- **Pro Edition** (BuiltByBit, comercial): adiciona quarentena suave reversível (`/audit restore`), congelamento de contêineres (`FREEZE_HIGH_VALUE_CONTAINERS`), triangulação cross-server via Redis e alertas via webhook do Discord.

## Links rápidos

- [Instalação](installation.md)
- [Configuração](configuration.md)
- [Códigos de erro](error-codes.md)
- [Política de suporte](support-policy.md)
