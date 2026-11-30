"""Shim mince : rendu des tables délégué au socle (`socle.vues`) ; reste l'irréductible IRPP.

`table()` / `tableau_onglets()` sont génériques : ils vivent au socle (`socle.vues`), qui lit les
instantanés Markdown versionnés d'un dossier passé en argument. Ici on ne garde qu'un **effet de
bord `print`** (usage `#| output: asis`) autour d'eux, et la seule chose propre à la Tunisie : la
liste des barèmes datés lus dans le modèle OpenFisca de la Tunisie (page IRPP).
"""
from __future__ import annotations

from pathlib import Path

from socle import bareme as bar  # noqa: F401 — annotation de type des barèmes
from socle import openfisca_params as ofp
from socle import vues

TABLES = Path(__file__).resolve().parent / "tables"

_CHEMIN_IRPP = "impot_revenu.bareme"
_CHEMIN_CPE = "impot_revenu.contribution_personnelle_etat.bareme"


def table(nom: str, legende: str, label: str) -> None:
    """Table Markdown d'un instantané + légende Pandoc `{#label}` (imprime, `output: asis`)."""
    print(vues.table(nom, legende, label, dossier=TABLES))


def tableau_onglets(panneaux: list[tuple[str, str, str]], legende: str, label: str) -> None:
    """Une grandeur, plusieurs états datés en onglets (imprime, `output: asis`)."""
    print(vues.tableau_onglets(panneaux, legende, label, dossier=TABLES))


def _tbs():
    from openfisca_tunisia import CountryTaxBenefitSystem
    return CountryTaxBenefitSystem()


def baremes(chemin: str, dates: dict[str, str]) -> dict[str, "bar.Bareme"]:
    """{libellé -> barème} lus dans le modèle à des dates d'effet (dates = années de revenus)."""
    tbs = _tbs()
    return {libelle: ofp.bareme(tbs, chemin, date) for libelle, date in dates.items()}


def baremes_irpp() -> dict[str, "bar.Bareme"]:
    return baremes(_CHEMIN_IRPP, {
        "Revenus 1990 → 2016": "1990-01-01",
        "Revenus 2017 → 2024": "2017-01-01",
        "Revenus 2025 → 2026": "2025-01-01",
    })


def baremes_cpe() -> dict[str, "bar.Bareme"]:
    return baremes(_CHEMIN_CPE, {
        "Revenus 1962": "1962-01-01",
        "Revenus 1965": "1965-01-01",
        "Revenus 1980": "1980-01-01",
        "Revenus 1983": "1983-01-01",
        "Revenus 1986": "1986-01-01",
    })
