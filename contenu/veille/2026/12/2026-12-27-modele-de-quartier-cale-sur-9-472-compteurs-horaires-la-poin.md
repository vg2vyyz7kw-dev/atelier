---
titre: "Modèle de quartier calé sur 9 472 compteurs horaires : la pointe prédite à 2 % près"
date: "2026-12-27"
rubrique: "metier"
theme: "batiment"
genre: "Recherche"
a_retenir: "Calé sur des courbes horaires agrégées, un modèle de quartier prédit la pointe de canicule à 2 % près, à condition de diversifier les horaires et les consignes entre logements."
chiffre: "CV(RMSE) horaire : 31,4 % → 19,7 % après calage"
question: "Dans cette étude de Portland, quelle étape de calage réduit le plus l’erreur sur la pointe ?"
reponse: "La diversification des horaires d’occupation entre logements : l’erreur horaire tombe de 31,4 % à 21,7 % et l’erreur de pointe en canicule à 5,4 %."
sources: [{"titre": "Zhang et al., Applied Energy, vol. 407, mars 2026", "url": "https://www.sciencedirect.com/science/article/pii/S0306261925020781"}]
---

La question : un modèle énergétique de quartier peut-il prédire la pointe électrique d’été vue par un poste source ? L’équipe du laboratoire de Berkeley (Zhang, Sun, Hong et collègues) l’a testé à Portland, dans l’Oregon.

Les données : les courbes horaires d’environ 9 472 compteurs communicants d’un même poste, résidentiels à 90 %, en 2021 pour le calage et en 2023 pour la validation. Chaque bâtiment est simulé sous EnergyPlus.

La méthode ajuste la diversité du parc en quatre étapes : puissances internes relevées de 10 % ; horaires d’occupation diversifiés, avec 60 % de foyers présents en journée ; ventilation naturelle dans 80 % des logements ; 30 % des logements ne climatisant qu’au-delà de 30 °C.

Résultat : l’erreur horaire CV(RMSE) passe de 31,4 % à 19,7 %, et l’erreur sur la pointe journalière en canicule de 14,4 % à 2,6 %. En 2023, sans retouche : 20,9 % et 2,0 %. Relever les consignes de 2 °C entre 17 h et 21 h réduirait la pointe du poste de 6,1 %.

Limites : le lien compteur-bâtiment est estimé, le gaz est inconnu donc l’hiver mal calé, et les auteurs admettent un risque de surajustement.

Pour la simulation : à l’échelle du quartier, la pointe dépend de la dispersion des comportements. Des scénarios identiques partout fabriquent une pointe trop haute.

> **Pour s'en souvenir.** Si tous les logements simulés rentrent à 18 h et lancent la climatisation ensemble, la pointe est fausse.

> **Prendre du recul.** Un seul poste, un climat tempéré, une pointe d’été et de la climatisation : rien n’est démontré pour une pointe de chauffage en hiver. Les parts ajustées (60 %, 80 %, 30 %) sont calées sur le résultat, pas observées. L’article contient de légères incohérences de chiffres d’une section à l’autre.
