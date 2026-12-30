# Installation

1. Téléchargez `audit-suite-lite-<version>.jar` (ou `audit-suite-pro-<version>.jar`) et placez-le dans `plugins/`.
2. Démarrez le serveur une fois pour générer `config.yml`, `secrets.key` (clé HMAC 256 bits — **ne jamais** supprimer ; identique sur tous les nœuds d'un cluster), `state.meta`, la base H2 locale et `wal/`.
3. Vérifiez avec `/audit status`.
