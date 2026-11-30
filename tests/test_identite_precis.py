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
PRECIS_FR = Path("/home/benjello/projets/precis-socio-fiscal-tunisie/precis/fr")
FISC = PRECIS_FR / "fiscalite"

pytestmark = pytest.mark.skipif(
    not PRECIS_FR.is_dir(), reason="précis de référence absent localement"
)


def _csl(chemin: Path) -> dict[str, dict]:
    data = json.loads(chemin.read_text(encoding="utf-8"))
    items = data.get("items", []) if isinstance(data, dict) else data
    return {it["id"]: it for it in items}


def _bibliographie_precis() -> dict[str, dict]:
    """Bibliographie de référence : maître + section fiscalité (la section surcharge)."""
    ref = _csl(PRECIS_FR / "references.json")
    ref.update(_csl(FISC / "references.json"))
    return ref


def test_references_recopiees_verbatim():
    """Chaque entrée du references.json produit est identique à celle du précis."""
    produit = _csl(RACINE / "site" / "references.json")
    reference = _bibliographie_precis()
    assert produit, "references.json produit vide"
    differentes = [k for k, v in produit.items() if reference.get(k) != v]
    absentes = [k for k in produit if k not in reference]
    assert not absentes, f"entrées absentes du précis : {absentes}"
    assert not differentes, f"entrées différentes du précis : {differentes}"


def test_tables_bareme_recopiees_verbatim():
    """Les instantanés de barème sont octet pour octet ceux du précis."""
    tables = sorted((RACINE / "site" / "tables").glob("*.md"))
    assert tables, "aucun instantané de table"
    ecarts = [
        t.name for t in tables
        if not (FISC / "tables" / t.name).is_file()
        or (FISC / "tables" / t.name).read_bytes() != t.read_bytes()
    ]
    assert not ecarts, f"tables divergentes du précis : {ecarts}"


def test_dispositif_irpp_valide():
    """Le dispositif IRPP se charge et se valide par le socle."""
    from socle import dispositif

    disp = dispositif.charger(RACINE / "dispositifs" / "irpp.yml")
    assert disp.id == "irpp"
    assert any(e.rupture for e in disp.etapes), "aucune rupture datée"
    assert dispositif.base_legislative_md(disp).strip()
