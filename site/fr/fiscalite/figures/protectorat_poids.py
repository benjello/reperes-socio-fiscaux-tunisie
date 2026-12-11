"""Poids de quelques impôts dans le budget de l'État tunisien sous le Protectorat (exercices 1891-1955-56).

Lit la série `protectorat-recettes-articles` (recettes réalisées par article, famille et sous-famille
d'impôt ; un exercice = un document : règlement définitif, annexe du rapport au Président de la République,
rapport d'activité, Statistique générale, Annuaire statistique). Les fonctions servent les paragraphes
« Le poids sous le Protectorat » des antécédents : droits de douane (`douane`), capitation et impôts sur le
revenu (`revenu`), monopoles (`monopoles`), taxe sur les transactions (`transactions`).

Aucun nombre en dur dans les textes : chaque valeur vient d'ici, calculée sur les montants lus.

Dénominateur commun : « recettes fiscales, monopoles compris » = somme, au titre I (ressources ordinaires),
des familles d'impôt (`FISCALES`). Les exercices où le document ne donne que des totaux de chapitre
(famille `agrege` : 1924, 1935) sont écartés. Les exercices où un document agrège une famille (sous-famille
`generique` ou `mixte` : SGT 1936-1937, Annuaire 1940-1946 pour 1939-1944) sont écartés des calculs qui
demandent le détail de cette famille.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[4] / "scripts"
sys.path.insert(0, str(_SCRIPTS))
import figtools  # noqa: E402

SERIE = "protectorat-recettes-articles"
FISCALES = ["personnelle_revenu", "fonciers_agricoles", "patentes", "timbre_enregistrement", "douane",
            "consommation", "transactions", "monopoles"]
# Hors du dénominateur : droits de ports, sanitaires et de navigation (rémunération de services, et les ports
# concédés n'entrent au budget qu'en 1913) ; retenues sur les remises des débitants (affectées à des caisses).
HORS_FISCAL = {("douane", "maritime"), ("monopoles", "retenues_debitants")}
# Droits de douane au sens strict : hors droits de ports, sanitaires et de navigation (`maritime`), produits
# accessoires (magasinage, plombage) et amendes.
DOUANE = ["importation", "exportation", "extraction", "statistique", "formalites_importation",
          "formalites_exportation", "generique"]
FORMALITES = ["formalites_importation", "formalites_exportation"]
# Impôts sur le revenu : contribution personnelle d'État et impôts cédulaires (hors patente).
REVENU = ["contribution_personnelle", "traitements_salaires", "valeurs_mobilieres", "benefices"]
# Produits des monopoles proprement dits (hors amendes et retenues sur les remises des débitants).
PRODUITS_MONOPOLES = ["tabacs", "sel", "allumettes", "poudres", "cartes", "the", "cafe", "generique"]


def _articles() -> pd.DataFrame:
    d = figtools.series(SERIE)
    d = d[d.titre.astype(str) == "I"].copy()
    d["exercice"] = d.exercice.astype(str)
    d["MF"] = d.montant_F / 1e6
    return d


def _ordre(ex) -> list[str]:
    return sorted(set(ex), key=lambda e: (int(str(e)[:4]), str(e)))


def _calendrier(d: pd.DataFrame) -> pd.Series:
    return d.groupby("exercice").calendrier.first()


def _tableau(d: pd.DataFrame, famille: str) -> pd.DataFrame:
    """Montants (MF) de la famille par sous-famille et par exercice, plus le total fiscal."""
    detaille = d.groupby("exercice").famille.apply(lambda f: not (f == "agrege").any())
    ex = [e for e in _ordre(d.exercice) if detaille.get(e, False)]
    hors = pd.Series(list(zip(d.famille, d.sous_famille)), index=d.index).isin(HORS_FISCAL)
    fisc = d[d.famille.isin(FISCALES) & ~hors].groupby("exercice").MF.sum().reindex(ex)
    t = (d[d.famille == famille].pivot_table(index="exercice", columns="sous_famille", values="MF",
                                             aggfunc="sum").reindex(ex).fillna(0.0))
    t["fiscal"] = fisc
    return t


def _ex(e: str, cal: pd.Series) -> str:
    """Libellé d'exercice, avec la durée quand elle est particulière."""
    c = cal.get(e)
    if c is None or pd.isna(c) or str(c) in ("", "nan"):
        return e
    return f"{e} ({str(c).replace(f'exercice {e} ', 'exercice ')})"


