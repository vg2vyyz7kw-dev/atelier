---
titre: "Signature énergétique bayésienne : 2 788 maisons lues par leur compteur de chaleur"
date: "2026-12-25"
rubrique: "metier"
theme: "batiment"
genre: "Recherche"
a_retenir: "Une signature énergétique bayésienne tire des compteurs de chaleur journaliers un coefficient de déperdition par maison avec son incertitude, R² médian 0,94."
chiffre: "R² médian 0,94 sur 2 788 maisons (2018-2022)"
question: "Qu’apporte la version bayésienne de la signature énergétique par rapport à la régression classique ?"
reponse: "Des distributions a posteriori au lieu de valeurs uniques : chaque paramètre (déperdition, solaire, vent) vient avec son incertitude, bâtiment par bâtiment."
sources: [{"titre": "Energy and Buildings, vol. 356, avril 2026", "url": "https://www.sciencedirect.com/science/article/pii/S0378778826001350"}]
---

La question : peut-on estimer les caractéristiques thermiques de milliers de maisons à partir de leur seul compteur, incertitude comprise ? La signature énergétique classique, une droite entre puissance de chauffage et température extérieure, donne une valeur sans barre d’erreur. Une équipe de l’université technique du Danemark en publie une version bayésienne dans Energy and Buildings (avril 2026, accès libre).

La méthode : trois modèles, la signature de base, une version ARX qui ajoute la mémoire des jours précédents (l’inertie), une version ARMAX qui modélise aussi le bruit. Un échantillonnage MCMC, sous PyMC, donne pour chaque maison des distributions du coefficient de déperdition, de l’apport solaire et de l’effet du vent. Les données : les compteurs de chaleur d’Aalborg de 2018 à 2022, pour 2 788 maisons dotées d’un certificat énergétique, au pas journalier, avec la météo ERA5-Land.

Le résultat : le R² bayésien médian passe de 0,89 pour la signature simple à 0,94 pour l’ARMAX. Le coefficient de déperdition médian vaut 1,4 W/m².K (plage : 0,5 à 4). Sur une maison, la demande annuelle est estimée avec un intervalle de crédibilité de ±1 %.

Pour calibrer à l’échelle du quartier, c’est une façon de fabriquer des a priori par bâtiment avant de lancer un modèle physique.

> **Pour s'en souvenir.** La signature classique rend un chiffre ; la version bayésienne rend le chiffre et sa fourchette.

> **Prendre du recul.** Le coefficient obtenu est une grandeur « effective » : il mélange enveloppe, ventilation et habitudes, et les auteurs le disent biaisé par rapport au U physique. Une seule ville, un pas journalier, des résidus encore autocorrélés, et un coût de calcul élevé. Le ±1 % vaut pour une maison donnée.
