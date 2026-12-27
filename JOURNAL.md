# Journal

Les changements, du plus récent au plus ancien. Chaque entrée dit ce qui change, pourquoi,
et quel fichier lire pour comprendre.

## 27 décembre 2026 : premier squelette

**Ce qui change**

- Nouveau dépôt. Le site est un projet Astro en TypeScript strict, avec Preact pour les parties interactives.
- La veille devient un ensemble de notes Markdown dans `contenu/veille/`. Les 45 articles existants ont été convertis.
- Une page d'essai (`/essai/`) dit ce que le téléphone accepte : JavaScript de base, mémoire, modules, composant interactif.
- L'ancienne appli est archivée telle quelle dans `ancien/`.

**Pourquoi**

- L'ancienne appli était un seul fichier de 450 Ko fabriqué par une trentaine de retouches empilées, sans sources dans un dépôt.
- Astro livre les articles en HTML simple, lisible sans JavaScript : un bon choix pour un téléphone ancien.
- Un schéma vérifie chaque note à la construction : une note mal formée ne peut pas arriver en ligne.
- Preact s'écrit comme React et pèse dix fois moins.

**À lire pour comprendre**

- `site/src/content.config.ts` : le schéma des notes. C'est le contrat entre ceux qui écrivent la veille et le site.
- `site/src/pages/veille/[...id].astro` : comment un fichier Markdown devient une page.
- `site/src/components/Compteur.tsx` : le plus petit composant Preact possible.
- `site/src/pages/essai.astro` : trois façons d'exécuter du JavaScript dans une page Astro, de la plus ancienne à la plus moderne.
- `site/scripts/verifie-syntaxe.mjs` : comment on contrôle que le code livré reste lisible par un vieux Safari.
- `pipeline/convertit_ancien.py` et son essai : la conversion des anciens fichiers en Markdown.

**Limites connues**

- Rien n'a encore été vérifié sur un vrai iPhone : c'est le rôle de la page d'essai.
- Le contrôle de compatibilité regarde la syntaxe. Deux fonctions récentes sont utilisées par les outils
  (`Object.fromEntries`, `queueMicrotask`) : elles demandent iOS 12.2 au minimum.
- Le dépôt est privé, donc pas encore de mise en ligne automatique depuis ce dépôt.
