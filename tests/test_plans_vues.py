"""Pages de plan et vue par opération (scripts/engendrer_plans.py, scripts/vues.py) : à jour du
manifeste, des registres et de parties.yml ; plan par les comptes aligné sur structure-fr.yml."""
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import engendrer_plans as ep  # noqa: E402
import vues  # noqa: E402


def test_plans_a_jour():
    cibles = ep.cibles_plans()
    assert ep.FR / "plan-comptes.qmd" in cibles and ep.dossier("ar") / "plan-comptes.qmd" in cibles
    assert ep.verifier(cibles, ep.main) == 0


def test_vue_comptes_a_jour():
    assert ep.verifier([vues.FR / "vue-comptes.qmd"], vues.main) == 0


def test_plan_comptes_suit_le_manifeste():
    import yaml
    plans = yaml.safe_load(ep.PARTIES.read_text(encoding="utf-8"))["plans"]
    ep.verifier_plan_comptes(plans)          # sort en SystemExit si l'ordre diverge
    faux = [dict(p) for p in plans]
    pc = next(p for p in faux if p["id"] == "plan-comptes")
    pc["parties"] = list(reversed(pc["parties"]))
    with pytest.raises(SystemExit):
        ep.verifier_plan_comptes(faux)


def test_plan_comptes_arabe_suit_le_manifeste_arabe():
    import yaml
    plans = yaml.safe_load((ep.dossier("ar") / "parties.yml").read_text(encoding="utf-8"))["plans"]
    ep.verifier_plan_comptes(plans, ep.RACINE / "structure-ar.yml")


def test_plans_arabes_liens_vers_le_francais():
    """Un volume sans édition arabe garde son lien vers le français (bloc de l'accueil arabe)."""
    texte = (ep.dossier("ar") / "plan-comptes.qmd").read_text(encoding="utf-8")
    assert "](../fr/cadre/)" in texte and "](./fiscalite/)" in texte
    assert "](../fr/vue-comptes.html)" in texte


def test_vue_comptes_sans_identifiant_pour_le_lecteur():
    texte = (vues.FR / "vue-comptes.qmd").read_text(encoding="utf-8")
    assert "scripts/" not in texte
    assert "](" in texte and "[sec-" not in texte          # liens titrés, pas d'ancre nue
    for code in ("apu_centrale", "menages →", "→ snf"):
        assert code not in texte
