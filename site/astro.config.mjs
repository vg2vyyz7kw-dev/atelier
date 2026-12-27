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
      // Le téléphone de référence est un iPhone X dont la version d'iOS n'est pas connue :
      // on vise large tant que la page d'essai n'a pas dit ce qu'il accepte.
      target: ['safari11'],
      cssTarget: ['safari11'],
    },
  },
});
