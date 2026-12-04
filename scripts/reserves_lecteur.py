"""Applique `data/reserves-lecteur.yml` au catalogue de séries (`data/seriescache/catalog.snapshot.yml`).

Réécrit sur place, pour chaque série listée, les champs lus par le lecteur (`caveats`,
`perimetre`, `titre`, `caveats_ar`) par remplacements exacts ; le texte amont est gardé dans
`_amont_<champ>`. Idempotent : relancer après chaque rafraîchissement du catalogue depuis
tunisia-data. Échoue si un remplacement ne trouve plus son texte (le texte amont a changé :
reprendre la règle).

    uv run python scripts/reserves_lecteur.py [--verifier]

`--verifier` n'écrit rien et sort en erreur si le catalogue n'est pas à jour.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
REGLES = RACINE / "data" / "reserves-lecteur.yml"
CATALOGUE = RACINE / "data" / "seriescache" / "catalog.snapshot.yml"
# Mémoire du texte amont d'un champ réécrit sur place : permet de réappliquer.
AMONT = "_amont_"


def appliquer(catalogue: list[dict], regles: dict) -> list[str]:
    erreurs = []
    par_id = {e["id"]: e for e in catalogue}
    for sid, cibles in regles.items():
        e = par_id.get(sid)
        if e is None:
            erreurs.append(f"{sid} : série absente du catalogue")
            continue
        for cible, regle in cibles.items():
            texte = e.get(AMONT + cible, e.get(cible))
            if not isinstance(texte, str):
                erreurs.append(f"{sid}.{cible} : champ amont absent")
                continue
            e.setdefault(AMONT + cible, texte)
            for ancien, nouveau in regle["remplacer"]:
                if ancien not in texte:
                    erreurs.append(f"{sid}.{cible} : introuvable : {ancien[:70]!r}")
                    continue
                texte = texte.replace(ancien, nouveau)
            e[cible] = texte
    return erreurs


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    brut = CATALOGUE.read_text(encoding="utf-8")
    catalogue = yaml.safe_load(brut)
    regles = yaml.safe_load(REGLES.read_text(encoding="utf-8"))
    erreurs = appliquer(catalogue, regles)
    for err in erreurs:
        print(f"[reserves-lecteur] {err}", file=sys.stderr)
    nouveau = yaml.safe_dump(catalogue, allow_unicode=True, sort_keys=False)
    if "--verifier" in argv:
        a_jour = nouveau == brut and not erreurs
        print(f"[reserves-lecteur] catalogue {'à jour' if a_jour else 'PAS à jour'}", file=sys.stderr)
        return 0 if a_jour else 1
    if erreurs:
        return 1
    if nouveau != brut:
        CATALOGUE.write_text(nouveau, encoding="utf-8")
    print(f"[reserves-lecteur] {len(regles)} série(s) → {CATALOGUE.relative_to(RACINE)}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
