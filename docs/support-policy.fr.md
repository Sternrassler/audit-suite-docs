# Politique de support

## Commandes

- `/audit status` — Affiche la version du plugin et le mode actif.
- `/audit debug` — Affiche un diagnostic filtré par liste blanche. Tous les secrets, URIs de base, webhooks et adresses IP sont automatiquement masqués (`<REDACTED>` / `<REDACTED_IP>`).

## Rapports de bugs

Tout rapport de bug **doit** inclure :
1. Le type et la version du serveur (ex. Paper `1.21.11` ou Folia `26.3`)
2. La sortie anonymisée de `/audit debug`
3. Les lignes de journal `[ERR-XX]` pertinentes
