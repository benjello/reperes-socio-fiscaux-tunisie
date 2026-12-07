#!/usr/bin/env python3
"""État de la traduction arabe, chapitre par chapitre (lecture seule, sans réseau).

    uv run python scripts/etat_traduction_ar.py                 # résumé par volume
    uv run python scripts/etat_traduction_ar.py --csv FICHIER   # détail par chapitre

Pour chaque volume rendu en arabe (`structure-ar.yml`, volumes sans `edition:`), apparie
`site/fr/<vol>/<f>.qmd` et `site/ar/<vol>/<f>.qmd` et mesure :

- statut : `traduit`, `relais` (page « pas encore traduit » de l'ancien `arabe_cablage.py`),
  `absent` (pas de fichier arabe), `ar-seul` ;
- ancres `{#sec-…}` du FR absentes de l'arabe (le critère de parité du précis : il attrape les
  sections ajoutées ou non ancrées, pas un paragraphe ajouté sans titre) ;
- taille de la prose (caractères hors blocs de code et commentaires) et rapport AR/FR : un
  rapport bas signale une traduction tronquée ou antérieure à un ajout ;
- lignes de prose FR ajoutées ou modifiées depuis la dernière traduction arabe (texte FR du
  précis archivé au commit qui a touché l'arabe en dernier, comparé au FR actuel des repères) :
  c'est la mesure du retard réel, qui sépare une mise à jour par différence d'une retraduction ;
- dates du dernier commit FR et AR, dans les repères et dans le précis archivé : le FR modifié
  après l'arabe est le critère de retard du précis (`traduction_en_retard.py`).

Les `_glossaire.qmd` sont écartés (engendrés depuis `glossaire.yml`).
Candidat au socle (outil générique de paire de langues) : voir docs/notes/cadrage-retraduction-ar.md.
"""
from __future__ import annotations

import argparse
import csv
import difflib
import re
import subprocess
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
PRECIS = (RACINE / ".." / "precis-socio-fiscal-tunisie").resolve()
ANCRE_RE = re.compile(r"\{#(sec-[A-Za-z0-9_:.-]+)")
CODE_RE = re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE)
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
ENTETE_RE = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)
RELAIS = "Page-relais engendrée"


def volumes_ar() -> list[str]:
    manif = yaml.safe_load((RACINE / "structure-ar.yml").read_text(encoding="utf-8"))
    vols: list[str] = []

    def parcourir(noeud):
        if isinstance(noeud, dict):
            if "slug" in noeud and "edition" not in noeud and (RACINE / "site/ar" / noeud["slug"]).is_dir():
                vols.append(noeud["slug"])
            for v in noeud.values():
                parcourir(v)
        elif isinstance(noeud, list):
            for v in noeud:
                parcourir(v)

    parcourir(manif)
    return list(dict.fromkeys(vols))


def prose(texte: str) -> str:
    texte = ENTETE_RE.sub("", texte)
    texte = CODE_RE.sub("", texte)
    return COMMENT_RE.sub("", texte)


def date_git(depot: Path, chemin: str) -> str:
    if not depot.is_dir():
        return ""
    r = subprocess.run(["git", "-C", str(depot), "log", "-1", "--format=%cs", "--", chemin],
                       capture_output=True, text=True, check=False)
    return r.stdout.strip()


def fr_au_moment_de_la_traduction(vol: str, nom: str) -> str | None:
    """Texte FR du précis au commit qui a modifié l'arabe pour la dernière fois."""
    if not PRECIS.is_dir():
        return None
    r = subprocess.run(["git", "-C", str(PRECIS), "log", "-1", "--format=%H", "--",
                        f"precis/ar/{vol}/{nom}"], capture_output=True, text=True, check=False)
    h = r.stdout.strip()
    if not h:
        return None
    r = subprocess.run(["git", "-C", str(PRECIS), "show", f"{h}:precis/fr/{vol}/{nom}"],
                       capture_output=True, text=True, check=False)
    return r.stdout if r.returncode == 0 else None


