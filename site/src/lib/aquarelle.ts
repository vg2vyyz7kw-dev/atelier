// Taches d'aquarelle : de petits dessins SVG passés dans un filtre qui déforme et grène les bords.
// Reprise fidèle de l'habillage de l'appli d'origine. Tout est calculé à la construction du site
// et livré sous forme d'images intégrées au CSS : le téléphone n'a rien à calculer.

interface Options {
  largeur: number;
  hauteur: number;
  /** Graine du bruit : deux graines différentes donnent deux taches différentes. */
  graine: number;
  /** Force de la déformation des bords. */
  force: number;
  /** Finesse du grain : petit = grandes ondulations, grand = bords très découpés. */
  grain: number;
  /** Façon d'étirer l'image dans son cadre. */
  cadrage: 'none' | 'xMidYMid meet';
}

/** Un dessin SVG passé au filtre aquarelle, prêt à servir de `background-image`. */
export function svgAquarelle(corps: string, o: Options): string {
  const svg =
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 ${o.largeur} ${o.hauteur}' preserveAspectRatio='${o.cadrage}'>` +
    `<filter id='w' x='-20%' y='-20%' width='140%' height='140%'>` +
    `<feTurbulence type='fractalNoise' baseFrequency='${o.grain}' numOctaves='4' seed='${o.graine}' result='n'/>` +
    `<feDisplacementMap in='SourceGraphic' in2='n' scale='${o.force}' result='d'/>` +
    `<feGaussianBlur in='d' stdDeviation='.9' result='b'/>` +
    `<feColorMatrix in='n' type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 .12' result='a'/>` +
    `<feComposite in='b' in2='a' operator='in'/></filter>` +
    `<g filter='url(#w)'>${corps}</g></svg>`;
  return `url("data:image/svg+xml,${encodeURIComponent(svg)}")`;
}

/** Une petite tache ronde, pour le fond d'une icône. */
export function tache(couleur: string, graine: number, opacite = 0.8): string {
  return svgAquarelle(`<ellipse cx='50' cy='50' rx='34' ry='31' fill='${couleur}' opacity='${opacite}'/>`, {
    largeur: 100,
    hauteur: 100,
    graine,
    force: 14,
    grain: 0.05,
    cadrage: 'xMidYMid meet',
  });
}

/** Le fond d'une page : deux grandes taches douces, en haut à droite et à gauche. */
export function fond(couleur1: string, couleur2: string, graine: number): string {
  return svgAquarelle(
    `<ellipse cx='300' cy='70' rx='190' ry='110' fill='${couleur1}' opacity='.5'/>` +
      `<ellipse cx='70' cy='160' rx='150' ry='66' fill='${couleur2}' opacity='.42'/>`,
    { largeur: 400, hauteur: 320, graine, force: 26, grain: 0.012, cadrage: 'none' },
  );
}
