"""Contrôle de conservation d'un chapitre restructuré (chantier « Entreprises publiques »).

Une restructuration conservatrice déplace, replie et scinde, mais n'ajoute ni ne retire aucun fait.
Ce script compare l'ancien chapitre (un fichier, par défaut lu dans git à HEAD) aux nouveaux
fichiers (un ou plusieurs, en cas de scission) et liste :

- les phrases de l'ancien absentes du nouveau (retraits : à justifier dans le fichier d'exemptions) ;
- les phrases neuves (prose d'encadrement : à relire) ;
- les blocs de code (figures) disparus ou modifiés ;
- les ancres ``{#…}``, clés de citation ``@…`` et liens de glossaire ``#g-…`` disparus ;
- les commentaires HTML (TODO, RECHERCHE) disparus.

Comparaison insensible aux retours à la ligne, aux espaces et à l'emphase (``**``, ``*``).
Les titres de section sont comparés à part (ils peuvent être renommés : signalés, non bloquants).

Usage :
    uv run python scripts/conservation_chapitre.py site/fr/entreprises_publiques/_industrie.qmd \
        [--ancien REF_OU_FICHIER] [--nouveaux F1.qmd F2.qmd …] [--exemptions FICHIER.yml] [--detail]

``--ancien`` : révision git (défaut ``HEAD``) ou chemin d'un fichier. ``--nouveaux`` : défaut, le
chemin positionnel lui-même (version de travail). Fichier d'exemptions (YAML) :
``retraits: [{phrase: "…", motif: "redite de …"}]``. Sortie non nulle s'il reste un retrait non
exempté, un bloc de code, une ancre, une clé ou un commentaire perdus.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml

RE_CODE = re.compile(r"^```\{[^}]*\}.*?^```\s*$", re.S | re.M)
RE_COMMENT = re.compile(r"<!--.*?-->", re.S)
RE_ANCRE = re.compile(r"\{#([A-Za-z][\w:.-]*)")
RE_LABEL = re.compile(r"^#\|\s*label:\s*(\S+)", re.M)
RE_CLE = re.compile(r"(?<![\w@])@((?:sec|fig|tbl|eq)-[\w:-]+|[A-Za-z][\w:.#$%&+?<>~/-]*\w)")
RE_GLOSS = re.compile(r"\(#(g-[\w-]+)\)")
RE_FENCE = re.compile(r"^\s*:{3,}.*$", re.M)
RE_TITRE = re.compile(r"^(#{1,6})\s+(.*?)\s*(\{[^}]*\})?\s*$", re.M)
# Fin de phrase : ponctuation forte suivie d'un espace et d'une majuscule, d'un guillemet ou d'un
# crochet ; on ne coupe pas après une abréviation courante.
ABREV = ("n°", "art.", "M.", "Mme.", "cf.", "p.", "pp.", "éd.", "vol.", "etc.", "av.", "J.-C.")
RE_COUPE = re.compile(r"(?<=[.!?…])\s+(?=[«(\[*A-ZÀÂÉÈÊÎÔÛÇ0-9])")


def lire_ancien(chemin: Path, ancien: str) -> str:
    p = Path(ancien)
    if p.exists():
        return p.read_text(encoding="utf-8")
    racine = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=chemin.parent,
                            capture_output=True, text=True, check=True).stdout.strip()
    rel = chemin.resolve().relative_to(racine)
    return subprocess.run(["git", "show", f"{ancien}:{rel}"], cwd=racine,
                          capture_output=True, text=True, check=True).stdout


def normaliser(s: str) -> str:
    s = s.replace("**", "").replace("\u00a0", " ").replace("\u202f", " ")
    s = re.sub(r"(?<![\w*])\*(?!\s)|(?<!\s)\*(?![\w*])", "", s)
    return re.sub(r"\s+", " ", s).strip()


def phrases(prose: str) -> list[str]:
    """Découpe la prose (sans code, commentaires, clôtures ni titres) en phrases normalisées."""
    out: list[str] = []
    unites: list[str] = []
    for bloc in re.split(r"\n\s*\n", prose):
        lignes = bloc.strip().splitlines()
        if not lignes:
            continue
        # Tableaux : une unité par ligne. Listes : un item (avec ses lignes de suite) par unité,
        # marqueur retiré, puis découpe en phrases comme un paragraphe.
        if all(l.lstrip().startswith("|") for l in lignes):
            out.extend(normaliser(l) for l in lignes if normaliser(l))
            continue
        item = r"\s*(?:[-*+]|\d+\.)\s+"
        if re.match(item, lignes[0]):
            courant: list[str] = []
            for l in lignes:
                if re.match(item, l) and courant:
                    unites.append(" ".join(courant))
                    courant = []
                courant.append(re.sub("^" + item, "", l))
            unites.append(" ".join(courant))
        else:
            unites.append(" ".join(lignes))
    for u in unites:
        texte = normaliser(u)
        morceaux = RE_COUPE.split(texte)
        courant = ""
        for m in morceaux:
            courant = f"{courant} {m}".strip() if courant else m
            if not courant.endswith(ABREV):
                out.append(courant)
                courant = ""
        if courant:
            out.append(courant)
    return [p for p in out if p]


def analyser(texte: str) -> dict:
    codes = RE_CODE.findall(texte)
    sans_code = RE_CODE.sub("\n\n", texte)
    commentaires = [normaliser(c) for c in RE_COMMENT.findall(sans_code)]
    prose = RE_COMMENT.sub(" ", sans_code)
    titres = [normaliser(m.group(2)) for m in RE_TITRE.finditer(prose)]
    prose = RE_TITRE.sub("\n\n", prose)
    prose = RE_FENCE.sub("\n\n", prose)
    blocs_code = {}
    for c in codes:
        m = RE_LABEL.search(c)
        cle = m.group(1) if m else "sans-label:" + hashlib.sha1(c.encode()).hexdigest()[:10]
        blocs_code[cle] = hashlib.sha1(normaliser(c).encode()).hexdigest()
    return {
        "phrases": Counter(phrases(prose)),
        "codes": blocs_code,
        "commentaires": Counter(commentaires),
        "titres": titres,
        "ancres": Counter(RE_ANCRE.findall(RE_CODE.sub("", texte))),
        "cles": Counter(RE_CLE.findall(RE_COMMENT.sub("", sans_code))),
        "gloss": Counter(RE_GLOSS.findall(sans_code)),
    }


def manque(a: Counter, b: Counter) -> list[str]:
    return sorted((a - b).elements())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("chapitre", type=Path)
    ap.add_argument("--ancien", default="HEAD")
    ap.add_argument("--nouveaux", type=Path, nargs="+")
    ap.add_argument("--exemptions", type=Path)
    ap.add_argument("--detail", action="store_true", help="imprime les phrases neuves en entier")
    a = ap.parse_args(argv)

    ancien = analyser(lire_ancien(a.chapitre, a.ancien))
    nouveaux = a.nouveaux or [a.chapitre]
    nouveau = analyser("\n\n".join(p.read_text(encoding="utf-8") for p in nouveaux))
    # Les codes : fusion des dictionnaires.
    exempt: dict[str, str] = {}
    if a.exemptions and a.exemptions.exists():
        for r in (yaml.safe_load(a.exemptions.read_text(encoding="utf-8")) or {}).get("retraits", []):
            exempt[normaliser(r["phrase"])] = r.get("motif", "")

    retraits = manque(ancien["phrases"], nouveau["phrases"])
    non_exemptes = [p for p in retraits if p not in exempt]
    neuves = manque(nouveau["phrases"], ancien["phrases"])
    codes_perdus = [k for k in ancien["codes"] if k not in nouveau["codes"]]
    codes_modifies = [k for k in ancien["codes"]
                      if k in nouveau["codes"] and nouveau["codes"][k] != ancien["codes"][k]]
    pertes = {
        "ancres": manque(ancien["ancres"], nouveau["ancres"]),
        "cles de citation": sorted(set(ancien["cles"]) - set(nouveau["cles"])),
        "liens de glossaire": sorted(set(ancien["gloss"]) - set(nouveau["gloss"])),
        "commentaires (TODO, RECHERCHE)": manque(ancien["commentaires"], nouveau["commentaires"]),
    }
    titres_change = sorted(set(ancien["titres"]) ^ set(nouveau["titres"]))

    n_anc, n_nouv = sum(ancien["phrases"].values()), sum(nouveau["phrases"].values())
    print(f"Phrases : {n_anc} avant, {n_nouv} après ; conservées "
          f"{n_anc - len(retraits)} ({100 * (n_anc - len(retraits)) / max(n_anc, 1):.1f} %).")
    print(f"Retraits : {len(retraits)} ({len(retraits) - len(non_exemptes)} exemptés).")
    for p in non_exemptes:
        print(f"  - RETRAIT NON EXEMPTÉ : {p[:200]}")
    print(f"Phrases neuves (prose d'encadrement, à relire) : {len(neuves)}, "
          f"{sum(len(p.split()) for p in neuves)} mots.")
    for p in neuves:
        print(f"  + {p if a.detail else p[:160]}")
    print(f"Blocs de code : {len(ancien['codes'])} avant, {len(nouveau['codes'])} après ; "
          f"perdus {len(codes_perdus)}, modifiés {len(codes_modifies)}.")
    for k in codes_perdus:
        print(f"  - CODE PERDU : {k}")
    for k in codes_modifies:
        print(f"  ~ CODE MODIFIÉ : {k}")
    for nom, liste in pertes.items():
        print(f"{nom.capitalize()} perdus : {len(liste)}")
        for x in liste:
            print(f"  - {x[:200]}")
    if titres_change:
        print(f"Titres changés (non bloquant) : {len(titres_change)}")
        for t in titres_change:
            print(f"  ~ {t}")
    bloquant = non_exemptes or codes_perdus or codes_modifies or any(pertes.values())
    print("BILAN :", "ÉCHEC" if bloquant else "OK")
    return 1 if bloquant else 0


if __name__ == "__main__":
    sys.exit(main())
