# L'énergie (`_energie.qmd`)
Mots : 22 893 · TODO : 18 (+ 1 RECHERCHE) · Figures : 15 (10 tableaux) · Taux d'erreur de l'échantillon : 0 écart / 9 vérifiés (0 non vérifiable strict, 2 partiellement vérifiables)

## Ce que le chapitre établit
- Présente six entreprises publiques de l'énergie (STEG, ETAP, STIR, SNDP, SOTRAPIL, CTF) : naissance, statut, résultats, emploi, dette envers/créances sur l'État, garanties.
- STEG : capitaux propres négatifs depuis 2017 (sauf 2021), passifs de 6 624,0 MD (2013) à 17 994,5 MD (2023), opinions des commissaires aux comptes 2005-2021 avec réserves récurrentes (inventaire des immobilisations, patrimoine de 1962 non évalué).
- Énergies renouvelables/photovoltaïque : loi de 2015 ouvre le monopole STEG, quatre régimes (autoconsommation, autorisations, concessions, STEG en propre), objectif 30 % en 2030 ; trajectoire chiffrée volontairement laissée en attente (TODO figures) faute de série homogène.
- ETAP : résultats positifs sauf 2020-2021, dette envers l'État, réserves des commissaires sur le Cost Oil et le GPL Hasdrubal.
- STIR : fortes subventions budgétaires (869,4 MD en 2017 à 4 321,0 MD en 2022), pertes récurrentes, fonds propres négatifs, garanties « Mourabaha » répétées (2015, 2017, 2020, 2023), aucun rapport annuel/état financier en ligne identifié (lacune signalée).
- SNDP, SOTRAPIL, CTF : situations plus modestes, SOTRAPIL et CTF sans subvention d'exploitation ; CTF seule entreprise exemptée aussi du régime commun de recrutement (2020).
- Chapitre dense en tableaux repliés de fiches ministérielles et de textes juridiques (registres), avec de nombreux TODO et un bloc RECHERCHE conformes à la convention.

## Ruptures
- 1962 : décret-loi n° 62-8, nationalisation électricité/gaz et création de la STEG.
- 1972 : loi n° 72-22, création de l'ETAP.
- 1975 : rachat par l'État des actions du groupe ENI/ANIC/AGIP dans la STIR et l'ancêtre de la SNDP (rupture classée comme telle dans le registre STIR).
- 2015 : loi n° 2015-12, fin du monopole STEG pour le renouvelable (classée « rupture » dans le tableau des réformes).
- 2016-2024 : déploiement du renouvelable (décret de 2016, loi de 2019, concessions « 500/800 MW ») — classé étapes, cohérent avec la convention (pas de sur-classement en rupture).

