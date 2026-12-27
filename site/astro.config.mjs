// Configuration du site.
// BASE_PATH permet de servir le même site à des adresses différentes
// (GitHub Pages, Raspberry Pi) sans toucher au code.
import { defineConfig } from 'astro/config';
import preact from '@astrojs/preact';

const base = process.env.BASE_PATH ?? '/atelier/';

export default defineConfig({
  site: process.env.SITE_URL ?? 'https://vg2vyyz7kw-dev.github.io',
  base,
  trailingSlash: 'always',
  integrations: [preact()],
  // Pas de dossier commençant par « _ » : certains hébergeurs statiques les ignorent.
  build: { assets: 'fichiers' },
  vite: {
    build: {
      // Le téléphone de référence est en iOS 17 (mesuré avec la page d'essai le 27 décembre 2026).
      // On vise Safari 15 pour garder de la marge avec d'autres appareils.
      target: ['safari15'],
      cssTarget: ['safari15'],
    },
  },
});
