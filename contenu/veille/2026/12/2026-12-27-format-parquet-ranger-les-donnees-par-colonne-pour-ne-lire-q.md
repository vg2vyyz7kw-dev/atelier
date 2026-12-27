---
titre: "Format Parquet : ranger les données par colonne pour ne lire que l’utile"
date: "2026-12-27"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Parquet stocke les données par colonne, avec un sommaire en fin de fichier : une requête ne lit que les colonnes dont elle a besoin."
chiffre: "52 560 mesures par an et par capteur au pas de 10 min"
question: "Pourquoi une moyenne sur une seule colonne est-elle plus rapide en Parquet qu’en CSV ?"
reponse: "Parce que Parquet stocke chaque colonne à part et indique sa position dans les métadonnées : le lecteur ne charge que la colonne utile, pas toutes les lignes."
sources: [{"titre": "Apache Parquet, documentation officielle", "url": "https://parquet.apache.org/docs/concepts/"}]
---

Un fichier CSV range les données ligne par ligne : pour lire une seule colonne, il faut parcourir tout le fichier. Parquet fait l’inverse. Le fichier est découpé en groupes de lignes, et dans chaque groupe les valeurs sont stockées colonne par colonne, en blocs contigus eux-mêmes divisés en pages, l’unité de compression. Les métadonnées, écrites à la fin du fichier, indiquent où commence chaque bloc.

Un lecteur commence donc par ces métadonnées, puis va chercher uniquement les colonnes demandées.

Exemple : un bâtiment instrumenté avec douze colonnes par relevé (horodatage, compteur, puissance, températures, humidité, CO2...) au pas de 10 minutes, soit 52 560 lignes par an et par capteur. Pour la puissance moyenne mensuelle, deux colonnes suffisent : l’horodatage et la puissance. En Parquet, les dix autres ne sont jamais lues.

> **Pour s'en souvenir.** Un classeur à intercalaires : pour les températures, on ouvre le seul intercalaire « température », pas tous les relevés.

> **Prendre du recul.** Parquet n’est pas fait pour tout. Il ne se lit pas dans un éditeur de texte, se modifie mal ligne par ligne et n’apporte presque rien sur un petit fichier. Pour un export de simulation qu’on ouvre une fois dans un tableur, le CSV reste raisonnable. La question à se poser : lit-on souvent peu de colonnes sur beaucoup de lignes ?
