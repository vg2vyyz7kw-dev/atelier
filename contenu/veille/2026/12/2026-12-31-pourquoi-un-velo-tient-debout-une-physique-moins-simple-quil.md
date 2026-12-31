---
titre: "Pourquoi un vélo tient debout : une physique moins simple qu’il n’y paraît"
date: "2026-12-31"
rubrique: "grand-format"
theme: "sciences"
genre: "Techniques"
a_retenir: "Un vélo tient parce qu’il braque vers sa chute ; ni le gyroscope ni la chasse ne sont indispensables, plusieurs effets se combinent."
chiffre: "4,3 à 6 m/s : plage d’autostabilité du vélo de référence"
question: "Que fait un vélo autostable quand il commence à pencher à droite ?"
reponse: "Son guidon tourne à droite : les roues repassent sous le centre de gravité et le vélo se redresse. Gyroscope et chasse aident, sans être nécessaires."
sources: [{"titre": "Kooijman et al., Science, avril 2011", "url": "https://gwern.net/doc/technology/2011-koojiman.pdf"}, {"titre": "Meijaard et al. : équations de référence du vélo (2007)", "url": "https://eklausmeier.lima-city.de/pdf/meijaard2007.pdf"}, {"titre": "Université Cornell : pourquoi un vélo tient seul (2011)", "url": "https://news.cornell.edu/node/270218"}, {"titre": "Nature (via Scientific American) : un siècle d’énigme (2016)", "url": "https://www.scientificamerican.com/article/the-bicycle-problem-that-nearly-broke-mathematics/."}, {"titre": "J. Moore, TU Delft : comment le cycliste s’équilibre", "url": "https://moorepants.github.io/dissertation/delftbicycle.html"}, {"titre": "ONISR : l’accidentalité routière en 2025", "url": "https://www.onisr.securite-routiere.gouv.fr/sites/default/files/2026-06/Accidentalit%C3%A9_Routi%C3%A8re_2025_v7.pdf"}, {"titre": "IATSS Research : essai d’une direction assistée (2026)", "url": "https://www.sciencedirect.com/science/article/pii/S0386111226000026"}]
---

## De quoi parle-t-on

Posez un vélo à l’arrêt et lâchez-le : il tombe. Poussez-le sans personne dessus, assez vite, sur un terrain plat : il continue droit, encaisse une petite bourrade et se redresse tout seul avant de s’écrouler une fois ralenti. Cette faculté s’appelle l’autostabilité. Elle ne doit pas être confondue avec l’équilibre du cycliste, qui ajoute ses propres corrections, mais elle en est le socle mécanique.

La question paraît scolaire. On répond volontiers que les roues en rotation font gyroscope, comme une toupie, ou que la roue avant suit la direction comme une roulette de caddie. Les deux mécanismes existent. Aucun ne suffit à expliquer le phénomène, et aucun n’est indispensable : c’est ce qu’une équipe néerlandaise et américaine a montré en 2011 dans la revue Science, en construisant une machine dépourvue des deux.

## Comment ça marche

Un vélo qui roule est un pendule inversé : sa masse est placée haut, au-dessus d’une ligne très étroite qui relie les deux points de contact des pneus. Dès qu’il penche, la pesanteur accentue la chute. La parade est la même que pour un balai tenu en équilibre sur la main : on déplace l’appui sous la masse. Sur un vélo, il suffit de tourner le guidon du côté où l’on tombe. La trajectoire s’incurve, les roues viennent se replacer sous le centre de gravité et la machine se relève. Le physicien écossais Rankine décrivait déjà ce principe en 1869, et le baron von Drais avait montré vers 1818, avec sa draisienne, qu’on s’équilibre en braquant.

La vraie énigme est donc celle-ci : quand il n’y a personne, qu’est-ce qui fait tourner le guidon du bon côté ? Trois ingrédients peuvent y contribuer.

- Le premier est la chasse. Prolongez par la pensée l’axe de la direction jusqu’au sol : sur un vélo ordinaire, le pneu avant touche la route un peu en arrière de ce point. Quand le cadre penche, les forces au sol poussent alors la roue à braquer vers l’intérieur de la chute.
- Le deuxième est l’effet gyroscopique. Une roue en rotation que l’on incline tend à pivoter autour d’un autre axe : en penchant à droite, la roue avant est entraînée à tourner à droite.
- Le troisième est la répartition des masses. La fourche, le guidon et ce qu’ils portent forment un ensemble articulé, dont le centre de gravité peut tomber plus ou moins vite que celui du cadre et, ce faisant, braquer de lui-même.

