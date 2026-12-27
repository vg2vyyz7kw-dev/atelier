// Les rubriques de la veille : nom affiché, couleurs et icône, repris de l'appli d'origine.

export interface Rubrique {
  cle: string;
  nom: string;
  /** Couleur du texte et des filets, sur fond clair puis sur fond sombre. */
  clair: string;
  sombre: string;
  /** Couleur et graine de la tache d'aquarelle derrière l'icône. */
  teinte: string;
  graine: number;
  /** Contenu d'un <svg viewBox="0 0 24 24"> dessiné au trait. */
  icone: string;
}

export const RUBRIQUES_VEILLE: readonly Rubrique[] = [
  { cle: 'actualite', nom: 'Actualité', clair: '#3f6470', sombre: '#7ab8c6', teinte: '#7ab8c6', graine: 3, icone: '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c3 3 3 13 0 16M12 4c-3 3-3 13 0 16"/>' },
  { cle: 'grand-format', nom: 'Grand format', clair: '#33557a', sombre: '#a3c4e6', teinte: '#8fb0d0', graine: 31, icone: '<path d="M6 3.5h9l3 3V20.5H6zM15 3.5v3h3M9 11h6M9 14h6M9 17h3.5"/>' },
  { cle: 'metier', nom: 'Métier', clair: '#8a6414', sombre: '#e0b352', teinte: '#e0b352', graine: 8, icone: '<path d="M5 20V8l6-4v16M11 20V10h8v10M3 20h18M14 13h2M14 16h2M7.5 11v2M7.5 15v2"/>' },
  { cle: 'zoom-metier', nom: 'Zoom métier', clair: '#7a4a22', sombre: '#e6b48c', teinte: '#d6a57c', graine: 33, icone: '<circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="2.6"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/>' },
  { cle: 'effet-waw', nom: 'Effet waw', clair: '#95396a', sombre: '#ecaacb', teinte: '#e0a3c2', graine: 35, icone: '<path d="M11 4l1.900 5.600L18.500 11.500l-5.600 1.900L11 19l-1.900-5.600L3.500 11.500l5.600-1.900zM18.500 3.500V7M16.750 5.250h3.500"/>' },
  { cle: 'culture', nom: 'Culture générale', clair: '#4a6a43', sombre: '#93bd8a', teinte: '#a9c3a0', graine: 12, icone: '<path d="M12 6c-2-1.500-5-2-8-1.500v13c3-.500 6 0 8 1.500 2-1.500 5-2 8-1.500v-13c-3-.500-6 0-8 1.500zM12 6v13"/>' },
  { cle: 'esprit-critique', nom: 'Esprit critique', clair: '#b23a22', sombre: '#ee8268', teinte: '#d98a72', graine: 6, icone: '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5M8.800 9a1.900 1.900 0 1 1 2.600 1.800c-.600.300-.900.700-.900 1.400M10.500 14v.1"/>' },
  { cle: 'data', nom: 'Data et logiciel', clair: '#2b2a26', sombre: '#cfd6d2', teinte: '#b9b2a2', graine: 20, icone: '<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v6c0 1.400 3.100 2.600 7 2.600s7-1.200 7-2.600V6M5 12v6c0 1.400 3.100 2.600 7 2.600s7-1.200 7-2.600v-6"/>' },
  { cle: 'langue', nom: 'Langue', clair: '#524c8f', sombre: '#bdb8f0', teinte: '#b3aee0', graine: 37, icone: '<path d="M4 5h16v11h-8.500L7 19.500V16H4z"/><path d="M8 9.500h8M8 12.500h5"/>' },
  { cle: 'idees', nom: 'Idées', clair: '#1f6a5e', sombre: '#8ad4c5', teinte: '#8fcabd', graine: 39, icone: '<path d="M9.500 17.500h5M10.500 20.500h3M12 3.500a6 6 0 0 0-3.600 10.800c.7.600 1.100 1.300 1.100 2.200h5c0-.900.400-1.600 1.100-2.200A6 6 0 0 0 12 3.500z"/>' },
];

/** La rubrique correspondant à une clé, ou « Actualité » si la clé est inconnue. */
export function rubriqueDe(cle: string): Rubrique {
  return RUBRIQUES_VEILLE.find((r) => r.cle === cle) ?? (RUBRIQUES_VEILLE[0] as Rubrique);
}
