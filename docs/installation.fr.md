# Installation

## Prérequis

- **Serveur :** Paper ou Folia `1.21.11+` (compatible jusqu'à `26.x`)
- **Java :** Java 21 ou supérieur
- **Réseau :** Aucun requis (100 % hors ligne, zéro `bStats` ni télémétrie)

## Étapes

1. Téléchargez `audit-suite-lite-<version>.jar` (ou `audit-suite-pro-<version>.jar`).
2. Placez le JAR dans le dossier `plugins/` de votre serveur.
3. Démarrez le serveur une fois. Audit Suite génère :
   - `plugins/AuditSuiteLite/config.yml` (ou `AuditSuitePro/config.yml`)
   - `secrets.key` (clé HMAC 256 bits — **ne jamais** supprimer ou partager ; identique sur tous les nœuds d'un cluster)
   - `state.meta` (fichier de bail temporel monotone)
   - Base H2 locale (par défaut) et répertoire `wal/`
4. Vérifiez dans la console avec `/audit status`.
