# Backlog — édition arabe (RTL) multi-book

État : montage AR en miroir du FR terminé (11 volumes rendus, assemblés dans site/_site/ar).
Git laissé prêt, non committé.

## Reports / lacunes

- **Résumés d'accueil manquants (5 volumes)** : marche_travail, finances_locales, sante,
  compensation, agriculture n'ont pas de résumé arabe au précis (l'index AR n'en liste que 6).
  `structure-ar.yml` leur met `resume: ''`. À compléter si le précis AR fournit ces résumés.
- **Intitulés de parties en arabe** : les 5 titres de parties (I…V) de `structure-ar.yml` sont
  un calque arabe des parties FR (chrome de navigation absent du précis AR, qui est « plat » à
  6 volumes). À revoir avec le rédacteur si une nomenclature arabe officielle existe.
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
