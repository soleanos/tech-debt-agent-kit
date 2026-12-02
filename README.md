# Tech Debt Agent Kit

Kit agentique v1.0 — audit technique frontend/API, remédiation et chiffrage comparatif. Cible : GitHub Copilot dans VS Code, harness Copilot. Aucun serveur, package npm, clé API additionnelle ou MCP obligatoire. Le kit n'est pas un scanner exhaustif ni une certification de sécurité. Il analyse les preuves auxquelles l'agent a accès.

## Démarrage en 3 étapes
1. Extraire le ZIP. Copier les sous-dossiers `.github/agents`, `.github/skills`, `.github/tech-debt` à la racine du dépôt à auditer (attention aux fichiers/dossiers cachés); fusionner sans écraser les personnalisations existantes. Copier éventuellement `tools` et `examples` dans un dossier de travail séparé pour le calculateur. Ouvrir la racine du dépôt dans VS Code.
2. Dans Chat, choisir le harness **Copilot** et un modèle autorisé par votre organisation. Ouvrir la palette `Chat: Open Customizations`, vérifier les agents et skills workspace; vérifier les outils lecture/recherche et délégation. Sélectionner **Debt Orchestrator**. Autoriser uniquement les accès nécessaires; ne pas activer les approbations automatiques. Si le projet est confidentiel, vérifier la politique de traitement des sources par le fournisseur avant toute analyse.
3. Coller le prompt :

> Audite intégralement la dette technique de ce dépôt selon le profil générique. Détecte automatiquement frontend, API et BFF, délègue aux agents spécialisés, contre-audite les preuves et livre la matrice des règles d'or de developpement, les constats et un plan de remédiation priorisé. Chiffre en heures et JH sans IA, avec IA ancienne/limitée et IA récente/performante. Ne modifie aucun fichier source. Signale les éléments non vérifiables.

Les agents produisent le rapport dans le chat par défaut, sans écriture. Copier les blocs dans `audit.md`, `remediation.md`, `estimates.json` hors code source ou dans un dossier de rapports approuvé. Le calculateur local peut produire les totaux exacts. Si le chat est trop long, traiter par modules, puis demander consolidation des matrices et IDs. Si délégation indisponible, lancer les agents séparément puis transmettre leurs sorties au reviewer et à l'orchestrateur. Une exécution séquentielle dans le même agent n'est pas une revue indépendante.

## Architecture
```mermaid
flowchart TD
  U[Utilisateur] --> O[Debt Orchestrator]
  O --> Q[Debt Quality]
  O --> S[Debt Security]
  O --> B[Debt Backend]
  O --> F[Debt Frontend]
  Q --> C[Consolidation]
  S --> C
  B --> C
  F --> C
  C --> R[Debt Reviewer]
  R --> P[Debt Remediation]
  P --> E[Debt Estimator via orchestrateur]
  E --> D[Rapports et backlog]
```

| Agent | Mission |
|---|---|
| Debt Orchestrator | Inventaire, délégation, consolidation, revue et restitution |
| Debt Quality | Qualité, tests, CI, architecture et dépendances |
| Debt Security | Sécurité, autorisation, données, supply chain |
| Debt Backend | Java/Spring, REST, BDD, GraphQL |
| Debt Frontend | Angular et contrôles génériques React/Vue/autres |
| Debt Reviewer | Validation contradictoire des preuves et déduplication |
| Debt Remediation | Lots, priorités, dépendances, tests et rollback |
| Debt Estimator | Charges O/M/P et challenge des scénarios |

Les quatre skills (`tech-debt-audit`, `tech-debt-report`, `tech-debt-remediation`, `tech-debt-estimation`) portent la méthode indépendamment du modèle. Chaque agent a un rôle et une liste d'outils. Le coordinateur peut déléguer, les spécialistes ont uniquement read/search. Le fonctionnement des outils dépend du harness; vérifier les appels réels. Les restrictions de prompt ne sont pas une sandbox : pour une assurance forte, utiliser une copie expurgée et un environnement monté en lecture seule, sans accès réseau aux services métier, avec permissions minimales. Ne pas donner accès aux secrets ou à la production. Aucun changement source ni commande n'est demandé aux agents. Les agents n'exécutent pas le calculateur; le développeur le lance si souhaité.

## Référentiel et profils
Le catalogue comporte 75 contrôles : 63 adaptés adaptés des règles d'or que j'ai défini, d'après mes experiences sur des projets concret pour des clients banquaires . Voir `.github/skills/tech-debt-audit/references/catalogue.md` et `provenance.md`. Les documents originaux ne sont pas inclus pour éviter de redistribuer des références internes. Les conventions historiques et technologies spécifiques sont conditionnelles, pas des exigences universelles.

