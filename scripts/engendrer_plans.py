#!/usr/bin/env python3
"""Engendre deux pages de PLAN à partir de l'accueil (`index.qmd`) : par les comptes (A), par thème (B).

    uv run python scripts/engendrer_plans.py

But : offrir, sans déplacer aucun volume, deux entrées dans la table des matières (RFC 0001) :
le plan A par les comptes, structure du recueil, et le plan B thématique, aide à la lecture.
La « voie mixte », qui reprenait la table B avec un lien vers le sommaire par les comptes, a été
supprimée le 29/11/2026 : ce lien est désormais une phrase de la page B.
Les descriptions de volume ne sont pas recopiées : on réutilise les BLOCS de l'accueil,
simplement réordonnés selon `site/fr/parties.yml`. Le reste du site est identique.

Entrées, pour chaque édition (`fr`, `ar`) qui a un `parties.yml` :
  site/<lg>/index.qmd    — source unique des blocs de volume (lien + description) ;
  site/<lg>/parties.yml  — les deux plans : parties ordonnées, volumes, chapôs, à-venir ;
  structure-<lg>.yml     — manifeste, que le plan A doit suivre.
Sorties (pages générales) :
  site/<lg>/plan-comptes.qmd, plan-thematique.qmd.

Une vue absente d'une édition (ex. `vue-comptes` en arabe) se déclare dans son `parties.yml` avec
`href:` (lien vers l'autre édition). Le libellé du sélecteur est `libelle_vues:` (défaut français).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "site" / "fr"
INDEX = FR / "index.qmd"
PARTIES = FR / "parties.yml"
MANIFESTE = RACINE / "structure-fr.yml"
LANGUES = ("fr", "ar")
LIBELLE_VUES = "Vues du recueil"


def dossier(langue: str) -> Path:
    return RACINE / "site" / langue


def blocs_de_volume(index: Path = INDEX) -> dict[str, str]:
    """Découpe le `.sommaire-parties` de l'accueil en blocs, un par volume existant.

    La clé est le dossier du volume (`./cadre/` → `cadre`). Le bloc garde la puce,
    le lien et sa description indentée, tels quels.
    """
    texte = index.read_text(encoding="utf-8")
    m = re.search(r"::: \{\.sommaire-parties\}\n(.*?)\n:::", texte, re.S)
    if not m:
        sys.exit("index.qmd : bloc .sommaire-parties introuvable.")
    corps = m.group(1)
    lignes = corps.split("\n")
    blocs: dict[str, str] = {}
    cle = None
    tampon: list[str] = []

    def ferme():
        if cle is not None:
            blocs[cle] = "\n".join(tampon).rstrip()

    # volume de l'édition (`./cadre/`) ou volume d'une autre édition (`../fr/cadre/`)
    debut = re.compile(r"^- \[[^\]]+\]\((?:\./|\.\./[a-z]{2}/)([a-z_]+)/\)")
    for ligne in lignes:
        d = debut.match(ligne)
        coupe = d or ligne.startswith("### ") or ligne.startswith("- [") or ligne.startswith("Voir aussi") or ligne.startswith("Pour ")
        if coupe:
            ferme()
            cle = d.group(1) if d else None
            tampon = [ligne] if d else []
        elif cle is not None:
            tampon.append(ligne)
    ferme()
    return blocs


def rend_plan(plan: dict, blocs: dict[str, str], selecteur: str) -> str:
    lignes: list[str] = []
    lignes.append("---")
    lignes.append(f"title: \"{plan['titre']}\"")
    if plan.get("sous_titre"):
        lignes.append(f"subtitle: \"{plan['sous_titre']}\"")
    lignes.append("format:")
    lignes.append("  html:")
    lignes.append("    include-in-header: ../accueil.html")
    lignes.append("---")
    lignes.append("")
    lignes.append(selecteur)
    lignes.append("")
    if plan.get("intro"):
        lignes.append(plan["intro"])
        lignes.append("")
    lignes.append("::: {.sommaire-parties}")
    lignes.append("")
    for partie in plan["parties"]:
        lignes.append(f"### {partie['titre']}")
        lignes.append("")
        if partie.get("chapo"):
            lignes.append(partie["chapo"])
            lignes.append("")
        for cle in partie.get("volumes", []):
            if cle not in blocs:
                sys.exit(f"parties.yml : volume « {cle} » absent de l'accueil.")
            lignes.append(blocs[cle])
            lignes.append("")
        for av in partie.get("a_venir", []):
            lignes.append(f"- {av}")
            lignes.append("")
        if partie.get("voir_aussi"):
            lignes.append(partie["voir_aussi"])
            lignes.append("")
    lignes.append(":::")
    lignes.append("")
    return "\n".join(lignes)


def construire_selecteur(vues: list, libelle: str = LIBELLE_VUES):
    """Rend une fonction `courant -> markdown du sélecteur`, partagée par engendrer_plans et vues."""
    def pour(courant: str) -> str:
        items = []
        for v in vues:
            if v["id"] == courant:
                items.append(f"**{v['onglet']}**")
            else:
                items.append(f"[{v['onglet']}]({v.get('href') or v['id'] + '.html'})")
        return (
            "::: {.selecteur-plan}\n"
            f"**{libelle}** : "
            + " · ".join(items)
            + "\n:::"
        )
    return pour


def verifier_plan_comptes(plans: list, manifeste: Path = MANIFESTE) -> None:
    """Le plan A est la structure du site : ses volumes, dans l'ordre, sont ceux du manifeste
    (`structure-<lg>.yml`, qui engendre l'accueil). Un écart arrête le script."""
    m = yaml.safe_load(manifeste.read_text(encoding="utf-8"))
    attendu = [[v["slug"] for v in p["volumes"]] for p in m["parties"]]
    for plan in plans:
        if plan["id"] == "plan-comptes":
            lu = [p.get("volumes", []) for p in plan["parties"]]
            if lu != attendu:
                sys.exit(f"parties.yml : le plan « plan-comptes » ne suit pas les parties de {manifeste.name}\n"
                         f"  manifeste : {attendu}\n  plan      : {lu}")


def engendrer(langue: str) -> None:
    rep = dossier(langue)
    conf = yaml.safe_load((rep / "parties.yml").read_text(encoding="utf-8"))
    plans = conf["plans"]
    verifier_plan_comptes(plans, RACINE / f"structure-{langue}.yml")
    blocs = blocs_de_volume(rep / "index.qmd")

    # Sélecteur commun à toutes les vues (parties.yml « vues »), l'actuelle en gras.
    vues = conf.get("vues") or [{"id": p["id"], "onglet": p["onglet"]} for p in plans]
    selecteur_pour = construire_selecteur(vues, conf.get("libelle_vues", LIBELLE_VUES))

    for p in plans:
        sortie = rep / f"{p['id']}.qmd"
        sortie.write_text(rend_plan(p, blocs, selecteur_pour(p["id"])), encoding="utf-8")
        print(f"→ {sortie.relative_to(RACINE)}  ({len(p['parties'])} parties)")


def langues() -> list[str]:
    return [lg for lg in LANGUES if (dossier(lg) / "parties.yml").exists()]


def cibles_plans() -> list[Path]:
    out = []
    for lg in langues():
        conf = yaml.safe_load((dossier(lg) / "parties.yml").read_text(encoding="utf-8"))
        out += [dossier(lg) / f"{p['id']}.qmd" for p in conf["plans"]]
    return out


def main() -> int:
    for lg in langues():
        engendrer(lg)
    return 0


def verifier(cibles: list[Path], moteur) -> int:
    """Régénère `cibles` par `moteur`, compare à l'état précédent, restaure ; 1 si une page est périmée."""
    avant = {c: c.read_bytes() if c.exists() else None for c in cibles}
    try:
        moteur()
        perimees = [c for c in cibles if c.read_bytes() != avant[c]]
    finally:
        for c, b in avant.items():
            if b is not None:
                c.write_bytes(b)
    for c in perimees:
        print(f"périmée : {c.relative_to(RACINE)} (relancer le script qui l'engendre)")
    return 1 if perimees else 0


if __name__ == "__main__":
    if "--verifier" in sys.argv:
        raise SystemExit(verifier(cibles_plans(), main))
    raise SystemExit(main())
