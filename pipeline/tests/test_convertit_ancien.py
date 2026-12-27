import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from convertit_ancien import corps, note, theme, titre_court  # noqa: E402


def test_titre_court_retire_accents_et_ponctuation():
    assert titre_court("Heures creuses : 9,3 millions d'abonnés !") == "heures-creuses-9-3-millions-d-abonnes"


def test_titre_court_ne_renvoie_jamais_vide():
    assert titre_court("???") == "note"


def test_theme_garde_celui_de_l_article_quand_il_est_valide():
    assert theme({"c": "actu", "h": "nature"}) == "nature"
    assert theme({"c": "actu", "h": "inconnu", "g": "France"}) == "politique"


def test_corps_separe_les_paragraphes_mais_pas_les_elements_de_liste():
    assert corps("## Titre\nUn paragraphe.\n- un\n- deux") == "## Titre\n\nUn paragraphe.\n\n- un\n- deux"


def test_note_ecrit_un_entete_complet():
    texte = note({"c": "energie", "t": "Un titre", "x": "Du texte.", "u": "https://exemple.org/a", "s": "Exemple"}, "2026-12-27")
    assert texte.startswith('---\ntitre: "Un titre"\ndate: "2026-12-27"\nrubrique: "metier"\ntheme: "batiment"\n')
    assert '"url": "https://exemple.org/a"' in texte
    assert texte.endswith("Du texte.\n")