`config.json` : `profile=generic` applique les règles core; `profile=strict` active toutes les policy applicables (à relire et valider avant usage); dans les deux profils, `enabled_policy_rules` permet d'activer des conventions individuellement et `adopted_advice_rules` des recommandations. Les agents doivent interpréter ces paramètres explicitement, un outil ne les impose pas automatiquement. Les paramètres numériques et poids sont des instructions, pas une configuration de build. Toute dérogation doit être documentée. Ne pas traiter des seuils historiques comme preuve de support actuel. Le niveau d'audit est lecture seule; utiliser en entrée des rapports Sonar, SCA, tests, build, diff de contrats, etc. existants, datés et rattachés au commit. Si absents, déclarer UNKNOWN. Les agents n'installent pas d'outils, ne lancent pas d'audit réseau ni de build. Pour un audit plus profond, faire produire ces rapports par la CI autorisée et relancer l'analyse.

## Livrables et scores
- audit.md : synthèse direction, périmètre/commit, matrices PASS/FAIL/UNKNOWN/NA/WAIVED, preuves, risques et backlog dédupliqué.
- remediation.md : vagues, lots, critères d'acceptation, tests, rollback, charge O/M/P par scénario et confiance.
- estimates.json : données machine lisibles pour calcul des trois scénarios. Le script refuse les doubles comptes et les dépendances circulaires.

Conformité = PASS/(PASS+FAIL), pondéré; couverture distincte incluant les contrôles vérifiés/dérogés, hors NA. En dessous du seuil de couverture (80 % par défaut), score provisoire. Ne pas confondre score avec ratio de dette Sonar. Risque = impact × vraisemblance, priorité P0–P3. Voir le protocole détaillé.

## Chiffrage sans IA / avec IA
La méthode distingue analyse, implémentation, tests, revue et coordination. Les facteurs ne sont que des hypothèses initiales, pas des mesures d'un modèle commercial. Une IA récente peut être moins efficace selon tâche, qualité des tests, contexte ou restrictions. Les deux phases humaines protégées ne sont jamais réduites. La charge n'est pas la durée calendrier. Voir `.github/skills/tech-debt-estimation/references/methode.md` pour les coefficients et calibration.

Python 3.9+ facultatif, standard library uniquement :
```bash
python tools/estimate.py examples/estimates.json
python tools/estimate.py estimates.json > estimate-results.json
python -m unittest discover -s tools -v
```
Sous Windows utiliser `py` si `python` n'est pas dans PATH. Les résultats incluent heures, JH et gain probable par lot, par type et au total. Les bornes O/M/P sont des hypothèses, pas des percentiles. Le JSON exemple est fictif et ne décrit pas ton application. Le script ne scanne pas le code et n'appelle aucun modèle.

## Prompts ciblés
- Sélectionner Debt Backend : « Audite les API REST et la BDD de ce module. Vérifie les règles d'or, et distingue le contrat actuel des preuves de compatibilité. »
- Debt Frontend : « Audite ce projet Angular, notamment la règle d'or associé et les risques de régression. Donne les preuves et les contrôles non vérifiés. »
- Debt Remediation : « À partir du rapport joint audit.md, prépare le backlog, l'ordre de livraison et les estimations O/M/P. Hypothèses : 2 développeurs, 50 % disponibles, 7 h/JH. »
- Debt Estimator : « Challenge le chiffrage joint, en indiquant le modèle IA exact si fourni, ses limites, et les coefficients par phase. »

## Vérification d'installation
Vérifier que les 8 agents et 4 skills apparaissent dans le workspace. Demander un audit d'un module; confirmer dans l'activité que les sous-agents nommés sont réellement appelés, que leurs outils n'éditent pas et que le rapport distingue UNKNOWN. Vérifier manuellement quelques chemins:lignes. Tester le calculateur. Aucun test de bout en bout dans votre instance Copilot n'est fourni : les politiques de l'organisation, outils, modèles et versions du runtime peuvent modifier le comportement. Les agents ciblent le harness Copilot moderne et n'utilisent pas les champs Local-only `handoffs`/`agents`. Pour un autre assistant, réutiliser les skills et transposer les agents/outils selon sa documentation; compatibilité non garantie. Ne pas publier les rapports contenant des données internes sans revue.

## Références publiques (format agents/skills)
- https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference
- https://code.visualstudio.com/docs/agents/run/subagents
- https://code.visualstudio.com/docs/agent-customization/agent-skills

