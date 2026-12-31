---
titre: "Horodatage : stocker en UTC, afficher en heure locale"
date: "2026-12-31"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Stocke les mesures en UTC et convertis en heure locale au dernier moment : les jours n’ont pas tous 24 heures."
chiffre: "Europe/Paris : 23 h le 28 mars 2027, 25 h le 31 octobre"
question: "Combien de points de 30 minutes compte le jour du passage à l’heure d’hiver ?"
reponse: "50, car la journée dure 25 heures."
sources: [{"titre": "Documentation pandas, tz_localize", "url": "https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.tz_localize.html"}, {"titre": "Documentation Python, zoneinfo", "url": "https://docs.python.org/3.15/library/zoneinfo.html"}]
---

Une heure locale ne désigne pas toujours un instant unique. À l’automne, 2 h 30 sonne deux fois ; au printemps, elle n’existe pas. Une courbe de charge au pas de 30 minutes compte alors 50 ou 46 points au lieu de 48.

La parade : stocker l’instant en UTC, qui ne change jamais d’heure, et convertir en Europe/Paris pour l’affichage et les totaux journaliers. En Python, zoneinfo gère les bascules ; dans pandas, tz_localize demande quoi faire des heures ambiguës ou inexistantes.

> **Pour s'en souvenir.** L’UTC est le compteur kilométrique, l’heure locale le panneau au bord de la route : le premier ne recule jamais.

> **Prendre du recul.** Vérifie d’abord ce que livre la source : heure locale, UTC ou décalage explicite, et si l’horodatage marque le début ou la fin du pas. Pour un profil d’occupation, c’est l’heure locale qui compte.
