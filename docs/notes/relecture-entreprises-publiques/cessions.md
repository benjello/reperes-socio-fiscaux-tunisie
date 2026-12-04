# Céder : les cessions de participations et leurs recettes (`_cessions.qmd`)

> **Note du coordinateur (2026-12-04).** Les signaux « clé de citation absente de `references.json` » de ce dossier sont des **faux positifs** : ces clés sont dans la bibliographie commune `site/fr/references.json` (cascade déclarée dans le `_quarto.yml` du volume). Contrôle par script sur tout le volume : 0 clé absente, 0 citation non résolue dans le rendu. Ces signaux sont retirés du tableau de bord.

Mots : 6792 (7001 selon fidélité) · TODO : 2 · Figures : 1 · Taux d'erreur de l'échantillon : 0 écart / 9 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Retrace le cadre juridique de la cession de participations publiques : loi de 1987 (autorisation générale), loi de 1989 (régime organisé, périmètre des entreprises publiques), loi de 1994 (action spécifique, vente de blocs), lois/décrets de 1997-2000 (commission, comité technique, liquidateurs).
- Chiffre le bilan global 1987-2009 : 217 entreprises, 5 963 MD, par mode (privatisation totale, partielle, OPV, concession, liquidation).
- Détaille, opération par opération, le recueil 1998-2008 (162 lignes, 132 sociétés, 5 409,9 MD) et documente méthodiquement tous les écarts entre le recueil et le relevé annuel, année par année, avec leur explication.
- Reconstitue une règle de classement implicite de la Direction générale de la privatisation (ranger chaque entreprise sous son mode le plus gros) en la testant par le calcul — démarche remarquable de rigueur analytique.
- Articule les recettes de cession avant 2009 (DGPV) avec celles inscrites au budget 2010-2024 (Cour des comptes), en signalant explicitement que les deux séries n'ont ni la même source ni la même définition.
- Introduit la confiscation des biens de l'ancien président (2011) comme régime distinct, avec question de périmètre explicitement posée (une société confisquée est-elle une « entreprise publique » ?).

