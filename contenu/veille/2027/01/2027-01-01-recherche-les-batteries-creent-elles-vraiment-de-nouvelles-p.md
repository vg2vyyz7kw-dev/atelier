---
titre: "Recherche : les batteries créent-elles vraiment de nouvelles pointes ?"
date: "2027-01-01"
rubrique: "metier"
theme: "energie"
genre: "Note complète"
a_retenir: "Faire réagir le prix au pilotage des batteries change la pointe simulée de +83 % à −6 % ; la concentration locale reste le point faible."
question: "Pourquoi une simulation à prix exogène exagère-t-elle la pointe créée par les batteries ?"
reponse: "Toutes chargent sur les mêmes heures bon marché, alors qu'en réalité leur charge ferait monter le prix et les disperserait."
sources: [{"titre": "Hirth, arXiv 2609.35111, 23 novembre 2026", "url": "https://arxiv.org/pdf/2609.35111"}, {"titre": "Résumé arXiv (en anglais, traduit)", "url": "https://arxiv.org/abs/2609.35111"}]
---

## La référence

Lion Hirth (Hertie School et Neon, Berlin), « The overlooked price feedback: Why simulations overstate distribution grid peaks from home batteries under real-time pricing », prépublication arXiv 2609.35111, version du 23 novembre 2026. Un seul auteur, pas de revue indiquée.

## La question

Quand beaucoup de batteries domestiques suivent le même prix horaire, elles chargent ensemble et peuvent créer une pointe sur le réseau local. Beaucoup de simulations le montrent. Mais elles prennent le prix de gros comme une donnée, alors qu'une charge massive le fait monter et réduit l'intérêt de charger à ce moment.

## La méthode

Revue de 19 études (18 simulations, une expérimentation), dont aucune ne rend le prix dépendant des batteries. Puis simulation de 100 maisons allemandes, au pas horaire sur 2025, avec les variantes suivantes :

- la moitié avec 8 kWc de photovoltaïque ;
- batteries de 8 kWh et 4 kW, rendement aller-retour de 90 %, pilotage à prévision parfaite ;
- taux d'équipement de 0 à 50 % ;
- prix exogène, ou prix de gros fonction de la demande nette, calée sur le marché allemand ;
- sensibilités : taille des batteries, concentration locale, courbe de prix, profils mesurés, véhicules électriques.

## Les résultats

- Pointe de soutirage avec la moitié des foyers équipés : +83 % à prix fixe, −6 % quand le prix réagit.
- Les nouvelles pointes apparaissent à prix fixe dès 15 à 20 % d'équipement.
- Les heures de synchronisation totale passent de 169 à 7.
- Véhicules électriques à 50 % : +324 % à prix fixe, +24 % avec rétroaction.

## La contrepartie

La rétroaction n'est pas une garantie. Avec des batteries doublées (16 kWh, 8 kW), la pointe monte de 12 % même quand le prix réagit. Quand les batteries se concentrent dans certains quartiers, elle peut atteindre +24 %, car le prix national ne voit pas la congestion locale. Avec des profils mesurés au lieu de profils synthétiques, un jeu de données donne +23 %. Les limites : prévision parfaite, prix en forme réduite, un seul pays et une seule année.

## La conclusion de l'auteur

Les études à prix fixe surestiment les pointes locales et pourraient conduire à surdimensionner les réseaux. La tarification dynamique réduit le besoin d'instruments dédiés, sans le supprimer là où les équipements se regroupent.

## Pour un modélisateur

1. Dès qu'un modèle simule des flexibilités nombreuses, préciser si le prix est exogène. Pour un petit quartier, l'hypothèse tient à l'échelle du marché, mais seulement si le reste du pays ne fait pas la même chose.

2. Tester la concentration : une moyenne nationale ne dit rien du transformateur où un lotissement s'équipe d'un coup.

3. Comparer profils synthétiques et profils mesurés : le signe du résultat peut changer.

> **Prendre du recul.** Résultat d'un auteur seul, non encore évalué par des pairs : une hypothèse solide à tester, pas une règle de dimensionnement.
