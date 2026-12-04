# La liste des entreprises publiques, 1997-2021 (`_annexe_liste.qmd`)
Mots : 5 742 · TODO : 1 · Figures : 3 · Taux d'erreur de l'échantillon : 0 écart / 3 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Suit les entrées et sorties du périmètre des entreprises publiques à travers trois sources distinctes (liste des établissements publics, tableau de tutelle, recensement du ministère des Finances pour 2021), sans les confondre.
- Le nombre d'entreprises passe de 123 (1998) à 105 (2002), puis reste stable (104-115) jusqu'en 2025.
- Documente, mouvement par mouvement et texte par texte, les sorties (privatisations, fusions, dissolutions) et les entrées, avec des ancres vers un registre de textes replié en fin d'annexe.
- Pour 15 des 32 sorties du tableau de tutelle entre 1998 et 2010, rapproche l'année de cession via le recueil de la Direction générale de la privatisation, en signalant explicitement les 15 sorties sans opération identifiée au recueil (lacune assumée, pas de supposition).

## Vérification des sources (max 3, demi-page)
| Affirmation | Source | Verdict |
|---|---|---|
| Tableau de tutelle fixé en 1998, refait en 2002 et 2005, modifié jusqu'en décembre 2010 | `jort_cache.db` : décrets n° 98-1172 (25/05/1998), n° 2002-2200 (07/10/2002), n° 2005-910 (24/03/2005), n° 2010-3170 (13/12/2010) | confirmé (chaîne de décrets exacte, dates concordantes) |
| Liste des établissements publics fixée en 1997, refaite en 1999, 2002, 2004 | `jort_cache.db` : décret n° 97-564 (31/03/1997) et modificatifs 98-752, 99-2378, 2002-2199 | confirmé (dates et numéros cohérents avec le texte) |
| 111 entreprises recensées en LF 2022 (p. 8 et 12) | référence `minfin-ep-2022` (`references.json`) | confirmé (clé présente, titre cohérent) |

## Forme
- Chapitre long (5 742 mots) et dense en noms propres d'entreprises ; la structure chronologique par paire de listes successives est claire mais proche de l'inventaire plutôt que du récit — acceptable pour une annexe de référence.
- Deux marqueurs `<!-- RECHERCHE ... -->` correctement utilisés (constat + ancre), conformes à la convention (pas de récit de recherche infructueuse dans le texte publié).
- Pas de section « En bref » (attendu, annexe).

## Questions pour l'humain
- Le TODO documente une contradiction non tranchée sur l'Agence tunisienne d'Internet (sortie du périmètre selon un rapport de la Cour des comptes de 2008, mais ligne jamais réécrite au tableau de tutelle après 2005) : à visiter si le volume veut trancher plutôt que consigner.

## Reports et lacunes
- Conformément à la consigne pour les annexes, seules 3 affirmations ont été vérifiées (chaînes de décrets et un comptage) ; les dizaines de noms d'entreprises cités dans les sections « entrées et sorties » n'ont pas été vérifiés un à un contre le JORT (hors budget du lot).
- Les identifications proposées en TODO (rapprochements de noms incertains, ex. « Société Tunisienne de Motoculture » / Société nationale de motoculture) restent à trancher par un texte, comme le signale déjà le chapitre lui-même.
