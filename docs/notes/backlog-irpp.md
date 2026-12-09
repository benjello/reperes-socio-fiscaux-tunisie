# Backlog — repères socio-fiscaux Tunisie (IRPP)

État au montage initial sur le socle. La page IRPP a été **réduite au barème** (de l'héritage
cédulaire/CPE à l'IRPP 1990/2017/2025) ; le reste du chapitre du précis reste à porter.

## Sections du précis non encore portées (fidélité : à recopier)
Toutes présentes dans `precis/fr/fiscalite/_impot_revenu.qmd`, coupées ici car dépendantes de
l'infrastructure de figures **propre à la Tunisie** (voir ci-dessous) :
- « Comment se calcule l'IRPP » (mécanique, formules) ;
- barème année par année en **dinars constants** (`@fig-irpp-annuel`) — nécessite les séries IPC ;
- évolution de l'assiette et des **7 catégories** de revenu ;
- déductions pour charges de famille ; minimum d'impôt ; recouvrement ;
- **régime forfaitaire** et auto-entrepreneur ; revenus de l'**épargne et du capital** ;
- contribution sociale de solidarité ; réformes texte par texte ; longue période / rendement.

## Dépendances à trancher (propre Tunisie vs socle)
- Figures du précis : `scripts/figtools.py`, `scripts/openfisca_tables.py`, `scripts/figures/*`,
  `scripts/dinars_constants.py`, `scripts/taux_bareme.py`. Décider, pour chacune, port vers le socle
  (générique) ou vendoring local (propre TN). Voir le compte rendu, liste A/B.
- Séries macro (IPC, rendement de l'IRPP) : à cataloguer via `socle.serie` + `tunisia-data`.

## Écarts assumés avec le précis (branchement socle)
- L'onglet « Base législative » des tableaux (précis) renvoie à l'explorateur de paramètres du
  modèle ; retiré ici (règle « aucune mention du modèle »). La base légale vient de
  `dispositifs/irpp.yml` via `socle.dispositif`.
- Barème **lu** dans openfisca-tunisia (`impot_revenu.bareme`,
  `impot_revenu.contribution_personnelle_etat.bareme`) mais jamais cité dans le publié.

## À reconstituer (déjà noté par le précis)
- Tarifs de la CPE antérieurs à 1962 et lois de finances 1967-1979 non dépouillées (JORT/pist.tn).
- Seuil de la tranche à 0 % rapporté au SMIG (série à construire, `tunisia-data`).

## Figure « IRPP année par année » remontée au socle (2026-12-09)
- [x] Calcul, vues et tableau dans `socle.bareme_reel` (+ `socle.monnaie_constante`) ;
  `site/{fr,ar}/fiscalite/figures/baremes_revenu.py` n'en garde que les paramètres ;
  `scripts/dinars_constants.py`, `scripts/taux_bareme.py` délèguent leur calcul au socle ; monnaie
  (`rr_*`) posée par `set_ui` dans `scripts/figtools.py`. Sorties identiques (tableau, SVG), sauf le
  Markdown arabe (taux marginaux à 1 décimale au lieu de 2, défaut corrigé).
- [x] Socle a86ce9e poussé, verrou mis à jour ; sorties revérifiées avec le socle verrouillé
  (identiques). La page arabe n'importe pas `baremes_revenu` ; le `_freeze` fr est inchangé, aucun
  re-rendu requis.
