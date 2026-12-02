# Exemple fictif — extrait de rapport

Ce rapport est volontairement partiel, uniquement pour illustrer le format. Il ne concerne aucun dépôt réel. Les chemins et numéros de ligne sont simulés. Aucune conclusion globale n'est possible sur ce périmètre fictif.

## Matrice (extrait, poids 1)

| Module | Règle | Statut | Preuve fictive | Constat |
|---|---|---|---|---|
| api | GR10-01 | FAIL | src/OrderController.java:42–66, calcul de remise dans controller | TD-api-001 |
| web | GR12-12 | FAIL | src/order.component.html:18–23, bouton actif pendant POST | TD-web-001 |
| api | GR04-01 | UNKNOWN | Contrat antérieur indisponible | INV-01 |
| api | GR12-01 | NA | Pas Angular | — |

## Constats confirmés (simulation)

**TD-api-001 — Logique de remise dans controller**. Dette de maintenabilité. Attendu : controller limité au mapping et à la délégation; observé : calcul métier directement dans controller. Cause : responsabilité métier mal séparée. Impact 3, vraisemblance 3 (score 9, MEDIUM, P2), confiance HIGH dans ce scénario. Correction : extraire un service métier et préserver le contrat. Acceptation : tests des remises, mêmes réponses HTTP, controller sans calcul métier.

**TD-web-001 — Double soumission possible**. Défaut fonctionnel. Attendu : soumission désactivée pendant traitement; observé : bouton actif et aucune garde (simulation). Impact 3, vraisemblance 3 (score 9, MEDIUM, P2). Correction : état pending et garde, réactivation en cas d'erreur, vérifier idempotence serveur si nécessaire. Acceptation : deux clics rapides ne provoquent qu'une requête; nouvel essai possible après échec.

**INV-01 — Compatibilité historique non vérifiable**. Investigation séparée, aucun breaking change affirmé. Obtenir la version de référence du contrat et comparer; évaluer l'impact consommateurs si écart confirmé.

## Remédiation (extrait)

| Lot | Constat | Ordre | Responsable | Acceptation |
|---|---|---|---|---|
| L-01 | TD-api-001 | P2 | Backend | Tests de remise et contrat inchangé |
| L-02 | TD-web-001 | P2 | Frontend | Tests de soumission et récupération d'erreur |
| S-01 | INV-01 | Investigation | Tech Lead | Diff de contrats et rapport des changements |

Les lots sont indépendants dans cet exemple. Voir `estimates.json` et `estimate-results.json` pour le calcul complet. Prévoir retour à la version précédente si les tests ou la validation échouent; aucun changement de données ou de contrat prévu dans les deux corrections fictives.
