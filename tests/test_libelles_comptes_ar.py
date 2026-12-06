"""Table de traduction arabe des libellés des comptes (`site/ar/libelles-comptes.csv`).

Une seule table pour tous les registres de comptes : clé = identifiant `operation`, libellé de
compte, code de secteur ou valeur d'état. Justification des termes :
`docs/notes/termes-comptes-ar.md` ; questions ouvertes (colonne `decision`) :
`docs/notes/relecture-ar-comptes.md`.
"""

from __future__ import annotations

import csv
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
TABLE = RACINE / "site" / "ar" / "libelles-comptes.csv"
FR = RACINE / "site" / "fr"
COLONNES = ["domaine", "cle", "code", "fr", "fr_variantes", "ar", "statut", "source", "decision", "variante"]
DOMAINES = {"compte", "cote", "colonne", "secteur", "operation", "agregat", "etat", "poste"}
STATUTS = {"vérifié", "probable", "à vérifier"}
DECISIONS = {"A", "B", "C"}
# Registres de comptes dont les valeurs doivent toutes avoir un libellé arabe.
REGISTRES = ["compte-*.csv", "postes-*.csv", "correspondance-comptes.csv", "sommaire-comptes.csv"]
ETATS = ("statut", "hypothese", "controle", "couverture", "nature", "contrepartie_statut", "lien")


def _table() -> list[dict]:
    with TABLE.open(encoding="utf-8") as f:
        lecteur = csv.DictReader(f)
        assert lecteur.fieldnames == COLONNES
        return list(lecteur)


def _registres() -> list[tuple[str, list[dict]]]:
    fichiers = sorted({p for motif in REGISTRES for p in FR.glob(motif)})
    assert fichiers
    return [(p.name, list(csv.DictReader(p.open(encoding="utf-8")))) for p in fichiers]


def test_schema():
    lignes = _table()
    cles = [(l["domaine"], l["cle"]) for l in lignes]
    assert len(cles) == len(set(cles)), "clé en double"
    for l in lignes:
        assert l["domaine"] in DOMAINES, l
        assert l["statut"] in STATUTS, l
        assert l["ar"].strip() and l["fr"].strip(), l
        assert not any("a" <= c.lower() <= "z" for c in l["ar"].replace("B.1g", "")), l
        assert set(filter(None, l["decision"].split(";"))) <= DECISIONS, l
        if l["statut"] != "à vérifier" and l["domaine"] != "etat":
            assert l["source"], f"source manquante : {l['cle']}"


def test_couverture_des_registres():
    lignes = _table()
    par_domaine: dict[str, set[str]] = {}
    for l in lignes:
        par_domaine.setdefault(l["domaine"], set()).add(l["cle"])
        if l["domaine"] == "secteur":
            par_domaine["secteur"] |= {l["code"], *filter(None, l["fr_variantes"].split(";"))}
    manquants = set()
    for nom, rangs in _registres():
        for rang in rangs:
            if rang.get("operation"):
                manquants |= {("operation", rang["operation"])} - {("operation", c) for c in par_domaine["operation"]}
            if rang.get("compte") and rang["compte"] not in par_domaine["compte"]:
                manquants.add(("compte", rang["compte"]))
            if rang.get("secteur") and nom != "compte-secteurs-tee-controles.csv" \
                    and rang["secteur"] not in par_domaine["secteur"]:
                manquants.add(("secteur", rang["secteur"]))
            for col in ETATS:
                if rang.get(col) and f"{col}:{rang[col]}" not in par_domaine["etat"]:
                    manquants.add(("etat", f"{col}:{rang[col]}"))
    assert not manquants, sorted(manquants)[:20]


def test_couverture_des_postes():
    """Chaque poste du registre des postes a son libellé traduit (domaine `poste`)."""
    postes = {l["cle"] for l in _table() if l["domaine"] == "poste"}
    with open(FR / "postes-comptables.csv", encoding="utf-8") as f:
        registre = {r["poste"] for r in csv.DictReader(f)}
    assert not registre - postes, sorted(registre - postes)
    assert not postes - registre, sorted(postes - registre)  # pas de libellé orphelin


def test_lecteur_des_pages():
    """Le lecteur des pages arabes (`scripts/libelles_comptes.py`) résout toutes les clés des registres."""
    import sys
    sys.path.insert(0, str(RACINE / "scripts"))
    from libelles_comptes import Libelles

    L = Libelles(TABLE)
    assert L.secteur("S13") == L.secteur("apu") == L.secteur("administrations publiques")
    assert L.secteurs("snf;menages").count("؛") == 1
    for nom, rangs in _registres():
        for rang in rangs:
            if rang.get("operation"):
                L.operation(rang["operation"])
            if rang.get("compte"):
                L.compte(rang["compte"])
