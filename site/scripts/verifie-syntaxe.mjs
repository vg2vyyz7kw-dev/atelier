// Vérifie que tout le JavaScript envoyé au téléphone reste lisible par un vieux Safari.
// On relit chaque script produit par la construction avec un analyseur réglé sur une
// version ancienne du langage : s'il bute sur une écriture trop récente, la vérification échoue.
//
// Usage : node scripts/verifie-syntaxe.mjs
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'acorn';

const racine = new URL('../dist/', import.meta.url).pathname;

// Écritures que l'on refuse, avec la première version de Safari qui les comprend.
const INTERDITES = {
  ChainExpression: 'chaînage optionnel « ?. » (Safari 13.1)',
  '??': 'opérateur « ?? » (Safari 13.1)',
  BigInt: 'grands entiers (Safari 14)',
  PrivateIdentifier: 'champs privés « # » (Safari 14.1)',
  StaticBlock: 'blocs static (Safari 16.4)',
};
// Fonctions récentes : simple signalement, car un script peut vérifier leur présence avant de s'en servir.
const A_SURVEILLER = ['globalThis', 'structuredClone', '.replaceAll(', 'Object.fromEntries', '.at(', 'queueMicrotask', 'AbortController', 'IntersectionObserver'];

function fichiers(dossier) {
  return readdirSync(dossier).flatMap((nom) => {
    const chemin = join(dossier, nom);
    return statSync(chemin).isDirectory() ? fichiers(chemin) : [chemin];
  });
}

function parcourt(noeud, trouve) {
  if (!noeud || typeof noeud !== 'object') return;
  if (Array.isArray(noeud)) {
    for (const n of noeud) parcourt(n, trouve);
    return;
  }
  if (typeof noeud.type === 'string') {
    if (INTERDITES[noeud.type]) trouve.add(INTERDITES[noeud.type]);
    if (noeud.type === 'LogicalExpression' && noeud.operator === '??') trouve.add(INTERDITES['??']);
    if (noeud.type === 'Literal' && typeof noeud.bigint === 'string') trouve.add(INTERDITES.BigInt);
  }
  for (const cle of Object.keys(noeud)) {
    if (cle !== 'type') parcourt(noeud[cle], trouve);
  }
}

const signalements = new Map();

function essaie(code, type, ou) {
  for (const nom of A_SURVEILLER) {
    if (code.includes(nom)) signalements.set(nom, ou);
  }
  let arbre;
  try {
    // On lit avec une grammaire récente, puis on cherche nous-mêmes les écritures refusées :
    // « import() » et « import.meta » sont récents dans la norme mais compris depuis Safari 11.1.
    arbre = parse(code, { ecmaVersion: 2022, sourceType: type });
  } catch (erreur) {
    return { ou, quoi: `illisible : ${erreur.message}` };
  }
  const trouve = new Set();
  parcourt(arbre, trouve);
  return trouve.size > 0 ? { ou, quoi: [...trouve].join(', ') } : null;
}

const problemes = [];
let scripts = 0;
for (const chemin of fichiers(racine)) {
  const court = chemin.slice(racine.length);
  if (chemin.endsWith('.js') || chemin.endsWith('.mjs')) {
    scripts += 1;
    const p = essaie(readFileSync(chemin, 'utf8'), 'module', court);
    if (p) problemes.push(p);
  } else if (chemin.endsWith('.html')) {
    const html = readFileSync(chemin, 'utf8');
    const motif = /<script\b([^>]*)>([\s\S]*?)<\/script>/g;
    let m;
    while ((m = motif.exec(html))) {
      const attributs = m[1] ?? '';
      const code = m[2] ?? '';
      if (!code.trim() || /type="application\/(ld\+)?json"/.test(attributs)) continue;
      scripts += 1;
      const p = essaie(code, /type="module"/.test(attributs) ? 'module' : 'script', `${court} (script dans la page)`);
      if (p) problemes.push(p);
    }
  }
}

if (problemes.length > 0) {
  const uniques = [...new Map(problemes.map((p) => [p.quoi, p])).values()];
  console.error(`Écritures trop récentes pour un vieux Safari dans ${problemes.length} scripts :`);
  for (const p of uniques.slice(0, 12)) console.error(` - ${p.ou} : ${p.quoi}`);
  process.exit(1);
}
console.log(`${scripts} scripts relus : aucune écriture refusée par un Safari 12.`);
for (const [nom, ou] of signalements) console.log(` à surveiller : ${nom} (par exemple dans ${ou})`);
