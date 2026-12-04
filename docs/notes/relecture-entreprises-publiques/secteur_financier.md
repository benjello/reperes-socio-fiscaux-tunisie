# Le secteur financier public (`_secteur_financier.qmd`)

> **Note du coordinateur (2026-12-04).** Les signaux « clé de citation absente de `references.json` » de ce dossier sont des **faux positifs** : ces clés sont dans la bibliographie commune `site/fr/references.json` (cascade déclarée dans le `_quarto.yml` du volume). Contrôle par script sur tout le volume : 0 clé absente, 0 citation non résolue dans le rendu. Ces signaux sont retirés du tableau de bord.


Mots : 29 202 · TODO : 18 · Figures : 31 · Taux d'erreur de l'échantillon : 0 écart / 10 affirmations juridiques vérifiées (0 non vérifiable sur le fond ; 1 page non recoupable dans la base de métadonnées mais confirmée par `references.json`) + 4 chiffres confirmés contre `figdata/`.

## Ce que le chapitre établit

- Présente dix entités du secteur financier public : cinq banques publiques (STB, BH, BNA, BFPME, BTS), la CPSCL, et trois sociétés cotées à participation publique minoritaire ou mixte (BTE, STAR, Tunis Re).
- Pour chaque banque : capital et garanties de l'État (textes datés), comptes du tableau des banques publiques du ministère des Finances 2018-2023, ratios prudentiels, et opinion des commissaires aux comptes exercice par exercice sur longue période (souvent quinze à vingt exercices).
- Documente systématiquement l'écart mère/groupe (comptes individuels vs consolidés) et le périmètre de consolidation, filiale par filiale, pour STB, BH, BNA, BTE.
- Chiffre la dégradation ou l'amélioration des ratios réglementaires (solvabilité, Tier 1, créances classées) banque par banque, avec les minimums réglementaires en repère.
- Isole deux cas de détresse financière documentée par les commissaires aux comptes : la BFPME (fonds propres négatifs depuis 2020, pertes chaque année 2018-2023) et la BTE (ratio de solvabilité négatif en 2024, incertitude sur la continuité d'exploitation).
- Documente la concentration du risque de crédit de la BNA sur les entreprises publiques, en particulier l'Office des céréales (de 1 805 MD fin 2019 à 5 520 MD fin 2024, garanti par l'État).
- Relève les incohérences entre éditions successives du rapport du ministère des Finances (LF 2022, LF 2024, LF 2025) pour plusieurs banques, de façon transparente et chiffrée.

## Ruptures

- 1989 (BH) : transformation de la Caisse nationale d'épargne-logement en banque, loi n° 89-18.
- 2012 (STB) : souscription de 41 MD au capital et mise en jeu de la garantie de l'État pour 117 MD (loi n° 2012-17).
- 1994 et 2004 (BNA) : transferts de créances de l'État (133 MD puis 160 MD) en « dotation non remboursable », avec garantie.
- 2019 (BNA) : recapitalisation par compensation, capital porté de 176 à 320 MD (renvoyée au chapitre « Restructurer »).
- 2024 (BFPME) : augmentation de capital de 59,06 MD par compensation de dette, puis réduction et reconstitution du capital en 2024-2025 (assemblées extraordinaires).
- 2026 (BNA, BFPME, BTS) : trois réformes de la loi de finances 2026 qui engagent les banques publiques sur des quotas de financement agricole ou des abandons de créances — textes très récents, non encore mis en œuvre au moment de la rédaction.

## Affirmations lourdes

- Engagements de la BNA envers l'Office des céréales : de 524 MD (2016) à 5 520 MD (2024), garantis à 100 % par l'État de 2022 à 2024 — exposition budgétaire indirecte considérable, bien documentée et sourcée.
- BFPME : pertes cumulées de 142 882 KDT fin 2024, situation nette négative de 53 041 KDT, ratio de solvabilité à −5,9 % — établissement public en situation d'insolvabilité prudentielle depuis plusieurs exercices.
- BTE : ratio de solvabilité de −0,29 % fin 2024, capital minimum non atteint (38,9 MD de fonds propres pour un minimum de 50 MD), incertitude sur la continuité d'exploitation relevée par les commissaires.
- Réserves récurrentes des commissaires aux comptes de la STB et de la BH sur des comptes de suspens anciens et des insuffisances de système d'information, non résolues sur quinze ans.
- STB : absence de dividende versé à l'État de 2020 à 2023, malgré un résultat net positif chaque année.

