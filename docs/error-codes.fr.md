# Codes d'erreur

| Code | Module | Cause et action administrateur |
|---|---|---|
| `[ERR-CFG-01]` | Config | Syntaxe YAML invalide ou champ obligatoire manquant. Corrigez `config.yml` et redémarrez. |
| `[ERR-CFG-02]` | Config | Plage de valeurs invalide (ex. `retention-days < 1`, `mode` inconnu ou `node-numeric-id` en conflit). |
| `[ERR-CFG-03]` | Config | Erreur de migration de schéma lors de la mise à jour de `config.yml` (sauvegarde créée). |
| `[ERR-ENV-01]` | Platform | Plateforme non supportée (fork hybride Mohist/Arclight/CatServer) ou Lite et Pro installés ensemble. |
| `[ERR-ENV-02]` | Platform | Version Java ou API serveur non supportée (`< Java 21` ou `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Échec de connexion à la BD au démarrage ou droits d'écriture manquants. Vérifiez l'URI JDBC. |
| `[ERR-DB-02]` | Storage | Panne/timeout de la BD distante -> Circuit Breaker `OPEN`, spool WAL Fail-Open actif. |
| `[ERR-DB-03]` | Storage | Quota du spool plein (`events` 52 Mo / `quarantine` 3 Mo / `staff-audit` 1 Mo) -> politique `OBSERVE_DROP_OLDEST`. |
| `[ERR-DB-04]` | Storage | Trame corrompue en fin de segment WAL ignorée lors du replay (erreur CRC32). |
| `[ERR-MEM-01]` | Runtime | Ring buffer MPSC en mémoire plein -> événement ignoré (Fail-Open, max 1×/60 s). |
| `[ERR-SEC-01]` | Security | Signature `auditsuite:fp` falsifiée ou invalide (`ANOMALY_FORGED_TAG`). Vérifiez `secrets.key` et `cluster-id`. |
| `[ERR-SEC-02]` | Security | Impossible de charger/sauvegarder `secrets.key` ou permissions de fichier trop larges. |
| `[ERR-NET-01]` | Pro/Cluster | Connexion Redis perdue -> `clusterStateStale = true`, quarantaine cross-serveur en pause. |
