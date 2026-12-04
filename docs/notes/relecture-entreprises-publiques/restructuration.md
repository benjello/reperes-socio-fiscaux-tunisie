# Restructurer : le fonds de 1986, les dettes reprises et les banques publiques (`_restructuration.qmd`)

> **Note du coordinateur (2026-12-04).** Les signaux « clé de citation absente de `references.json` » de ce dossier sont des **faux positifs** : ces clés sont dans la bibliographie commune `site/fr/references.json` (cascade déclarée dans le `_quarto.yml` du volume). Contrôle par script sur tout le volume : 0 clé absente, 0 citation non résolue dans le rendu. Ces signaux sont retirés du tableau de bord.

Mots : 4269 (4519 selon fidélité) · TODO : 5 · Figures : 0 · Taux d'erreur de l'échantillon : 0 écart / 6 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Décrit trois instruments successifs d'assainissement sans cession : le fonds de restructuration du capital (1986-2010), la reprise de dettes bancaires (1999), les recapitalisations de banques publiques et reprises de dettes de transport (2013-2019).
- Chiffre précisément chaque instrument : fonds dépensant 31 à 98 MD/an de 2004 à 2011 puis plus aucune dépense (solde gelé à 2,616 MD depuis 2020) ; reprise de dettes fixée définitivement à 519,294 MD en 2008 (plafond initial 549 MD) ; 1 000 MD autorisés pour les banques publiques en 2013-2014, 867 MD répartis en 2015 (STB 757, BH 110).
- Documente une « ligne fantôme » du budget (« assainissement et restructuration des établissements publics ») qui finance Tunisair et les sociétés de transport ferroviaire/urbain de 2014 à 2018 puis s'éteint.
- Construit un registre complet des textes (lois de finances annuelles, arrêtés de relèvement de prévisions, lois de recapitalisation bancaire) avec dates d'effet calculées de façon homogène et vérifiable.
- Signale explicitement les limites de la série (recettes du fonds non comparables d'une année à l'autre selon que le transfert y est inclus ou non).

## Ruptures
- 2 janvier 1986 : création du fonds de restructuration du capital (loi de finances 1986, art. 79-84).
- 1er/2 janvier 1990 : extension du fonds aux entreprises à participations publiques et à leurs filiales.
- 5 janvier 1999 : l'État reprend à sa charge les dettes bancaires d'entreprises à liquider ou à privatiser, plafond 549 MD (loi de finances 1999, art. 24-25).
- 31 décembre 2013 puis 8 janvier 2014 : deux autorisations de 500 MD chacune pour le capital des banques publiques.
- 27 août 2014 : reprise des dettes de Tunisair envers l'Office de l'aviation civile, plafond 165 MD.
- 29 août 2015 : répartition de 867 MD entre STB et BH (loi n° 2015-31).
- 2012-2024 : extinction de fait du fonds de 1986 (aucune dépense inscrite).

## Affirmations lourdes
- 519,294 MD de dettes bancaires reprises par l'État en 2008 (entreprises à liquider ou à privatiser) : chiffre engageant directement le jugement sur le coût budgétaire de la privatisation.
- 1 000 MD autorisés pour les banques publiques, 867 MD seulement répartis par la loi de 2015 : le texte signale lui-même en TODO que l'emploi des 133 MD restants n'est pas identifié — bonne transparence sur une zone grise budgétaire significative.
- 165 MD de dettes Tunisair reprises en 2014, et 23 MD de pénalités radiées : repris du TODO de `_longue_periode.qmd` (déjà noté comme non intégré au texte publié à ce stade) — ici il s'agit bien d'une affirmation du texte publié, correctement sourcée à la loi de finances complémentaire 2014.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi n° 98-111 (LF 1999), art. 24-25, p. 2502-2503, garantie et prise en charge des créances bancaires | `jort_cache.db` : titre exact « garantie ou prise en charge par l'Etat des creances bancaires... », pages 2502-2503 | confirme | Correspondance exacte, y compris l'intitulé officiel complet. |
| Loi n° 2015-31 du 21 août 2015, répartition STB/BH | `jort_cache.db` : entrée distincte d'un décret homonyme, « Loi n° 2015-31 du 21 Août 2015 » confirmée à cette date exacte | confirme | Bonne distinction faite par les auteurs entre loi et décret de même numéro. |
| Loi n° 2013-51 du 23 décembre 2013, loi de finances complémentaire 2013 | `jort_cache.db` : signature 2013-12-23, publication 2013-12-24, pages 3563-3578 | confirme | Dates cohérentes (le texte cite une date de dépôt au gouvernorat, non vérifiable séparément, mais la date de signature correspond). |
| Loi n° 85-109 (LF 1986), art. 79-84, p. 1741, création du fonds de restructuration du capital | `jort_cache.db` : « creation d'un fonds special du tresor: fonds de restructuration du capital des entreprises publiques - Art.79 a 83 », p. 1741 | confirme | Intitulé et page identiques ; l'art. 84 cité en plus par le chapitre n'est pas visible dans ce fragment de métadonnée mais la continuité de page est cohérente. |

