---
titre: "Précision et rappel : un détecteur a deux façons de se tromper"
date: "2026-12-30"
rubrique: "esprit-critique"
theme: "esprit"
genre: "Esprit critique"
a_retenir: "Un détecteur se juge sur deux chiffres : la précision (quand il alerte, a-t-il raison ?) et le rappel (combien de vrais cas attrape-t-il ?)."
chiffre: "Précision 0,831 ; rappel 0,774 (étude du 16 déc. 2026)"
question: "Quelle différence entre la précision et le rappel d’un détecteur ?"
reponse: "La précision est la part des alertes qui sont justes. Le rappel est la part des vrais cas qui ont été détectés. On peut améliorer l’un en dégradant l’autre."
sources: [{"titre": "Williams et al., ACP, 16 décembre 2026", "url": "https://acp.copernicus.org/articles/26/17931/2026/"}, {"titre": "Karmactive", "url": "https://www.karmactive.com/aviation-contrail-predictor-model-exeter-humidity-study/"}]
---

« Fiable à 80 % » ne veut rien dire tant qu’on ne sait pas de quoi on parle. Un détecteur peut se tromper de deux façons : sonner pour rien (fausse alerte) ou se taire à tort (cas manqué). Deux mesures les séparent.

La précision répond à : quand il sonne, a-t-il raison ? Le rappel répond à : parmi les vrais cas, combien en attrape-t-il ? L’étude sur les traînées d’avion publiée le 16 décembre donne les deux. Précision 0,831 : sur 100 traînées annoncées, 83 existent. Rappel 0,774 : sur 100 traînées réelles, 77 étaient annoncées, 23 ont échappé au modèle. Le score F1, 0,801, est une moyenne des deux qui pénalise le plus faible.

On peut toujours gonfler l’un en sacrifiant l’autre. Un détecteur qui sonne tout le temps a un rappel parfait et une précision nulle. Devant un test, une alarme ou une IA, demande donc les deux chiffres, et lequel des deux types d’erreur coûte le plus cher.

> **Pour s'en souvenir.** Le filet de pêche : mailles larges, il ne prend que du poisson mais en laisse filer ; mailles fines, il prend tout, algues comprises.

> **Prendre du recul.** Ces scores dépendent du seuil choisi et des données de test : ils ne se transposent pas tels quels à une autre région ou une autre saison. Le bon compromis dépend du coût des erreurs : pour un dépistage, manquer un cas est grave ; pour un filtre antispam, c’est la fausse alerte qui gêne.
