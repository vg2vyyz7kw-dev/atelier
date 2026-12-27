// Champ de recherche de la bibliothèque.
// Le fichier des fiches n'est téléchargé qu'au moment où l'on commence à chercher.
import { useRef, useState } from 'preact/hooks';
import { type Fiche, filtre } from '../lib/recherche';

interface Props {
  /** Adresse du fichier recherche.json. */
  source: string;
}

type Etat = 'repos' | 'charge' | 'pret' | 'erreur';

export default function Recherche({ source }: Props) {
  const [demande, setDemande] = useState('');
  const [etat, setEtat] = useState<Etat>('repos');
  const fiches = useRef<Fiche[]>([]);

  async function charge() {
    if (etat !== 'repos') return;
    setEtat('charge');
    try {
      const reponse = await fetch(source);
      if (!reponse.ok) throw new Error(String(reponse.status));
      fiches.current = (await reponse.json()) as Fiche[];
      setEtat('pret');
    } catch {
      setEtat('erreur');
    }
  }

  const resultats = etat === 'pret' ? filtre(fiches.current, demande) : [];

  return (
    <div class="recherche">
      <input
        type="search"
        placeholder="Chercher dans toute la veille"
        aria-label="Chercher dans toute la veille"
        autocomplete="off"
        value={demande}
        onFocus={charge}
        onInput={(e) => {
          setDemande(e.currentTarget.value);
          void charge();
        }}
      />
      {etat === 'erreur' && <p class="note">La recherche n’a pas pu se charger. Vérifie la connexion.</p>}
      {demande.trim().length > 1 && etat === 'charge' && <p class="note">Chargement…</p>}
      {demande.trim().length > 1 && etat === 'pret' && (
        <div class="carte">
          {resultats.length === 0 ? (
            <p class="note">Rien ne correspond.</p>
          ) : (
            <ul class="liste">
              {resultats.map((f) => (
                <li key={f.url}>
                  <a href={f.url}>{f.titre}</a>
                  <span class="note">{f.date}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </div>
  );
}
