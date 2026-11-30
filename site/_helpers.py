"""Branchement des blocs « tables » et « figures » de la page IRPP sur le socle.

Ce module ne contient AUCUN contenu propre : il reproduit le rendu des tableaux du précis
(instantanés Markdown copiés verbatim dans `tables/`) et branche les figures sur `socle.bareme`
et `socle.openfisca_params`, qui lisent le barème dans le modèle OpenFisca de la Tunisie.

Deux écarts assumés avec le précis, tous deux pour respecter la règle « aucune mention du modèle
dans le publié » :
- on ne lit PAS les `tables/<nom>.liens.yml` (onglet « Base législative » du précis renvoyant à
  l'explorateur de paramètres du modèle) ; la base législative vient de `socle.dispositif` ;
- l'en-tête de commentaire des instantanés (qui cite le fichier de paramètre) est retiré.

Les fonctions `table()` / `tableau_onglets()` sont génériques (candidates au socle) ; seule la
liste des barèmes datés lus dans le modèle est propre à la Tunisie.
"""

from __future__ import annotations

import re
from pathlib import Path

from socle import bareme as bar
from socle import openfisca_params as ofp

TABLES = Path(__file__).resolve().parent / "tables"

# Chemins des barèmes dans le modèle OpenFisca de la Tunisie (non publiés : usage interne).
_CHEMIN_IRPP = "impot_revenu.bareme"
_CHEMIN_CPE = "impot_revenu.contribution_personnelle_etat.bareme"


def _corps(nom: str) -> str:
    """Corps d'un instantané `tables/<nom>.md`, en retirant l'en-tête de commentaire."""
    txt = (TABLES / f"{nom}.md").read_text(encoding="utf-8")
    txt = re.sub(r"<!--.*?-->\s*", "", txt, flags=re.S)
    return txt.strip()


def table(nom: str, legende: str, label: str) -> None:
    """Reproduit `markdown_avec_legende` : table Markdown + légende Pandoc référençable `{#label}`.

    Le Markdown (et non un DataFrame stylé) laisse Pandoc résoudre les citations `[@clé]` que
    contient le tableau.
    """
    print(f"{_corps(nom)}\n\n: {legende} {{#{label}}}\n")


def tableau_onglets(panneaux: list[tuple[str, str, str]], legende: str, label: str) -> None:
    """Reproduit `markdown_un_tableau_en_onglets` : une grandeur, plusieurs états datés en onglets.

    `panneaux` : (titre de l'onglet, nom d'instantané, note de source). Une seule ancre `{#label}`.
    """
    onglets = []
    for titre, nom, note in panneaux:
        corps = _corps(nom)
        onglets.append(f"### {titre}\n\n{corps}\n\n{note}\n" if note else f"### {titre}\n\n{corps}\n")
    print(f"::: {{#{label}}}\n\n::: {{.panel-tabset}}\n\n" + "\n".join(onglets)
          + f"\n:::\n\n{legende}\n\n:::\n")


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
