"""Convertit les anciens fichiers de veille (JSON) en notes Markdown.

Usage :
    python3 pipeline/convertit_ancien.py DOSSIER_JSON DOSSIER_MARKDOWN

Chaque article devient un fichier `AAAA/MM/AAAA-MM-JJ-titre-court.md`, avec un en-tête
(front matter) que le site vérifie à la construction. Les offres d'emploi ne sont pas converties.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

RUBRIQUES = {
    "actu": "actualite",
    "energie": "metier",
    "culture": "culture",
    "esprit": "esprit-critique",
    "travail": "data",
    "fond": "grand-format",
    "zoom": "zoom-metier",
    "waw": "effet-waw",
    "langue": "langue",
    "idees": "idees",
}
THEMES = {
    "energie", "batiment", "nature", "histoire", "politique", "monde",
    "sciences", "corps", "data", "esprit", "langue", "culture",
}


def titre_court(titre: str, longueur: int = 60) -> str:
    """Transforme un titre en morceau de nom de fichier : minuscules, sans accent, tirets."""
    sans_accent = unicodedata.normalize("NFKD", titre).encode("ascii", "ignore").decode()
    mots = re.sub(r"[^a-z0-9]+", "-", sans_accent.lower()).strip("-")
    return mots[:longueur].rstrip("-") or "note"


def theme(article: dict) -> str:
    """Étagère de la bibliothèque : celle indiquée par l'article, sinon déduite de sa rubrique."""
    h = article.get("h")
    if h in THEMES:
        return h
    c = article.get("c") or ""
    g = (article.get("g") or "").lower()
    if c in ("energie", "zoom"):
        return "batiment"
    if c == "travail":
        return "data"
    if c in ("esprit", "idees"):
        return "esprit"
    if c == "langue":
        return "langue"
    if c == "waw":
        return "sciences"
    if c == "actu":
        if "france" in g or "conomie" in g:
            return "politique"
        if "science" in g or "tech" in g:
            return "sciences"
        return "monde"
    return "culture"


def corps(texte: str) -> str:
    """Le texte de l'article, avec une ligne vide entre les paragraphes comme le veut Markdown."""
    lignes = [ligne.strip() for ligne in texte.split("\n") if ligne.strip()]
    # Les repères « [schéma 1] » plaçaient un dessin dans l'ancienne appli : ils n'ont pas de sens ici.
    lignes = [ligne for ligne in lignes if not re.fullmatch(r"\[sch[ée]ma [1-3]\]", ligne, re.IGNORECASE)]
    sortie: list[str] = []
    for ligne in lignes:
        est_liste = ligne.startswith("- ")
        if sortie and not (est_liste and sortie[-1].startswith("- ")):
            sortie.append("")
        sortie.append(ligne)
    return "\n".join(sortie)


def note(article: dict, date: str) -> str:
    """Le fichier Markdown complet d'un article."""
    entete: dict[str, object] = {
        "titre": article["t"],
        "date": date,
        "rubrique": RUBRIQUES.get(article.get("c") or "", "actualite"),
        "theme": theme(article),
    }
    # Longueurs maximales acceptées par le schéma du site (site/src/content.config.ts).
    for cle, champ, maximum in (
        ("genre", "g", 40), ("a_retenir", "r", 320), ("chiffre", "n", 80), ("question", "q", 240), ("reponse", "a", 320),
    ):
        if article.get(champ):
            entete[cle] = str(article[champ])[:maximum]
    entete["titre"] = str(entete["titre"])[:200]
    sources = []
    if isinstance(article.get("u"), str) and article["u"].startswith("https://"):
        sources.append({"titre": str(article.get("s") or "Source")[:120], "url": article["u"]})
    for lien in article.get("l") or []:
        if isinstance(lien, list) and len(lien) == 2 and str(lien[1]).startswith("https://"):
            sources.append({"titre": str(lien[0])[:120] or "Source", "url": lien[1]})
    if sources:
        entete["sources"] = sources[:10]
    # Une valeur JSON est aussi du YAML valide : pas besoin de bibliothèque pour écrire l'en-tête.
    lignes = [f"{cle}: {json.dumps(valeur, ensure_ascii=False)}" for cle, valeur in entete.items()]
    parties = ["---", *lignes, "---", "", corps(article.get("x") or "")]
    image = article.get("im")
    if isinstance(image, dict) and str(image.get("u", "")).startswith("https://upload.wikimedia.org/"):
        legende = str(image.get("a") or "").replace("]", "")
        parties += ["", f"![{legende}]({image['u']})"]
        if image.get("cr"):
            parties += ["", f"*Image : {image['cr']}*"]
    if article.get("m"):
        parties += ["", f"> **Pour s'en souvenir.** {article['m']}"]
    if article.get("p"):
        parties += ["", f"> **Prendre du recul.** {article['p']}"]
    return "\n".join(parties) + "\n"


def convertit(dossier_json: Path, dossier_md: Path) -> int:
    """Convertit tous les fichiers du dossier. Renvoie le nombre de notes écrites."""
    ecrites = 0
    for fichier in sorted(dossier_json.glob("????-??-??.*.json")):
        date, genre = fichier.name[:10], fichier.name[11:-5]
        if genre == "offres":
            continue
        donnees = json.loads(fichier.read_text(encoding="utf-8"))
        vus: set[str] = set()
        for article in donnees.get("items") or []:
            titre = article.get("t") if isinstance(article, dict) else None
            if not isinstance(titre, str) or not titre or article.get("c") == "offres":
                continue
            nom = f"{date}-{titre_court(titre)}"
            if nom in vus:
                continue
            vus.add(nom)
            cible = dossier_md / date[:4] / date[5:7] / f"{nom}.md"
            cible.parent.mkdir(parents=True, exist_ok=True)
            cible.write_text(note(article, date), encoding="utf-8")
            ecrites += 1
    return ecrites


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(convertit(Path(sys.argv[1]), Path(sys.argv[2])), "notes écrites")
