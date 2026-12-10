# Backlog — `socle-verifier-tout` au vert (2026-12-10)

Commande : `uv run socle-verifier-tout` depuis la racine du dépôt (environnement du dépôt). Lancée avec
`uv run --project ../socle-socio-fiscal …`, l'assemblage échoue faute de `nbformat` dans
l'environnement du socle : ce n'est pas une panne du dépôt.

## Fait

- [x] **`references_coherentes` : 18 → 0.**
  - 17 divergences (9 clés arabes : `lf-1978`, `loi68-8`, `lfc-2008`, `lfc-2014`, `loi82-71`,
    `lfc-2016`, `lfc-2017`, `lfc-2018`, `lfc-2019`) sont héritées du précis, qui les tolérait dans
    `scripts/references_tolerances.yml` (déclarées le 2026-11-01). Les notices arabes des repères
    devant rester identiques à celles du précis (`tests/test_identite_precis.py`), le fichier a été
    repris tel quel à la racine, sous le nom attendu par le socle : `references_tolerances.yml`.
  - `bct-ra-2024` (ajout des repères, `site/ar/references.json`, hors contrôle d'identité) : la
    notice racine renvoyait au rapport en français. Elle est alignée sur celle du volume compensation
    (édition arabe, `RA_2024_ar.pdf`, HTTP 200 le 2026-12-10). Le total 11 479,5 cité par les
    résidus de `compte-apu` y est relevé p. 83 du PDF arabe.
- [x] **`jargon_depouillement` : 1 → 0.** `site/fr/retraites/_secteur_prive.qmd` (note de lecture de
  `fig_rsna_taux_equilibre`) : « pour lesquelles aucune donnée n'a été retrouvée » devient « qu'aucune
  des deux sources ne couvre ». L'annexe de la Banque mondiale couvre 1980 et 1985-1991 ; la série de
  la caisse commence en 2000.

## Reports

- [ ] **Édition arabe, même tournure** : `site/ar/retraites/_secteur_prive.qmd` l. 691, « التي لم يتم
  العثور على بيانات لها ». À reprendre d'après le nouveau français par la session de l'édition arabe :
  le fichier est en cours chez elle (non commité le 2026-12-10). Le contrôle de jargon ne lit que le
  français.
- [ ] **Lever les 9 tolérances arabes** : unifier chaque notice d'après le fascicule arabe (adresse
  `…A/Ja….pdf`, recueil, pagination). Cela suppose soit de corriger le précis, soit d'admettre une
  exception à `test_references_recopiees_verbatim`. Décision humaine ou bibliographe. Pistes : le
  catalogue JORT (`jort_rechercher`, langue ar) donne pour `loi68-8` 252-254, `lfc-2008` 4165-4177,
  `lfc-2014` 2183-2232, `loi82-71` 1737 et `lfc-2019` 4266-4274. Ce sont des paginations du
  catalogue, identiques en fr et en ar, à confirmer sur le fascicule. Pour `lf-1978`, les articles
  vont de 3599 à 3618. Le titre arabe de `loi68-8` est à fixer d'après le JORT arabe.
- [ ] **Recette, budget de page dépassé** (vu le 2026-12-10, masqué jusque-là par la panne
  d'assemblage) : `fr/energie/_energie.html` 2 440 ko, `fr/entreprises_publiques/_offices.html`
  2 530, `_secteur_financier.html` 4 054, `_transports.html` 3 106, `fr/industrie/_industrie.html`
  2 352. SVG de ces volumes régénérés par d'autres sessions (non commités).
- [ ] **Golden, contenu modifié** : 11 pages `fr/*/_glossaire.html` et 4 chapitres `fr/fiscalite/`
  (`_impot_revenu`, `_impot_societes`, `_timbre_enregistrement`, `_tva`). Cela suit les modifications
  en cours de `glossaire.yml` (+7 014 lignes, non commité) et le barème IRPP (8d61a00). Régénérer
  le golden une fois ces travaux commités, pas avant.
