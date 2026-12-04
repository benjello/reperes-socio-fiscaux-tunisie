# Les dividendes et les versements au budget (`_recettes.qmd`)

> **Note du coordinateur (2026-12-04).** Les signaux « clé de citation absente de `references.json` » de ce dossier sont des **faux positifs** : ces clés sont dans la bibliographie commune `site/fr/references.json` (cascade déclarée dans le `_quarto.yml` du volume). Contrôle par script sur tout le volume : 0 clé absente, 0 citation non résolue dans le rendu. Ces signaux sont retirés du tableau de bord.

Mots : 4628 (5027 selon fidélité) · TODO : 3 · Figures : 4 · Taux d'erreur de l'échantillon : 0 écart / 12 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Distingue nettement deux flux que le rapport officiel tient séparés : la part de l'État dans les bénéfices des entreprises (dividendes), et l'ensemble des versements au budget (d'abord fiscaux).
- Chiffre la part de l'État dans les bénéfices 2017-2023 : de 98,3 MD (2020) à 333,0 MD (2018), très concentrée sur quelques entreprises (ETAP notamment).
- Documente la retenue sur les bénéfices de la Banque centrale alimentant le Fonds de péréquation des changes (1999-2001) et ses conséquences sur l'écart entre part arrêtée et montant inscrit au budget, avec un travail d'enquête remarquable sur les écarts non expliqués (fiche de recherche dédiée).
- Remonte la série des versements au budget à 1983 via les rapports de la Banque centrale, avec changements de périmètre (revenus pétroliers) et de base du PIB bien signalés.
- Articule les trois périodes de la série (1983-2016 BCT, 2003-2009 clôture, 2010-2024 clôture détaillée) sans les confondre.
- Relève une rupture de définition en 2018 entre deux éditions du rapport sur les entreprises publiques (régie des tabacs : 1 559,2 MD vs 910,1 MD).

## Ruptures
- Gestion 1999 : création du Fonds de péréquation des changes (loi de finances 1999, art. 18).
- Gestion 2001 : le fonds alimenté par une retenue sur les bénéfices de la BCT (loi de finances 2001, art. 34).
- 1993 : séparation des revenus pétroliers de la ligne « revenus des participations » (avant 1993 agrégés).
- 2017 : la part du budget dans les profits de la BCT dépasse la moitié des versements (cohérent avec `_longue_periode.qmd`).
- 2020 : la Cour des comptes cesse d'imprimer un total consolidé des versements (rupture de présentation, déjà vue dans d'autres chapitres du lot).
- 2025 (édition LF2025 du rapport EP) : disparition du tableau croisé versements/transferts par échantillon, remplacé par les encours croisés.

## Affirmations lourdes
- Écart documenté et non résolu de 109,3 MD en 2011 entre la BCT (1 457,5 MD) et la Cour des comptes (1 566,8 MD) — affirmation d'incertitude assumée plutôt que choix arbitraire, bonne pratique.
- Écart de 8 MD sur la part BCT au budget 2011 entre Cour des comptes (874 MD) et ministère des Finances/BCT (882 MD) — même traitement transparent.
- Le solde échantillon « reçoit plus qu'il ne verse » : 6 939,8 MD en 2022 (valeur provisoire) — affirmation à fort relief politique, correctement datée et sourcée à une édition précise.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi de finances 1999 (loi n° 98-111 du 28/12/1998), art. 18, p. 2502, création du Fonds de péréquation des changes | `jort_cache.db` : entrée "Art.18 ... creation d'un fonds de perequation des changes", page 2502 | confirme | Correspondance exacte, y compris le numéro de page et l'intitulé officiel. |
| Loi de finances 2001 (loi n° 2000-98 du 25/12/2000), art. 34, p. 3178, « cinquième tiret » ajouté au fonds | `jort_cache.db` : "Art.34 ajoutant ... un cinquieme tiret", page 3178 | confirme | Intitulé officiel identique au mot près. |
| Part de l'État dans les bénéfices, exercice 2018 = 333,0 MD, dont 295 MD de l'ETAP | `entreprises-publiques-dividendes.csv` (tunisia-data) | confirme | Exact. |
| Exercice 2019 : 146,5 MD de l'ETAP sur 263,8 MD | même CSV | confirme | Exact. |
| Exercice 2020 = 98,3 MD (minimum de la série 2017-2023) | même CSV, LF2024 | confirme | Exact. |
| Exercice 2022 : 99,3 MD (partiel, LF2024) puis 204,6 MD (arrêté, LF2025) | même CSV | confirme | Les deux valeurs par édition correspondent précisément. |

