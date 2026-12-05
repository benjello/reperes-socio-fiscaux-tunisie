# Porter le contenu du précis dans les repères : méthode et lots (2026-12-05)

Liste qui fait foi : `precis-a-porter.tsv` (292 fichiers sous `precis/`, diff `676ed354` →
`origin/master` du précis). Le précis local est sur `origin/master` (`c715bfba`) ; `676ed354` reste
lisible (objet présent, hors de toute branche).

## Méthode

Pour un fichier déjà présent dans les repères, on fusionne en 3 voies :
- base : `git show 676ed354:precis/<f>`, la version d'où vient la copie des repères ;
- ours : `site/<f>`, la copie des repères ;
- theirs : `git show origin/master:precis/<f>`.

Outil : `diff3 -m ours base theirs` (`git merge-file` est bloqué par la garde d'outils). Si la copie des
repères est identique à la base, on copie simplement `theirs`.

**Fichiers engendrés, ne pas fusionner** : `site/fr/index.qmd` et `site/<lg>/<vol>/_quarto.yml` sont
écrits par `socle-structurer` depuis `structure-fr.yml`. Les changements du précis sur ces fichiers se
reportent dans le manifeste (lot C).

**Vocabulaire** : le précis a remplacé « précis » par « ouvrage » ; les repères disent « recueil ».
**Décision (humaine) : « recueil ».** Appliqué le 2026-12-05 à `site/fr` et `scripts/` (hors
`entreprises_publiques`) : « l'ouvrage » → « le recueil », « de l'ouvrage » → « du recueil »,
« à l'ouvrage » → « au recueil », « cet ouvrage » → « ce recueil » ; gardés : « l'ouvrage de Dafflon
et Gilbert » et les pluriels (« autres ouvrages », bibliographie). À refaire sur chaque fichier porté
ensuite (volumes `energie`, `industrie`, `logement`, fichiers EP).

## Lot 1 : les 84 fichiers existants (fusion faite, NON commitée, NON rendue)

Hors `entreprises_publiques` (13 fichiers, autre session) : 71 fichiers.
- 50 identiques à la base : remplacés par `theirs`. Parmi eux, les 7 pages générales copiées le
  04/12 et jamais commitées (`annexe-budget-etat`, `annexe-dette-publique`, `annexe-sources`,
  `comment-lire`, `correspondance-instruments`, `index-institutions`, `principes-structure`) : mises
  au niveau d'`origin/master`.
- 13 fusions sans conflit, dont `figures/annexe_budget.py` (l'écart voulu des repères,
  `table_missions_execute()` sans colonnes `fichier` et `page_pdf`, est conservé).
- 8 conflits résolus :
  - 4 `_glossaire.qmd` (education, environnement, informel, transport) : version des repères (volume
    sans édition arabe) ;
  - `comment-constitue.qmd` : version des repères (pas de mention du modèle), reste du précis
    (« ouvrage ») ;
  - `annexe-comptes-nation.qmd` : version du précis (paragraphe « Des comptes vérifiés », note du
    tableau avec le reste du monde), avec la formulation des repères « chaque année se lit seule /
    se lit dans sa base » au lieu d'« instantané » ;
  - `index.qmd`, `fiscalite/_quarto.yml` : inchangés (engendrés, voir plus haut).

**Le lot 1 ne se rend pas seul.** 26 des 71 fichiers incluent `../encadres-comptes/*.md`, importent
`passage_comptes` ou renvoient à `compte-apu.html`, `correspondance-comptes.csv`,
`../energie/_energie.html`. Il faut le lot A avant tout rendu.

## Lot A : la chaîne des comptes (prérequis du lot 1)

Hors de `precis-a-porter.tsv` pour la partie `scripts/` : la liste ne couvre que `precis/`.
- scripts du précis (35 modifiés ou nouveaux sous `scripts/`) : au minimum `reconstruire_comptes.py`,
  `couverture_comptes.py`, `passage_comptes.py`, `sommaire_comptes.py`,
  `generate_correspondance_comptes.py`, `generate_cnat_secteurs.py`, `comptes_tee.py`,
  `reconstruire_secteurs.py`, `etendue_postes.py`, `expliquer_residus.py`, `engendrer_plans.py`,
  `vues.py` ; leurs tests (`tests/test_passage_comptes.py`, `test_reconstruire_comptes.py`…).
  Chemins à adapter : `precis/fr` → `site/fr`, `precis/_seriescache` → cache des repères
  (`data/seriescache`). Question : socle ou repères (générique ou propre à la Tunisie) ?
- registres et sorties : `postes-comptables.csv`, `postes-etendue.csv`, `sommaire-comptes.csv`,
  `correspondance-comptes.csv`, `annee-reference.yml`, `compte-apu-*.csv`, `compte-couverture-*.csv`,
  `compte-secteurs-*.csv` ;
- séries : `cnat-secteurs` (et bases 1997, 1983) dans le cache des repères ;
- `encadres-comptes/` (61 fichiers, engendrés par `reconstruire_comptes.py`) ;
- pages : `compte-apu`, `compte-secteurs`, `correspondance-comptes`, `sommaire-comptes`,
  `plan-comptes`, `vue-comptes`, `plan-thematique`, `series-longues` (+ `figures/series_longues.py`).

### Lot A, état du 2026-12-05 (suite) : A1 copié, NON commité, NON rendu

**Décision (humaine)** : les scripts des comptes vont **aux repères** (`scripts/`), pas au socle : ils
sont propres à la Tunisie (format de l'INS, bases 2015/1997/1983, entrepôt `tunisia-data`, résidus
expliqués par des séries du MinFin et de la BCT). Un noyau générique (rattachement poste → case
SCN, couverture, justesse, identités du TEE) pourra être extrait au socle plus tard (backlog).

Découpage : **A1** = la chaîne proprement dite ; **A2** = `engendrer_plans`, `vues`,
`qa_reconstruction_couverture` et pages `plan-comptes`, `plan-thematique`, `vue-comptes`, reporté au
lot C (`engendrer_plans` écrit `index.qmd`, engendré par `socle-structurer`, et lit `parties.yml`).

Fait (A1) :
- `scripts/` : 10 scripts + `fichiers_entrepot.py` ; chemins `precis/fr` → `site/fr`,
  `precis/_seriescache` → `data/seriescache` ;
- `tests/` : 8 tests (`test_cnat_secteurs`, `test_couverture_comptes`, `test_etendue_postes`,
  `test_expliquer_residus`, `test_passage_comptes`, `test_reconstruire_comptes`,
  `test_fichiers_entrepot`, `test_correspondance`) : 62 passent, 2 échouent (voir blocage) ;
- `data/seriescache` : 31 fichiers absents copiés (séries `cnat-*` dont `cnat-secteurs` et bases
  1997/1983, `cnat-tee`, `cnat-tof`, séries du registre, `raccord-scn-*`, `fichiers-entrepot.yml`) ;
  26 entrées ajoutées à `catalog.snapshot.yml` (ajout seul, entrées existantes intactes) ;
  `budget-recettes-totales.csv` et `finances-locales-communes-agregats.csv` mis au niveau du précis
  (copie des repères = base), entrée de catalogue de la seconde reprise du précis puis
  `reserves_lecteur.py` réappliqué (catalogue à jour) ;
- `site/fr` : registres et sorties CSV, `annee-reference.yml`, `encadres-comptes/` (61), pages
  `compte-apu`, `compte-secteurs`, `correspondance-comptes`, `sommaire-comptes`, `series-longues`,
  `figures/series_longues.py` : 86 fichiers, identiques à l'octet à `origin/master` ; les scripts
  relancés les reproduisent. Les 5 pages ajoutées à `pages_generales` de `structure-fr.yml`.

**Blocage du rendu** : la chaîne des comptes renvoie aux volumes du lot C. `reconstruire_comptes.py
--verifier` : 12 ancres absentes (`investissement`, `echanges`, et `sec-ep-comptes` dans
`entreprises_publiques/_emploi_comptes`, chantier de l'autre session) ;
`generate_correspondance_comptes.py` : pages visées absentes `cadre/_monnaie_credit`,
`consommation/`, `echanges/`, `energie/`, `industrie/`, `investissement/`, `logement/` ; le lot 1
(`compensation/`) renvoie 3 fois à `energie/_energie.html`. Le rendu de A1 + lot 1 suppose donc de
porter d'abord les volumes du lot C cités (tous sauf `synthese`), ou de neutraliser ces renvois.

### Lot C, état du 2026-12-05 (suite) : 4 volumes copiés, NON rendus

Décision (humaine) : porter les volumes du lot C que cite la chaîne des comptes, sans refaire les
parties. Fait : `cadre`, `consommation`, `investissement`, `echanges` copiés de `origin/master`
(sources seules, sans `_site`, `_freeze`, `figdata`) ; ajoutés à `structure-fr.yml` dans une partie
**provisoire** « VI. Le cadre et les comptes de la nation » ; `socle-structurer` relancé (seuls leurs
`_quarto.yml` et l'accueil changent). Reste après ce pas : `energie/`, `industrie/`, `logement/`
visés par `correspondance-comptes.csv`, et l'ancre `sec-ep-comptes`.

**Conflit avec le chantier entreprises publiques** : sur `origin/master`, `energie/_energie.qmd`,
`industrie/_industrie.qmd` et `logement/_habitat.qmd` sont les chapitres d'`entreprises_publiques`
**déplacés** (commits `ddbebca7`, `b54bda18`, `a759ffd9`) ; dans le volume EP du précis il ne reste
que des renvois (`_energie.qmd` +2 −933, `_industrie.qmd` +2 −871, `_habitat.qmd` +2 −416). Or la
session EP restructure `entreprises_publiques/_industrie.qmd` sur place (pilote, non commité) et tient
les repères pour source de vérité de ce volume (« énergie et industrie : pas de scission »). Porter
ces trois volumes tels quels déplacerait ses chapitres.

**Décision (humaine, option 1)** : faire le déplacement du précis, **après le commit de la session
EP** : `git mv` des fichiers restructurés des repères (`entreprises_publiques/_energie.qmd`,
`_industrie.qmd`, `_habitat.qmd`) vers `energie/`, `industrie/`, `logement/`, renvois de deux lignes
du précis laissés dans le volume EP, puis le reste des trois volumes (`index`, `_depense`, `_etudes`,
`_institutions`, `_glossaire`, `figures/`) copié de `origin/master`, et les 13 fichiers EP du lot 1
(dont `_emploi_comptes.qmd`, qui porte l'ancre `sec-ep-comptes`) fusionnés en 3 voies. La session
EP n'est pas joignable par WalkyTalky depuis cette session (autre espace) : l'humain la prévient.

### Option 1 faite (2026-12-05, suite) : `energie`, `industrie`, `logement` portés, rendus

Ordre suivi :
1. Branche EP : sources commitées sur `chantier/entreprises-publiques` (`d1fc76b` : pilote
   `_industrie.qmd`, plan, exemptions, `conservation_chapitre.py`, glossaire, `_quarto.yml`), sans le
   rendu ; travail du portage déjà fait commité sur `main` (`f5b4300`) ; fusion `ec6fd4e`.
2. `git mv` de `entreprises_publiques/{_energie,_industrie,_habitat}.qmd` vers `energie/`,
   `industrie/`, `logement/`. `_energie` et `_habitat` étaient identiques à la base : version du
   précis. `_industrie` (restructuré par la session EP, 17 conflits en 3 voies) : on a gardé la
   version des repères et rejoué les transformations mécaniques du déplacement du précis — titre
   « Les entreprises publiques de l'industrie et des mines », `from figures import` →
   `from figures.ep import`, renvois `@sec-ep-…`/`@tbl-ep-…` vers d'autres chapitres → liens
   explicites (« section « … » du livre « … » »). Script de réécriture : `scripts/renvois_chapitre_deplace.py`
   (à lancer depuis la racine), validé en le rejouant sur la base : il redonne le fichier du précis
   à une phrase près, retouchée à la main.
3. Renvois de deux lignes du précis laissés dans le volume EP (`{#sec-ep-…-renvoi}`) ; les 10
   autres fichiers EP du lot 1 (dont `_emploi_comptes.qmd`, ancre `sec-ep-comptes`) étaient
   identiques à la base : version du précis ; `_glossaire.qmd` (11 conflits) : entrées retirées
   comme dans le précis, phrase d'introduction des repères (sans édition arabe) ;
   `_glossaire.infobulles.html` : version du précis.
4. Reste des trois volumes copié d'`origin/master` (`index`, `_institutions`, `_depense`,
   `_etudes`, `_glossaire` et infobulles, `figures/` dont `ep.py`, `references.json`) ; filtres,
   légendes et CSL copiés de `cadre/` ; glossaires : liens arabes → texte (volumes sans édition
   arabe). Manifeste : les trois volumes ajoutés à la **partie IV** (politiques sectorielles),
   place provisoire commentée ; `socle-structurer` relancé.
5. « recueil » : 3 occurrences dans le volume EP (`_transports`, `_cessions`, `_emploi_comptes`) ;
   « l'ouvrage » de `energie/_energie.qmd` (ouvrage d'art, canalisations) gardé.

Vérification : `reconstruire_comptes.py --verifier` OK (plus d'ancre absente) ;
`generate_correspondance_comptes.py` sans page manquante ; pytest **67 OK** (les 2 échecs attendus
ont disparu) ; rendu complet (`socle-assembler --manifeste structure-fr.yml --racine site --sortie
site/_site`, 45 min, puis `--sans-rendu --optimiser`) ; **recette OK** (319 pages, plus
d'avertissement de lien) ; golden recapturé (319 pages). Avertissement hérité : `?@tbl-ep-enr-jalons`
(`energie/_energie`, déjà noté dans `bascule-socle-generaliste.md`).

N.B. le README (« `socle-rendre --racine . --site site` ») est périmé pour le site multi-livres :
il échoue (« not a Quarto project ») et laisse `site/_glossaire.qmd`, `site/precis.csl`. La commande
est `socle-assembler` (ci-dessus).

## Lot B : `_dev` et pages `dev-qa-*` (26 fichiers FR, 7 AR)

Pages de contrôle qualité de la reconstruction. Décision : les publier (hors manifeste ?) ou les
laisser dans l'archive.

## Lot C : nouveaux volumes et manifeste

`synthese` (13), `cadre` (11), `energie` (11), `industrie` (11), `logement` (10), `consommation` (6),
`echanges` (6), `investissement` (6), `parties.yml`. Reporter dans `structure-fr.yml` les parties du
précis (neuf parties suivant la séquence des comptes, nouvel accueil). **`industrie` touche le
pilote « industrie » de la session entreprises publiques : coordonner.** Les sous-parties de volume
(`part:` dans `fiscalite/_quarto.yml` du précis) ne sont pas gérées par le socle
(`Volume.chapitres: list[str]`) : évolution du socle à faire.

## Lot D : édition arabe

18 fichiers AR, la plupart des traductions des pages du lot A ou B. Outil de traduction copié mais
non branché (`socle-socio-fiscal/docs/heritage/precis-traduction/`).

## Lot E : déplacements vers le plan A

Après les lots A à C : `plan-par-operations-mouvements.md` (état du 25/11), à revérifier contre les
noms de fichiers et ancres des repères à ce moment-là. Questions 2 à 8 et 11 de la RFC 0001 ouvertes.

## Reports et décisions ouvertes (backlog du portage)

- [x] Volumes `cadre`, `consommation`, `investissement`, `echanges` copiés (partie VI provisoire).
- [x] `energie`, `industrie`, `logement` : option 1 faite (voir « Option 1 faite »).
- [ ] Volumes `industrie`, `energie`, `logement` en partie IV provisoire : place définitive avec le plan A.
- [x] `glossaire.yml` des repères : porte les 26 entrées des glossaires des trois volumes, définitions
      identiques (vérifié 2026-12-05). Les `_glossaire.qmd` restent au format du précis (équivalent
      arabe, source) : le socle ne sait pas engendrer un glossaire restreint à un volume.
- [x] Contrôle de conservation du pilote `industrie` relancé : pilote OK, déplacement mécanique
      seulement (détail dans `docs/notes/entreprises_publiques-industrie-plan.md`).
- [ ] Branche `chantier/entreprises-publiques` fusionnée : supprimer la copie de travail
      `~/projets/reperes-wt-ep` (rendu non commité seulement) et la sauvegarde
      `~/projets/reperes-ep-sauvegarde/`, après accord de la session EP.
- [x] README : build du site par `socle-structurer`/`socle-assembler`/`socle-recette`.
- [ ] Script de réécriture des renvois d'un chapitre déplacé (`@sec-…` → lien vers un autre livre) :
      candidat au socle si d'autres déplacements suivent (plan A, lot E).
- [ ] Partie VI provisoire de `structure-fr.yml` : à refondre avec le plan A (lot C/E).
- [x] Ancre `sec-ep-comptes` dans `entreprises_publiques/_emploi_comptes` (portée avec l'option 1).
- [ ] A2 (plans, vues, `qa_reconstruction_couverture`) avec le lot C.
- [ ] 26 entrées de catalogue ajoutées sans règle de `data/reserves-lecteur.yml` : leurs `caveats`
      sont le texte amont ; relire pour le lecteur.
- [ ] Extraction éventuelle au socle du noyau générique des comptes (quand un deuxième pays en aura besoin).
- [x] Vocabulaire : « recueil » (appliqué ; à refaire sur les fichiers portés ensuite).
- [x] Commit de la branche EP, fusion, puis déplacement de `_energie`, `_industrie`, `_habitat` (option 1).
- [ ] Édition arabe des pages A1 (`precis/ar/compte-apu.qmd`…) : lot D.

## Séparation des chantiers (2026-12-05)

Le chantier « Entreprises publiques » (non commité, fait le 04/12 depuis des sessions ouvertes dans
`sources-afrique-ouest`) est **rangé sur la branche `chantier/entreprises-publiques`**, copie de
travail `~/projets/reperes-wt-ep` (761 fichiers : `site/fr/entreprises_publiques/`,
`docs/notes/backlog-entreprises-publiques.md`, `entreprises_publiques-industrie-{plan.md,exemptions.yml}`,
`scripts/conservation_chapitre.py`), non commité, contenu identique à l'octet. Sauvegarde hors git :
`~/projets/reperes-ep-sauvegarde/` (avec `liste.tsv`), à supprimer une fois la branche commitée.
Dans `main`, ces fichiers sont revenus à `HEAD`. `.pi/ghost-autocomplete/` est ignoré localement
(`.git/info/exclude`).

Règle : une copie de travail par chantier. La session EP reprend dans `~/projets/reperes-wt-ep`,
commite sur sa branche ; fusion dans `main` quand le pilote est relu ; puis déplacement
`_energie`/`_industrie`/`_habitat` (option 1) depuis `main`.

### Rendu et recette du 2026-12-05 (socle local)

- Volumes nouveaux : `filtres/insecables.lua`, `legendes.{scss,html}`, `precis.csl` copiés d'un volume
  existant (le socle ne les pose pas : évolution possible de `socle-structurer`).
- Jargon corrigé (recette) : règles ajoutées à `data/reserves-lecteur.yml` (`cnat-tof`,
  `echanges-rapprochement`, `bct-ra-bdp-1978-1996`, `-raccord`, `bct-ra-recettes-ordinaires`) ; prose
  de `compte-apu`, `sommaire-comptes`, `compte-secteurs` (slugs `ins-*` remplacés par leur titre).
- Restent, **hors portage, dans le domaine EP** (état `HEAD` du volume, corrigé dans la branche
  `chantier/entreprises-publiques`) : jargon de `entreprises_publiques/index` (réserves du catalogue :
  `divergence_entre_editions`, `ecart_somme_milliers`, `steg_complement_subvention_non_confirme`) et
  liens de glossaire vers `ar/entreprises_publiques/` (volume sans édition arabe) ; le `_quarto.yml`
  du volume à `HEAD` ne liste que `index` (les chapitres sont rendus dans la branche EP), d'où des liens
  morts vers ses chapitres depuis `caisses` et `compensation`.
- [x] `compte-secteurs` : slugs de séries du tableau de montée en couverture remplacés par leur nom
      (non rendu : à vérifier au prochain rendu complet).
- [ ] `compte-apu` : « tableau complet du compte reconstruit » sans lien de téléchargement : en publier un.
- [ ] Réserves des autres séries du catalogue encore en jargon (≈ 50 champs, liste par
      `JARGON_MOTIFS` du socle) : non visibles aujourd'hui, à traiter avant qu'une page les cite.

- Repris de la branche EP dans `main` (identiques sur les deux, pas de conflit à la fusion) :
  `entreprises_publiques/_glossaire.qmd` (renvois arabes en texte, volume sans édition AR) et
  `_quarto.yml` (19 chapitres, conforme au manifeste). Rendu complet, **recette OK** (reste en
  avertissement : 5 liens vers `energie/`, `industrie/`, `logement/`, attendus avec l'option 1),
  golden recapturé (302 pages), pytest 65 OK / 2 échecs attendus (mêmes volumes, ancre `sec-ep-comptes`).
