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
  est laissé : titre de document.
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
  **Terminologue lancé le 2026-12-06** : proposition attendue dans `docs/notes/termes-comptes-ar.md`
  (libellés des CSV de `site/fr/` : comptes, opérations, secteurs, côtés, avec sources et statut).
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

- **Socle non commité** (2026-12-06) : `SiteMeta.language` et `SiteMeta.titre_parties`
  (`src/socle/structure.py`, tests). Rendu fait avec `--with-editable ../socle-socio-fiscal` ; après
  commit du socle : `uv lock --upgrade-package socle-socio-fiscal` dans les repères.

## Hors périmètre (confié à l'humain)
- Workflow de déploiement combiné fr+ar (support socle multi-langue en cours).
- Commit (git bloqué).
