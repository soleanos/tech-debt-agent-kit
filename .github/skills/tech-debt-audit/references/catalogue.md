# Catalogue de contrôles v1.0

`core` = contrôle générique si applicable; `policy` = convention activée explicitement; `advice` = recommandation, hors score sauf adoption explicite. Les règles GR sont adaptées des fichiers fournis, EXT sont des ajouts. La politique projet peut documenter une exception, pas masquer un risque. `all` tout module; `frontend` tout front dont Angular; `java` backend Java; `api` REST/autre API non GraphQL; `graphql` GraphQL; `angular` Angular.

| ID | Scope | Origine | Type | Contrôle | Preuves à chercher |
|---|---|---|---|---|---|
| GR01-01 | all | GR-01 §1 | core | Tests pertinents et documentation maintenue | Tests, README, rapports; vérifier parcours critiques, pas seulement présence de fichiers |
| GR01-02 | all | GR-01 §1.1 | core | Analyse statique et métriques qualité | CI et export Sonar ou équivalent; date et commit |
| GR01-03 | all | GR-01 §1.2 | core | Analyse des dépendances | CI et rapport SCA; dépendances directes/transitives |
| GR01-04 | all | GR-01 §2 | core | KISS, SOLID, responsabilités et patterns adaptés | Classes/modules, couplage, complexité; pas de pattern imposé sans besoin |
| GR02-01 | all | GR-02 §1.1 | core | Validation des entrées à la frontière de confiance | Validation serveur, requêtes paramétrées, encodage contexte, tests négatifs |
| GR02-02 | all | GR-02 §1.2 | core | Stockage sûr des mots de passe si gérés | Algorithme de hachage adapté, configuration, aucun secret reproduit |
| GR02-03 | all | GR-02 §1.3 | core | Sessions et authentification sécurisées | Configuration OIDC ou équivalent, expiration, cookies, validation jetons selon architecture |
| GR02-04 | all | GR-02 §1.4 | core | HTTPS sur les interfaces exposées | Ingress, proxy, infrastructure; sans preuve déploiement = inconnu |
| GR02-05 | all | GR-02 §1.5 | core | Erreurs sans fuite de données | Handlers, logs, tests; messages publics contrôlés |
| GR02-06 | all | GR-02 §1.6 | core | Tests sécurité réguliers adaptés au risque | Rapport daté ou politique; pas de test intrusif automatique |
| GR02-07 | all | GR-02 §1.7 | core | Dépendances maintenues et vulnérabilités traitées | Lockfiles, SCA daté, politique de support; ne pas inventer CVE/EOL |
| GR02-08 | api,graphql | GR-02 §1.8 | core | Autorisation par ressource et périmètre métier | Contrôles objet/tenant, tests croisés; ne pas confondre authentification et autorisation |
| GR02-09 | all | GR-02 §3 | core | Analyse sécurité intégrée au cycle de livraison | Pipeline SAST/SCA et traitement des résultats; outils équivalents acceptés |
| GR03-01 | api | GR-03 introduction et revue | core | Contrat OpenAPI et revue contract-first | Spec, génération, PR/ADR; présence seule ne prouve pas l'antériorité |
| GR03-02 | api | GR-03 §1 | core | Ressources métier simples, indépendantes du stockage et de l'UI | Contrat, DTO, appels, analyse de modélisation |
| GR03-03 | api | GR-03 §1.3–1.4 | core | Sémantique HTTP, REST, méthodes sûres/idempotentes selon usage | Routes, effets, tests et cache; analyser l'intention réelle |
| GR03-04 | api | GR-03 §2.1–2.2 | policy | Conventions snake_case, noms anglais, documentation française, chemin normé | OpenAPI et politique explicite; ne pas imposer de domaine interne |
| GR03-05 | api | GR-03 §2.3–2.4 | core | Schéma de sécurité et propagation d'identité si nécessaire | OpenAPI security, filtre, appels aval; nom de header configurable |
| GR03-06 | api | GR-03 §2.5 | core | Corrélation entrante et propagation aval | Trace/context, interceptors, tests; header configurable |
| GR03-07 | api | GR-03 §2.7–2.8 | core | Codes HTTP et erreurs cohérentes, 500 non bavard | Contrat, handlers, tests; ne pas imposer un format propriétaire |
| GR03-08 | api | GR-03 §2.8 | policy | Format d'erreur conventionnel code/message et messages 401/500 | Contrat et handlers; convention locale seulement si activée |
| GR04-01 | api | GR-04 §1–2 | core | Compatibilité des contrats et stratégie d'évolution/versioning | Diff avec contrat de référence; pas de référence = inconnu pour ruptures |
| GR04-02 | api | GR-04 §2 | policy | Version majeure dans URL, DTO versionnés, au plus deux versions en prod | Routes, DTO, inventaire déployé; chiffre unique convention locale |
| GR04-03 | api | GR-04 §2 | core | Dépréciations, tests de compatibilité et coordination consommateurs | Spec, CI, communication, métriques; preuves opérationnelles requises |
| GR05-01 | api,graphql | GR-05 §1.1–1.3 | core | Health check et informations de version disponibles, exposition minimale | Actuator ou équivalent, ingress, règles réseau; endpoints info internes |
| GR05-02 | api,graphql | GR-05 §1.2–1.3 | policy | Routes /health/check et /info | Configuration effective et politique locale |
| GR05-03 | api,graphql | GR-05 §1.4 | advice | Métriques Prometheus ou équivalent selon besoin | Instrumentation, configuration; optionnel dans la source |
| GR07-01 | all | GR-07 §1–2 | core | Flags identifiables, tests actifs et inactifs si présents | Inventaire, tests, références de suivi; ne pas exiger de flags sans besoin |
| GR07-02 | all | GR-07 §3–4 | core | Fallback explicite, cache/TTL adapté, documentation d'exploitation | Client flags, gestion panne, tests; cache recommandé pas obligatoire partout |
| GR07-03 | all | GR-07 §1,3 | policy | Convention de noms et référence ticket selon politique locale | Inventaire et convention; aucun fournisseur spécifique imposé |
| GR08-01 | api,graphql | GR-08 | core | Migrations BDD versionnées et reproductibles si BDD gérée | Changelogs, historique, pipeline; équivalent accepté dans profil générique |
| GR08-02 | api,graphql | GR-08 | policy | Liquibase obligatoire si BDD gérée | Dépendances et changelogs; profil strict uniquement |
| GR09-01 | api,graphql | GR-09 §1 | core | Logs structurés JSON exploitables | Configuration et échantillon expurgé, collecteur si accessible |
| GR09-02 | api,graphql | GR-09 §2 | core | Horodatage, niveau, application, composant, corrélation, message | Configuration et traces expurgées; vérifier propagation |
| GR09-03 | api,graphql | GR-09 §2 | policy | Champs d'identité/entité et format exact des logs selon politique | Validation minimisation et protection des données; jamais enregistrer tokens |
| GR09-04 | api,graphql | GR-09 §1.3 | policy | Configuration de collecte JSON conforme à la plateforme | Manifestes/collecteur; annotations Filebeat uniquement si pertinent |
| GR10-01 | java | GR-10 §1.1–1.2 | core | Controllers sans logique métier, mapping DTO/domain | Tracer controller, service, mapper; vérifier données exposées |
| GR10-02 | java | GR-10 §1.3 | core | Traçage des appels entrants sans données sensibles | Filtres/intercepteurs, logs expurgés; Logbook seulement recommandé |
| GR10-03 | java | GR-10 §2.1 | policy | MapStruct pour mappings | Dépendances et usages; profil générique accepte mapping explicite adapté |
| GR12-01 | angular | GR-12 §6 | policy | Angular >=17 (seuil historique du référentiel) | Manifestes et lockfile; ne signifie pas version actuellement supportée |
| GR12-02 | angular | GR-12 §1,6 | core | ESLint exécuté en CI | Configuration et pipeline, résultats si disponibles |
| GR12-03 | angular | GR-12 §1 | advice | Formatage, conventions commits et hooks selon équipe | Prettier, commitlint, Husky ou alternatives; recommandations |
| GR12-04 | angular | GR-12 §2.1,6 | policy | Budget initial 500 kB avertissement, 800 kB erreur avant compression | angular.json et rapport de build; seuil configurable et type budget vérifié |
| GR12-05 | angular | GR-12 §2.2 | core | Polices de secours et stratégie font-display pertinente | CSS, font-face; applicable si polices spécifiques |
| GR12-06 | angular | GR-12 §2.3,6 | core | Build production optimisé, tree shaking et JS/CSS minifiés | Config, ESM, artefacts build; pas d'affirmation sans artefacts pour résultat |
| GR12-07 | angular | GR-12 §2.4–2.5 | advice | Styles modulaires; pas de CSS inline généralisé sans justification | Styles, taille et caching; styles de composant/critical CSS légitimes |
| GR12-08 | angular | GR-12 §3,6 | core | Logs frontend contrôlés, centralisés selon besoin, sans console.log de production | Service de logs, build, chemins d'erreur, absence de données sensibles |
| GR12-09 | angular | GR-12 §4 | policy | Tracking et consentement selon exigences métier | Configuration, datalayers, tests; pas de fournisseur imposé |
| GR12-10 | angular | GR-12 §5 | policy | Configuration authentification conforme au parcours décidé | Options prompt/onLoad/redirectUri si politique applicable; pas de copier-coller aveugle |
| GR12-11 | angular | GR-12 §6 | core | Storage local/session sans données sensibles inappropriées | Services storage, données, durée et menace XSS |
| GR12-12 | angular | GR-12 §6 | core | Loader et prévention des doubles soumissions | Templates, états, tests d'erreur et concurrence |
| GR12-13 | angular | GR-12 §6 | core | Éviter souscriptions imbriquées; tracer état NgRx si utilisé | Flux RxJS et store; ne pas exiger NgRx pour un autre état |
| GR12-14 | angular | GR-12 §6 | core | Métier hors templates/composants; éviter calculs coûteux dans templates | Services, templates, flux; appels de signal légitimes |
| GR12-15 | angular | GR-12 §6 | core | Installation reproductible en CI avec lockfile | package-lock/npm ci ou équivalent pnpm/yarn frozen |
| GR12-16 | angular | GR-12 §6 | policy | Export dist et documentation Compodoc dans CI | Artefacts, config et historique CI si disponible |
| GR12-17 | angular | GR-12 §6 | core | Structure dist cohérente avec builder et mode de rendu | Artefacts réellement produits; SSR/CSR différenciés |
| GR13-01 | graphql | GR-13 §2,4 | core | Responsabilités cohérentes des resolvers, gateway et sous-graphes si fédérés | Schéma, resolvers et appels; pas de fédération obligatoire |
| GR13-02 | graphql | GR-13 §3.1–3.2 | policy | Conventions snake_case, champs anglais, doc française, /graphql | Schéma, routes et politique locale |
| GR13-03 | graphql | GR-13 §3.3–3.5 | core | Authentification, propagation identité conditionnelle et corrélation | Gateway, resolvers, appels aval, tests |
| GR13-04 | graphql | GR-13 §3.6 | core | Évolution additive, dépréciation et compatibilité des schémas | Diff schémas, composition si fédération, tests consommateurs |
| GR13-05 | graphql | GR-13 §3.7–3.8 | core | Erreurs GraphQL et données partielles gérées sans fuite | Tests et spec du transport; ne pas exiger HTTP 200 pour toutes erreurs |
| GR13-06 | graphql | GR-13 §3.8 | policy | Masquage locations/path selon convention de réponse | Formatter et politique; ne pas imposer hors profil strict |
| GR13-07 | graphql | GR-13 §3.9 | core | Logs conformes aux règles communes | Réutiliser GR09; ne pas doubler les tickets |
| EXT-01 | all | Complément | core | Architecture et cycles de dépendances, code mort et duplication significative | Graphe imports, appelants, analyse statique; preuves concrètes |
| EXT-02 | all | Complément | core | Tests critiques, intégration et non-régression; CI bloque les échecs | Rapports et config; couverture inconnue sans mesure |
| EXT-03 | all | Complément | core | Secrets, privilèges CI, dépendances et supply chain | Config expurgée, permissions, lockfile, provenance; aucun secret lu volontairement |
| EXT-04 | api,graphql | Complément | core | Timeouts, retry borné, idempotence, résilience, limites et pagination | Clients, config, tests; choix selon risques et contrats |
| EXT-05 | api,graphql | Complément | core | Transactions, requêtes N+1, index et migrations sûres | Code, SQL, plans si disponibles; ne pas inventer latence ou plan |
| EXT-06 | frontend | Complément | core | Accessibilité, UX erreurs, performance et responsive | Templates, navigation clavier, tests/mesures; WCAG non certifié sans audit |
| EXT-07 | frontend | Complément | core | Gestion état, cycle de vie, annulation et cache | Composants et flux; vérifier race conditions et fuites |
| EXT-08 | graphql | Complément | core | N+1, limites profondeur/coût, authorization resolver | Resolvers, batching, limites, tests |
| EXT-09 | all | Complément | core | Support des versions et processus de mise à jour | Manifeste, politique datée, rapports; inconnue sans source fiable |
| EXT-10 | all | Complément | core | Déploiement réversible, observabilité et runbook | CI/CD, probes, rollback, alertes; ne pas lancer de déploiement |
| EXT-11 | java | Complément | core | Frontières transactionnelles, exceptions, concurrence et validation | Services, repositories, tests; éviter règles dogmatiques |
| EXT-12 | all | Complément | advice | Dette documentaire et ownership | README, ADR, responsables, procédure de build |
