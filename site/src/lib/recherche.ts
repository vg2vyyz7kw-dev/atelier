// Recherche dans la bibliothèque, côté téléphone : on filtre une liste de fiches déjà chargée.

export interface Fiche {
  titre: string;
  resume: string;
  theme: string;
  date: string;
  url: string;
}

/** Met en minuscules et retire les accents, pour que « energie » trouve « Énergie ». */
export function normalise(texte: string): string {
  return texte
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
}

/**
 * Les fiches qui contiennent tous les mots de la demande, dans le titre ou le résumé.
 * Une demande vide ne renvoie rien : on n'affiche des résultats que si l'on cherche quelque chose.
 */
export function filtre(fiches: readonly Fiche[], demande: string, maximum = 30): Fiche[] {
  const mots = normalise(demande).split(/\s+/).filter((m) => m.length > 1);
  if (mots.length === 0) return [];
  const resultat: Fiche[] = [];
  for (const fiche of fiches) {
    const texte = normalise(`${fiche.titre} ${fiche.resume}`);
    if (mots.every((m) => texte.includes(m))) {
      resultat.push(fiche);
      if (resultat.length >= maximum) break;
    }
  }
  return resultat;
}
