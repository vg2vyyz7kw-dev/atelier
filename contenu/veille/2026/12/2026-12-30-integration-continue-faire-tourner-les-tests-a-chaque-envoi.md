---
titre: "Intégration continue : faire tourner les tests à chaque envoi de code"
date: "2026-12-30"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "L’intégration continue lance automatiquement les tests à chaque envoi de code, pour qu’une erreur soit repérée tout de suite et près de sa cause."
question: "Que fait l’intégration continue, et qu’est-ce qu’elle ne garantit pas ?"
reponse: "Elle construit et teste automatiquement le code à chaque envoi, ce qui repère tôt les régressions. Elle ne garantit rien sur ce que les tests ne couvrent pas."
sources: [{"titre": "Documentation GitHub, Intégration continue", "url": "https://docs.github.com/fr/enterprise-cloud@latest/actions/get-started/continuous-integration"}]
---

L’intégration continue, ou CI, consiste à envoyer souvent son code dans un dépôt partagé, où chaque envoi est construit et testé automatiquement. Une machine lance les tests à ta place, à chaque fois.

L’erreur se voit tôt, et il y a peu de code à relire pour la trouver. Avec GitHub Actions, un fichier décrit le déroulé. Un événement, par exemple un envoi de code, le déclenche. Une machine virtuelle récupère le dépôt, installe les dépendances et lance les tests. Le résultat s’affiche sur la demande de fusion : vert, on peut relire et fusionner ; rouge, une modification a cassé quelque chose.

Exemple : un dépôt qui convertit des relevés de compteurs au pas de 10 minutes en consommations horaires. Un collègue modifie la gestion du changement d’heure. La CI relance le test de la journée de 23 heures, fin mars : il échoue avant la fusion, pas dans le bilan annuel.

> **Pour s'en souvenir.** Le contrôle technique fait à chaque sortie du garage plutôt qu’une fois tous les deux ans.

> **Prendre du recul.** La CI ne vaut que ce que valent les tests : une suite vide passe toujours au vert. Elle ne vérifie pas que le calcul est physiquement juste, seulement qu’il se comporte comme prévu sur les cas écrits. Et des tests trop lents finissent par être contournés : mieux vaut une suite courte, lancée à chaque fois.
