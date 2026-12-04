# L'eau et les communications (`_eau_communications.qmd`)

Mots : 15 755 · TODO : 10 · Figures : 11 (+ 4 tableaux) · Taux d'erreur de l'échantillon : 0 écart / 7 vérifiés (0 non vérifiable)

## Ce que le chapitre établit

- Quatre entreprises traitées une par une, selon la même grille (statut, comptes, dette, subvention, emploi) : SONEDE, ONAS, Tunisie Télécom, La Poste.
- Chacune est systématiquement distinguée entre ce que le budget lui verse (transferts) et, pour Tunisie Télécom, ce qu'elle verse au budget (contribution aux ressources propres, part de l'État dans les bénéfices) — la confusion classique entre les deux flux est évitée.
- Les dettes et créances croisées avec l'État sont chiffrées et renvoyées à un chapitre dédié (`@sec-ep-croisees`), évitant la redite.
- Les garanties de l'État aux emprunts de chaque entreprise sont recensées texte par texte, avec confrontation systématique aux rapports de la Cour des comptes sur la clôture du budget (aucune ligne de paiement de 2010 à 2024 pour ces trois entreprises).
- Une section spécifique documente, pour Tunisie Télécom, les opinions des commissaires aux comptes (2007-2009) avec le détail des réserves — rare dans le volume d'après les constats d'ensemble.
- Chaque entreprise a sa propre section « Des éditions qui ne concordent pas » qui chiffre les écarts entre éditions successives du rapport du ministère des Finances — traitement rigoureux de la volatilité des chiffres provisoires.
- La Poste est présentée avec sa spécificité (comptes courants postaux, bilan de plus de 12 milliards de DT porté hors du format des fiches d'entreprise classiques).

## Ruptures

- **1993** (loi n° 93-41) : l'ONAS change de statut et de tutelle (ministère de l'Environnement), devient soumis au régime fiscal des établissements publics administratifs — qualifiée « rupture » dans le texte.
- **1998** (code de la poste, loi n° 98-38) : cadre juridique de l'activité postale créé ex nihilo — qualifiée « rupture ».
- **2004** (loi de finances pour 2004, prose seulement) : l'Office national des télécommunications devient la Société nationale des télécommunications, société anonyme — changement de nature juridique majeur, **non repris comme ligne de la table de chronologie** du chapitre (pas d'ancre `#r-ep-tt-2004`).
- **2006** (prose, renvoi à `@sec-ep-cessions-operations`) : ouverture de 35 % du capital de Tunisie Télécom à un partenaire privé (Emirates International Telecommunications) et sortie du droit commun de la tutelle — rupture de gouvernance, traitée uniquement en prose et par renvoi.
- **2020** (décret gouvernemental n° 2020-422) : Tunisie Télécom soustraite à la réglementation des marchés publics et à une grande part du décret sur la tutelle — rupture de régime juridique, présente dans la table mais qualifiée « étape ».

## Affirmations lourdes

- SONEDE : 809,2 MD de créances sur l'État fin 2023 (3e montant du classement) ; dette totale de 1 056,4 MD fin 2018 (édition LF 2022).
- ONAS : 252,0 MD de dettes envers l'État fin 2023 (9e montant).
- Tunisie Télécom : compensation de 136,5 MD de créances croisées avec l'État en 2022, avec abandon de pénalités liées aux amnisties fiscales de 2019 et 2022 — opération qui mélange relation commerciale et politique fiscale.
- La Poste : bilan de 15,6 Md DT fin 2023 (passifs hors fonds propres), bénéfices cumulés de 298,4 MD sur 2021-2023 qui résorbent les pertes antérieures.
- Réserves des commissaires aux comptes de Tunisie Télécom (2007-2009) : jusqu'à sept motifs de réserve une année donnée, dont des encaissements clients non identifiés de plusieurs dizaines de MD et un risque fiscal de 44,6 MD sur la TVA du chiffre d'affaires international — jugement professionnel qui engage la crédibilité des comptes publiés.
- Garanties de l'État : plus d'une douzaine de prêts garantis recensés pour les trois entreprises (SONEDE, ONAS, Tunisie Télécom), en devises (euros, dollars, yens, dinars koweïtiens) — somme agrégée non donnée dans le chapitre (seulement les lignes).

## Vérification des sources

| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi n° 68-22 du 2 juillet 1968, création SONEDE, JORT n°27, p. 743-745 | `jort_cache.db`, table `textes` | confirmé | Numéro, date, JORT et pages exacts |
| Loi n° 76-21 du 21 janvier 1976, JORT n°5, p. 168 | `jort_cache.db` | confirmé | Modification du conseil d'administration SONEDE, concorde |
| Loi n° 2018-3 du 22 janvier 2018, garantie AFD 60 M€ SONEDE, JORT n°8, p. 264 | `jort_cache.db` | confirmé | Titre exact (station du Sahel), date, page concordent |
| Loi n° 2019-48 du 3 juin 2019, dotation SONEDE 641 200 028 DT | `jort_cache.db` + PDF `Jo0472019.pdf` (pdftotext p. 1654) | confirmé | Montant et sa décomposition (261 381 629 + 269 656 482 + 110 161 917) retrouvés mot pour mot dans le PDF |
| Loi n° 93-41 du 19 avril 1993, ONAS, JORT n°30, p. 531 | `jort_cache.db` | confirmé | Concorde |
| Loi n° 95-36 du 17 avril 1995, création Tunisie Télécom, JORT n°33, p. 796-797 | `jort_cache.db` | confirmé | Concorde |
| Décret n° 98-1305 du 15 juin 1998, création Office national des postes, JORT n°51, p. 1369-1371 | `jort_cache.db` | confirmé | Concorde |
| Clés de citation (`loi68-22-sonede`, `loi2019-48-sonede`, `minfin-ep-2024`, etc.) | `references.json` (local) puis `site/fr/references.json` | confirmé | Les clés `minfin-ep*` ne sont pas dans le `references.json` du sous-dossier mais dans celui du niveau `fr/` (613 entrées) — fonctionnement normal, pas une anomalie |