def lignes_changees(avant: str, apres: str) -> int:
    """Lignes de prose FR ajoutées ou modifiées depuis `avant` (blocs de code exclus)."""
    a = [l for l in prose(avant).splitlines() if l.strip()]
    b = [l for l in prose(apres).splitlines() if l.strip()]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sum(j2 - j1 for op, _, _, j1, j2 in sm.get_opcodes() if op in ("replace", "insert"))


def mesurer(vol: str, nom: str) -> dict:
    fr = RACINE / "site/fr" / vol / nom
    ar = RACINE / "site/ar" / vol / nom
    tfr = fr.read_text(encoding="utf-8") if fr.exists() else ""
    tar = ar.read_text(encoding="utf-8") if ar.exists() else ""
    if not ar.exists():
        statut = "absent"
    elif not fr.exists():
        statut = "ar-seul"
    elif RELAIS in tar:
        statut = "relais"
    else:
        statut = "traduit"
    afr, aar = ANCRE_RE.findall(tfr), set(ANCRE_RE.findall(tar))
    manquantes = [a for a in dict.fromkeys(afr) if a not in aar]
    cfr, car = len(prose(tfr)), len(prose(tar))
    base = fr_au_moment_de_la_traduction(vol, nom) if statut == "traduit" else None
    nb_lignes = len([l for l in prose(tfr).splitlines() if l.strip()])
    return {
        "volume": vol, "fichier": nom, "statut": statut,
        "ancres_fr": len(set(afr)), "ancres_ar": len(aar), "ancres_manquantes": len(manquantes),
        "car_fr": cfr, "car_ar": car if statut == "traduit" else 0,
        "rapport_ar_fr": round(car / cfr, 2) if cfr and statut == "traduit" else "",
        "lignes_fr": nb_lignes,
        "lignes_fr_changees_depuis_trad": lignes_changees(base, tfr) if base is not None else "",
        "date_fr_reperes": date_git(RACINE, f"site/fr/{vol}/{nom}"),
        "date_ar_reperes": date_git(RACINE, f"site/ar/{vol}/{nom}"),
        "date_fr_precis": date_git(PRECIS, f"precis/fr/{vol}/{nom}"),
        "date_ar_precis": date_git(PRECIS, f"precis/ar/{vol}/{nom}"),
        "liste_manquantes": " ".join(manquantes),
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--csv", type=Path, help="écrit le détail par chapitre")
    args = p.parse_args()
    lignes = []
    for vol in volumes_ar():
        noms = {f.name for d in ("fr", "ar") for f in (RACINE / "site" / d / vol).glob("*.qmd")}
        for nom in sorted(noms - {"_glossaire.qmd"}):
            lignes.append(mesurer(vol, nom))
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(lignes[0]))
            w.writeheader()
            w.writerows(lignes)
    print(f"{'volume':28} trad relais abs  ancres-manq  car_fr(k) car_ar(k)")
    for vol in dict.fromkeys(l["volume"] for l in lignes):
        ls = [l for l in lignes if l["volume"] == vol]
        compte = {s: sum(l["statut"] == s for l in ls) for s in ("traduit", "relais", "absent")}
        tr = [l for l in ls if l["statut"] == "traduit"]
        print(f"{vol:28} {compte['traduit']:4} {compte['relais']:6} {compte['absent']:3}  "
              f"{sum(l['ancres_manquantes'] for l in tr):11}  "
              f"{sum(l['car_fr'] for l in tr) // 1000:9} {sum(l['car_ar'] for l in tr) // 1000:9}")
    tr = [l for l in lignes if l["statut"] == "traduit"]
    print(f"Total : {len(tr)} traduits, {sum(l['statut'] == 'relais' for l in lignes)} relais, "
          f"{sum(l['ancres_manquantes'] for l in tr)} ancres FR absentes de l'arabe.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