L’histoire de ces explications est longue. En 1897, le mathématicien français Emmanuel Carvallo, puis l’étudiant de Cambridge Francis Whipple, dont le travail paraît en 1899, mettent le vélo en équations et montrent que certaines bicyclettes peuvent tenir seules dans une plage de vitesse donnée. Carlo Bourlet étudie le même problème et reçoit pour ses travaux un prix de l’Académie des sciences. En 1910, Felix Klein et Arnold Sommerfeld, deux grands noms, concluent que le gyroscope est nécessaire. En 1970, le Britannique David Jones publie dans Physics Today le récit de sa quête d’un vélo impossible à conduire : il annule l’effet gyroscopique avec une seconde roue tournant à l’envers, et son engin reste utilisable, à peine, sans les mains. En plaçant au contraire le contact du pneu devant l’axe de direction, il obtient une machine impossible à mener mains lâchées. Il en déduit que la chasse est la clé. Cette conclusion a longtemps fait autorité.

Jim Papadopoulos, ingénieur passé par l’université Cornell, reprend ensuite les équations avec le mécanicien Andy Ruina, puis, à partir du début des années 2000, avec les Néerlandais Arend Schwab et Jaap Meijaard. En 2007, ils publient un jeu d’équations de référence, vérifié par plusieurs méthodes. Quatre ans plus tard, avec Jodi Kooijman, ils annoncent qu’ils peuvent obtenir l’autostabilité sans gyroscope et sans chasse. Leur prototype ressemble à une trottinette pliante : de très petites roues, chacune doublée d’un disque contrarotatif, et une chasse légèrement négative, d’environ 4 millimètres. Au-dessus de quelque 8 kilomètres par heure, frappé sur le côté, il revient à la verticale.

Son secret tient à une petite masse placée à l’avant, en avant de l’axe de direction et plus bas que la masse arrière. Comme un crayon tombe plus vite qu’un manche à balai, l’avant bascule plus vite que l’arrière ; les deux étant articulés, cette différence braque la roue vers la chute. Les auteurs préviennent toutefois que ce raisonnement imagé n’est pas une règle générale : la stabilité résulte d’une interaction entre la chasse, la rotation des roues, les masses et la géométrie, qu’aucune formule simple ne résume.

## Les chiffres

Le modèle classique d’un vélo sans cycliste compte environ 25 paramètres : empattement, inclinaison de la direction, chasse, masses, positions des centres de gravité, inerties des roues. Pour le vélo de référence défini en 2007, l’autostabilité n’apparaît qu’entre 4,3 et 6,0 mètres par seconde, soit à peu près de 15 à 22 kilomètres par heure.

Juste en dessous, il oscille de gauche à droite avec une amplitude croissante. Au-dessus, il devient très légèrement instable sur un autre mode : il se couche lentement en spirale, si lentement qu’un cycliste corrige sans s’en apercevoir. Ces valeurs ne valent que pour ce vélo-là, avec ses dimensions, et pour un modèle qui néglige la souplesse du cadre, le jeu de la direction et le glissement des pneus.

Le cycliste, lui, ne s’en remet pas à l’autostabilité. Les mesures de Jason Moore, menées à Delft sur un vélo instrumenté, montrent qu’on s’équilibre surtout avec le guidon, bien peu avec le buste. En ville, le braquage reste de l’ordre de 3 degrés, et peut atteindre 15 degrés à basse vitesse avant un virage. En passant de 20 à 5 kilomètres par heure, l’amplitude moyenne des coups de guidon est multipliée par plus de six, et les genoux se mettent à battre latéralement. L’auteur précise que son échantillon était minuscule, deux cyclistes sur tapis roulant.

## Ce que ça change

La première conséquence est contre-intuitive : pour tourner à gauche, on braque d’abord brièvement à droite. Ce contre-braquage fait pencher le vélo à gauche, après quoi le guidon revient dans le sens du virage. La plupart des cyclistes le font sans le savoir. L’automaticien Karl Åström et ses collègues y voient une réponse « inversée », bien connue en théorie de la commande : le système part d’abord du mauvais côté. Il en découle un piège concret : on ne s’écarte pas d’une bordure toute proche en braquant directement à l’opposé, puisque la roue doit d’abord s’en rapprocher.

La deuxième touche à la sécurité, donc aux politiques de mobilité. En France métropolitaine, 235 cyclistes ont été tués en 2025 selon l’Observatoire national interministériel de la sécurité routière, soit 26 % de plus qu’en 2019, et environ 2 800 ont été gravement blessés. Parmi les tués, 41 % ont eu leur accident sans aucun tiers impliqué. La stabilité n’explique pas à elle seule ces chutes, dues aussi à des obstacles ou à des malaises, et ces nombres bruts ne disent rien du risque par kilomètre, puisque la pratique évolue. Ils montrent en revanche que perdre le contrôle de sa machine est un sujet en soi. L’âge compte beaucoup : en 2024, 71 % des cyclistes tués avaient 55 ans ou plus.

