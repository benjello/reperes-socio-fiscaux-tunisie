# L'emploi, la masse salariale et les résultats (`_emploi_comptes.qmd`)

> **Note du coordinateur (2026-12-04).** Les signaux « clé de citation absente de `references.json` » de ce dossier sont des **faux positifs** : ces clés sont dans la bibliographie commune `site/fr/references.json` (cascade déclarée dans le `_quarto.yml` du volume). Contrôle par script sur tout le volume : 0 clé absente, 0 citation non résolue dans le rendu. Ces signaux sont retirés du tableau de bord.

Mots : 2185 (2293 selon fidélité) · TODO : 2 · Figures : 3 · Taux d'erreur de l'échantillon : 0 écart / 3 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Effectifs et masse salariale des entreprises publiques (hors secteur financier, hors caisses) pour les quatre seuls exercices publiés : 2018, 2019, 2020, 2022.
- Avertit explicitement que les quatre points ne forment pas une série homogène (périmètre différent à chaque édition).
- Concentration forte : les 40 entreprises de l'échantillon font 85-86 % des agents ; la STEG seule emploie 13 473 agents en 2022.
- Résultat net agrégé négatif sur les six exercices publiés 2017-2022, de −177,9 MD à −4 187,1 MD.
- Les produits d'exploitation incluent les subventions, ce qui peut faire paraître positif un résultat d'exploitation qui ne l'est qu'après subvention.
- Tableau des six éditions du rapport (LF2020 à LF2025) avec leurs périmètres respectifs, utile pour comprendre pourquoi les séries ne se chaînent pas.
- Comptes en partie provisoires : 62 entreprises sur 85 ont des états arrêtés pour l'exercice 2022, les 23 autres reposent sur des documents transmis sans états financiers.

## Ruptures
- Aucune rupture juridique datée dans ce chapitre : il décrit des ruptures de périmètre statistique d'une édition à l'autre du rapport (pas des réformes).
- 2021-2022 : bond des produits d'exploitation (34,5 à 49,1 Md DT), concomitant avec la hausse des transferts budgétaires (+6,3 Md).

## Affirmations lourdes
- Résultat net agrégé négatif chaque année 2017-2022, jusqu'à −4 187,1 MD en 2018 (−3,7 % du PIB) : affirmation lourde qui engage le jugement sur la rentabilité du secteur public.
- Pertes concentrées : somme des résultats négatifs 2022 = 4 302,9 MD contre 1 763,2 MD de résultats positifs.
- Incohérences de source relevées et assumées dans le texte (ex. total 2020 incohérent avec la somme des fiches des 40 entreprises : 86 182 vs 81 889,5 imprimés) — bon réflexe de transparence.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| « 99 836 agents pour 84 entreprises en 2018 » | `entreprises-publiques-effectifs-ensemble.csv` (tunisia-data), ligne LF2022/2018 | confirme | Valeur et nombre d'entreprises identiques. |
| Résultat net agrégé 2018 = −4 187,1 MD, 78 entreprises | `entreprises-publiques-resultats-agreges.csv`, LF2021/2018 | confirme | Valeur exacte. |
| Résultat net agrégé 2019 = −177,9 MD, 81 entreprises | `entreprises-publiques-resultats-agreges.csv`, LF2023/2019 = −177,93 | confirme | Arrondi correct. |

## Chiffres contre figdata
| Chiffre du texte | Figdata/CSV source | Écart |
|---|---|---|
| Effectif 2018 = 99 836 | `entreprises-publiques-effectifs-ensemble.csv` | aucun |
| Résultat net 2018/2019 | `entreprises-publiques-resultats-agreges.csv` | aucun |
| (pas de CSV `figdata/` dédié à ce chapitre — les tableaux sont générés par fonctions `ep.tableau_effectifs`, `ep.tableau_resultats` sans fichier `.csv` exposé dans `figdata/`) | — | non applicable |

## Forme
- Plan clair : effectifs/masse salariale, puis panorama des éditions, puis résultats — cohérent avec la règle 16 adaptée à un chapitre de constat statistique plutôt que de réforme.
- Bon usage des blocs repliés pour les tableaux détaillés par entreprise (50 entreprises, 2016-2023).
- **Signal 1** : citations `[@minfin-ep-2020]`, `[@minfin-ep]`, `[@minfin-ep-2022]`, `[@minfin-ep-2023]`, `[@minfin-ep-2024]`, `[@minfin-ep-2025]` utilisées dans tout le chapitre mais **absentes de `entreprises_publiques/references.json`** (vérifié par recherche exacte de clé) — à corriger avant publication si ce fichier est bien la bibliographie de référence du volume (voir Reports et lacunes pour la réserve méthodologique).
- Pas de section « En bref » (signal 2, hérité du volume).

## Questions pour l'humain
- Le chapitre traite comme acquis que « 99 523 pour 86 [entreprises] » en 2019 etc. ne forment pas une série : faut-il un graphique en points disjoints plutôt qu'une ligne, pour éviter toute lecture erronée par un lecteur pressé ? (déjà fait en partie pour les effectifs des dix plus gros employeurs, @fig-ep-effectifs)
- Le TODO sur les numéros de page « à contrôler » pour LF2022-LF2024 est-il déjà résolu ailleurs dans le backlog du dépôt source (tunisia-data) ?

## Reports et lacunes
- Je n'ai pas pu confirmer indépendamment si `entreprises_publiques/references.json` est bien la bibliographie de production (le site semble utiliser `../references.bib`, quasi vide, et il existe un second `references.json` au niveau du site, daté différemment, qui lui contient d'autres clés mais pas `minfin-ep-*` non plus) — la clé `minfin-ep-2022` etc. n'apparaît dans aucun des deux fichiers consultés. C'est un signal à vérifier par l'humain ou par le script de contrôle de bibliographie du projet, pas une certitude d'erreur de ma part.
- Pas de `figdata/*.csv` identifié pour ce chapitre (tableaux générés par fonctions Python sans export CSV séparé) : impossible de faire le contrôle « chiffres contre figdata » prévu au point 3 de la consigne au sens strict ; vérification faite directement contre les CSV source de tunisia-data à la place.
- Pas de vérification faite sur les effectifs des entreprises individuelles (STEG, CPG, GCT, Transtu, Tunisair) faute de budget — échantillon limité aux trois totaux agrégés les plus structurants.
