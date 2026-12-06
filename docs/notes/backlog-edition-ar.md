# Backlog — édition arabe (RTL) multi-book

État : montage AR en miroir du FR terminé (11 volumes rendus, assemblés dans site/_site/ar).
Git laissé prêt, non committé.

## Reports / lacunes

- **Résumés d'accueil manquants (5 volumes)** : marche_travail, finances_locales, sante,
  compensation, agriculture n'ont pas de résumé arabe au précis (l'index AR n'en liste que 6).
  `structure-ar.yml` leur met `resume: ''`. À compléter si le précis AR fournit ces résumés.
- **Plan arabe aligné sur le plan par les comptes (lot D, 2026-12-05)** : `structure-ar.yml` a les
  9 parties du FR (titres et résumés du terminologue, `docs/notes/lot-d-titres-parties-ar.md`) ;
  les 13 volumes sans édition arabe sont listés à l'accueil avec un lien vers le FR
  (`edition: fr`, mention « (النسخة الفرنسية) », socle `Volume.edition`) ; sous-parties de
  `fiscalite` en arabe. Décisions : parties = أقسام, volumes = أجزاء ; الحسابات الوطنية partout ;
  pas de pages `dev-qa-*` arabes (pages internes). **À relire par un arabophone** : titres et
  résumés des parties, titres AR des 13 volumes FR, sous-parties de `fiscalite` (choix de الضرائب,
  forme du glossaire des comptes, plutôt que الأداءات du titre de la partie IV ; « الآليات
  المشتركة بين الضرائب » pour « les dispositifs qui traversent les impôts »).
- [x] **الحسابات القومية → الحسابات الوطنية** (2026-12-06) : `site/ar/remunerations_publiques/index.qmd`
  et libellés `ar` de 15 modules `figures/*.py` (fr et ar). **Reste**, hors de ce dépôt :
  `perimetre_ar`/réserves arabes du catalogue (`data/seriescache/catalog.snapshot.yml`, venu du
  `catalog.yml` de `tunisia-data`, visible dans `ar/retraites/_secteur_prive`) : à corriger dans
  `tunisia-data` (copie de travail occupée par une autre session le 06/12), puis reprendre le
  catalogue. Le `title-short` d'une notice (`references.json`, « تغيير سنة أساس الحسابات القومية »)
  est laissé : titre de document. **Complément (2026-12-06)** : quatre restes « للحسابات القومية »
  (forme avec لل, manquée par la première recherche) corrigés : `remunerations_publiques/index.qmd`,
  `prestations_sociales/_prestations_familiales.qmd` (cellule Python), `glossaire.yml` (2 définitions) ;
  laissé : « نظام الحسابات القومية لسنة 1993 » (titre de document). Volumes rerendus, golden identique.
- [x] **Libellés Quarto en arabe** (2026-12-06) : Quarto n'a pas de fichier de langue arabe ; tout
  restait en anglais (« Appendices », « Table of contents », et dans le texte 355 « Section » et 45
  « Chapter » des renvois croisés). Socle : `site.language` (recopié dans `language:` des
  `_quarto.yml`), test. `structure-ar.yml` : 40 libellés (section-title-*, toc, recherche, renvois).
  **À relire par un arabophone** ; choix : الفصل (chapitre ; ambigu avec « article » de loi au JORT),
  **الفقرة** pour « section » (أقسام étant réservé aux parties), الملحق, ملاحق.
