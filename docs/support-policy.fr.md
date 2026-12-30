# Politique de Support

## Canaux de Support

- **Édition Lite (Modrinth / Hangar) :** Support communautaire via [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) (au mieux, sans délai de réponse garanti).
- **Édition Pro (BuiltByBit) :** Support direct pour les acheteurs vérifiés via **BuiltByBit Conversations** ou par e-mail à `audit-support@sternrassler.de` (délai de réponse cible : 24–48 heures les jours ouvrables).

## Périmètre du Support

**Pris en charge :**
- JAR officiels publiés sur Modrinth, Hangar ou BuiltByBit
- Paper et Folia `1.21+`
- Problèmes reproductibles accompagnés de la sortie `/audit debug` et des lignes de log `[ERR-XX]` pertinentes

**Non pris en charge :**
- JAR compilés soi-même ou modifiés
- Logiciels serveur non pris en charge (Spigot, CraftBukkit, serveurs hybrides) ou forks si le problème n'est pas reproductible sur Paper/Folia standard
- Conflits avec des plugins tiers sans reproduction minimale
- Copies Pro sans licence ou divulguées

## Remboursements (Pro)

Les biens numériques sur BuiltByBit ne sont pas remboursables après téléchargement, sauf en cas de défaut technique vérifié et reproductible sur une version prise en charge de Paper/Folia qui ne peut être résolu dans un délai raisonnable.

## Commandes

- `/audit status` — Affiche la version du plugin et le mode actif.
- `/audit debug` — Génère un résumé de diagnostic basé sur une liste blanche. Tous les secrets, URI de base de données, webhooks et adresses IP sont automatiquement masqués (`<REDACTED>` / `<REDACTED_IP>`).

## Rapports de Bug

Tout rapport de bug **doit** inclure :
1. Le type et la version du serveur (ex. Paper `1.21.11` ou Folia `26.3`)
2. La sortie anonymisée de `/audit debug`
3. Les lignes de log `[ERR-XX]` pertinentes
