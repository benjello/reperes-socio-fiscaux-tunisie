"""Preuve d'identité : le dépôt « repères » reproduit fidèlement la matière du précis tunisien.

Ces tests démontrent que le contenu repris (références CSL, instantanés de barème) est recopié
**verbatim** depuis le précis socio-fiscal tunisien, et que le dispositif IRPP se charge et se
valide par le socle. Ils sautent si le précis de référence n'est pas présent localement.

Même logique que `socle-verifier` (commande générique du socle) ; ici en test exécutable avec les
modules du socle déjà installés (`socle.dispositif`, `socle.references`).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
PRECIS = Path("/home/benjello/projets/precis-socio-fiscal-tunisie/precis")
PRECIS_FR = PRECIS / "fr"
SITE = RACINE / "site"
LANGUES = ("fr", "ar")
# Tables dont seul le commentaire HTML de provenance a été neutralisé (mention du modèle) :
# données identiques, octets différents (docs/notes/backlog-bascule-12-volumes.md).
TABLES_NEUTRALISEES = {"prestations_sociales/tables/circulaire_42_annexe_2.md"}

pytestmark = pytest.mark.skipif(
    not PRECIS_FR.is_dir(), reason="précis de référence absent localement"
)


def _csl(chemin: Path) -> dict[str, dict]:
    data = json.loads(chemin.read_text(encoding="utf-8"))
    items = data.get("items", []) if isinstance(data, dict) else data
    return {it["id"]: it for it in items}


# Notices créées dans les repères après l'archivage du précis (absentes du précis par construction).
AJOUTS_APRES_PRECIS = {
    "ar": {"sna2008-ar", "imfgfsm2014-ar",  # sources arabes des comptes (termes-comptes-ar.md)
           "bct-ra-2024",  # citée par la page arabe compte-apu (résidus)
           # notices FR du volume cotisations_sociales, citées par ar/_accidents_travail
           "decret2002-583", "decret2008-3707", "decret2018-747"},
}


def _references_produites() -> list[Path]:
    """`references.json` du multi-book : un par langue et un par volume (hors rendus)."""
    return [rj for lg in LANGUES for rj in sorted((SITE / lg).glob("**/references.json"))
            if not {"_site", "_freeze"} & set(rj.parts)]


def test_references_recopiees_verbatim():
    """Chaque entrée de chaque references.json (langue, volume) est identique à celle du
    même fichier du précis (bibliographie de la langue, surchargée par celle du volume)."""
    fichiers = _references_produites()
    assert fichiers, "aucun references.json produit"
    for rj in fichiers:
        rel = rj.relative_to(SITE)
        maitre = PRECIS / rel.parts[0] / "references.json"
        reference = _csl(maitre) if maitre.is_file() else {}
        if (PRECIS / rel).is_file():
            reference.update(_csl(PRECIS / rel))
        produit = _csl(rj)
        differentes = [k for k, v in produit.items() if k in reference and reference[k] != v]
        ajouts = AJOUTS_APRES_PRECIS.get(rel.parts[0], set()) if len(rel.parts) == 2 else set()
        absentes = [k for k in produit if k not in reference and k not in ajouts]
        assert not absentes, f"{rel} : entrées absentes du précis : {absentes[:10]}"
        assert not differentes, f"{rel} : entrées différentes du précis : {differentes[:10]}"


def test_tables_bareme_recopiees_verbatim():
    """Les instantanés de tables (`<volume>/tables/*.md`) sont octet pour octet ceux du précis."""
    tables = [t for lg in LANGUES for t in sorted((SITE / lg).glob("*/tables/*.md"))]
    assert tables, "aucun instantané de table"
    ecarts = []
    for t in tables:
        rel = t.relative_to(SITE)
        if rel.relative_to(rel.parts[0]).as_posix() in TABLES_NEUTRALISEES:
            continue
        src = PRECIS / rel
        if not src.is_file() or src.read_bytes() != t.read_bytes():
            ecarts.append(rel.as_posix())
    assert not ecarts, f"tables divergentes du précis : {ecarts}"


def test_dispositif_irpp_valide():
    """Le dispositif IRPP se charge et se valide par le socle."""
    from socle import dispositif

    disp = dispositif.charger(RACINE / "dispositifs" / "irpp.yml")
    assert disp.id == "irpp"
    assert any(e.rupture for e in disp.etapes), "aucune rupture datée"
    assert dispositif.base_legislative_md(disp).strip()
