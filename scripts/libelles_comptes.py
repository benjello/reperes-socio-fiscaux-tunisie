"""Libellés traduits des comptes nationaux, pour les pages de comptes d'une édition non française.

Une seule source : la table `site/<lg>/libelles-comptes.csv` (aujourd'hui `site/ar/`), clé =
identifiant `operation`, libellé de compte, code de secteur ou `colonne:valeur` d'état. La table
est justifiée dans `docs/notes/termes-comptes-ar.md` ; les lignes en attente de relecture
(colonne `decision`) changent dans la table seule, jamais dans les pages.

Les registres de comptes (CSV des postes, des comptes reconstruits, des contrôles) restent dans
`site/fr/` : ils sont neutres quant à la langue sauf leurs libellés, que cette table traduit. Les
pages arabes les lisent par `fr("nom.csv")` (nom littéral : le gel de `socle.gel` le détecte).

    import sys; sys.path.insert(0, "../../scripts")
    from libelles_comptes import Libelles, fr
    L = Libelles("libelles-comptes.csv")
    L.operation("tva"), L.compte("Compte de production"), L.secteur("S13"),
    L.etat("statut", "écart"), L.colonne("md"), L.agregat("pib")
"""

from __future__ import annotations

import csv
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SITE = RACINE / "site"


def fr(nom: str) -> Path:
    """Chemin d'un registre de l'édition française (données communes aux éditions)."""
    return SITE / "fr" / nom


class Libelles:
    """Table de traduction des libellés des comptes (domaine, clé) → libellé traduit."""

    def __init__(self, table: str | Path = "libelles-comptes.csv", langue: str = "ar"):
        chemin = Path(table)
        if not chemin.is_absolute() and not chemin.exists():
            chemin = SITE / langue / chemin
        with chemin.open(encoding="utf-8") as f:
            self.lignes = list(csv.DictReader(f))
        self._index: dict[tuple[str, str], dict] = {}
        for l in self.lignes:
            self._index[(l["domaine"], l["cle"])] = l
        # Secteurs : aussi par code SCN (S13) et par variantes françaises (« administrations publiques »).
        for l in self.lignes:
            if l["domaine"] == "secteur":
                for alias in [l["code"], l["fr"], *l["fr_variantes"].split(";")]:
                    if alias:
                        self._index.setdefault(("secteur", alias.strip()), l)
            elif l["domaine"] == "compte" and l["fr"]:
                self._index.setdefault(("compte", l["fr"]), l)

    def ligne(self, domaine: str, cle: str) -> dict:
        try:
            return self._index[(domaine, str(cle).strip())]
        except KeyError:
            raise KeyError(f"libellé absent de la table : {domaine}:{cle}") from None

    def ar(self, domaine: str, cle: str, defaut: str | None = None) -> str:
        """Libellé traduit ; `defaut` s'il est donné et la clé absente, sinon KeyError."""
        try:
            return self.ligne(domaine, cle)["ar"]
        except KeyError:
            if defaut is not None:
                return defaut
            raise

    def a_verifier(self, domaine: str, cle: str) -> bool:
        """Vrai si le libellé est encore « à vérifier » (terme sans attestation sûre)."""
        return self.ligne(domaine, cle)["statut"] == "à vérifier"

    def operation(self, cle: str) -> str:
        return self.ar("operation", cle)

    def poste(self, cle: str) -> str:
        """Libellé d'un poste du registre `postes-comptables.csv` (clé = identifiant du poste)."""
        return self.ar("poste", cle)

    def compte(self, cle: str) -> str:
        return self.ar("compte", cle)

    def secteur(self, cle: str) -> str:
        return self.ar("secteur", cle)

    def secteurs(self, cles: str, sep: str = "؛ ") -> str:
        """Liste de secteurs séparés par « ; » dans les registres (`snf;menages`)."""
        return sep.join(self.secteur(c) for c in str(cles).split(";") if c.strip())

    def colonne(self, cle: str) -> str:
        return self.ar("colonne", cle)

    def cote(self, cle: str) -> str:
        return self.ar("cote", cle)

    def agregat(self, cle: str) -> str:
        return self.ar("agregat", cle)

    def etat(self, colonne: str, valeur: str) -> str:
        """Valeur d'état d'un registre (`statut`, `controle`, `couverture`, `nature`…)."""
        return self.ar("etat", f"{colonne}:{valeur}")
