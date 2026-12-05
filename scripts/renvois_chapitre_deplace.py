"""Réécrit les renvois croisés (@sec-…, @tbl-…, @fig-…) d'un chapitre déplacé vers un autre livre
en liens explicites, à la manière du précis (commits b54bda18 & co).

usage : python renvois.py FICHIER_CIBLE  (réécrit sur place ; liste les ancres non trouvées)
"""
import re
import sys
from pathlib import Path

SITE = Path("site/fr")
LIVRES = {
    "entreprises_publiques": "Les entreprises publiques",
    "energie": "L'énergie",
    "industrie": "L'industrie et les mines",
    "logement": "Le logement et la construction",
}
SOURCES = [p for v in LIVRES for p in sorted((SITE / v).glob("*.qmd"))]

ANCRE_TITRE = re.compile(r"^(#+)\s+(.*?)\s*\{#((?:sec)-[\w-]+)")
LABEL = re.compile(r"(?:#\|\s*label:\s*|\{#)((?:tbl|fig)-[\w-]+)")


def index():
    out = {}
    for p in SOURCES:
        texte = p.read_text(encoding="utf-8")
        chapitre = None
        for ligne in texte.splitlines():
            m = ANCRE_TITRE.match(ligne)
            if m:
                niveau, titre, ancre = m.groups()
                if niveau == "#" and chapitre is None:
                    chapitre = titre
                out.setdefault(ancre, (p, "chapitre" if niveau == "#" else "section", titre, chapitre))
                continue
            for lab in LABEL.findall(ligne):
                out.setdefault(lab, (p, "tableau" if lab.startswith("tbl") else "figure", None, chapitre))
    # tableaux émis par une fonction python : def f(..., tbl_id: str = "tbl-…")
    for py in (SITE / "entreprises_publiques" / "figures").glob("*.py"):
        src = py.read_text(encoding="utf-8")
        for fn, lab in re.findall(r"def (\w+)\([^)]*?tbl_id: str = \"((?:tbl)-[\w-]+)\"", src, re.S):
            if lab in out:
                continue
            for p in SOURCES:
                t = p.read_text(encoding="utf-8")
                if re.search(rf"\.{fn}\(", t):
                    chap = next((m.group(2) for m in map(ANCRE_TITRE.match, t.splitlines()) if m and m.group(1) == "#"), None)
                    out[lab] = (p, "tableau", None, chap)
                    break
    return out


def main(cible):
    cible = Path(cible)
    texte = cible.read_text(encoding="utf-8")
    locales = set(re.findall(r"\{#((?:sec|tbl|fig)-[\w-]+)", texte)) | set(
        re.findall(r"#\|\s*label:\s*((?:tbl|fig)-[\w-]+)", texte))
    idx = index()
    manquants = set()

    def remplace(m):
        ancre = m.group(1)
        if ancre in locales:
            return m.group(0)
        if ancre not in idx:
            manquants.add(ancre)
            return m.group(0)
        p, genre, titre, chapitre = idx[ancre]
        livre = LIVRES[p.parent.name]
        url = f"../{p.parent.name}/{p.stem}.html#{ancre}"
        if genre in ("chapitre", "section"):
            lib = f"{genre} « {titre} » du livre « {livre} »"
        else:
            lib = f"{genre} du chapitre « {chapitre} » du livre « {livre} »"
        return f"[{lib}]({url})"

    nouveau = re.sub(r"(?<![\w\[])@((?:sec|tbl|fig)-[\w-]+)", remplace, texte)
    cible.write_text(nouveau, encoding="utf-8")
    for a in sorted(manquants):
        print("ANCRE INTROUVABLE", a)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        main(f)