La troisième est industrielle. Si la stabilité ne tient pas à une recette unique, des géométries jamais essayées pourraient convenir : vélos cargos, vélos pliants à petites roues, engins pour personnes âgées. Les chercheurs de Cornell estimaient en 2011 que des formes meilleures que les actuelles restaient peut-être à découvrir. L’enjeu dépasse la mécanique, car le vélo est l’un des moyens de transport les plus sobres en énergie, et le risque de chute pèse particulièrement sur les plus âgés. Le marché, lui, ne suit pas une ligne droite : d’après l’Union sport et cycle, reprise par Cleanrider, 1,84 million de vélos neufs ont été vendus en France en 2025, dont 507 000 à assistance électrique, en baisse pour la quatrième année consécutive au total, tandis que l’occasion et la réparation progressaient.

## Le débat

Sur la physique, la controverse sur la nécessité du gyroscope et de la chasse est tranchée : les équations et l’expérience concordent. Jones n’avait pas tort de souligner l’importance de la chasse, qui pèse lourd sur les vélos usuels ; il avait tort d’en faire la condition. Les auteurs de 2011 insistent sur ce point : « non nécessaire » ne veut pas dire « sans importance ». Presque tout vélo autostable peut être rendu instable en déréglant un seul de ces paramètres.

Ce qui reste ouvert est la relation entre stabilité et agrément de conduite. Un vélo très autostable est-il plus sûr, ou seulement plus paresseux à manœuvrer ? L’autostabilité se calcule, tandis que la « maniabilité » dépend d’un pilote qui apprend, anticipe et regarde la route. Les fabricants ont longtemps réglé leurs géométries par essais successifs, et Papadopoulos regrettait en 2016, dans la revue Nature, que les cadres aient si peu évolué.

Le débat public porte ailleurs, sur les moyens de réduire les victimes. Le comité des experts du Conseil national de la sécurité routière, dans un rapport consacré au vélo, place parmi ses priorités le casque obligatoire, au nom de son efficacité établie en cas de choc à la tête. La Fédération française des usagers de la bicyclette s’y oppose pour les adultes : le casque protège après la chute mais ne l’évite pas, une obligation pourrait décourager les trajets courts et le vélo en libre-service, et la priorité doit aller aux aménagements et à la modération de la vitesse. Les partisans de l’obligation répondent qu’elle généraliserait vite une protection utile quelle que soit la cause du choc. Les deux positions ne s’excluent pas sur le fond, mais elles ne classent pas les urgences de la même façon.

## Et demain ?

À Delft, les chercheurs testent une direction assistée : des capteurs détectent l’inclinaison et un petit moteur, logé dans le guidon, donne de brèves impulsions de braquage. Le prototype présenté en 2019 avec le fabricant Gazelle visait les vitesses supérieures à 4 kilomètres par heure. Une étude publiée en 2026 dans IATSS Research l’a mis à l’épreuve avec 24 cyclistes dont on secouait le guidon. À 6 kilomètres par heure, l’assistance réduisait nettement la probabilité de chute, presque de moitié en termes de rapport des chances. À 10 kilomètres par heure, la baisse observée n’était pas assez nette pour être statistiquement établie.

Trois signaux seront à suivre : des essais en situation réelle, sur de longues durées et avec des cyclistes âgés ; le prix et la fiabilité d’un tel moteur sur un vélo de série ; la question du comportement des usagers, qui pourraient rouler plus vite ou moins attentivement s’ils se croient retenus. L’autre voie, moins spectaculaire, reste l’infrastructure.

## À raconter

À la fin des années 1970, l’administration américaine finance une moto dirigée par la roue arrière, censée être plus sûre. Karl Åström et ses collègues rapportent le verdict : elle s’est révélée sûre d’une façon inattendue, puisque personne ne parvenait à la conduire. Sa chute était trop rapide pour les réflexes humains. L’ingénieur Richard Klein, à l’université de l’Illinois, a ensuite construit un vélo du même genre pour faire sentir ce problème.

## En une phrase simple

Un vélo qui avance tient debout parce que sa direction tourne du côté où il tombe et ramène les roues sous lui, comme la main qui court sous un balai en équilibre ; plusieurs effets mêlés, et non un seul, font tourner ce guidon.

> **Pour s'en souvenir.** La main qui court sous un balai en équilibre : la roue court sous le cycliste qui tombe.

> **Prendre du recul.** On sait calculer si un vélo sans cycliste est stable. On sait beaucoup moins dire quelle géométrie rend un vélo sûr et agréable pour une personne donnée, qui apprend et corrige sans y penser.