## Vérification des sources

| Affirmation (ligne) | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi n° 57-15 du 17 août 1957, 200 millions de francs, JORT p. 64 | `jort_cache.db` | confirme | numéro, date, jort_numero 7, page 0064 exacts |
| Loi n° 2012-17 du 21 septembre 2012, 41 MD + garantie 117 MD, JORT p. 2220 | `jort_cache.db` | confirme | titre, date, jort_numero 76, page 2220 exacts |
| Loi n° 89-18 du 22 février 1989 (transformation BH), JORT p. 339 | `jort_cache.db` | confirme | date_publication 1989-03-03 = « 3 mars 1989 » du texte |
| Loi n° 2018-8 du 12 février 2018 (garantie BEI 120 M€), JORT p. 396 | `jort_cache.db` (sans page) + `references.json` | confirme | page absente de la base de métadonnées mais confirmée par la notice bibliographique du volume |
| Loi n° 59-47 du 28 avril 1959 (BNA, 200 000 dinars) | `jort_cache.db` | confirme | numéro, date, page 419-420 exacts |
| Loi n° 94-30 du 21 février 1994 (BNA, transfert 133 MD) | `jort_cache.db` | confirme | titre, date, page 325 exacts |
| Décret n° 2004-751 du 22 mars 2004 (garantie BNA 160 MD) | `jort_cache.db` | confirme | titre, date, page 732 exacts |
| Loi n° 2009-27 du 11 mai 2009 (BNA, 30 MD) | `jort_cache.db` | confirme | date, page 1270 exacts |
| Loi n° 97-87 du 29 décembre 1997 (BTS, 6 MD) | `jort_cache.db` | confirme | date, page 2435 exacts |
| Loi n° 2001-56 du 22 mai 2001 (CPSCL, fonds de dotation 86,16 MD) | `jort_cache.db` | confirme | date, page 1200 exacts |
| Citations `@minfin-ep`, `@minfin-ep-2020/2022/2024/2025` (37 occurrences dans ce chapitre) | `references.json` | confirmé (correction du coordinateur) | les clés sont dans `site/fr/references.json`, bibliographie partagée du site ; le script `cles.py` ne trouve aucune clé absente dans le volume |

## Chiffres contre figdata

| Chiffre du texte | figdata | Écart |
|---|---|---|
| STB, total des actifs fin 2018 : 10 520 MD | `fig_ep_stb_fiches.csv`, 2018 : 10520,0 | aucun |
| STB, total des actifs fin 2023 et résultat net : 14 597 MD / 50,6 MD | `fig_ep_stb_fiches.csv`, 2023 : 14597,0 / 50,6 | aucun |
| BNA, total des actifs et résultat net fin 2018 : 11 663 MD / 175 MD | `fig_ep_bna_fiches.csv`, 2018 : 11663,0 / 175,0 | aucun |
| BNA, total des actifs et résultat net fin 2023 : 20 469 MD / 190 MD | `fig_ep_bna_fiches.csv`, 2023 : 20469,0 / 190,0 | aucun |
| BTS, résultat net 2018 et 2023 : 5,8 MD / 9,8 MD | `fig_ep_bts_fiches.csv` | aucun |

## Forme

