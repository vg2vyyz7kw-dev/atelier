---
titre: "Partitionnement : ranger les fichiers par dossier pour ne pas tout lire"
date: "2026-12-28"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Partitionner, c’est ranger les données en dossiers selon une colonne souvent filtrée, pour que le moteur saute tout ce que la requête ne demande pas."
question: "Pourquoi une requête sur janvier 2026 est-elle rapide sur des mesures partitionnées par année et par mois ?"
reponse: "Le filtre porte sur les clés de partition : le moteur ne lit que le dossier annee=2026/mois=1 et ignore tous les autres fichiers."
sources: [{"titre": "Documentation DuckDB, Hive Partitioning", "url": "https://duckdb.org/docs/1.4/data/partitioning/hive_partitioning.html"}]
---

Partitionner une table, c’est la découper en fichiers rangés dans des dossiers nommés d’après la valeur d’une colonne. La convention la plus répandue, dite Hive, écrit clé=valeur dans le chemin : mesures/annee=2026/mois=1/fichier.parquet. Quand une requête filtre sur cette colonne, le moteur écarte les dossiers inutiles avant d’ouvrir le moindre fichier.

Exemple : dix ans de courbes de charge au pas de dix minutes pour un parc de bâtiments. Rangées par année et par mois, elles occupent 120 dossiers. Pour le bilan de janvier 2026, le filtre annee = 2026 AND mois = 1 n’en lit qu’un. Avec DuckDB, l’écriture tient en une ligne : COPY mesures TO 'mesures' (FORMAT parquet, PARTITION_BY (annee, mois)).

C’est le complément du format Parquet : Parquet évite de lire les colonnes inutiles, le partitionnement évite de lire les fichiers inutiles.

> **Pour s'en souvenir.** Des archives rangées par année et par mois : pour janvier 2026, tu ouvres un seul classeur, pas toute l’armoire.

> **Prendre du recul.** Le gain n’existe que si les requêtes filtrent sur la clé choisie. Partitionner trop fin, par compteur ou par jour, crée des milliers de petits fichiers, plus lents à lister qu’à lire. Choisis la clé d’après les questions réellement posées, le plus souvent le temps, et garde peu de valeurs distinctes.
