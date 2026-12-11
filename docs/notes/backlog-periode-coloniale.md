# Backlog — période coloniale (1881-1956) dans les repères Tunisie

Ouvert le 12/12/2026, à partir du recoupement des séries de Cogneau, Dupraz et Mesplé-Somps (JEH 2021) avec les comptes
publiés du Protectorat (travail fait dans `~/projets/sources-afrique-ouest`).

## Acquis (à ne pas refaire)

- **Licence** : D. Cogneau, mail du 08/12/2026 — reprise des séries sous CC BY-SA 4.0 en citant l'article JEH 2021
  (« Fiscal Capacity and Dualism in Colonial States ») et le dépôt openICPSR 133361, pour chaque série. Fichiers :
  `FrEmpirePubFin.xlsx`, `FrEmpirePersonnel.xlsx`, `FrEmpireMiliSub.dta` (dossier de données de la diffusion,
  `~/precis-diffusion-donnees/pieces-recues/2026-12-0{7,8}-cogneau/` ; copies dans `sources-afrique-ouest/corpus/cogneau/`).
- **Recoupement** (détail : `sources-afrique-ouest/docs/notes/cogneau-finances-coloniales.md`, § « Écarts avec les
  comptes publiés : Tunisie », et `backlog-cogneau-tunisie.md`) :
  - pas d'omission notable : impôts + monopoles de la série ≥ ch. I + II + III publiés, 1893-1935 (sauf 1924 −0,5 %,
    1925 −5,5 %) ; 190 couples année-composante sur 266 reconstitués à moins de 100 F près ;
  - **timbre et enregistrement rangés dans les monopoles** (≈ 2-10 % des impôts avant 1911, 11-25 % en 1911-1934,
    29 % en 1941 ; mutations dans les impôts jusqu'en 1903 ; chiffres vérifiés le 13/12 par deux relectures) (définition des auteurs : « various
    registration fees ») → leur `tax_revenue` sous-estime les impôts indirects ; corriger avant tout usage de structure ;
  - 1924-1925 tirées en partie du budget prévisionnel (JORT arabe) ; 1922, 1931 (en partie), 1941 : reclassements
    probables entre composantes (hypothèses) ; 1928 inexpliqué ; après 1946 la série dépasse le publié (+27 % en 1946, +30 % en 1947) ;
  - surplus côté monopoles non attribué : +1 à +5 M F (1915-1919), +9 à +16 M F (1920-1934), 1928 +61,6.
  - Note aux auteurs (version vérifiée du 13/12) = référence pour les chiffres, pas la note de travail
    (qui contenait des erreurs, p. ex. 1892).
- **Série publiée continue 1893-1955**, sourcée page par page (rapports annuels, règlements, SGT, Annuaires) :
  `sources-afrique-ouest/docs/notes/tunisie-recettes-publiees-1893-1955.csv` ; BCT 1958-1969 :
  `cogneau-ecarts-tunisie-1958-1970.csv`. Classeur de synthèse : `~/Downloads/cogneau-tunisie-recoupement.xlsx`.
- **Calendrier budgétaire** : exercices hégiriens (1891 = 1308, période normale) → année civile ; 1930 = 15 mois ;
  1931-32 = avril-mars ; 1932 = 9 mois (avril-décembre) ; 1933 : retour à l'année civile + période complémentaire ;
  1947-1955 : exercices à cheval (1948-49 = 15 mois) ; 1960 : gestion de 9 mois.
- Sources : annexe de `~/precis-diffusion-donnees/pieces-jointes/2026-12-11-cogneau/note-cogneau-tunisie-courte.md`
  (titres, années, pages imprimées).

## Emplacements possibles (repérés le 13/12, à proposer à l'humain avant d'écrire)

- **A. Sections « antécédents » existantes** des pages de fiscalité : `fiscalite/_timbre_enregistrement.qmd`
  `#sec-te-antecedents`, `_droits_douane.qmd` `#sec-dd-antecedents`, `_patrimoine_immobilier.qmd`
  `#sec-pi-antecedents` (+ `_tva.qmd` `#sec-tva-origine`). On y ajoute le Protectorat comme amont.
- **B. Page `series-longues.qmd`** (déjà : lois de règlement, recettes BCT, balance des paiements) : nouvelle
  section « Les recettes du Protectorat, 1893-1955 » + raccord BCT 1958-1969 (point 6). Identifiants stables à ne
  pas toucher (voir commentaire en tête de page).
- **C. Page dédiée** (p. ex. `periode-coloniale.qmd`) : synthèse et renvois ; risque de doublon avec A et B.
- Proposition par défaut : B pour la série + A pour chaque impôt ; C seulement si le volume l'exige.

