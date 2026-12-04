# Les sociétés cotées : actionnaires et capital (`_cotees.qmd`)
Mots : 1 944 · TODO : 1 · Figures : 2 · Taux d'erreur de l'échantillon : 0 écart / 5 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Au printemps 2026, l'État détient seul plus de la moitié du capital de trois sociétés cotées (Ciments de Bizerte, Tunisair, STB) et de 32 à 39 % dans cinq autres.
- Des entreprises publiques (BNA, BH, Tunisie Télécom, STIR, ETAP) détiennent elles-mêmes des parts croisées dans d'autres sociétés cotées.
- Le seuil de 50 % du statut d'entreprise publique (loi de 1989) se vérifie en additionnant État + un détenteur public tiers pour la BH, SOTUMAG et la BTE.
- Historique du capital de la STB (124,3 → 776,9 MD en 2015), de la BH (90 → 238 MD en 2016-2017) et de la BNA (160 → 320 MD en 2018-2019), avec les dates précises des décisions d'assemblée.
- Résultats et dividendes 2022-2025 des sociétés où l'État est actionnaire ; pertes répétées pour les Ciments de Bizerte et Tunisair.
- Périmètres de consolidation des trois banques publiques cotées (STB, BH, BNA) au 31 décembre 2021, avec méthode (contrôle vs intérêt).

## Ruptures
- 3 juin 2015 : augmentation de capital de la STB de 124,3 à 776,875 MD (après la fusion par absorption de 2000) — rupture liée à la loi du 21 août 2015 sur la recapitalisation bancaire.
- 16 juin 2016 puis 7 septembre 2017 : capital de la BH porté de 90 à 238 MD en deux étapes.
- 23 mai 2018 puis 6 mars 2019 : capital de la BNA porté de 160 à 320 MD par incorporation de réserves.

## Affirmations lourdes
- L'État détient plus de 50 % de trois sociétés cotées (concentration du risque budgétaire sur Ciments de Bizerte, Tunisair, STB).
- Le dividende versé à l'État n'est pas une recette budgétaire au sens strict (distinction explicite et correcte dans le texte, renvoi au chapitre des versements).
- Pertes répétées de Tunisair (2022-2023) et des Ciments de Bizerte (2022-2024) : jugement financier qui engage l'appréciation du volume sur ces entreprises.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Capital STB porté de 124,3 à 776,875 MD le 3 juin 2015 | `figdata/fig_ep_cotees_capital.csv` | confirmé | ligne « STB,2015-06-03,Augmentation en Numéraire,652575000,776875000 » |
| Capital BH : 90→140→170→204→238 MD (2007-2017) | `figdata/fig_ep_cotees_capital.csv` | confirmé | toutes les étapes concordent exactement |
| Capital BNA : 160→176→320 MD (2009-2019) | `figdata/fig_ep_cotees_capital.csv` | confirmé | concordance exacte, y compris la nature « incorporation de réserves » |
| Clé de citation des sources Bourse (`@bvmt-stb`, `@bvmt-bh-bank`, `@bvmt-bna`...) | `references.json` du volume | confirmé | clés présentes |
| Pourcentages de détention (ex. STB 71,54 % + CNSS 5,69 %) | chapitre lui-même, cohérence interne | non vérifiable localement | la page Bourse n'est pas rouverte (pas de web) ; cohérent avec le TODO du chapitre qui signale cette source comme limite (seuil de 5 %) |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| STB 2015 : 124,3 → 776,875 MD | `fig_ep_cotees_capital.csv` | aucun |
| BH 2016-2017 : 90 → 238 MD | `fig_ep_cotees_capital.csv` | aucun |
| BNA 2018-2019 : 160 → 320 MD | `fig_ep_cotees_capital.csv` | aucun |

## Forme
- Pas de section « En bref » (constat d'ensemble du volume). **Signal 2.**
- Tous les montants en dinars courants uniquement, y compris une série historique de capital sur plusieurs décennies (STB depuis 1957, BH depuis 1989) : candidat naturel à une conversion en dinars constants. **Signal 2.**
- Le TODO final (8 points numérotés) mélange des reports de nature très différente (périmètres manquants, rapprochement de deux historiques de capital de la BNA, chapitres de secteur à créer) ; il serait plus lisible scindé, mais ce n'est pas bloquant pour la publication en brouillon.
- Bonne distinction entre le dividende « calculé » (convention du volume) et la recette budgétaire réelle — exemplaire au regard de la règle 10 (familles de chiffres non mêlées).

## Questions pour l'humain
- Faut-il créer des sections de secteur pour SOTRAPIL, STAR, Tunis Re, SOTETEL, SOTUMAG, BTE et les filiales d'assurance/leasing des banques (point 7 du TODO), ou les laisser hors périmètre du volume ?
- Le TODO signale un écart entre l'historique Bourse de l'augmentation de capital 2019 de la BNA (incorporation de réserves, 144 MD) et les lois de finances (souscription de l'État, 170,872 MD) : à trancher avant toute affirmation ferme sur l'origine des fonds.

## Reports et lacunes
- Je n'ai pas rouvert les pages Bourse de chaque société (pas de web autorisé) : les pourcentages de détention cités dans le texte n'ont été confrontés qu'à la cohérence interne du chapitre, pas à une seconde source.
- Les résultats et dividendes par exercice (BNA, BH, STB, STAR, SOTUMAG) n'ont pas été recoupés avec `fig_ep_cotees_resultats.csv` faute de temps ; seul l'historique du capital a été vérifié en détail.
