---
titre: "Fonctions fenêtrées SQL : calculer sur les lignes voisines sans perdre le détail"
date: "2026-12-26"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "OVER (PARTITION BY … ORDER BY …) calcule sur les lignes voisines en gardant chaque ligne : différences, cumuls et moyennes glissantes."
question: "Quelle différence entre AVG avec GROUP BY et AVG avec OVER ?"
reponse: "GROUP BY fusionne les lignes : une ligne par groupe. OVER garde chaque ligne et lui ajoute la moyenne calculée sur sa fenêtre de lignes voisines."
sources: [{"titre": "Documentation PostgreSQL 18, Window Functions", "url": "https://www.postgresql.org/docs/18/tutorial-window.html"}]
---

Une fonction fenêtrée calcule une valeur à partir d’un ensemble de lignes liées à la ligne courante, sans les fusionner. C’est la différence avec GROUP BY : un agrégat classique rend une ligne par groupe, une fonction fenêtrée rend une ligne par ligne d’entrée. Dans OVER, PARTITION BY découpe les données en paquets, ORDER BY les ordonne.

Exemple : une table de relevés (compteur, horodatage, index en kWh), où l’index est cumulé. La consommation de chaque pas de temps est index moins LAG(index) OVER (PARTITION BY compteur ORDER BY horodatage) : LAG lit la ligne précédente du même compteur. Avec AVG(puissance) OVER (... ROWS BETWEEN 5 PRECEDING AND CURRENT ROW), on lisse la courbe par une moyenne glissante sur six pas.

Piège : ces fonctions s’exécutent après WHERE et GROUP BY. Pour filtrer sur leur résultat (par exemple les sauts d’index négatifs), il faut une sous-requête.

> **Pour s'en souvenir.** Une fenêtre qui glisse le long de la courbe de charge : on regarde les voisins sans rien tasser.

> **Prendre du recul.** Sans ORDER BY dans OVER, la fenêtre couvre tout le paquet ; avec, elle s’arrête par défaut à la ligne courante : même fonction, résultat différent. Et LAG suppose des pas réguliers : un relevé manquant fausse la différence. Vérifie donc l’écart de temps entre deux lignes avant de faire confiance au calcul.
