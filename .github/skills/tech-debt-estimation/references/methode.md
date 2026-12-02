# Méthode de chiffrage v1.0
Unité : heure de travail humain; 1 JH = 7 h par défaut. Estimer pour un développeur autonome connaissant la stack, même Definition of Done. Ventiler chaque lot en `analysis`, `implementation`, `tests`, `review`, `coordination`. Pour chaque phase, saisir [optimiste, probable, pessimiste] en heures, en justifiant volume, complexité, accès, tests, dépendances, régression. Pas de durée nulle pour les travaux nécessaires. Les scénarios partagent le même périmètre, pas le même effort. `review` couvre relecture, validation, sécurité et reprise manuelle; `coordination` couvre réunions, doc, approbation, préparation livraison. Délais d'attente et coût des licences séparés. Pour un lot bloqué par une inconnue importante, chiffrer uniquement un spike, pas une correction fictive.

## Coefficients initiaux (hypothèses modifiables)
Un multiplicateur représente la part du temps humain restant par rapport à sans IA. Chaque triplet suit l'ordre optimiste/probable/pessimiste; pas une probabilité statistique. `none` = [1,1,1] partout. Les facteurs peuvent dépasser 1 si rework important. L'ancienneté seule ne prédit pas la performance : préciser contexte, qualité du modèle, disponibilité outils, accès au code, compétence, contraintes sécurité. En cas d'interdiction IA utiliser `none`.

| Phase | IA ancienne/limitée | IA récente/performante |
|---|---|---|
| analysis | .85 / .95 / 1.15 | .65 / .80 / 1.10 |
| implementation | .65 / .85 / 1.25 | .40 / .65 / 1.10 |
| tests | .70 / .90 / 1.20 | .50 / .75 / 1.10 |
| review | 1 / 1 / 1 | 1 / 1 / 1 |
| coordination | 1 / 1 / 1 | 1 / 1 / 1 |

Moduler explicitement par phase pour chaque lot : migrations risquées, sécurité et métier complexe -> facteurs proches de 1, ou >1. Sur tâches non assistables utiliser 1. Pour les deux phases protégées, facteurs toujours >=1. Les coûts de prompts, vérification des suggestions et rework doivent être inclus (analysis/implementation/tests selon activité, ou review supplémentaire explicitement sans double comptage). Une surcharge commune de livraison doit être ventilée une seule fois.

## Calcul
Pour chaque scénario s, phase p et borne b, `H(s,b)=Σ H_sansIA(p,b) × facteur(s,p,b)`. Additionner lots uniques et bornes correspondantes; total pessimiste conservateur, pas un P90; arrondir uniquement à l'affichage. Gain probable = (H0 probable - Hs probable)/H0 probable, négatif si surcoût; ne rien calculer si base nulle. JH = H / heures par JH. Calendrier indicatif = JH / (effectif × disponibilité), borne inférieure de charge, puis tenir compte du chemin critique, dépendances, indivisibilité et attentes. Ne pas promettre un délai. Indiquer charge corrective distincte des spikes; ne pas mélanger temps machine et humain.

## Calibration
Choisir 3–10 tickets représentatifs (petit refactor, tests, migration, sécurité), même DoD, noter modèle/version/date, contexte, temps actif par phase, rework, défauts de revue, taux de réussite tests. Comparer à des tickets comparables ou baseline mesurée; éviter biais de familiarité et complexité. Remplacer les facteurs par ratios observés par phase et famille; conserver dispersion et taille d'échantillon. Si peu de données, garder fourchette large et confiance LOW. Ne pas inventer d'efficacité ni citer un benchmark sans preuve.