## Affirmations lourdes
- STIR : subvention passant de 869,4 MD (2017) à 4 321,0 MD (2022, provisoire) et à 2 840,1 MD en 2023 (provisoire) ; fonds propres négatifs jusqu'à −1 728,9 MD (2022, provisoire selon une édition) avec écarts signalés entre éditions (jusqu'à 1 454,1 MD d'écart sur les fonds propres 2020, signe inversé) — le texte signale lui-même l'écart sans l'expliquer.
- STEG : passifs doublant en dix ans (6 624,0 → 17 994,5 MD), capitaux propres négatifs sauf 2021 (effet de « modifications comptables » retraitant +3 469,6 MD en 2021 puis −2 716,1 MD en 2022).
- Garanties de l'État au profit de la STIR pour ses importations de pétrole brut (150 M USD en 2014, 136 M USD en 2019, 100 M USD en 2023) : engagement hors bilan répété, à rapprocher du chapitre des garanties.
- Réserves des commissaires aux comptes de la STEG et de l'ETAP non levées sur plusieurs exercices (patrimoine non évalué depuis 1962 pour la STEG ; restitution des sites et GPL Hasdrubal pour l'ETAP, jusqu'à 86 % du bénéfice 2018 absorbé par la seule réserve sur les provisions de restitution).

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Décret-loi n° 62-8 du 3 avril 1962, JORT p. 363-364 | jort_cache.db (table textes) | confirme | date_signature 1962-04-03, JORT n° 18, p. 363-367 (fourchette couvrant 363-364) |
| Loi n° 72-22 du 10 mars 1972, p. 314 | jort_cache.db | confirme | date, JORT n° 11, page identiques |
| Loi n° 60-11 du 26 juillet 1960, p. 1005 | jort_cache.db | confirme | titre, date, JORT n° 36, page identiques |
| Décret gouvernemental n° 2016-1393 du 19 déc. 2016 (compensation STIR, plafond 152,0 MD) | jort_cache.db | confirme (partiel) | numéro/date confirmés ; champ `pages` vide en base, montant 152 034 304 dinars non recoupé sur PDF (non vérifié, pas de fascicule ouvert faute de temps) |
| Loi n° 2015-12 du 11 mai 2015 (JORT n° 38 du 12 mai) | jort_cache.db + fascicule JORT 2015/fr/Jo0382015.pdf | confirme (partiel) | date et JORT n° 38 confirmés ; la base ne porte que la pagination arabe (p. 1243-1247), alors que le chapitre cite p. 926-932 (édition française) ; le fascicule du dossier « fr » ouvert est en fait en arabe — pagination française non vérifiable localement avec les moyens de cet échantillon |
| Loi n° 2019-47 du 29 mai 2019 — le chapitre signale lui-même une lacune (« référence au JO à confirmer ») | jort_cache.db | confirme | JORT n° 47 du 29 mai 2019, p. 1756-1765 : la lacune signalée dans le texte peut être levée |
| Décret gouvernemental n° 2016-1123 du 24 août 2016 (JORT n° 71 du 30 août) | jort_cache.db | confirme | date_signature et date de publication identiques |
| Loi n° 82-60 du 30 juin 1982 (SOTRAPIL), JORT n° 48 du 2 juillet | jort_cache.db | confirme | titre, dates, pages 1489-1490 identiques |
| Décret gouvernemental n° 2020-1061 du 30 décembre 2020 (CTF, art. 22 ter) | jort_cache.db | confirme | titre, dates, pages 3351-3352 identiques |

Citations et `references.json` : échantillon de clés (`@dl62-8-steg`, `@loi72-22-etap`, `@loi60-11-stir`, `@loi2015-12`, `@loi2019-47`, `@decret2016-1123`, `@loi82-60-sotrapil`, `@decret2020-1061`) non recoupé individuellement avec `references.json` faute de temps (voir lacunes) ; forme des clés cohérente avec le reste du volume.

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| STEG, passifs fin 2013 : 6 624,0 MD | `fig_ep_steg_comptes.csv` : 6 623,963 | aucun (arrondi) |
| STEG, passifs fin 2023 : 17 994,5 MD | idem : 17 994,491 | aucun (arrondi) |
| ETAP, produits d'exploitation 2004 : 372,6 MD | `fig_ep_etap_rapports.csv` : 372,586 | aucun |
| ETAP, produits d'exploitation 2022 : 3 151,2 MD | idem : 3 151,185 | aucun |
| STIR, transferts du budget 2017 : 869,4 MD / 2022 : 4 321,0 MD | `fig_ep_stir_budget.csv` | aucun, valeurs identiques |

