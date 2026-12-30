# Codes d'erreur

| Code | Cause | Action administrateur |
|---|---|---|
| `[ERR-SEC-01]` | Signature `auditsuite:fp` falsifiée ou invalide (`ANOMALY_FORGED_TAG`). | Inspectez l'objet et l'historique du joueur ; vérifiez que `secrets.key` et `cluster-id` sont identiques sur tous les nœuds. |
| `[ERR-DB-03]` | Échec d'écriture en base ; Circuit Breaker ouvert, événements enregistrés dans le WAL CRC32 local de 64 Mo. | Vérifiez la connexion et les identifiants BD. Le WAL est rejoué automatiquement après reprise. |
