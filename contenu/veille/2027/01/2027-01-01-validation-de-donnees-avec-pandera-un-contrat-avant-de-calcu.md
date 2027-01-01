---
titre: "Validation de données avec pandera : un contrat avant de calculer"
date: "2027-01-01"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Écris le contrat de tes données et vérifie-le à l’entrée : mieux vaut une erreur claire qu’un résultat faux et silencieux."
question: "Avec pandera, qu’apporte l’option lazy=True ?"
reponse: "Toutes les règles sont vérifiées avant de lever l’erreur, qui liste tous les échecs au lieu du premier seulement."
sources: [{"titre": "Documentation pandera", "url": "https://pandera.readthedocs.io/en/latest/"}, {"titre": "pandera : validation « lazy »", "url": "https://pandera.readthedocs.io/en/latest/lazy_validation.html"}]
---

Une simulation qui reçoit une puissance négative ou un texte dans une colonne de nombres peut planter, ou pire, donner un résultat faux sans rien dire. La validation de données consiste à écrire ce qu’on attend d’un tableau, puis à le vérifier à l’entrée du traitement.

En Python, la bibliothèque pandera décrit ce contrat sous forme de schéma : les colonnes, leur type et des règles. Pour une courbe de charge, on écrit par exemple : schema = pa.DataFrameSchema({"puissance_kw": pa.Column(float, pa.Check.ge(0))}), puis schema.validate(df). ge(0) signifie « supérieur ou égal à 0 ».

Par défaut, la validation s’arrête à la première erreur. Avec lazy=True, pandera contrôle tout puis renvoie la liste des échecs : colonne, règle, valeur fautive et ligne. Idéal pour dire d’un coup à un fournisseur de données ce qui cloche.

> **Pour s'en souvenir.** Le contrôle à réception sur un chantier : on vérifie l’isolant sur le quai, pas après avoir fermé la cloison.

> **Prendre du recul.** Un schéma ne détecte que ce qu’on a pensé à écrire : une valeur plausible mais fausse passe. Et « puissance positive » serait faux pour un site qui injecte du photovoltaïque, si l’injection est comptée en négatif.
