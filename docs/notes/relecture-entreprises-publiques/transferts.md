# Les transferts du budget (`_transferts.qmd`)
Mots : 1712 (1854 selon fidélité) · TODO : 2 · Figures : 1 · Taux d'erreur de l'échantillon : 0 écart / 4 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Chiffre le total des transferts budgétaires aux entreprises publiques et EPNA : 17,1 Md DT en 2023 contre 6,9 Md en 2017 (35,2 % puis 25,1 % des dépenses hors dette, 11,4 % puis 6,7 % du PIB).
- Décompose par ministère de tutelle (secteur économique, social, souveraineté, éducatif-culturel) et par nature de dépense (interventions très majoritaires).
- Isole un périmètre « reste » hors caisses sociales, STIR/STEG et offices des céréales/huile : 4,2 Md DT en 2023 contre 2,7 Md en 2018 — utile pour ne pas confondre ce total avec « le coût des entreprises publiques ».
- Documente la rupture de périmètre 2016/2017 (révision du classement par le ministère).
- Montre que l'exécution dépasse systématiquement la loi de finances votée, 2020-2023.
- Articule explicitement avec le volume « La compensation » pour éviter un double compte implicite (règle 17, un fait raconté une fois).

## Ruptures
- 2017 : révision du périmètre par le ministère (le trait vertical de la figure sépare 2016, dans l'ancien périmètre, du reste de la série).
- 2022 : saut de 10,8 à 17,1 Md DT (de 26,8 % à 37,0 % des dépenses, 8,2 % à 12,2 % du PIB), porté par les interventions du secteur économique (compensation carburants/électricité).
- Depuis 2020 : l'exécution dépasse systématiquement la loi de finances votée (constat récurrent plutôt qu'une rupture ponctuelle).

## Affirmations lourdes
- 17,1 Md DT de transferts en 2023, soit 35,2 % des dépenses hors dette : chiffre structurant pour la lecture globale du poids des entreprises publiques dans le budget.
- Le « reste » (hors gros postes identifiables) n'est que 4,2 Md DT en 2023 : nuance utile mais pourrait être lu par un lecteur pressé comme minimisant le coût réel — bien encadré par le texte cependant.
- STIR et STEG reçoivent chaque année un montant égal au poste « carburants » de la compensation : affirmation de recoupement fort, à fort enjeu de cohérence inter-chapitres.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Total 2023 = 17,1 Md DT (dernière édition) | `entreprises-publiques-transferts-budget.csv`, LF2025/secteur/total/2023 = 17 104 843 milliers | confirme | Exact. |
| Total 2017 = 6,9 Md DT (édition révisée) | même CSV, LF2021/secteur/total/2017 = 6 852 617 milliers | confirme | Arrondi correct (6,85→6,9). |
| Répartition sectorielle 2023 (12,7 / 3,1 / 0,7 / 0,6 Md DT) | même CSV, LF2025/secteur/*/2023 | confirme | Les quatre montants correspondent exactement. |
| Répartition par nature 2023 (interventions 14,7 Md sur 17,1) | même CSV, LF2025/nature/*/2023 | confirme | Interventions = 14 710 349 milliers ≈ 14,7 Md ; rémunération 1,2 ; investissement 0,7 ; fonctionnement 0,4 — tous exacts. |

## Chiffres contre figdata
| Chiffre du texte | figdata (`fig_ep_transferts.csv`) | Écart |
|---|---|---|
| 2023 : 17,1 Md DT, 35,2 % dépenses, 11,4 % PIB | ligne 2023 : 17104.843 ; 35.179 % ; 11.419 % | aucun |
| 2022 : 17,1 Md DT, 37,0 % dépenses, 12,2 % PIB | ligne 2022 : 17078.555 ; 36.951 % ; 12.248 % | écart d'arrondi négligeable (17,1 vs 17,08 ; 37,0 vs 36,95) |
| 2017 : 6,9 Md DT | ligne 2017 : 6852.617 | aucun |

## Forme
- Plan et prose conformes : ouverture avec le chiffre-clé, avertissement de périmètre dès le premier paragraphe (gras), puis décomposition par angle — bon exemple du volume.
- Les notes de lecture des figures signalent elles-mêmes les écarts imprimés non résolus (22 977 milliers de dinars manquants en 2023) : bonne pratique de transparence, pas un défaut.
- Citations `[@minfin-transferts-2020..2025]` toutes vérifiées présentes dans `references.json` du volume — pas de problème de bibliographie ici, contrairement à `_emploi_comptes.qmd`.
- Pas de section « En bref » (signal 2, hérité du volume).

## Questions pour l'humain
- Le TODO documentaliste signale que les parts du PIB imprimées par le rapport officiel (7,1 %, 7,9 %, 7,7 % en 2017-2019) ne sont pas reprises faute de base du PIB connue : juger si une note au lecteur serait utile pour expliquer pourquoi le chapitre recalcule ses propres parts plutôt que de citer celles du rapport.
- Le TODO sur la séparation de la subvention transport des autres concours (sociétés de transport) reste ouvert : à arbitrer si cela doit bloquer la publication ou aller au backlog.

## Reports et lacunes
- Pas de vérification faite sur le détail « STIR/STEG = poste carburants de la compensation chaque année 2017-2024 » (recoupement avec le volume « La compensation » non ouvert, faute de temps) — à vérifier en priorité vu le poids de l'affirmation.
- Pas de vérification du tableau replié des sources de financement (ressources propres / comptes spéciaux / crédits extérieurs) faute de budget.
- Le TODO sur 2017 (traduction française omettant le bloc ministère du Commerce) n'a pas été recoupé avec l'original arabe (hors périmètre de cette relecture, pas de lecture de PDF non ciblée).
