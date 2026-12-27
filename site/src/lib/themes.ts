// Les étagères de la bibliothèque : une par thème du schéma des notes.
// L'icône est le contenu d'un <svg viewBox="0 0 24 24"> dessiné au trait.

export interface Theme {
  cle: string;
  nom: string;
  couleur: string;
  icone: string;
}

export const THEMES_BIBLIOTHEQUE: readonly Theme[] = [
  { cle: 'energie', nom: 'Énergie et climat', couleur: '#e0b352', icone: '<path d="M13 3L5.5 13.5H11L10 21l8.5-10.5H13z"/>' },
  { cle: 'batiment', nom: 'Bâtiment et ville', couleur: '#d6a57c', icone: '<path d="M5 20V8l6-4v16M11 20V10h8v10M3 20h18M14 13h2M14 16h2M7.5 11v2M7.5 15v2"/>' },
  { cle: 'nature', nom: 'Nature', couleur: '#a9c3a0', icone: '<path d="M12 3l4.5 6.5H14l4 6H6l4-6H7.5zM12 15.5V21"/>' },
  { cle: 'histoire', nom: 'Histoire et art', couleur: '#c9a48a', icone: '<path d="M3.5 9.5L12 4l8.5 5.5M6 9.5V18M10 9.5V18M14 9.5V18M18 9.5V18M3.5 20.5h17"/>' },
  { cle: 'politique', nom: 'Politique et économie', couleur: '#b3aee0', icone: '<path d="M12 4v16M7.5 20h9M5 7.5h14M5 7.5L2.5 14a2.6 2.6 0 0 0 5 0zM19 7.5L16.5 14a2.6 2.6 0 0 0 5 0z"/>' },
  { cle: 'monde', nom: 'Monde', couleur: '#7ab8c6', icone: '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c3 3 3 13 0 16M12 4c-3 3-3 13 0 16"/>' },
  { cle: 'sciences', nom: 'Sciences et techniques', couleur: '#8fb0d0', icone: '<path d="M9 3.5h6M10 3.5v6L5 18a2 2 0 0 0 1.800 3h10.400A2 2 0 0 0 19 18l-5-8.500v-6M7.5 15.5h9"/>' },
  { cle: 'corps', nom: 'Corps et santé', couleur: '#e0a3a3', icone: '<path d="M12 20s-7.500-4.500-7.500-10.500a4 4 0 0 1 7.500-2 4 4 0 0 1 7.500 2C19.500 15.500 12 20 12 20zM6.500 12h3l1.500-2.500 2 4.500 1.500-2h3"/>' },
  { cle: 'data', nom: 'Data et logiciel', couleur: '#b9b2a2', icone: '<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v6c0 1.400 3.100 2.600 7 2.600s7-1.200 7-2.600V6M5 12v6c0 1.400 3.100 2.600 7 2.600s7-1.200 7-2.600v-6"/>' },
  { cle: 'esprit', nom: 'Esprit critique et idées', couleur: '#d98a72', icone: '<path d="M9.500 17.500h5M10.500 20.500h3M12 3.500a6 6 0 0 0-3.600 10.800c.7.600 1.100 1.300 1.100 2.200h5c0-.900.400-1.600 1.100-2.200A6 6 0 0 0 12 3.500z"/>' },
  { cle: 'langue', nom: 'Langue', couleur: '#c3a3c7', icone: '<path d="M4 5h16v11h-8.500L7 19.500V16H4z"/><path d="M8 9.500h8M8 12.500h5"/>' },
  { cle: 'culture', nom: 'Culture générale', couleur: '#8fcabd', icone: '<path d="M12 6c-2-1.500-5-2-8-1.500v13c3-.500 6 0 8 1.500 2-1.500 5-2 8-1.500v-13c-3-.500-6 0-8 1.500zM12 6v13"/>' },
];

/** Le thème correspondant à une clé, ou « Culture générale » si la clé est inconnue. */
export function themeDe(cle: string): Theme {
  const trouve = THEMES_BIBLIOTHEQUE.find((t) => t.cle === cle);
  // Le dernier élément existe toujours : la liste ci-dessus n'est pas vide.
  return trouve ?? (THEMES_BIBLIOTHEQUE[THEMES_BIBLIOTHEQUE.length - 1] as Theme);
}

/** Range des éléments par thème, en gardant leur ordre d'arrivée dans chaque thème. */
export function parTheme<T extends { theme: string }>(elements: readonly T[]): Map<string, T[]> {
  const rayons = new Map<string, T[]>();
  for (const e of elements) {
    const rayon = rayons.get(e.theme);
    if (rayon) rayon.push(e);
    else rayons.set(e.theme, [e]);
  }
  return rayons;
}
