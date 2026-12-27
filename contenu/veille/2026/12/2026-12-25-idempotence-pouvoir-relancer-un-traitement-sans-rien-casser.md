---
titre: "Idempotence : pouvoir relancer un traitement sans rien casser"
date: "2026-12-25"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Idempotent : même résultat qu’on l’exécute une fois ou dix. On l’obtient avec une clé unique et un upsert, ou en réécrivant une partition entière."
question: "Un import de courbe de charge tourne deux fois par erreur. Comment éviter les doublons ?"
reponse: "En le rendant idempotent : une clé unique (compteur, horodatage) et un upsert (MERGE), ou la réécriture complète de la partition du jour."
sources: [{"titre": "Documentation Databricks", "url": "https://docs.databricks.com/aws/fr/ldp/best-practices/processing-guarantees"}]
---

Un traitement est idempotent s’il donne le même résultat qu’on le lance une fois ou dix fois sur la même entrée. C’est vital en data, parce qu’un pipeline finit toujours par planter et qu’on le relance : coupure réseau, fichier en retard, clic en trop.

Exemple : chaque nuit, tu importes la courbe de charge d’un bâtiment, un point toutes les 30 minutes. Avec un simple INSERT, si le job tourne deux fois, chaque point existe en double et la consommation du jour double. Version idempotente : une clé unique (compteur, horodatage) et un upsert, c’est-à-dire un MERGE qui remplace la ligne si elle existe. Autre solution : effacer puis réécrire toute la partition du jour.

En simulation, c’est naturel : même entrée, même sortie. En data, il faut le construire.

> **Pour s'en souvenir.** Un bouton « allumer » : appuie dix fois, la lumière n’est allumée qu’une fois.

> **Prendre du recul.** La question à poser devant n’importe quel script : que se passe-t-il si je le relance tout de suite ? Si la réponse t’inquiète (doublons, compteur incrémenté deux fois, mail envoyé deux fois), il n’est pas idempotent.