def _cols(t: pd.DataFrame, cols: list[str]) -> pd.Series:
    return t[[c for c in cols if c in t.columns]].sum(axis=1)


def douane() -> dict:
    """Droits de douane : part dans les recettes fiscales, monopoles compris ; sortie contre entrée au
    premier exercice ; taxe de formalités douanières rapportée aux droits d'importation."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "douane")
    t["douane"] = _cols(t, DOUANE)
    t["part"] = t.douane / t.fiscal * 100
    premier, dernier = t.index[0], t.index[-1]
    avant = [e for e in t.index if int(e[:4]) <= 1913]  # jusqu'à la Grande Guerre
    an_max = t.part.idxmax()
    f = t[_cols(t, FORMALITES) > 0].copy()
    f["formalites"] = _cols(f, FORMALITES)
    f["ratio"] = f.formalites / f.importation
    an_f = f.ratio.idxmax()
    return {
        "n": len(t), "premier": premier, "dernier": dernier,
        "part_premier": float(t.part.loc[premier]), "part_dernier": float(t.part.loc[dernier]),
        "part_max": float(t.part.max()), "an_max": _ex(an_max, cal),
        "fin_avant": avant[-1], "part_fin_avant": float(t.part.loc[avant[-1]]),
        "sortie_premier": float(t.exportation.loc[premier]),
        "entree_premier": float(t.importation.loc[premier]),
        "import_fin_avant": float(t.importation.loc[avant[-1]]),
        "douane_fin_avant": float(t.douane.loc[avant[-1]]),
        "formalites_premier": _ex(f.index[0], cal),
        "an_formalites": _ex(an_f, cal), "formalites": float(f.formalites.loc[an_f]),
        "import_formalites": float(f.importation.loc[an_f]), "ratio_formalites": float(f.ratio.max()),
        "formalites_dernier": float(f.formalites.loc[dernier]),
        "import_dernier": float(t.importation.loc[dernier]),
        "table": t,
    }


def revenu() -> dict:
    """Medjba (capitation) jusqu'en 1913, taxe personnelle ensuite ; impôts sur le revenu (contribution
    personnelle d'État et cédulaires) : premier exercice au budget et part au dernier exercice."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "personnelle_revenu")
    t["revenu"] = _cols(t, REVENU)
    med = t[t.medjba > 0]
    tp = t[t.get("taxe_personnelle", 0) > 0]
    # Exercices où la medjba est encore l'impôt de capitation (avant la taxe personnelle).
    capit = med[med.index.map(lambda e: e < tp.index[0])]
    part_med = capit.medjba / capit.fiscal * 100
    detail = t[(t.get("mixte", 0) == 0)]
    rev = detail[detail.revenu > 0]
    return {
        "med_premier": capit.index[0], "med_dernier": capit.index[-1],
        "med_min": float(capit.medjba.min()), "med_max": float(capit.medjba.max()),
        "part_med_premier": float(part_med.iloc[0]), "part_med_dernier": float(part_med.iloc[-1]),
        "tp_premier": tp.index[0], "tp_montant": float(tp.taxe_personnelle.iloc[0]),
        "med_reliquat": float(t.medjba.loc[tp.index[0]]),
        "tp_dernier": tp.index[-1],
        "vm_premier": t[t.get("valeurs_mobilieres", 0) > 0].index[0],
        "cpe_premier": t[t.get("contribution_personnelle", 0) > 0].index[0],
        "ts_premier": t[t.get("traitements_salaires", 0) > 0].index[0],
        "rev_dernier": _ex(rev.index[-1], cal), "revenu_dernier": float(rev.revenu.iloc[-1]),
        "part_rev_dernier": float(rev.revenu.iloc[-1] / rev.fiscal.iloc[-1] * 100),
        "patente_dernier": float(d[(d.exercice == rev.index[-1]) & (d.famille == "patentes")].MF.sum()),
        "table": t,
    }