## Décision (humain, session « période coloniale »)

- **B + A** retenus ; C écarté. B = section `{#sec-sl-protectorat}` de `series-longues.qmd`, avant
  `#sec-sl-reglement` (sources ; calendrier des exercices ; figure `fig-sl-protectorat` 1893-1955 ; raccord BCT
  1958-1969 `tbl-sl-raccord` ; encadré série Cogneau + correction timbre/enregistrement). A = amont Protectorat dans
  `#sec-te-antecedents` (d'abord), `#sec-dd-antecedents`, `_impot_revenu.qmd` l. 39 (ajouter `#sec-ir-antecedents`),
  nouvelle sous-section dans `_droits_consommation.qmd` (monopoles), `#sec-tva-origine` (taxe sur les transactions).
- **Données** : migrer de `sources-afrique-ouest` vers **`../tunisia-data`** (modèle : entrée de catalogue
  `bct-ra-recettes-ordinaires` — saisies dans `sources/transcriptions/`, script `scripts/build_*.py`, sortie
  `data/processed/…`, entrée `catalog.yml`) les saisies `scripts/tunisie_*_saisies.csv`, `annuaire_tunisie_*`,
  `sgt_tunisie_*`, les scripts `cogneau_tunisie_*.py`, `cogneau_regles_tunisie.py`, `cogneau_recoupement_tunisie.py`,
  `tunisie_recettes_publiees_serie.py`, `tunisie_reglement_*`, et les CSV `docs/notes/cogneau-*tunisie*` +
  `tunisie-recettes-publiees-1893-1955.csv`, puis les retirer de `sources-afrique-ouest` (y laisser un renvoi).
  Reco : laisser dans `sources-afrique-ouest` l'extraction générique `cogneau_extraire.py` (tous territoires,
  sert l'Afrique de l'Ouest) ; `tunisia-data` lit le classeur Cogneau sous CC BY-SA. Les repères lisent la sortie
  via `site/fr/figures/series_longues.py`, comme la série BCT.

## État (point d'arrêt)

- Session « repères — période coloniale » ouverte puis passée en handoff avant toute écriture dans `site/` :
  backlog et note vérifiée relus ; repérage : `site/fr/series-longues.qmd` (235 lignes, sections
  `#sec-sl-reglement`, `#sec-sl-recettes`, `#sec-sl-bdp`) ; antécédents dans `fiscalite/_timbre_enregistrement.qmd`
  (794 l.), `_droits_douane.qmd` (897), `_patrimoine_immobilier.qmd` (707), `_tva.qmd` (1185).
- ~~Prochaine action : présenter les options A/B/C~~ → décision B + A (ci-dessus).
- **Migration faite** (horloge système : 2026-12-11), non commitée (git bloqué en écriture dans la session) :
  - tunisia-data : saisies `sources/transcriptions/protectorat/` (32), chaîne `scripts/protectorat/` (15 scripts +
    `cogneau_tunisie_extraire.py`) lancée par `scripts/build_protectorat_recettes.py`, sorties
    `data/processed/protectorat/` (18 CSV, dont la tranche Cogneau `cogneau-series-tunisie.csv`, CC BY-SA),
    **17 CSV reproduits octet pour octet** ; brut `data/raw/cogneau/FrEmpirePubFin.xlsx` et `data/raw/protectorat/`
    (corpus PDF 4,5 Go, déplacé de `corpus/cogneau/tunisie/`) ; fiche `sources/protectorat-finances-publiques.md` ;
    catalogue : `protectorat-recettes-publiees`, `protectorat-cogneau-series-tunisie`, `protectorat-ecarts-cogneau`,
    `protectorat-raccord-bct` (BCT 1958/59-1969 contre série ; l'exercice a/a+1 colle à l'année a+1 de la série),
    `protectorat-monopoles-cogneau` (colonne `TE_MF` = timbre et enregistrement) ; tests tunisia-data : 1 040 passés ;
    test `tests/test_protectorat_recettes.py` (rejeu complet en copie temporaire) ; notes `docs/notes/backlog-cogneau-tunisie.md`,
    `ebauche-tunisie-protectorat.md`, chaîne `docs/chaines/tunisie-reglements.md` ; `docs/notes/organisation-depots.md` § 4 et 7.
  - sources-afrique-ouest : 67 fichiers supprimés (non indexés), renvoi `docs/notes/renvoi-tunisie-vers-tunisia-data.md`,
    bandeau en tête de `cogneau-finances-coloniales.md`. Restent : `cogneau_extraire.py`, `cogneau_test.py`,
    `cogneau_ebauche_tunisie.py` (comparaison entre territoires), `engendrer_structure_tunisie.py` (hors données),
    entrées tunisiennes de `sources/registre.yml` (report : tri lors du passage aux fiches par source).
  - Clés de citation fixées dans le catalogue, à créer dans `site/fr/references.json` (étape B) :
    `rapport-situation-tunisie`, `rapports-activite-protectorat`, `jort-ar-budgets-1924-1927`,
    `douanes-tunisie-documents-statistiques`, `statistique-generale-tunisie`, `annuaire-statistique-tunisie-1940-1956`,
    `cogneau-dupraz-mesple-somps-2021`, `cogneau-dupraz-mesple-somps-2021-donnees`.