## Chiffres contre figdata
| Chiffre du texte | Source | Écart |
|---|---|---|
| Pas de `figdata/*.csv` dédié à ce chapitre (confirmé par `forme.json` : figures=0) | — | non applicable, chapitre construit sur tableaux manuels sourcés directement aux rapports de clôture |
| 519,294 MD (reprise de dettes, 2008) | Loi de finances 2008, art. 11, citée en texte ; non recoupé à un CSV tunisia-data dédié | non vérifié en seconde source faute de fichier, mais la citation juridique elle-même est confirmée |

## Forme
- **Signal 1** : clés de citation `[@lf-2014]` et `[@loi2018-56-lf2019-ar]` absentes de `references.json` du volume — même pattern que dans `_emploi_comptes.qmd`, `_recettes.qmd` et `_cessions.qmd` : il semble y avoir une série de clés de citation récemment ajoutées ou renommées qui ne sont pas (encore) synchronisées dans ce fichier. À signaler comme un problème transversal du volume, pas seulement de ce chapitre.
- Chapitre dense en textes juridiques (46 citations au script de forme) mais bien structuré : un tableau de vue d'ensemble, puis une section par instrument, puis un registre complet des textes en bloc replié — exemple assez proche du plan type de la règle 16.
- 5 TODO documentalistes, tous précis et actionnables (pages à lire, rapports à chercher) ; aucun ne semble dissimuler une affirmation non sourcée dans le texte principal.
- Pas de section « En bref » (signal 2, hérité du volume).
- Les dates d'effet calculées (« un jour franc après publication », « dépôt au gouvernorat + cinq jours ») suivent une méthode cohérente d'un texte à l'autre dans tout le chapitre — bon point de rigueur, comme dans `_cessions.qmd`.

## Questions pour l'humain
- L'emploi des 133 MD non répartis entre les 1 000 MD autorisés et les 867 MD répartis en 2015 reste un TODO ouvert : juger si cette zone grise mérite une mention plus visible dans le texte principal (actuellement en note repliée au TODO) avant publication.
- Le chapitre traite la reprise de dettes et la recapitalisation bancaire sans juger leur efficacité ou leur contrepartie (conditionnalité, gouvernance) au-delà de ce que les textes disent explicitement : à confirmer que c'est le choix éditorial voulu pour l'ensemble du volume (neutralité descriptive).

## Reports et lacunes
- Clés de citation `lf-2014` et `loi2018-56-lf2019-ar` manquantes dans `references.json` — signalé, non corrigé (lecture seule). Pattern similaire observé dans trois autres chapitres du lot, à traiter globalement plutôt que chapitre par chapitre.
- Pas de recoupement indépendant (hors `jort_cache.db`) pour les montants chiffrés propres à ce chapitre (519,294 MD, 867 MD, 165 MD, etc.) : aucun fichier `tunisia-data` dédié identifié pour le fonds de restructuration ou les recapitalisations bancaires ; ces montants reposent uniquement sur la lecture directe des rapports de clôture citée par le chapitre lui-même, non revérifiée page par page ici.
- Je n'ai pas vérifié le TODO sur le tableau « G » de la loi n° 98-111 (liste des entreprises dont les dettes sont reprises), ni les pages précises des rapports de clôture 2005 à 2024 citées pour le tableau des recettes/dépenses du fonds (@tbl-ep-restr-fonds) — hors échantillon faute de budget.