def monopoles() -> dict:
    """Produits des monopoles : part dans les recettes fiscales et part du tabac, aux exercices où le
    document détaille les produits ; entrée du thé."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "monopoles")
    t["produits"] = _cols(t, PRODUITS_MONOPOLES)
    non_ventile = [e for e in t.index if t.get("generique", pd.Series(0.0, index=t.index)).loc[e] > t.produits.loc[e] / 2]
    # Détail par produit : écarter les exercices où le produit non ventilé fait plus de la moitié.
    t = t[t.get("generique", 0) <= t.produits / 2].copy()
    t["part"] = t.produits / t.fiscal * 100
    t["part_tabac"] = t.tabacs / t.produits * 100
    premier, dernier = t.index[0], t.index[-1]
    the = t[t.get("the", 0) > 0]
    return {
        "n": len(t), "premier": premier, "dernier": _ex(dernier, cal),
        "part_premier": float(t.part.loc[premier]), "part_dernier": float(t.part.loc[dernier]),
        "part_min": float(t.part.min()), "part_max": float(t.part.max()),
        "an_min": _ex(t.part.idxmin(), cal), "an_max": _ex(t.part.idxmax(), cal),
        "tabac_min": float(t.part_tabac.min()), "tabac_max": float(t.part_tabac.max()),
        "the_premier": the.index[0],
        "lacune": [e for e in non_ventile if e < the.index[0] and int(e[:4]) > 1900], "the_dernier": float(t.the.loc[dernier] / t.produits.loc[dernier] * 100),
        "tabac_dernier": float(t.part_tabac.loc[dernier]),
        "table": t,
    }


def transactions() -> dict:
    """Taxe sur les transactions (1948-) puis taxes à la production et à la consommation (1955-56) :
    montant et part dans les recettes fiscales, monopoles compris ; rang parmi les articles."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "transactions")
    t = t[t[[c for c in t.columns if c != "fiscal"]].sum(axis=1) > 0].copy()
    t["total"] = t.drop(columns="fiscal").sum(axis=1)
    t["part"] = t.total / t.fiscal * 100
    premier, dernier = t.index[0], t.index[-1]
    plein = t.index[1]  # premier exercice entier après l'institution
    # Rang de la taxe sur les transactions parmi les articles de l'exercice le plus récent.
    x = d[(d.exercice == dernier) & d.famille.isin(FISCALES)].sort_values("MF", ascending=False)
    tabac = float(x[x.sous_famille == "tabacs"].MF.sum())
    return {
        "premier": _ex(premier, cal), "plein": _ex(plein, cal), "dernier": _ex(dernier, cal),
        "montant_premier": float(t.total.loc[premier]), "montant_plein": float(t.total.loc[plein]),
        "part_plein": float(t.part.loc[plein]), "part_dernier": float(t.part.loc[dernier]),
        "tt_dernier": float(t.transactions.loc[dernier]),
        "production_dernier": float(t.get("production", pd.Series(0.0, index=t.index)).loc[dernier]),
        "consommation_dernier": float(t.get("consommation", pd.Series(0.0, index=t.index)).loc[dernier]),
        "premier_article": x.iloc[0].poste, "tabac_dernier": tabac,
        "table": t,
    }


if __name__ == "__main__":
    for f in (douane, revenu, monopoles, transactions):
        r = f()
        print(f.__name__, {k: (round(v, 1) if isinstance(v, float) else v)
                           for k, v in r.items() if k != "table"})