- Repères : cache rafraîchi (`data/seriescache/` : `protectorat-recettes-publiees`, `protectorat-raccord-bct`,
  `protectorat-monopoles-cogneau` + `catalog.snapshot.yml`, +142 lignes, ajouts seuls), via
  `figtools.set_entrepot(loaders.load, loaders.meta); figtools.refresh_cache(...)` (tunisia_data.loaders).
- Signalé à l'humain : horloge système au 2026-12-11 alors que ce backlog date des 12-13/12 ; dates de la migration
  écrites d'après l'horloge.
- **B fait (non commité)** : section `#sec-sl-protectorat` de `site/fr/series-longues.qmd` (avant `#sec-sl-reglement`) :
  sources, trois présentations, calendrier, figure `fig-sl-protectorat` (log, segments A/C/B, série Cogneau en tireté,
  années comblées en cercles vides), encadré Cogneau (CC BY-SA ; timbre et enregistrement : 9 exercices sur 14 à 1,5 MF
  près — 10 dans la note, qui prend le chapitre I de 1918 à la somme des articles ; reclassement dans les monopoles
  « plausible, non vérifié au détail »), `tbl-sl-raccord` (BCT 1958/59-1969, a/a+1 ; monopoles 1,45-1,72, 1,96 en 9 mois),
  tableau replié exercice par exercice. Fonctions : partie 5 de `site/fr/figures/series_longues.py` (aucun nombre en
  dur hors `SEUIL_TE_MF`, provenance republiée sans le chemin de la fiche). Identifiants stables ajoutés au commentaire
  de tête ; sous-titre et introduction élargis. 10 références ajoutées à `site/fr/references.json` (documentaliste) :
  les 8 clés du catalogue + `bct-ra-1959`, `bct-ra-1960`. Chiffres relus par un sous-agent (conformes ; ratio des
  monopoles corrigé ; fiche tunisia-data alignée sur la note : « réfutée » retiré). `socle-verifier-tout --sans-rendu` :
  tout vert après mise à jour de la seule entrée `fr/series-longues.html` de `golden/contenu.json`.
- Fichiers à commiter (repères) : `site/fr/series-longues.qmd`, `site/fr/series-longues.html`,
  `site/fr/figures/series_longues.py`, `site/fr/references.json`, `site/fr/_fig/fig_sl_protectorat.png`,
  `site/fr/figdata/fig_sl_protectorat.csv{,.yml}`, `golden/contenu.json`, `data/seriescache/protectorat-*.csv`,
  `data/seriescache/catalog.snapshot.yml`, ce backlog. tunisia-data : en plus de la migration,
  `sources/protectorat-finances-publiques.md` (§ Précautions). `local_site/` et `site/ar/series-longues.html` :
  artefacts de rendu, à ne pas commiter avec ce lot.
- **Reports de B** :
  - édition arabe : la section n'est pas dans `site/ar/series-longues.qmd` (libellés arabes prêts dans `_AR`,
    `LIB_PRES_AR`, `md_raccord`, `md_protectorat` ; relecture terminologue à faire) → `backlog-edition-ar.md` ;
  - références (documentaliste) : licence CC BY-SA non relue sur openICPSR (HTTP 403) ; `tunisie-commerce-1913/1917.pdf`
    sans ligne dans `capture.txt` (origine bnsp déduite) ; arks SGT 1927, 1929, 1936 et Annuaires 1947-1956 (sauf 1955)
    non contrôlés ; pas d'extrait local de la SGT 1939 ; `capture.txt` cite les anciennes URL Odyssée (404) → à mettre
    à jour dans tunisia-data ; éditeur de la SGT et URL du JORT arabe non lus ;
  - `source_ligne` du catalogue (`protectorat-recettes-publiees`) n'énumère ni le JORT arabe ni les Douanes.
