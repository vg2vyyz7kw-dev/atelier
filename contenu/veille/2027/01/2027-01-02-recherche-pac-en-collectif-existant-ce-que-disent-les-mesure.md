---
titre: "Recherche : PAC en collectif existant, ce que disent les mesures"
date: "2027-01-02"
rubrique: "metier"
theme: "energie"
genre: "Note complète"
a_retenir: "En existant, la température des émetteurs pèse plus que l'âge du bâtiment : SPF mesuré de 3,2 avec radiateurs contre 4,2 avec plancher chauffant."
question: "Qu'est-ce qui distingue le plus les SPF mesurés : l'année de construction ou la température des émetteurs ?"
reponse: "La température des émetteurs : 3,2 avec radiateurs, 4,2 avec plancher chauffant ; pas de lien net avec l'année."
sources: [{"titre": "Lämmle et al., Energy Technology, 2023 (en anglais)", "url": "https://publica-rest.fraunhofer.de/server/api/core/bitstreams/97871825-8a46-4ebc-b545-3c838200678f/content"}]
---

## La référence

M. Lämmle, J. Metz, M. Kropp, J. Wapler, T. Oltersdorf, D. Günther, S. Herkel et C. Bongs (Fraunhofer ISE), « Heat Pump Systems in Existing Multifamily Buildings: A Meta-Analysis of Field Measurement Data Focusing on the Relationship of Temperature and Performance of Heat Pump Systems », revue Energy Technology, 2023, article 2300379. Ce n'est pas une nouveauté, mais l'une des synthèses de mesures les plus directement utiles à la question du jour.

## La question

Les températures de départ élevées des immeubles existants permettent-elles d'y installer des pompes à chaleur performantes, et de quoi dépend la performance mesurée ?

## La méthode

Les données de plusieurs campagnes de l'institut sont recalculées sur une base commune :

- 58 systèmes dans des bâtiments existants, suivis de juillet 2018 à juin 2019, surtout des maisons individuelles et quelques petits collectifs ;
- sources : 45 sur air, 14 sur sol, 4 sur capteurs hybrides photovoltaïques-thermiques (ces derniers mesurés en 2022) ;
- températures moyennes pondérées par la chaleur produite, et quatre périmètres de performance (SPF1 à SPF4) ;
- en complément, la température de départ maximale de 2 502 modèles certifiés.

## Les résultats sur le chauffage (périmètre SPF3)

- Source sol : 4,1 ; source air : 3,3.
- Radiateurs : 3,2 ; mixte : 3,4 ; plancher chauffant : 4,2.
- Maisons individuelles : 3,7 ; collectifs : 3,2.
- Environ 0,1 point de moins par tranche de 10 kWh/m²/an de besoin de chaleur en plus.
- Pas de lien net avec l'année de construction.
- Machines : 48 % atteignent 55 °C de départ, 34 % atteignent 60 °C. Les modèles au propane ont une température maximale médiane de 70 °C, contre 55 °C au R32 (voir la veille du 01/01 sur la F-gas).

## Un cas bivalent

À Karlsruhe, 30 logements et 2 107 m², PAC sur air et sur sol avec chaudière gaz à condensation en appoint : SPF3 de 3,25 sur mars 2022 à février 2023. La PAC couvre environ 77 % de la chaleur dans le corps du texte et 73 % dans la conclusion, écart que l'article n'explique pas. Les émissions estimées baissent d'environ 40 % avec les facteurs de 2020, et d'environ 65 % avec ceux projetés pour 2040.

## La contrepartie et la conclusion

Les auteurs jugent la rénovation par PAC techniquement démontrée en collectif, mais les départs à 60-70 °C restent le principal obstacle et chaque immeuble demande une étude propre. L'échantillon compte peu de collectifs et une seule saison pour la plupart des sites.

## Pour un modélisateur

1. Caler la performance sur la température de départ réelle et la loi d'eau, pas sur l'âge du bâtiment.

2. Déclarer le périmètre de tout SCOP comparé : deux chiffres sur des périmètres différents ne se comparent pas.

3. En bivalent, simuler la couverture au pas horaire et faire une sensibilité sur le facteur carbone de l'électricité.

> **Prendre du recul.** Le point de comparaison avec Rezé est frappant : autour de 3 de performance et des trois quarts de couverture dans les deux cas, sur des immeubles et des pays différents. Deux cas ne font pas une règle.
