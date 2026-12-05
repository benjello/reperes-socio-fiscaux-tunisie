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
- **Uniformiser الحسابات القومية → الحسابات الوطنية** dans le précis porté (`remunerations_publiques`
  au moins) : décidé au lot D, pas encore appliqué.
- **« Appendices » en anglais** dans la barre latérale des volumes arabes (Quarto ne le traduit pas
  pour `lang: ar`) : préexistant ; à régler au socle (`language:` du `_quarto.yml`, ex.
  `section-title-appendices: ملاحق`).
- **Lacunes du terminologue** (§ 5 de la note du lot D) : pas de source arabe des comptes
  nationaux ni du SCN 2008 au catalogue (demander au bibliographe) ; FBCF : glossaire
  « التكوين الخام لرأس المال الثابت » ≠ INS « إجمالي تكوين رأس المال الثابت » (l'INS fait foi) ;
  corpus JORT OCR restreint ; aucune `source_traduction` au glossaire.
- **Page arabe « L'ouvrage par les comptes »** (et plan thématique, vue des comptes) : non
  engendrées en arabe (titres proposés au § 4 de la note) ; édition arabe des pages A1 : à venir.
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

## Hors périmètre (confié à l'humain)
- Workflow de déploiement combiné fr+ar (support socle multi-langue en cours).
- Commit (git bloqué).