## Forme
- Conforme pour l'essentiel à la convention : ruptures en gras au premier plan, détail replié en `.chronologie-repliable`, TODO et RECHERCHE correctement ancrés, séparation claire des familles de chiffres (comptes publiés vs fiches ministérielles, jamais mêlées sans le dire).
- **Signal 1 (à corriger avant publication)** : la section énergies renouvelables renvoie deux fois à une « longue période » (@sec-ep-enr-longue-periode) qui reste sans aucune figure versée (TODO figures non résolu) : le lecteur suit un lien vers une section sans contenu chiffré propre — à combler ou à retirer avant publication.
- **Signal 1** : pas de section « En bref » (constat général du lot, cohérent avec les autres chapitres) — absence à trancher au niveau du volume.
- **Signal 2 (à retravailler)** : le chapitre mêle, dans une même puce, des familles de chiffres différentes sans les nommer explicitement comme telles (comptes publiés de l'entreprise vs fiches du ministère des Finances) ; la distinction existe mais est implicite, repose sur la mémoire du lecteur d'une section à l'autre.
- **Signal 2** : aucune valeur en dinars constants dans tout le chapitre (règle 9), malgré des séries longues (STEG 2013-2023, ETAP 2004-2024) qui se prêtent à un indice de prix.
- Les six sous-chapitres suivent un schéma répété (statut légal → comptes → dette/garanties → emploi → source → annexes repliées), ce qui est cohérent et lisible, mais allonge le chapitre par répétition de structure plutôt que par argument.

## Questions pour l'humain
- Le chapitre documente longuement les désaccords entre éditions du rapport du ministère des Finances (signes inversés, écarts de plusieurs centaines de MD) sans trancher : est-ce le traitement souhaité (transparence sur la donnée) ou faut-il une note de synthèse plus explicite sur la fiabilité de la source ?
- La section renouvelable renvoie plusieurs fois à une trajectoire chiffrée non encore constituée : faut-il publier le chapitre sans cette figure, la retirer des renvois, ou attendre qu'elle existe ?
- Le choix de ne jamais chaîner les séries d'origine différente (ex. basse tension vs toitures résidentiel) est prudent mais laisse le lecteur sans vue d'ensemble du renouvelable : est-ce le niveau de rigueur voulu pour un chapitre publié, ou réservé au travail interne ?

## Reports et lacunes
- Montant exact de la compensation STIR de 2016 (152 034 304 dinars, décret n° 2016-1393) non recoupé avec le PDF du fascicule JORT (champ `pages` vide dans la base, fascicule non ouvert faute de temps) — à vérifier en priorité si ce chapitre est retravaillé, car c'est une affirmation lourde (créances réciproques État/STIR).
- Pagination française de la loi n° 2015-12 (p. 926-932 citée dans le chapitre) non confirmée : le fascicule JORT 2015 n° 38 du dossier `fr` local s'est révélé être en arabe (p. 1243-1247 dans la base) ; absence d'un fascicule français exploité localement pour ce numéro — lacune à signaler au documentaliste, pas nécessairement une erreur du chapitre (paginations arabe/française distinctes étant courantes).
- Échantillon de vérification concentré sur les textes juridiques (dates/numéros/pages JORT) et cinq valeurs figdata ; je n'ai pas vérifié les montants issus des rapports annuels d'entreprises (ETAP, STEG, STIR) ni les rapports de la Cour des comptes cités pour les garanties (@cdc-cloture-*), faute de temps dans le budget imparti.
- Pas de vérification systématique des clés de `references.json` (existence, forme d'URL pist.tn) au-delà des huit citations juridiques contrôlées par la base JORT ; le volume a 207 citations dans ce seul chapitre, l'échantillon est donc très partiel sur ce point précis.
- Je n'ai pas ouvert les CSV `fig_ep_cotees_cac_etap.csv` / `fig_ep_cotees_cac_steg.csv` (opinions des commissaires aux comptes) pour confronter le détail année par année aux puces correspondantes du texte ; seules les valeurs comptables ont été recoupées.
- Les nombreux TODO du chapitre (18) documentent déjà eux-mêmes des lacunes de sourcing (rapports STIR/SNDP/CTF introuvables en ligne, listes de participations incomplètes, arrêtés de prix de rachat du photovoltaïque non identifiés) : je ne les ai pas revérifiés, ils sont pris tels quels comme déjà consignés par le documentaliste.
