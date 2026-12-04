# Tunisie Trade Net (`_autres_entreprises.qmd`)
Mots : 2 820 · TODO : 3 · Figures : 3 · Taux d'erreur de l'échantillon : 0 écart / 5 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- TTN est une société anonyme (capital 2 MD), sous tutelle du ministère des Finances, sans participation directe de l'État (85,25 % d'autres actionnaires publics, 14,75 % de privés).
- Dette et subvention d'exploitation nulles ou non renseignées sur toute la période 2018-2023 (fiches ministère des Finances).
- Produits d'exploitation, résultat net et fonds propres en croissance continue de 2018 à 2025 (comptes publiés par la société jusqu'en 2025).
- Effectif en baisse tendancielle (69 à 61 agents entre 2018 et 2023).
- Les éditions successives du rapport du ministère des Finances se contredisent sur plusieurs cases (effectif, immobilisations, « total des passifs » qui est en réalité le total des actifs en LF 2024).
- Opinions sans réserve des commissaires aux comptes (2023-2025), avec deux observations récurrentes (applications développées en interne, déséquilibre du fonds social) et un manquement statutaire signalé chaque année (PDG non actionnaire, art. 208 et 270 du code des sociétés commerciales).

## Ruptures
- 26 juin 2006 (effet 10 juillet 2006) : décret n° 2006-1807 fixant l'organigramme de TTN — étape.
- 26 juin 2006 (effet 10 juillet 2006) : décret n° 2006-1808 fixant les emplois fonctionnels — étape.
- 9 novembre 2009 (effet 23 novembre 2009) : décret n° 2009-3511, qui réorganise les emplois fonctionnels et abroge le décret n° 2006-1808 — ajustement.
- 29 juin 2021 : nomination d'un premier commissaire aux comptes pour 2021-2023 (assemblée générale ordinaire).
- 27 juin 2023 : nomination d'un second cabinet pour 2024-2026.

## Affirmations lourdes
- Aucune dette financière ni subvention d'exploitation sur toute la période observée (2018-2023) — affirmation forte sur l'autonomie financière de l'entreprise, bien étayée par trois éditions du rapport.
- Manquement statutaire répété (PDG non actionnaire, trois exercices de suite) : jugement qui engage la réputation de gouvernance de l'entreprise, correctement sourcé sur les rapports des commissaires aux comptes.
- Incohérence non résolue entre le rapport d'activité 2023 (commissaire nommé le 29 juin 2021, cabinet « CACI ») et l'en-tête du rapport des commissaires de 2023 (autre cabinet) — signalée en TODO, pas dans le texte publié : bon traitement.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Décret n° 2006-1807 du 26 juin 2006, art. 1-4, p. 1758-1759 | `jort_cache.db` table `textes` | confirmé | numéro, date de signature (26/06/2006) et pages (1758-1759) concordent |
| Décret n° 2009-3511 du 9 novembre 2009, art. 1 et 10, p. 3553-3555 | `jort_cache.db` | confirmé | date de signature et pages concordent exactement |
| Produits d'exploitation 2018 = 6,1 MD, effectif 69 agents | `figdata/fig_ep_ttn_fiches.csv` (édition LF 2022) | confirmé | valeurs identiques (6.1 MD, 69 agents) |
| Produits d'exploitation 2023 = 10,4 MD, effectif 61 agents | `figdata/fig_ep_ttn_fiches.csv` (édition LF 2025) | confirmé | valeurs identiques (10.4 MD, 61 agents) |
| Clé de citation et forme des références (`@decret2006-1807-ttn`, `@decret2009-3511-ttn`, `@es-ttn-2023`...) | `references.json` du volume | confirmé | clés présentes ; non vérifié au-delà (pas d'ouverture des URL) |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| Produits d'exploitation 2018 : 6,1 MD | `fig_ep_ttn_fiches.csv` : 6.1 | aucun |
| Produits d'exploitation 2023 : 10,4 MD | `fig_ep_ttn_fiches.csv` : 10.4 | aucun |
| Résultat net 2023 : 7,1 MD | `fig_ep_ttn_fiches.csv` : 7.1 (avant et après modifications comptables) | aucun |
| Effectif 2018/2023 : 69/61 agents | `fig_ep_ttn_fiches.csv` : 69.0/61.0 | aucun |

## Forme
- Pas de section « En bref » (constat d'ensemble du volume, non propre à ce chapitre). **Signal 2.**
- Tous les montants sont en dinars courants uniquement ; aucune série en dinars constants (règle 9), alors que la croissance des produits et des fonds propres sur sept ans mériterait un déflateur. **Signal 2.**
- Les TODO (3) sont correctement hors texte publié, avec ancre claire ; aucun récit de recherche dans le corps du texte. Bonne pratique.
- Le tableau des textes juridiques (registre replié) sépare bien rupture/étape/ajustement.
- Chapitre court et focalisé (une seule entreprise), cohérent avec le périmètre « domicile unique ».

## Questions pour l'humain
- Le chapitre documente un écart non résolu entre deux cabinets de commissaires aux comptes (rapport d'activité 2023 vs rapport des commissaires 2023) : ce point reste en TODO, pas dans le texte — à visiter si publication intégrale.
- Faut-il introduire des montants en dinars constants pour TTN (base à choisir) avant publication, ou différer au prochain cycle de retouche de forme ?

## Reports et lacunes
- Je n'ai vérifié que 5 affirmations sur les ~26 citations du chapitre (minimum requis : 3) ; les comptes publiés 2024-2025 et le détail des rapports des commissaires aux comptes n'ont pas été recoupés avec une source primaire autre que le texte lui-même (le chapitre cite ses propres sources de façon cohérente, mais je n'ai pas ouvert les PDF des états financiers).
- Pas de vérification de l'identité des « autres actionnaires publics » (85,25 % du capital) : le chapitre lui-même signale cette lacune en TODO, je ne l'ai pas creusée (hors périmètre de la relecture, pas de web).
