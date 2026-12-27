// Adresses des images hébergées sur Wikimedia Commons, à partir du nom exact du fichier.

function nomDansAdresse(fichier: string): string {
  return encodeURIComponent(fichier.trim().replace(/ /g, '_'));
}

/** Adresse de l'image redimensionnée à la largeur demandée (Commons redirige vers la bonne vignette). */
export function imageCommons(fichier: string, largeur: number): string {
  return `https://commons.wikimedia.org/wiki/Special:FilePath/${nomDansAdresse(fichier)}?width=${largeur}`;
}

/** Page du fichier sur Commons : auteur, licence et image en pleine taille. */
export function pageCommons(fichier: string): string {
  return `https://commons.wikimedia.org/wiki/File:${nomDansAdresse(fichier)}`;
}