## Chiffres contre figdata

| Chiffre du texte | figdata | Écart |
|---|---|---|
| SONEDE, transferts du budget 2022 : 369,1 MD, chiffre provisoire | `fig_ep_sonede_budget.csv` : 369.1, LF 2024, statut provisoire | aucun |
| Tunisie Télécom, fonds propres fin 2018 : 1 380,4 MD | `fig_ep_tt_fiches.csv` : 1380.4 | aucun |
| Tunisie Télécom, dette totale fin 2018 : 2 081,9 MD, dont 1 235,0 MD banques et 128,4 MD État | `fig_ep_tt_fiches.csv` : 2081.9 / 1235.0 / 128.4 | aucun |
| La Poste, total des passifs fin 2021 : 12 055,4 MD | `fig_ep_poste_fiches.csv` : 12055.4 | aucun |

Échantillon limité à SONEDE, Tunisie Télécom et La Poste faute de temps ; ONAS non croisée avec figdata.

## Forme

- Signal 1 (à corriger avant publication) : absence de section « En bref » en tête de chapitre, malgré le plan type (règle 16) ; le résumé des quatre entreprises doit se déduire des quatre phrases en gras, ce qui n'équivaut pas à une section dédiée.
- Signal 1 : aucun montant en dinars constants (règle 9) malgré des séries longues (1968-2024) et des montants cumulés sur plusieurs décennies (dotations SONEDE 1968-2013, fonds propres, dette) — risque de lecture faussée de l'évolution réelle sur une période à forte inflation.
- Signal 2 (à retravailler) : les ruptures de statut de Tunisie Télécom (2004, SA ; 2006, ouverture de capital et dérogation de tutelle) sont traitées en prose et par renvoi à d'autres chapitres, sans ligne propre dans la table de chronologie de ce chapitre — à la différence des autres ruptures (ONAS 1993, code de la poste 1998) qui, elles, ont leur ligne.
- Signal 2 : les chiffres d'activité (eau facturée, redevances, abonnés) sont systématiquement renvoyés au backlog (TODO) plutôt qu'intégrés même partiellement — cohérent avec la règle 2, mais appauvrit la description de l'activité réelle des entreprises.
- Point positif, pas un défaut : aucun récit de recherche infructueuse dans le texte publié ; toutes les recherches vaines (rapports annuels sans CAC, sites 404, Registre national payant) sont en commentaires `<!-- TODO -->`, conformément aux règles 4-6.
- Pas de mélange de familles de chiffres (règle 10) : le chapitre reste dans le registre comptable/budgétaire d'une entreprise, sans recours à la comptabilité nationale ni à des études économiques.

## Questions pour l'humain

- Faut-il ajouter une section « En bref » en tête de ce chapitre (et des 23 autres), ou juger que les phrases introductives en gras de chaque entreprise en tiennent lieu ?
- Faut-il reprendre les montants clés (transferts, dettes, fonds propres) en dinars constants, vu l'amplitude temporelle (1968-2024) ?
- La transformation de Tunisie Télécom en société anonyme (2004) et l'ouverture de son capital (2006) méritent-elles une ligne propre dans la table de chronologie de ce chapitre, plutôt qu'un simple renvoi au chapitre « Céder » ?
- Le traitement très inégal des rapports des commissaires aux comptes (document détaillé pour Tunisie Télécom 2007-2009, néant pour SONEDE/ONAS/Poste faute de documents en ligne) doit-il être signalé au lecteur comme une limite de la source, ou laissé tel quel (déjà fait en TODO caché) ?

## Reports et lacunes

- Échantillon de vérification des sources juridiques limité à 7 affirmations (minimum du barème vu la longueur, 15 755 mots → 6-7 attendus) ; sur les 84 citations et ~250 occurrences de montants en dinars du chapitre, la couverture reste très partielle. Non vérifiés faute de temps : les montants en devises des garanties (ex. 60 M€, 30 M dinars koweïtiens) au-delà de l'identification correcte de la loi d'approbation ; le contenu détaillé des conventions annexées (non lues, comme le signale d'ailleurs le chapitre lui-même).
- N'ai pas rouvert le document de référence 2010 de Tunisie Telecom (`es-tt-2009`) pour recontrôler les chiffres des réserves des commissaires aux comptes (49,8 MD, 336,2 MD, risque fiscal de 44,6 MD, etc.) : confiance reportée sur la citation existante, non recoupée page à page.
- Croisement figdata limité à SONEDE, Tunisie Télécom et La Poste ; l'ONAS n'a pas été confrontée à `fig_ep_onas_fiches.csv` faute de temps.
- Les nombreux TODO documentalistes du chapitre (séries de textes non lus, rapports annuels sans rapport des commissaires aux comptes pour SONEDE/ONAS/Poste) sont déjà consignés par le chapitre lui-même ; je ne les ai pas rouverts ni recontrôlés, seulement constatés comme pris en compte par la convention (règle 3, manques en commentaire).
- Pas de vérification du calcul de la valeur ajoutée (figures `*_va`) ni des tableaux détaillés par exercice (`tableau_fiche_detail`), qui restent à confronter aux PDF des rapports minfin-ep si une relecture plus approfondie est décidée.
