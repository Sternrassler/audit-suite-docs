# Documentação do Audit Suite

**Audit Suite** é um plugin forense anti-dupe e de auditoria econômica para **Paper** e **Folia** (`1.21+` a `26.x`, Java 21+), sem NMS, sem telemetria e 100% offline.

## Edições

- **Lite Edition** (Modrinth / Hangar, gratuita): modo `OBSERVE_ONLY`, assinatura PDC HMAC-SHA256 (`auditsuite:fp`) para itens não empilháveis, invariância de fluxo e saldo para empilháveis, persistência local H2 / PostgreSQL / MariaDB e spool WAL Fail-Open de 64 MB.
- **Pro Edition** (BuiltByBit, comercial): adiciona quarentena suave reversível (`/audit restore`), congelamento de contêineres (`FREEZE_HIGH_VALUE_CONTAINERS`), triangulação cross-server via Redis e alertas via webhook do Discord.

## Desempenho e orçamento de recursos

- **Orçamento de tick:** `< 0,25 ms/tick` média, `< 1,0 ms/tick` P99 a `500 eventos/s` (medido: `0,085 ms` / `0,59 ms`).
- **Orçamento de heap:** `<= 64 MB` sob carga máxima (medido: `16,3 MB` delta).
- **Drenagem no desligamento:** `<= 3,0 s` offline no Paper & Folia `1.21.11` / `26.3` (medido: `0,6–0,85 s`).

## Links rápidos

- [Instalação](installation.md)
- [Configuração](configuration.md)
- [Comandos e permissões](commands.md)
- [Códigos de erro](error-codes.md)
- [Política de suporte](support-policy.md)