- **A, étape 1 faite (non commitée)** : paragraphe « Le poids sous le Protectorat » dans `#sec-te-antecedents`
  (`site/fr/fiscalite/_timbre_enregistrement.qmd`) : timbre et enregistrement au chapitre II ; 14 exercices 1915-1934 ;
  2,9 MF (1915) à 73,2 MF (1931, exercice avril 1931-mars 1932) ; 10 à 20 % des recettes fiscales publiées (ch. I et II) ;
  renvoi à `../series-longues.html#sec-sl-protectorat` ; série Cogneau citée. Valeurs lues par `protectorat()` (fin de
  `site/fr/fiscalite/figures/timbre_enregistrement.py`, séries `protectorat-monopoles-cogneau` et
  `protectorat-recettes-publiees`), aucun nombre en dur. Relu par un sous-agent (recalcul depuis les saisies : conforme).
  `socle-verifier-tout --sans-rendu` : OK (golden inchangé). Fichiers : les deux ci-dessus (+ `_site/` rendu local,
  à ne pas commiter sauf usage du dépôt). Nuance non exploitée : 1918, chapitre I imprimé 13,50 MF contre 18,50 MF en
  somme d'articles (n'affecte pas les bornes).
- **Constat pour la suite de A** : les autres antécédents (douane, impôts directs, monopoles, taxe sur les transactions)
  demandent (1) des montants par article que le catalogue ne publie pas encore — les saisies existent dans
  `tunisia-data/sources/transcriptions/protectorat/` (articles du règlement : douane import, sortie, extraction
  phosphates et minerais, statistique douanière, medjba, achour, canoun, monopoles…, 1891-1934, recouvrements à
  dédoublonner entre fichiers) ; (2) l'histoire des textes (suppression de la medjba en 1913, taxe personnelle, taxe
  sur les transactions, union douanière), à établir au JORT par le juriste / documentaliste (aucune source vérifiée
  dans la note Cogneau, qui ne porte que sur les montants). Proposition : construire dans tunisia-data une série
  `protectorat-recettes-articles` (format long : exercice, chapitre, article, famille, montant, source paginée), test
  figé, puis un paragraphe de poids par section, lu par fonction, comme pour le timbre. **Validé par l'humain**
  (1 : série par article, oui ; 2 : juriste au JORT en parallèle pour l'histoire des textes).
- ~~Report : docstring de `cogneau_tunisie_monopoles.py` « hypothèse réfutée »~~ → aligné (« plausible, non vérifiée
  au détail »), non commité (tunisia-data).
- **Commits** : repères `163504b` (B + A étape 1), tunisia-data `7cd4533` (migration), sources-afrique-ouest
  `55f4392` (retrait).
- **Prochaine action : A, suite** : `#sec-dd-antecedents`, `_impot_revenu.qmd` (`#sec-ir-antecedents`),
  `_droits_consommation.qmd` (monopoles ; fichier déjà modifié par un autre chantier, ne pas mêler les diffs),
  `#sec-tva-origine`, après décision sur la série par article.

## À faire (ordre proposé)

1. **Décider l'emplacement** (architecte) : antécédents dans les pages de fiscalité (sections « histoire ») et/ou une
   note du compte des APU reconstruit (point 7 de `backlog-bascule-fiscalite.md`). Les repères couvrent
   « principalement depuis 1956 » : la période coloniale y entre comme antécédent et raccord de séries.
2. **Timbre et enregistrement** (`site/fr/fiscalite/_timbre_enregistrement.qmd`) : poids 1915-1934 (2,9 M F en 1915 →
   73 M F en 1931 ; 11-25 % des impôts en 1911-1934), sources publiées citées à la page.
3. **Droits de douane** (`_droits_douane.qmd`, RECHERCHE `r-douane-union-douaniere-protectorat`) : droits de sortie,
   phosphates et minerais, statistique douanière, reversement par le Trésor français des droits sur les vins (1934).
4. **Impôt sur le revenu / foncier** : medjba supprimée en 1913 (→ taxe personnelle), canoun, achour, mradjas, taxe
   locative, contribution personnelle d'État, impôt sur les valeurs mobilières, contribution sur les bénéfices de guerre.
5. **Consommation, monopoles** (tabacs, sels, allumettes, Régie) ; taxe sur les transactions (préhistoire de la TVA).
6. **Série longue des recettes publiques 1893-1969** (figure + table) : série publiée + BCT ; données Cogneau en
   complément (niveaux par tête, comparaison des colonies), avec la correction timbre/enregistrement.
7. Références : verser les sources publiées dans `references.json` (pas de renvoi au précis, déprécié).

## Garde-fous

- Citer les sources publiées (page imprimée), pas le classeur ; données Cogneau : citer JEH 2021 + openICPSR 133361.
- Dépôt partagé : ~1 600 changements non commités d'autres sessions → ne commiter que ses propres chemins.
- `uv sync --all-extras` ; `socle-verifier-tout --sans-rendu` avant commit.