## Ruptures
- 16 août 1987 (date d'effet) : première autorisation générale de céder des participations de l'État (loi n° 87-47).
- 9 février 1989 (date d'effet) : la loi n° 89-9 organise la cession et fixe le périmètre des entreprises publiques, abroge la loi de 1987.
- 15 août 1994 (date d'effet des articles courants) / 1er janvier 1995 (article 9 nouveau) : action spécifique, vente de blocs d'actions, extension aux banques et assurances à 34 %.
- 12 mai 1999 (date d'effet) : régime propre de la liquidation à l'amiable.
- 2006 : l'ouverture de 35 % du capital de Tunisie Télécom concentre à elle seule la moitié des recettes de cession 1987-2009.
- 2017 : les recettes de privatisation disparaissent des tableaux budgétaires (jusqu'en 2024).
- 18 mars 2011 (date d'effet) : confiscation des biens de l'ancien président et de son entourage.

## Affirmations lourdes
- 5 963 MD de recettes de cession 1987-2009, dont la moitié rien qu'en 2006 (Tunisie Télécom) : chiffre structurant pour tout jugement sur l'ampleur de la privatisation tunisienne.
- Rupture nette : aucune recette de privatisation inscrite au budget de 2017 à 2024 — lue par le chapitre comme un fait budgétaire, sans interprétation politique explicite (bon réflexe de neutralité).
- Le chapitre documente un écart imprimé non résolu de 3 MD (tourisme/artisanat) et le signale en recherche ouverte plutôt que de le dissimuler ou de l'expliquer sans preuve — bonne pratique.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi n° 87-47 du 2 août 1987, « relative à la restructuration des entreprises publiques » | `jort_cache.db`, table `textes`, numero=87-47 | confirme | Date de signature et titre exacts. |
| Loi n° 89-9 du 1er février 1989, publiée le 7 février 1989, JORT n° 9, p. 203-205 ; date d'effet calculée au 9 février 1989 | `jort_cache.db` : date_signature 1989-02-01, date_publication 1989-02-07, pages 0203-0205 | confirme | La date d'effet du chapitre (9 février) est bien un calcul (publication + 1 jour franc), explicité dans le tableau des textes — cohérent, pas une erreur malgré l'écart apparent avec la date de signature. |
| Décret n° 2000-2280 du 10 octobre 2000, p. 2481-2488 | `jort_cache.db` : date_signature 2000-10-10, pages 2481-2488 | confirme | Exact. |
| Décret-loi n° 2011-13 du 14 mars 2011, p. 338, date d'effet 18 mars 2011 | `jort_cache.db` : date_signature 2011-03-14, date_publication (édition JORT n°18) 2011-03-18, pages 0338-0342 | confirme | Le texte cite l'article 1er : effet « à partir de la date de sa publication », cohérent avec le 18 mars retenu. |
| Décrets n° 97-410 (21/02/1997, p. 366) et n° 98-1440 (13/07/1998, p. 1636) | `jort_cache.db` | confirme | Dates et pages exactes pour les deux textes. |
| « 217 entreprises, 114 en privatisation totale, 41 en liquidation, produit de 5 963 MD » | `privatisation_bilan_global_par_mode.csv` (tunisia-data) | confirme | Chiffres identiques au détail. |
| « 162 lignes, 132 sociétés, 5 409,9 MD, dont 4 460,6 MD de cessions de titres » (1998-2008) | `privatisation_recueil_par_nature.csv` (tunisia-data) | confirme | Correspondance exacte, y compris la décimale. |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| 2006 : 3 110,5 MD, 6,8 % du PIB, 31,2 % des dépenses | `fig_ep_cessions.csv` ligne 2006 | aucun (déjà confronté lors de la relecture de `_longue_periode.qmd`) |
| 2013 : reprise de 1 000 MD du solde BCT | `fig_ep_cessions.csv` note méthode | confirme (deux valeurs documentées, le texte retient la bonne) |
| « Deux relevés, quatre années divergentes » (1998 : 481,4 puis 456,6 ; 1999 : 68,9 puis 43,5) | `entreprises-publiques-privatisation.csv` (tunisia-data, deux éditions du classeur) | confirme | Les deux éditions sont bien présentes et distinctes dans la source. |

## Forme
- **Signal 1** : `[@loi89-9]` est cité plusieurs fois dans le texte (notamment dans le tableau replié des textes) mais la clé `loi89-9` est **absente** de `entreprises_publiques/references.json` — à corriger avant publication (vérifié par recherche exacte et par recherche floue de variantes, aucune clé proche trouvée).
- Très bon exemple de méthode : le chapitre explique sa propre règle de reconstruction (classement des entreprises en concession/vente d'actifs) et la teste par le calcul plutôt que de l'asserter — à citer en modèle pour d'autres chapitres du volume.
- Les tableaux détaillés (annexes de rémunération des liquidateurs, écarts du recueil) sont correctement repliés (règle 18-19) ; le texte principal se suffit.
- Pas de section « En bref » (signal 2, hérité du volume).
- Chapitre long (6 800 mots) mais pas redondant : chaque sous-section traite un aspect distinct sans répéter un fait déjà raconté (règle 17 respectée).

## Questions pour l'humain
- Le TODO sur le statut des sociétés confisquées depuis 2011 (sont-elles des « entreprises publiques » au sens de la loi 89-9 ?) est un choix de périmètre structurant pour le volume entier : à trancher avant publication finale, pas seulement en backlog.
- Le chapitre reconstitue une règle de classement non documentée par la DGPV elle-même (mode = celui qui porte le plus gros montant) : juger si cette reconstruction doit être présentée avec plus de prudence éditoriale (actuellement bien signalée, mais c'est une inférence, pas une donnée officielle).

## Reports et lacunes
- Clé de citation `loi89-9` manquante dans `references.json` du volume — signalé, non corrigé (lecture seule).
- Pas de vérification faite sur le tableau détaillé des 162 lignes du recueil, opération par opération (uniquement les totaux agrégés par nature et par secteur ont été confrontés aux CSV de tunisia-data).
- Pas d'ouverture du PDF JORT pour confirmer le texte précis des articles cités (ex. art. 23 à 32 de la loi 89-9) : vérification limitée aux métadonnées (dates, pages, titres) de `jort_cache.db`, conformément à la consigne de ne pas lire de PDF non ciblé ; plusieurs fascicules anciens (1989) semblent être des PDF image sans couche texte, ce qui rendrait de toute façon un contrôle textuel coûteux (OCR nécessaire).
- Je n'ai pas vérifié le TODO sur les textes d'autorisation de la seconde licence de téléphonie mobile et de Tunisie Télécom (mentionné comme à lire par le documentaliste).
