#!/usr/bin/env python3
"""Bascule d'un volume AR : copie verbatim de precis/ar/<slug> -> site/ar/<slug>,
ajoute les ressources AR (rtl.scss, legendes.scss, legendes.html propre, csl) et
APPLIQUE LE MÊME SCRUB OPENFISCA que la bascule FR (invariant : jamais le modèle
OpenFisca dans le publié).

Le scrub ne touche que des commentaires/TODO en français recopiés tels quels dans
les .qmd arabes (le corps arabe n'est pas traduit ni modifié) :
  - « openfisca-tunisia#438 et #459 »  -> « réf. interne »      (renvois d'issues)
  - « openfisca-tunisia 0.111 », etc.  -> « paramétrage interne » (versions du modèle)
  - « scripts/openfisca_tables.py »    : évité en prenant la legendes.html FR déjà nettoyée.
Le `import openfisca_tables as ot` des cellules python reste (cellule non échoée ; 0 au publié,
comme en FR).
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PRECIS_AR = (RACINE / ".." / "precis-socio-fiscal-tunisie" / "precis" / "ar").resolve()
PRECIS_FR = (RACINE / ".." / "precis-socio-fiscal-tunisie" / "precis" / "fr").resolve()
PRECIS_ROOT = (RACINE / ".." / "precis-socio-fiscal-tunisie" / "precis").resolve()
# Sous-dossiers « techniques » d'un volume : ne pas hériter du FR (chacun a les siens).
SKIP_HERIT = {"figures", "figdata", "tables", "_fig", "public", ".quarto", "_freeze", "filtres"}
RTL_SRC = PRECIS_AR / "remunerations_publiques" / "rtl.scss"
LEGENDES_HTML_FR = RACINE / "site" / "fr" / "retraites" / "legendes.html"  # version nettoyée
CSL_SRC = RACINE / "site" / "ar" / "precis-ar.csl"  # copie durable (identique à l'asset socle)

EXCLUDE = {"_quarto.yml", "public", ".quarto", "_freeze"}


def scrub(text: str) -> str:
    # URL github d'issue : https://github.com/openfisca/openfisca-tunisia/issues/NNN
    text = re.sub(r"https?://github\.com/openfisca/openfisca-tunisia/issues/(\d+)",
                  r"https://github.com/réf. interne #\1", text)
    # chemin openfisca/openfisca-tunisia#NNN
    text = re.sub(r"openfisca/openfisca-tunisia#\S+", "réf. interne", text)
    # renvois d'issues openfisca-tunisia#NNN (et #NNN)
    text = re.sub(r"openfisca-tunisia#\S+(?: et #\S+)*", "réf. interne", text)
    # versions du modèle « openfisca-tunisia X.Y[.Z] »
    text = re.sub(r"openfisca-tunisia \d+(?:\.\d+)+", "paramétrage interne", text)
    # tout autre renvoi en prose « openfisca-tunisia » restant
    text = re.sub(r"openfisca-tunisia", "paramétrage interne", text)
    return text


def bascule(slug: str) -> None:
    src = PRECIS_AR / slug
    dst = RACINE / "site" / "ar" / slug
    if not (src / "index.qmd").exists():
        print(f"  !! {slug}: pas d'index.qmd dans precis/ar — ignoré")
        return
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    for item in src.iterdir():
        if item.name in EXCLUDE:
            continue
        if item.is_dir():
            shutil.copytree(item, dst / item.name)
        else:
            shutil.copy2(item, dst / item.name)
    # Données neutres en langue : certains volumes (ex. fiscalite) lisent des sous-dossiers
    # de séries (tva/, timbre/, douane/, incitations/) présents uniquement dans l'arbre FR
    # (precis/ar y renvoie par symlink pour figures/tarifs, mais pas pour ces dossiers de
    # données). On hérite du FR tout sous-dossier de données absent côté AR.
    frdir = PRECIS_FR / slug
    if frdir.is_dir():
        for item in frdir.iterdir():
            if item.is_dir() and item.name not in SKIP_HERIT and not (dst / item.name).exists():
                shutil.copytree(item, dst / item.name)
    # ressources AR
    shutil.copy2(RTL_SRC, dst / "rtl.scss")
    shutil.copy2(PRECIS_ROOT / "legendes.scss", dst / "legendes.scss")
    shutil.copy2(LEGENDES_HTML_FR, dst / "legendes.html")  # déjà scrubbée (sans openfisca_tables.py)
    shutil.copy2(CSL_SRC, dst / "precis-ar.csl")
    # scrub openfisca dans tous les .qmd
    n = 0
    for qmd in dst.rglob("*.qmd"):
        t = qmd.read_text(encoding="utf-8")
        s = scrub(t)
        if s != t:
            qmd.write_text(s, encoding="utf-8")
            n += 1
    print(f"  ok {slug}: copié + {n} .qmd scrubbé(s)")


if __name__ == "__main__":
    for slug in sys.argv[1:]:
        bascule(slug)
