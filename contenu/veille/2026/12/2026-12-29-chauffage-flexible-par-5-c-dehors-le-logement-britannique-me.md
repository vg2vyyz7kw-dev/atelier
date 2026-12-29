---
titre: "Chauffage flexible : par 5 °C dehors, le logement britannique médian tient 6,4 heures"
date: "2026-12-29"
rubrique: "metier"
theme: "energie"
genre: "Recherche"
a_retenir: "D’après les compteurs de gaz, le logement britannique médian met 6,4 heures à passer de 21 à 18 °C par 5 °C dehors, mais 3,6 heures seulement par −5,8 °C."
chiffre: "6,4 h de 21 à 18 °C par 5 °C dehors (préprint, 2024)"
question: "Comment les auteurs obtiennent-ils la constante de temps d’un logement sans le visiter ?"
reponse: "En divisant une capacité thermique estimée (pièces × 17,6 m² × 250 kJ/m².K) par une déperdition tirée de la consommation de gaz annuelle rapportée aux degrés-jours."
sources: [{"titre": "Halloran, Lizana et McCulloch, arXiv, mai 2024", "url": "https://arxiv.org/pdf/2405.10450"}, {"titre": "Université d’Oxford, jeu de données associé, 2024", "url": "https://ora.ox.ac.uk/objects/uuid:76f9bb1d-6d1b-4ffd-a238-8eb54f1df69e"}, {"titre": "Turner et al., Applied Energy, essai de terrain, 2025", "url": "https://eprints.soton.ac.uk/499747/1/APEN_final_ASHP_flexibility.pdf"}]
---

## La question

Un logement chauffé par une pompe à chaleur peut-il s’effacer quelques heures du réseau électrique sans que ses occupants aient froid ? La réponse dépend de la chaleur emmagasinée dans les murs, les planchers et le mobilier, et de la vitesse à laquelle elle s’échappe. Trois chercheurs de l’université d’Oxford, Claire Halloran, Jesus Lizana et Malcolm McCulloch, ont voulu chiffrer cette réserve pour tout le parc britannique, quartier par quartier, afin d’alimenter les modèles de planification du système électrique. Leur manuscrit, déposé sur arXiv en mai 2024 et soumis à une revue, se lit comme un préprint.

## La méthode

L’originalité est de partir des consommations mesurées plutôt que des diagnostics. Pour chaque petite zone statistique (34 753 en Angleterre et au pays de Galles, 6 505 en Écosse), les auteurs prennent la consommation annuelle de gaz des ménages relevée aux compteurs de 2017 à 2021, en retiennent la part consacrée au chauffage, puis la divisent par les degrés-jours locaux, calculés en base 15,5 °C sur une grille météorologique d’un kilomètre. Ils obtiennent un coefficient de déperdition moyen par logement, en kilowatts par degré. La capacité thermique est estimée plus grossièrement : nombre moyen de pièces tiré du recensement, 17,6 m² par pièce, et 250 kilojoules par mètre carré et par degré, valeur d’inertie moyenne de la méthode réglementaire britannique. Le rapport des deux grandeurs donne une constante de temps, en heures. Le logement est alors traité comme un corps unique qui refroidit selon la loi de Newton, ce qui fournit le temps mis pour passer de 21 à 18 °C, chauffage coupé, à une température extérieure donnée.

## Les résultats

Le logement médian perd 0,21 kW par degré d’écart avec l’extérieur et stocke 6,5 kWh par degré, soit une constante de temps de 30,6 heures. Par 5 °C dehors, il tient 6,4 heures avant d’atteindre 18 °C, la moitié des zones se situant entre 5,5 et 7,0 heures. Mais cette durée fond avec le froid : 4,7 heures au cinquième centile des températures d’hiver, et 3,6 heures le jour le plus froid de la période 2010-2022, à −5,8 °C de moyenne. À l’échelle du pays, une plage de 3 °C représente environ 500 GWh de chaleur, soit de l’ordre de 200 GWh d’électricité pour des pompes à chaleur dont le coefficient de performance serait de 2,5. La géographie compte : la capacité va d’environ 3 kWh par degré dans les centres denses, faits de petits appartements, à 10 dans les zones rurales.

## La validation

Deux recoupements encadrent le résultat. Une méthode fondée sur les certificats de performance énergétique donne 22,8 heures pour le parc actuel, écart que les auteurs attribuent à des certificats qui surestiment les déperditions. À l’inverse, 740 logements équipés de pompes à chaleur et suivis toutes les deux minutes donnent 44,4 heures, dans un échantillon où les maisons individuelles sont surreprésentées.

## La limite

Le modèle à une seule capacité ignore que l’air refroidit bien plus vite que les murs, et suppose une température extérieure constante. La déperdition tirée des compteurs mêle le bâti et les usages : un ménage qui se chauffe peu paraît bien isolé. Seule la durée est chiffrée, pas la puissance effaçable, et seuls les logements au gaz sont couverts.

## Ce que ça change pour un travail de simulation

La recette se reproduit avec des consommations annuelles à maille fine et des degrés-jours : quelques lignes de code donnent une carte de constantes de temps pour un territoire. Elle rappelle surtout que la flexibilité du chauffage n’est pas une constante : elle est la plus faible quand le réseau en a le plus besoin, pendant les vagues de froid. Un essai de terrain anglais sur 30 logements, publié en 2025 dans Applied Energy, s’en tenait d’ailleurs à des effacements de 30 à 120 minutes, pour une baisse intérieure maximale d’environ 0,8 °C.

> **Pour s'en souvenir.** Une maison est une batterie de 6,5 kWh par degré, qui fuit à 0,21 kW par degré : elle se vide d’autant plus vite qu’il gèle.

> **Prendre du recul.** Préprint sans relecture par les pairs visible. La capacité thermique repose sur une valeur unique par mètre carré, et la déperdition déduite des consommations dépend des comportements. Le parc britannique, peu isolé et chauffé au gaz, ne se transpose pas tel quel à la France.
