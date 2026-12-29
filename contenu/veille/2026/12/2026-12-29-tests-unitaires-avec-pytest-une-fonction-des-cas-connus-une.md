---
titre: "Tests unitaires avec pytest : une fonction, des cas connus, une vérification automatique"
date: "2026-12-29"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Un test unitaire fige un cas dont on connaît la réponse ; relancé à chaque modification, il signale tout de suite qu’un calcul a changé."
question: "À quoi sert @pytest.mark.parametrize ?"
reponse: "À relancer le même test sur plusieurs jeux d’entrées et de sorties attendues. Chaque jeu compte comme un test, et pytest indique précisément lequel échoue."
sources: [{"titre": "Documentation pytest, How to parametrize", "url": "https://docs.pytest.org/parametrize.html"}, {"titre": "pytest, référence approx", "url": "https://docs.pytest.org/en/6.2.x/reference.html"}]
---

Un test unitaire est un petit programme qui appelle une fonction avec une entrée connue et vérifie la sortie attendue. Avec pytest, c’est une fonction dont le nom commence par test_ et qui contient un assert.

Exemple : dju(temperatures, base=18) calcule des degrés-jours de chauffage, en version simplifiée la somme des écarts positifs entre 18 °C et la température moyenne de chaque jour. Cas à tester : [10, 20, 18] donne 8 ; une semaine d’été donne 0 ; une liste vide donne 0. Le décorateur @pytest.mark.parametrize("temperatures, attendu", [([10, 20, 18], 8), ([25, 30], 0), ([], 0)]) relance le même test pour chaque cas et nomme celui qui casse.

Pour des décimaux, on compare avec pytest.approx : en virgule flottante, 0.1 + 0.2 == 0.3 est faux, mais 0.1 + 0.2 == approx(0.3) est vrai. Quand tu modifies la fonction, les tests disent aussitôt si un résultat a changé.

> **Pour s'en souvenir.** Les cas tests d’un code de simulation thermique, en miniature : une entrée connue, une sortie attendue, rejoués à chaque version.

> **Prendre du recul.** Un test ne prouve que ce qu’il vérifie : des tests tous verts sur trois cas ne garantissent rien sur le quatrième. Les erreurs se logent aux bords : liste vide, valeur manquante, journée pile à 18 °C, changement d’heure. Mieux vaut peu de tests sur ces cas limites que beaucoup sur le cas moyen.
