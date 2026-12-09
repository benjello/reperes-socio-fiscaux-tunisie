# En attente — PIB de l'INS : millésime épinglé et copies périmées (09/12/2026)

Signalement du chantier « veille / pivots » de `tunisia-data`. À verser au backlog
(`backlog-reprise-precis-transverse.md`, et `backlog-bascule-caisses.md` pour le point caisses)
par l'archiviste. Rien n'a été modifié dans les données ou les pages des repères ; seul
`pivots.lock.yml` a été ajouté à la racine.

## Constat

- L'INS a mis à jour ses comptes annuels (page `statistiques/73`, « mise à jour 03-08-2026 ») :
  PIB courant 2023 149 733,8 → 149 793,6 MD ; 2024 159 760,6 → 159 852,7 MD ; 2025 171 642,1 MD.
- **Les séries principales des repères suivent déjà ce millésime** : `pib-courant-par-base`,
  `pib-courant-enchaine`, `denominateurs-depenses-etat-pib` viennent de l'édition PDF 2021-2025
  des Comptes de la nation, qui porte les mêmes chiffres.
- Millésime épinglé dans `pivots.lock.yml` : `pib-courant-ins` = `2026-08-03`. Contrôle :
  `uv run --project ../socle-socio-fiscal socle-pivots --etat` (convention :
  `socle-socio-fiscal/docs/conventions/pivots.md`).

## Copies de l'ancien PIB relevées par `socle-pivots --etat`

Exclues à bon droit (raison dans `pivots.lock.yml`) : `cnat-pib-nominal` et `cnat-secteurs-controles`
(toutes éditions côte à côte), `bct-pib-emplois-long` (relais BCT), `irpp-ratios` (PIB du ministère
des Finances, qui garde l'édition 2020-2024 : voir `tunisia_data/build/irpp.py`).

Restent signalées, **à trancher par le chantier caisses** :

- [ ] `site/{fr,ar}/caisses/figdata/fig_caisses_s1314_organismes.csv` (2023 et 2024) et
      `fig_cnss_comptes_post_2004.csv` (2023) : le dénominateur PIB est pris dans `irpp-ratios`,
      donc **PIB du ministère des Finances**, en retard d'une édition sur l'INS. Soit passer à
      `pib-courant-par-base` (INS, édition en vigueur), soit garder le PIB du ministère et le dire
      dans la figure, puis ajouter ces fichiers à `ignorer` avec la raison.

## Autres suites

- [ ] Le registre des dénominateurs au PIB (`docs/notes/registre-denominateurs-pib.yml` du précis
      archivé, lu par `socle.denominateurs`) n'a pas été repris ici : le reprendre, avec le pivot et
      le millésime de chaque ratio.
- [ ] Brancher `socle-pivots --etat` dans la recette (`verifier.sh`) quand la convention sera admise.