- [x] Intertitre « Les parties » de l'accueil arabe → « الأقسام » (socle : `site.titre_parties`).
- **Lacunes du terminologue** (§ 5 de la note du lot D) : pas de source arabe des comptes
  nationaux ni du SCN 2008 au catalogue (demander au bibliographe) ; FBCF : glossaire
  « التكوين الخام لرأس المال الثابت » ≠ INS « إجمالي تكوين رأس المال الثابت » (l'INS fait foi) ;
  corpus JORT OCR restreint ; aucune `source_traduction` au glossaire.
- [x] **Pages de plan arabes** (2026-12-06) : `site/ar/plan-comptes.qmd` et `plan-thematique.qmd`,
  engendrées par `scripts/engendrer_plans.py` (désormais pour chaque édition qui a un
  `site/<lg>/parties.yml`) depuis `site/ar/parties.yml` (traduction du FR ; chapôs du plan A =
  résumés de `structure-ar.yml` ; titres du § 4 de la note du lot D : « المؤلَّف حسب الحسابات »).
  Volumes, annexes et pages sans édition arabe : lien vers le FR avec « (النسخة الفرنسية) ».
  Ajoutées aux `pages_generales` arabes ; l'objet de l'accueil arabe y renvoie. Tests
  (`test_plans_vues.py`). **À relire par un arabophone** (intro et chapôs du plan B, à-venir).
  Ponctuation du sélecteur : « عروض المؤلَّف : » garde l'espace française avant les deux-points.
- **`vue-comptes` arabe** : non faite (engendrée par `scripts/vues.py` depuis le registre des postes,
  libellés en français) ; le sélecteur arabe renvoie à la page française.
- **Pages A1 arabes** (`compte-apu`, `compte-secteurs`, `correspondance-comptes`, `sommaire-comptes`,
  `series-longues`) : non faites. Le précis n'en a que des pages-relais (« لم يُترجم بعد »), aucune
  traduction. Ampleur : ≈ 1 200 lignes FR, prose en grande partie dans des `print(f"…")` de
  cellules Python, tableaux engendrés depuis des CSV à libellés français (postes, opérations) ;
  traduire suppose des libellés arabes dans les registres (`postes-comptables.csv`…) et un
  vocabulaire des comptes encore « à vérifier » (§ 5 de la note du lot D : pas de SCN 2008 arabe au
  catalogue). Chantier à part : terminologue (libellés des opérations SCN) puis rédacteur.
  **Terminologue fait (2026-12-06)** : `docs/notes/termes-comptes-ar.md`, 166 libellés (86 vérifiés,
  69 probables, 11 à vérifier) + libellés d'état (tous à vérifier). Sources : annuaire INS
  2019-2023 bilingue (ch. 17), SCN 2008 arabe (version de travail ONU), MSFP 2014 arabe (PDF
  vérifiés en ligne).
  - **Questions A/B/C (القومي/الوطني des agrégats ; « brut » الإجمالي/الخام ; الأداءات/الضرائب)
    confiées à un relecteur arabophone** (l'humain ne tranche pas) : dossier avec contextes,
    sources, options et exemples dans **`docs/notes/relecture-ar-comptes.md`** (2026-12-06). En
    attendant, forme provisoire = proposition du terminologue, marquée dans la table (colonne
    `decision`). **`glossaire.yml` non aligné** tant que la relecture n'a pas répondu (entrées :
    `formation-brute-capital-fixe`, `valeur-ajoutee-brute`, `revenu-disponible-brut`,
    `revenu-national-disponible-brut`, `revenu-national-brut`, `impots-produits-nets-subventions`).
  - [x] **Notices** (2026-12-06) : `sna2008-ar` et `imfgfsm2014-ar` ajoutées à
    `site/ar/references.json` (URL, ISBN arabe et pages vérifiés sur les PDF). Pas de clé
    `ins-annuaire-2019-2023` : la notice `ins-annuaire` (déjà en ar) vise l'édition 2019-2023 ;
    citer `ins-annuaire` avec la page. Les notices vivent dans `site/<lg>/references.json`, pas au
    catalogue de `tunisia-data`. Le précis étant archivé, `test_identite_precis` admet désormais une
    liste d'ajouts propres aux repères (`AJOUTS_APRES_PRECIS`).
  - [x] **Table de traduction** (2026-12-06) : `site/ar/libelles-comptes.csv`, 153 lignes
    (comptes, côtés, colonnes, secteurs, 71 opérations des registres, agrégats, états ; clé =
    identifiant `operation`, libellé de compte, code de secteur ou `colonne:valeur`) ; test
    `tests/test_libelles_comptes_ar.py` (schéma, couverture complète des registres de comptes).
    74 vérifiés, 40 probables, 39 à vérifier ; 21 lignes en attente de la relecture (A, B, C).
    Engendrée une fois depuis la note ; **la table est désormais la source**, la note la justifie.
  - **Hors table (reports)** : vocabulaire de `correspondance-instruments.csv` (§ 8 de la note) et
    colonne `identite` (formules) ; à ajouter quand la page `correspondance-instruments` sera
    traduite.
  - **Doublon bibliographique** (FR) : `ins-annuaire` et `ins-annuaire-statistique` désignent la
    même publication (bibliographe).
  - **Reports du terminologue** : pas d'édition arabe des *Comptes de la nation* (INS) ;
    incohérences internes de l'INS (FBCF 4 formes, D.72, B.9f) ; non lus : annuaires antérieurs,
    glossaire ESCWA, lois 60-30, 83-112, 2004-71 et code des assurances en arabe.
  - **Prochaine étape** : rédacteur pour les pages A1 arabes, en lisant les libellés dans la table
    (peut commencer avant la relecture : seules 21 lignes changeraient).
  - **Rédaction lancée (2026-12-06)** : infrastructure posée — `scripts/libelles_comptes.py`
    (lecteur de la table : `Libelles`, `fr()` pour lire les registres de `site/fr/`), test
    `test_lecteur_des_pages`, `site/ar/_metadonnees-pages.yml` (lang/dir/csl/crossref/callouts arabes
    des pages rendues à l'unité, via `metadata-files:`), 5 pages ajoutées aux `pages_generales` de
    `structure-ar.yml`. Trois rédacteurs en cours : `compte-apu` ; `compte-secteurs` ;
    `correspondance-comptes` + `sommaire-comptes` + `series-longues`. Règle : tout terme A/B/C
    inséré depuis la table, jamais figé dans la prose.
  - [x] **Pages A1 arabes rédigées et rendues (2026-12-06)** : `site/ar/compte-apu.qmd`,
    `compte-secteurs.qmd`, `correspondance-comptes.qmd`, `sommaire-comptes.qmd`, `series-longues.qmd`
    (mêmes plans, ancres et citations que le FR ; libellés par `Libelles`, A/B/C insérés depuis la
    table, vérifié par recherche). `site/fr/figures/series_longues.py` : branche arabe (sortie FR
    identique, vérifiée). Table : + `statut:sans terme`, `controle:equilibre_compte`.
    `site/ar/references.json` : + `bct-ra-2024` (citée par les résidus ; ajoutée à
    `AJOUTS_APRES_PRECIS`). `parties.yml` arabe : lien des comptes reconstruits vers l'arabe, plans
    réengendrés. Rendu `--volumes .`, recette OK, golden 346, pytest 89 OK.
  - **Reports des pages A1** :
    - **Figures arabes cassées (socle, tous volumes)** : matplotlib 3.11.2 (verrou) fait déjà la
      mise en forme et le sens RTL ; `socle.figtools_riche.fig_text` (arabic_reshaper + bidi) la
      refait et inverse le texte (vérifié sur une image d'essai le 2026-12-06). Correction socle :
      `fig_text` = identité quand matplotlib ≥ 3.11 (ou quand libraqm est actif), puis rerendre les
      volumes arabes. Touche aussi les figures déjà publiées (ex. `cotisations_sociales`).
    - **Libellés des postes** : les pages affichent l'identifiant (`tva`, `irpp`…) faute de colonne
      arabe dans `postes-comptables.csv` (ajouter `libelle_ar`).
    - **Textes longs traduits dans `compte-apu.qmd`** (dictionnaires marqués « LIBELLÉ HORS TABLE ») :
      `nature_source` (24), `residu_nomme`, notes des contrôles, explications des résidus (gabarits ;
      un texte nouveau sans gabarit donne « — » et un avertissement). À verser dans un registre
      traduit, ou à tenir alignés avec le FR. Idem la liste `SOURCES` de `compte-secteurs.qmd`.
    - **compte-secteurs** : 4 libellés INS du TEE tronqués à la lecture, cités en français
      (`lang="fr"`) : garder ou remplacer par une mention neutre. F.7 `produits_derives` hors table
      (absent des données).
    - **Abscisses décimales** de `fig_bdp` (1977.5…), FR et AR.
    - **Vocabulaire choisi par les rédacteurs, à joindre à la relecture arabophone** : recueil =
      المؤلَّف, poste = بند, résidu = الباقي, justesse = الدقّة, TEE = « الجدول الاقتصادي
      الإجمالي » (SCN arabe : « المتكامل » ?), gestion = تصرّف, exercice = دورة مالية, fonds de concours,
      comptes spéciaux du Trésor, péréquation/rachats/bonification (CNRPS), intitulés BCT ; titre
      « حساب الاستغلال » (à vérifier) en intertitre de `correspondance-comptes` et `sommaire-comptes`.
    - Renvois au FR faute d'édition arabe : annexes (comptes de la nation, budget, dette, PIB),
      `comment-constitue`, volumes sans édition arabe, chapitres arabes sans l'ancre visée
      (`sec-cot-pensions-comptes`, `sec-fst-serie`, `sec-ri-reperes-budgetaires`).
    - Recette : `ar/series-longues` « que rien ne relie » (comme le FR).
    - **Site assemblé antérieur au fil d'Ariane** (constaté le 2026-12-06) : `site/_site` date d'avant
      l'ajout de `_socle_fil.html` (aucun `socle-fil` dans les pages rendues) ; la recette signale
      120 pages « sans lien vers l'accueil » (les liens « Retour à l'accueil » ont été retirés). Un
      rerendu complet fr+ar est nécessaire ; à faire avec la correction `fig_text` (rerendu des
      volumes arabes).
  Idem pour les autres pages générales FR sans édition arabe (`annexe-*`, `comment-*`,
  `correspondance-instruments`, `index-institutions`, `parcours-atmp`, `principes-structure`).
- **Crossref non résolu** (préexistant) : `ar/prestations_sociales/index` cite
  `@sec-prest-contributives`, mais `_contributives.qmd` n'est pas dans les chapitres du volume (ni
  en arabe ni en français).
- **Scrub OpenFisca** : `scripts/bascule_ar.py` rejoue le scrub de la bascule FR (commentaires
  TODO en français recopiés tels quels dans les .qmd AR) : `openfisca-tunisia#NNN`→`réf. interne`,
  `openfisca-tunisia X.Y`→`paramétrage interne`, URLs d'issues idem ; `legendes.html` prise dans
  la version FR déjà nettoyée. Seul `import openfisca_tables as ot` reste (cellule non échouée,
  0 au publié). Vérifié : 0 « openfisca » dans site/_site/ar.
- **fiscalite — données neutres** : precis/ar/fiscalite symlinke figures/tarifs vers le FR et ne
  contient pas les dossiers de séries tva/, timbre/, douane/, incitations/. `bascule_ar.py` hérite
  ces sous-dossiers de données du précis FR (langue-neutres). À surveiller si d'autres volumes
  acquièrent ce besoin.
- **Avertissements Quarto bénins** : « Unable to parse table from raw html block » (itables) et,
  pour cotisations_sociales, « problem with a fenced div » — présents côté précis, sans effet sur
  la sortie (output créé). À confirmer identiques au FR.

- [x] **Socle commité et poussé** (2026-12-06) : `SiteMeta.language` et `titre_parties` (socle
  9702b56), verrou des repères mis à jour, commit 337b969 (non poussé). Après `uv sync`, penser à
  `--all-extras` (sinon pandas manque et 2 tests échouent).

## Hors périmètre (confié à l'humain)
- Workflow de déploiement combiné fr+ar (support socle multi-langue en cours).
- Push des repères (337b969, be61aae fil d'Ariane, 5783fa3 pages arabes des comptes : trois
  commits en avance sur origin/main au 2026-12-06).