## Chiffres contre figdata
| Chiffre du texte | figdata (`fig_ep_dividendes.csv`) | Écart |
|---|---|---|
| 2018 : 333,0 MD, 1,12 % dépenses, 0,29 % PIB | ligne 2018/LF2022 : 333.0 ; 1.117 % ; 0.295 % | aucun (arrondi) |
| 2020 : 98,3 MD, 0,26 % dépenses, 0,08 % PIB | ligne 2020/LF2024 : 98.3 ; 0.261 % ; 0.082 % | aucun |
| 2022 : 204,6 MD (arrêté) / 99,3 MD (partiel LF2024) | lignes 2022/LF2025 et 2022/LF2024 | aucun |

## Forme
- **Signal 1** : clés de citation `[@lf-1999]` et `[@lf-2001]` absentes de `references.json` du volume, malgré une vérification juridique par ailleurs irréprochable (dates, articles et pages exacts) — à corriger, probablement un simple renommage de clé oublié dans la bibliographie.
- **Signal 1** : `[@minfin-finances-publiques-2011]` cité deux fois mais absent de `references.json` (seul `minfin-finances-publiques-2010` y figure).
- Chapitre dense et très rigoureux : chaque écart de source est documenté avec sa raison probable ou laissé en recherche ouverte plutôt que lissé — exemplaire pour la méthode du volume (voir aussi `_cessions.qmd`).
- Beaucoup de notes en TODO/RECHERCHE très détaillées (fiches nommées, pages précises) : bon signe de traçabilité, mais alourdit la lecture ; cohérent avec la convention des blocs repliés.
- Pas de section « En bref » (signal 2, hérité du volume).
- Chapitre long et dense en chiffres (97 mentions de dinars au script de forme) : au moins deux familles de chiffres cohabitent (comptabilité budgétaire de la Cour, données de la Banque centrale) mais elles sont bien distinguées par section, pas mêlées dans un même paragraphe (règle 10 respectée).

## Questions pour l'humain
- Les écarts non résolus (109,3 MD en 2011, 8 MD en 2011, écarts de 5-10 MD sur plusieurs exercices 2002-2007) occupent une place importante du texte : juger si certains peuvent être déplacés en note repliée pour alléger le texte principal, tout en gardant la trace du travail de recherche.
- Le TODO sur la ventilation 2011 (chercher dans le rapport de clôture de la gestion 2011 et le rapport « Finances publiques ») reste ouvert : à prioriser avant publication finale ou à assumer comme limite documentée ?

## Reports et lacunes
- Clés de citation `lf-1999`, `lf-2001`, `minfin-finances-publiques-2011` à vérifier dans la bibliographie du volume — signalé, non corrigé (lecture seule).
- Pas de vérification faite sur les figures `fig_ep_flux.csv`, `fig_ep_versements.csv` et `fig_ep_bct_ra.csv` (uniquement `fig_ep_dividendes.csv` confronté), faute de budget — le texte semble cohérent en première lecture avec les montants cités en prose.
- Les nombreuses citations à des pages précises des rapports annuels de la Banque centrale (1983-2025, plus de 25 rapports cités) n'ont pas été vérifiées une à une : seul le travail sur les lois de finances 1999 et 2001 a été confronté à `jort_cache.db` ; un contrôle systématique des pages BCT demanderait l'ouverture de chaque rapport PDF, hors périmètre de l'échantillon prévu par la consigne.
