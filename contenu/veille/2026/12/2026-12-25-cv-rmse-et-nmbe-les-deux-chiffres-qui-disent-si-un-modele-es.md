---
titre: "CV(RMSE) et NMBE : les deux chiffres qui disent si un modèle est calibré"
date: "2026-12-25"
rubrique: "metier"
theme: "batiment"
genre: "Jargon"
a_retenir: "NMBE mesure le biais global, CV(RMSE) la dispersion des écarts ; seuils ASHRAE : ±5 % et 15 % en mensuel, ±10 % et 30 % en horaire."
chiffre: "CV(RMSE) < 15 % mensuel, < 30 % horaire"
question: "Un modèle a un NMBE de 1 % mais un CV(RMSE) horaire de 60 %. Est-il calibré ?"
reponse: "Non. Le biais global est faible parce que les erreurs se compensent, mais la dispersion horaire dépasse largement le seuil ASHRAE de 30 %."
sources: [{"titre": "Frontiers in Mechanical Engineering, 2019", "url": "https://discovery.ucl.ac.uk/10073567/1/fmech-05-00020.pdf"}]
---

Le CV(RMSE) est le coefficient de variation de l’erreur quadratique moyenne : la racine de la moyenne des écarts au carré entre mesure et simulation, divisée par la moyenne des mesures. Il mesure la dispersion des écarts. Le NMBE, biais moyen normalisé, est la somme des écarts divisée par le nombre de points et par la moyenne mesurée : il dit si le modèle surestime ou sous-estime globalement.

Selon les critères de l’ASHRAE, un modèle est dit calibré si le NMBE tient dans ±5 % et le CV(RMSE) sous 15 % en données mensuelles, ou ±10 % et 30 % en données horaires.

Confusion fréquente : croire qu’un modèle validé au pas mensuel l’est au pas horaire. Une étude britannique de 2019 montre deux immeubles de bureaux conformes en mensuel dont le CV(RMSE) horaire atteint environ 67 %.

En pratique : annoncer le pas de temps avec le chiffre, et vérifier les usages un par un.

> **Pour s'en souvenir.** NMBE : la balance est-elle décalée ? CV(RMSE) : tremble-t-elle ? Il faut les deux pour lui faire confiance.

> **Prendre du recul.** Ces seuils sont des conventions, pas des preuves : un modèle peut les respecter avec des paramètres faux qui se compensent. Appliqués à la consommation totale, ils cachent les erreurs par usage. Et un NMBE proche de zéro peut recouvrir de gros écarts de signes opposés.
