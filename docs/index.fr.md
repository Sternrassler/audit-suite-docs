# Documentation Audit Suite

**Audit Suite** est un plugin forensique anti-dupe et d'audit économique pour **Paper** et **Folia** (`1.21+` à `26.x`, Java 21+), sans NMS, sans télémétrie et 100 % hors ligne.

## Éditions

- **Lite Edition** (Modrinth / Hangar, gratuit) : mode `OBSERVE_ONLY`, empreinte PDC HMAC-SHA256 (`auditsuite:fp`) pour les objets non empilables, invariance des flux/soldes pour les objets empilables, persistance locale H2 / PostgreSQL / MariaDB et spool WAL Fail-Open de 64 Mo.
- **Pro Edition** (BuiltByBit, commercial) : ajoute le Soft-Quarantine réversible (`/audit restore`), le gel des conteneurs (`FREEZE_HIGH_VALUE_CONTAINERS`), la triangulation cross-serveur via Redis et les alertes webhook Discord.

## Performance et budget de ressources

- **Budget tick :** `< 0,25 ms/tick` en moyenne, `< 1,0 ms/tick` P99 à `500 événements/s` (mesuré : `0,085 ms` / `0,59 ms`).
- **Budget heap :** `<= 64 Mo` à pleine charge (mesuré : `16,3 Mo` delta).
- **Drain d’arrêt :** `<= 3,0 s` hors ligne sur Paper & Folia `1.21.11` / `26.3` (mesuré : `0,6–0,85 s`).

## Liens rapides

- [Installation](installation.md)
- [Configuration](configuration.md)
- [Commandes et permissions](commands.md)
- [Codes d'erreur](error-codes.md)
- [Politique de support](support-policy.md)