- ~~Signal 1 : citations `@minfin-ep*` sans entrée bibliographique~~ — faux positif, retiré par le coordinateur (entrées dans `site/fr/references.json`).
- **Signal 1** : absence de section « En bref » (constat d'ensemble du volume, confirmé ici) — le chapitre commence directement par la STB, sans vue d'ensemble du secteur financier public (nombre d'entités, poids total des actifs, exposition de l'État).
- **Signal 2 (à retravailler)** : le chapitre est très long (29 200 mots, 1 415 lignes) pour neuf sous-sections répétant une structure identique (capital, comptes, ratios, filiales, mère/groupe, commissaires aux comptes) ; le lecteur doit parcourir un volume important de détail chronologique par banque avant d'atteindre une vue d'ensemble du secteur — aucune n'existe dans ce chapitre.
- **Signal 2** : aucun montant en dinars constants (règle 9) sur des séries longues (BTE 2004-2024, BTS 2006-2025, STAR 2002-2024) ; toutes les comparaisons d'une entreprise à l'autre ou d'un exercice à l'autre sont en dinars courants.
- Pas de rupture isolée hors série : chaque texte juridique est systématiquement daté et replacé dans un tableau chronologique repliable — conforme à la convention.
- Les tableaux de ratios et de réserves des commissaires aux comptes restent au premier plan (non repliés), conformément à la règle 10 (tableau court visible) ; le détail exercice par exercice est replié — bonne application.
- Quelques passages très denses en chiffres bruts non arrondis (par ex. les motifs de réserve de la BNA ou de la STB, chiffrés au dinar ou au KDT près sur dix ans) relèvent davantage d'un dépouillement exhaustif que d'un texte rédigé pour un lecteur non spécialiste — tension avec la règle 29 (ton académique, prose développée, pas un dépouillement commenté).

## Questions pour l'humain

- Faut-il une section de synthèse en tête de chapitre (poids agrégé du secteur financier public, exposition totale de l'État via garanties et dotations non remboursables) avant de détailler chaque établissement ? Le chapitre n'en a pas.
- Le traitement très détaillé des réserves des commissaires aux comptes, exercice par exercice sur quinze à vingt ans et par banque, est-il le niveau de détail voulu pour un chapitre publié, ou relève-t-il d'un fichier de travail à renvoyer en annexe/replié plus largement ?
- La BTE et Tunis Re sont des sociétés cotées où l'État n'est pas majoritaire (32 % et moins de 5 % via l'État directement) : le chapitre les traite au même rang que les banques publiques à 100 % ou majoritaires (STB, BH, BNA, BFPME, BTS) — périmètre à trancher par l'humain (le texte le signale lui-même pour Tunis Re).
- La lacune bibliographique sur `@minfin-ep*` est-elle un problème de build à corriger immédiatement (avant publication même en brouillon), ou un report déjà identifié par l'équipe technique ?

## Reports et lacunes

- Échantillon de vérification limité aux textes juridiques (10 lois/décrets) et à 5 cross-checks figdata, sur un total de 281 citations et 384 occurrences de montants en dinars dans le chapitre : l'essentiel des chiffres d'états financiers individuels (BTE, STAR, Tunis Re, BFPME, BTS) cités dans le texte n'a pas été recoupé avec les PDF de la Bourse de Tunis ou du CMF — hors du périmètre de l'échantillon et du budget imparti (pas de téléchargement, pas de lecture de PDF hors métadonnées déjà extraites).
- Les nombreux TODO (documentaliste) laissés dans le texte (18 au total) listent eux-mêmes des lacunes assumées par les auteurs (textes non lus, rapports annuels à obtenir, écarts non expliqués) : je ne les ai pas revérifiés un par un, je me fie à leur présence comme preuve de transparence méthodologique déjà actée.
- Je n'ai pas vérifié si la lacune `@minfin-ep*` dans `references.json` touche aussi les éditions citées par numéro de page précis (ex. `@minfin-ep-2022, p. 39`) dans les quinze autres chapitres du volume qui la partagent — signalé comme constat transversal mais non quantifié chapitre par chapitre.
- Pas de vérification du rendu HTML réel (poids de page, affichage des figures Python) : le constat d'ensemble indique que cette page dépasse le budget de poids, mais je n'ai pas mesuré par combien ni identifié quelle figure en est la cause principale (31 figures dans ce seul chapitre).
