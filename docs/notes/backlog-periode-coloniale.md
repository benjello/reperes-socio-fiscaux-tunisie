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
- ~~Prochaine action : A, suite~~ → faite (session du 11/12, horloge système), commitée : tunisia-data `60c5ed6`, repères `83cd59b`.

### A, suite (commitée : tunisia-data `60c5ed6`, repères `83cd59b`)

- **tunisia-data** : série `protectorat-recettes-articles` (5 579 lignes, 65 exercices 1891 à 1955-56 ; un exercice =
  un document, priorité règlement > rapport le plus récent > Annuaire > SGT ; 1924 et 1935 au niveau du chapitre).
  Fichiers : `scripts/protectorat/tunisie_recettes_articles.py`, `scripts/protectorat/tunisie_recettes_familles.csv`
  (106 motifs ; ajout du motif 85 : prélèvements sur fonds de réserve hors medjba),
  `data/processed/protectorat/tunisie-recettes-articles-1891-1955{,-conflits,-controle}.csv`,
  `scripts/build_protectorat_recettes.py`, `catalog.yml`, `sources/protectorat-finances-publiques.md`,
  `tests/test_protectorat_recettes.py` (21 tests verts ; rejeu : les 18 sorties déjà versionnées inchangées).
- **Repères** : cache `data/seriescache/protectorat-recettes-articles.csv` + `catalog.snapshot.yml` (ajouts seuls) ;
  module `site/fr/fiscalite/figures/protectorat_poids.py` (douane, revenu, monopoles, transactions ; dénominateur
  « recettes fiscales, monopoles compris » = familles fiscales du titre I, hors droits de ports et retenues des
  débitants) ; paragraphes « Le poids sous le Protectorat » dans `_droits_douane.qmd` (+ régime de l'union d'après
  GATT L/559), `_impot_revenu.qmd` (« L'héritage beylical et colonial » ; phrase fausse « mejba abolie après 1864,
  puis réintroduite » retirée), `_tva.qmd` (« Avant 1955 : la taxe sur les transactions », d'après BEST n° 42),
  `_droits_consommation.qmd` (« Sous le Protectorat : les monopoles », d'après les visas du décret du 29 mars 1956) ;
  3 références ajoutées à `site/fr/references.json` (`gatt-l559-1956`, `best-1950-42-taxe-transactions`,
  `decret-1956-03-29-budget-annexe-monopoles`). Aucun nombre en dur. Chiffres relus par un sous-agent (14 valeurs
  recalculées depuis les saisies : conformes ; pages GATT et BEST, dénominateur et 3 formulations corrigés).
  `socle-verifier-tout --sans-rendu` : OK ; rendu local des 4 chapitres : OK (`_site/`, `_freeze/` : à ne pas commiter).
- **Commit** : par chemins explicites. `_droits_consommation.qmd` porte aussi un hunk d'un autre chantier (l. ~340,
  visas des décrets 91-550/551) : n'indexer que le hunk « Sous le Protectorat » (`git add -p` ou patch partiel).
- **Reports (A, suite)** :
  - série : 1916 « Droits de ports concédés » 10 675 113,02 (coquille du rapport 1924 ; 1 675 113,02 au rapport 1920),
    laissée telle quelle et portée aux conflits ; règlement arabe 1925 : articles qui ne bouclent pas sur les totaux des
    ch. II, III et V (saisie incomplète probable, à revoir à l'image) ; fin du ch. V absente pour 1916 et 1919-1923 ;
    conflits détectés par libellé seulement (rapprochement par numéro d'article à faire) ; corrections des autres
    scripts (1915, 1916) non reprises ; `retenues_debitants` et « Autres impôts directs » (1938-1946) : classement
    à revoir dans la table des familles (effet sous l'arrondi) ;
  - juriste (Gallica en 403) : décrets du 29 décembre 1913 (mejba → taxe personnelle) et du 24 décembre 1936
    (suppression de la taxe personnelle au 1er janvier 1937) connus seulement par `tunisia-data/docs/notes/
    ebauche-tunisie-protectorat.md` § 6, non relus ; décret du 25 juin 1948 : numéros d'articles divergents (26-33
    à l'image, 59-62 selon le BEST n° 30) et remplacement de la taxe de formalités non établi (les Annuaires la
    montrent jusqu'en 1955-56) ; lien entre la taxe sur les transactions et le décret du 29 décembre 1955 (JO arabe
    1955 n° 104, local, non lu) ; lois françaises des 19 juillet 1890, 19 juillet 1904, 30 mars 1928 (JORF non lu) ;
    textes de 1884, 1890, 1898, 1923 (patente), 1932 (CPE ; or la CPE figure au budget dès 1928 : texte antérieur à
    trouver), 1939 (alcools) non lus ; monopole du sel et du thé : texte fondateur introuvable ; décret du
    24 décembre 1936 (taxe de formalités) non lu ; `docs/recherches.yml` cité par les commentaires RECHERCHE absent ;
  - documentaliste : dates hégiriennes des visas du décret de 1956 à confirmer à l'image (p. 470) ; URL pist.tn
    déduite ; PDF GATT et BEST restés dans `/tmp/v` (non rangés dans tunisia-data) ; auteur de l'article du BEST ;
  - édition arabe : les 4 paragraphes ne sont pas dans `site/ar/` → `backlog-edition-ar.md` ;
  - foncier (canoun, achour, mradjas) : traité depuis, voir « À faire », point 5.

## À faire

Les points 1 à 7 de l'ancienne liste (emplacement, timbre-enregistrement, douane, impôt sur le revenu, monopoles et
taxe sur les transactions, série longue 1891-1955, références) sont faits : B et A, commits `163504b`, `83cd59b`
(repères) et `7cd4533`, `60c5ed6` (tunisia-data). Restent les reports listés plus haut, dont certains attendent une
décision humaine :

1. **Série** (tunisia-data) : revoir à l'image le règlement arabe de 1925 (ch. II, III et V) et la fin du ch. V
   (1916, 1919-1923) ; rapprocher les conflits par numéro d'article ; classer `retenues_debitants` et « Autres impôts
   directs ». La coquille de 1916 (droits de ports) reste dans les conflits sauf décision contraire.
2. **Juriste** : textes non relus (Gallica en 403 : réessayer ou passer par un autre accès) ; le JO arabe 1955 n° 104
   est local, à lire en premier.
3. **Documentaliste** : dates hégiriennes p. 470 ; auteur de l'article du BEST. (PDF GATT et BEST copiés le 11/12 dans
   `tunisia-data/data/raw/protectorat/` : `gatt-l559-1956.pdf`, `best-1950-42-taxe-transactions.pdf`, hors git.)
4. **Édition arabe** des 4 paragraphes → `backlog-edition-ar.md`.
5. **Foncier** — **fait** (option D) : sous-section `#sec-irpp-foncier-protectorat` de `_impot_revenu.qmd` (poids lus
   par `foncier()` de `protectorat_poids.py` ; lignée des textes jusqu'à la loi de finances pour 1987) ; renvoi depuis
   `finances_locales/_impots_immeubles.qmd` ; références ajoutées à `site/fr/references.json` :
   `fornacciari1954-impots-fonciers` (BEST n° 87, avril 1954), `loi-1958-114-impot-olives`,
   `loi-1962-71-impot-agricole` ; `lf-1987` (déjà dans `caisses/references.json`) fusionnée et alignée dans les deux
   fichiers (pages « 1611, 1630 »). Lois de 1958, 1962 et 1986 relues par OCR des fascicules pist.tn (image seule).
   Anomalie alfa 1951-52 levée : 1 483,1 MF imprimé à l'Annuaire 1955 p. 157, et la colonne boucle sur le total du
   chapitre I (5 703). Reports :
   - **Série** (tunisia-data) : (a) Annuaire 1955 p. 157, exercice 1950-51 : la somme des articles du chapitre I fait
     4 546,4 MF, le total imprimé 3 969 (écart 577,4 dans le document ; saisie conforme à l'image) ; (b) SGT 1939 p. 88,
     exercices 1936-1937 : le poste « Propriété non bâtie (canouns mradjas khodors achours vigne et bétail) » est
     classé `canoun` au lieu de `mixte` (contourné dans `foncier()` par le libellé) ; (c) 1938, 1945, 1946 (Annuaire
     1947, classement de 1947) : ni vigne ni maraîchères, alors que l'impôt sur la vigne date du décret du 21 mai 1931
     (selon la LF 1987, art. 17) et que les postes reparaissent en 1947 — classement à vérifier.
   - **Juriste** : textes d'avant 1956 connus par le seul BEST (Fornacciari 1954) — décrets du 22 janvier 1894 (ou
     22 décembre : la loi n° 62-71 écrit « 22 décembre 1894 (15 rejeb 1311) », or 15 rejeb 1311 tombe en janvier),
     2 et 9 juillet 1894, 3 juillet 1895, 17 novembre 1897, 8 décembre 1901, 28 octobre 1903, 31 décembre 1910,
     21 décembre 1918, 28 décembre 1926, 30 décembre 1927, 26 décembre 1935, décembre 1940 (19 selon la loi n° 62-71 et
     le BEST p. 42, 21 selon le BEST p. 40 : le texte écrit « Un décret de décembre 1940 »), 23 mai 1949 (art. 21-25), 25 mai 1950 ; seule
     l'édition arabe (al-Raïd) est locale, sans OCR. Origine beylicale de l'achour et du canoun non documentée ;
     texte de la fusion de Djerba (1900) non identifié. Non lus : décret du
     4 octobre 1956 (contribution additionnelle au canoun), modifications de l'impôt agricole 1966-1975 (lois n° 66-79,
     68-41, 70-66, 74-101, 75-83 ; décret n° 69-458), loi n° 84-84 art. 16, LF 1989 (loi n° 88-145) art. 60 ; régime
     des revenus agricoles de 1987 à 1989 (CPE, contribution de solidarité) ; étendue des pages de la loi n° 86-106.
     **Avancé** (lu à l'image, al-Raïd 1926 n° 105, p. 2, décret du 23 joumada II 1345 = 28 décembre 1926) : le
     décret de 1926 vise le canoun « des oliviers et dattiers » du 15 rejeb 1311 = **22 janvier 1894** (la date « 22
     décembre 1894 » de la loi n° 62-71 française est donc une coquille), le khodor de Djerba du 22 décembre 1845
     (22 dhou al-hijja 1261 ; la loi n° 62-71 arabe, art. 14, écrit 29 dhou al-hijja, à vérifier), les mradjas du
     Cap-Bon (1er chaâbane 1286 = 6 novembre 1869) et de Sfax (12 ramadan 1294 = 20 septembre 1877), et le décret du
     13 juillet 1899 sur le recouvrement des impôts directs. Il crée à compter du 1er janvier 1927 le « canoun des
     mradjas » sur tout le pays sauf Djerba (mradjas de 1869 et 1877 abrogés, art. 8). La loi n° 58-45 (JORT 1958
     n° 25, p. 323, OCR) est lue : art. 15 à 17, canoun des oliviers, des dattiers, des arbres fruitiers. PDF du Raïd rangé hors git :
     `tunisia-data/data/raw/protectorat/raid-1926-105-canoun-mradjas.pdf`.
   - **Édition arabe** de la sous-section → `backlog-edition-ar.md`.
   - Glossaire : achour, canoun, mradjas, khodor n'ont pas d'entrée (`glossaire.yml`, tenu par un autre chantier).

## Garde-fous

- Citer les sources publiées (page imprimée), pas le classeur ; données Cogneau : citer JEH 2021 + openICPSR 133361.
- Dépôt partagé : ~1 600 changements non commités d'autres sessions → ne commiter que ses propres chemins.
- `uv sync --all-extras` ; `socle-verifier-tout --sans-rendu` avant commit.
