# Formats de restitution
## audit.md
1. Application, date, commit/branche (ou inconnus), modules, profil, stack, criticité métier, sources/rapports et leur date.
2. Synthèse exécutive : décision proposée, top risques, scores et couverture, nombre de constats uniques par sévérité/priorité, inconnues critiques, statut de la revue.
3. Matrice complète : module | rule_id | statut | poids | preuve | justification | IDs constats. Toutes règles du scope, y compris NA et UNKNOWN. Pour grandes applications, fournir la matrice en plusieurs blocs sans tronquer silencieusement.
4. Fiches constats : ID, titre, module, règles, type, attendu/observé, preuve chemin:lignes ou référence rapport, cause, impact/vraisemblance et justification, sévérité/priorité, confiance, occurrences, correction, acceptation. Séparer hypothèses.
5. Périmètre, échantillonnage, exclusions, vérifications non réalisées, limites, dérogations, divergences de revue. Pas de note définitive si couverture faible.
## remediation.md
Tableau lot | constats | priorité | dépendances | responsable (rôle) | acceptation | risques/rollback. Détailler actions et tests. Roadmap ordonnée en vagues (pas de durée de sprint inventée), chemin critique, actions bloquées et spikes distincts. Pour chaque scénario : heures et JH O/M/P, gain probable, hypothèses, modèle exact ou classe non spécifiée, validation humaine, confiance. Afficher les sommes par type corrective/spike et total, pas de double comptage. Fournir le JSON d'estimation ci-dessous.
## estimates.json (entrée du calculateur)
```
{"hours_per_day":7,"lots":[{"id":"L-01","kind":"correction","findings":["TD-api-001"],"depends_on":[],"phases":{"analysis":[1,2,3],"implementation":[2,4,6],"tests":[1,2,3],"review":[1,2,3],"coordination":[0,1,2]},"reason":"Périmètre et hypothèses", "factors":{}}]}
```
`factors` optionnel : objet `legacy`/`recent` -> phases -> triplets; seules phases remplacées changent. `kind` = correction ou spike. Chaque ID constat ne figure que dans un lot correction; plusieurs actions pour le même constat sont sous-tâches du lot, pas lots séparés. Les dépendances pointent vers des lots existants. Un spike peut référencer une investigation (ID distinct). Les valeurs sont des heures humaines finies, non négatives et ordonnées. Toute dérogation aux coefficients est justifiée dans `reason`. Les lots doivent avoir un résultat indépendamment testable.
