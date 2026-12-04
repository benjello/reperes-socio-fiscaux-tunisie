# Les grandes entreprises (`_grandes_entreprises.qmd`)
Mots : 1 972 · TODO : 0 · Figures : 3 · Taux d'erreur de l'échantillon : 0 écart / 6 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Chapitre d'ouverture de la partie « Les entreprises » : transferts du budget et résultats nets d'une douzaine de grandes entreprises publiques, 2017-2022.
- Trois entreprises (STIR, Office des céréales, STEG) concentrent 10,9 Md DT sur 14,6 Md DT de transferts en 2022 (valeur provisoire).
- Convention méthodologique explicite et bien tenue : trois grandeurs à ne pas confondre — transferts du budget (flux), subvention d'exploitation (ligne comptable), dette envers l'État (encours) — illustrée exercice par exercice pour 2019.
- Les classements du ministère des Finances ne publient le résultat net que pour les dix premiers bénéfices et les dix premières pertes : une case vide n'est pas un résultat nul (point méthodologique explicite, bien traité).
- Des révisions substantielles d'une édition à l'autre : transferts STIR 2019 (1 296,0 MD en LF 2021 → 1 905,3 MD en LF 2023) ; résultat Groupe chimique 2020 (−205,0 MD en LF 2023 → −593,3 MD en LF 2024).
- Une créance de l'État sur les entreprises n'est documentée par aucune série systématique par entreprise (lacune signalée explicitement dans le texte, pas reportée en TODO caché).

## Ruptures
- 2019 : année retenue pour le rapprochement des trois grandeurs (transferts, subvention, dette) faute d'exercice plus récent où les trois soient imprimées ensemble pour 22 entreprises.
- Révision de 2020 à 2024 du résultat net du Groupe chimique tunisien (−205,0 → −593,3 MD) entre deux éditions du rapport.
- Révision des transferts STIR de 2019 (quasi-doublement entre deux éditions, lié au mécanisme de solde de subvention les années suivantes).

## Affirmations lourdes
- 6 956,8 MD d'arriérés de subventions non réglées fin 2023 (retard de paiement de l'État envers les entreprises), explicitement non chiffré en délai — bon traitement de l'incertitude, sans affirmation hasardeuse.
- Transferts cumulés 2022 : 14,6 Md DT pour l'échantillon, dont 10,9 Md DT pour trois entreprises seulement — concentration budgétaire majeure.
- Résultat net « avant modifications comptables » retenu par les classements ministériels (ex. STEG 2021 : −42,7 MD retenu contre +3 469,6 MD après modifications) : écart d'affichage comptable à fort enjeu si mal compris par un lecteur pressé.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Transfert STEG 2019 = subvention d'exploitation = 1 242,0 MD | `figdata/fig_ep_ge_transferts.csv` | confirmé | valeur identique dans les trois éditions (LF 2021-2023) |
| Transfert STIR 2019 : 1 296,0 MD (LF 2021) → 1 905,3 MD (LF 2023) | `figdata/fig_ep_ge_transferts.csv` | confirmé | les deux valeurs et les deux éditions concordent exactement |
| Transfert SONEDE 2019 = 169,9 MD (dernière édition) | `figdata/fig_ep_ge_transferts.csv` | confirmé | LF 2023 : 169,9 ; éditions antérieures 169,6 (cohérent avec « révisé ») |
| Clé de citation `@minfin-ep`, `@minfin-ep-2022`, `@minfin-ep-2023`, `@minfin-ep-2024` | `references.json` du volume | confirmé | clés présentes avec titres cohérents (rapports annexe 9 des lois de finances) |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| STEG 2019 : 1 242,0 MD (transfert = subvention) | `fig_ep_ge_transferts.csv` : 1242.0 | aucun |
| STIR 2019 : 1 296,0 → 1 905,3 MD | `fig_ep_ge_transferts.csv` : 1296.0 (LF2021/2022), 1905.3 (LF2023) | aucun |
| SONEDE 2019 : 169,9 MD | `fig_ep_ge_transferts.csv` : 169.9 (LF2023) | aucun |

## Forme
- Pas de section « En bref » (constat d'ensemble du volume). **Signal 2.**
- Tous les montants en dinars courants ; aucune série constante sur la période 2017-2022, malgré une inflation significative sur ces années. **Signal 2.**
- Exemplaire au regard de la règle 10 : la section « Trois grandeurs à ne pas confondre » est précisément le traitement que la convention de forme demande (familles de chiffres jamais mêlées, chacune nommée et methodée) — aucun signal à ce titre.
- Bonne gestion de l'absence de données (lacune consignée, sans supposition, pour les délais de paiement et les créances par entreprise) — conforme à la règle 2.

## Questions pour l'humain
- Le chapitre documente une lacune structurelle (aucune série de délai de paiement des arriérés, aucune créance de l'État par entreprise hors sept entreprises de tête) : faut-il la mentionner en tête de la partie III plutôt qu'en fin de chapitre, pour qu'un lecteur rapide ne la manque pas ?
- Les classements de résultat net (dix premiers bénéfices / dix premières pertes) induisent un biais de sélection explicite ; le chapitre le signale, mais aucune figure ne montre combien d'entreprises échappent chaque année au classement — à juger utile ou non.

## Reports et lacunes
- Je n'ai vérifié que les transferts (3 entreprises, 2019) parmi les nombreux chiffres du chapitre ; les résultats nets 2017-2022 (Transtu, SNCFT, Office des céréales) et le tableau de rapprochement des 22 entreprises n'ont pas été recoupés individuellement avec les fiches sources, faute de budget.
- Je n'ai pas vérifié le montant exact de 6 956,8 MD d'arriérés de subventions (renvoyé à la section @sec-ep-croisees, hors de mon lot).
