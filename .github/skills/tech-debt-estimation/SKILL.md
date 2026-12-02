---
name: tech-debt-estimation
description: Chiffrer une remédiation de dette technique en heures humaines, sans IA et avec IA ancienne ou récente, avec hypothèses, fourchettes et calibration.
---
# Estimation
Lire [méthode](references/methode.md) et [format](../tech-debt-report/references/formats.md). Partir uniquement de constats confirmés et du périmètre inspecté. Décomposer en lots de travail uniques, séparer investigations des corrections, expliciter les inconnues. Utiliser les mêmes critères d'acceptation pour les trois scénarios. Calculer les heures humaines, non la durée de génération. Indiquer version exacte du modèle si fournie, sinon scénario hypothétique. Pas de réduction sur validation humaine obligatoire. Ne jamais présenter les coefficients comme des résultats scientifiques. Recommander un pilote et recalibrer par données mesurées. Le script optionnel `tools/estimate.py` vérifie les calculs hors agent, sans réseau ni dépendance externe.
