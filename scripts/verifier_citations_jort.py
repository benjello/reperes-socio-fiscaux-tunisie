#!/usr/bin/env python3
"""Vérifie les textes cités par le repère contre le corpus JORT local (métadonnées).

Usage :
    uv run python scripts/verifier_citations_jort.py \
        [--db ~/projets/PDFs-legislation-tunisie/jort_cache.db] [--sortie sources/citations-jort.yml]

Parcourt les `references.json` des volumes FR, extrait les textes à numéro (loi, décret,
décret-loi, arrêté « n° AAAA-NNN »), et cherche chacun dans la base locale `jort_cache.db`
(table `textes`, numéros parfois zéro-paddés). Écrit un rapport YAML par texte :
`confirme` (présent dans les métadonnées du corpus local), `absent_base` (introuvable —
lacune du crawl OU citation à contrôler). Lecture seule sur la base ; aucun contenu modifié.

Le corpus local (103 Go, 1860→2026, ~80 000 textes indexés) appartient au dépôt
`PDFs-legislation-tunisie` ; on ne lit ici que `jort_cache.db`.
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
MOTIF = re.compile(
    r"(loi organique|décret-loi|décret gouvernemental|décret|loi|arrêté)\s+n°\s*"
    r"([0-9]{2,4})-([0-9]+)", re.IGNORECASE)


def citations() -> list[tuple[str, str, str]]:
    """[(numero 'AAAA-NNN', type, id de référence)] depuis les references.json FR."""
    vus: dict[str, tuple[str, str, str]] = {}
    for f in sorted(RACINE.glob("site/fr/*/references.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        items = d["items"] if isinstance(d, dict) and "items" in d else d
        for e in items:
            t = (e.get("title") or "") + " " + (e.get("note") or "")
            m = MOTIF.search(t)
            if m:
                num = f"{m.group(2)}-{m.group(3)}"
                vus.setdefault(e.get("id"), (num, m.group(1).lower(), e.get("id")))
    return sorted(set(vus.values()))


def variantes(num: str) -> list[str]:
    """Formes possibles en base : brut, partie droite zéro-paddée à 3 et 4, et inversée."""
    annee, _, n = num.partition("-")
    return list(dict.fromkeys([num, f"{annee}-{int(n):03d}", f"{annee}-{int(n):04d}",
                               f"{int(n)}-{annee}"]))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--db", default=str(Path.home()
                   / "projets/PDFs-legislation-tunisie/jort_cache.db"))
    p.add_argument("--sortie", default="sources/citations-jort.yml")
    a = p.parse_args()
    cnx = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    cur = cnx.cursor()
    confirmes, absents = [], []
    for num, typ, rid in citations():
        hit = None
        for v in variantes(num):
            row = cur.execute(
                "SELECT numero, date_publication FROM textes WHERE numero = ? LIMIT 1",
                (v,)).fetchone()
            if row:
                hit = row
                break
        (confirmes if hit else absents).append((num, typ, rid, hit))
    sortie = RACINE / a.sortie
    sortie.parent.mkdir(exist_ok=True)
    lignes = ["# Vérification des textes cités contre le corpus JORT local (métadonnées).",
              "# Engendré par scripts/verifier_citations_jort.py — lecture seule sur la base.",
              f"confirmes: {len(confirmes)}", f"absents_base: {len(absents)}", "details_absents:"]
    for num, typ, rid, _ in absents:
        lignes.append(f"  - {{numero: '{num}', type: {typ}, ref: {rid}}}")
    sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"[verifier-citations-jort] {len(confirmes)} confirmés, {len(absents)} absents "
          f"→ {sortie.relative_to(RACINE)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
