# Ce qu'est une entreprise publique, et la tutelle de l'État (`_statut.qmd`)

Mots : 11 219 · TODO : 1 · Figures : 1 · Taux d'erreur de l'échantillon : 0 écart / 7 vérifiés (2 non vérifiables)

## Ce que le chapitre établit
- Le périmètre des entreprises publiques tient à deux lois (1969, 1985) puis à la loi n° 89-9 de 1989 (plus de 50 % de participation publique), dans sa rédaction de 1996 à 2006.
- Chronologie complète des réformes de 1969 à 2019 : tutelle étendue aux filiales (1969), seuil de 34 % (1985), cession autorisée (1987), seuil à plus de 50 % (1989), banques/assurances puis liste d'établissements (1994-2001), tutelle allégée en concurrence (2006), rapport annuel obligatoire (2019).
- Quatre décrets d'application de l'article 22 ter (2006, 2009, 2013, 2020) allègent la tutelle d'entreprises nommément désignées, sans abroger les décrets antérieurs.
- Trois catégories juridiques d'entreprises publiques (établissement public non administratif sur liste, société à capital 100 % public, société à participation publique >50 %).
- Le contrôle des fautes de gestion passe de la Cour de discipline financière (1985-2019, 21 rapports annuels dépouillés) à la Cour des comptes (depuis le 1ᵉʳ janvier 2020).
- La désignation des administrateurs publics évolue de la nomination ministérielle (1989) au concours (depuis 2020), avec un décret de 2022 qui revient partiellement en arrière (membres indépendants, cumul de mandats).
- Aucun texte modifiant la loi de 1989 après 2006, ni la liste des établissements après 2007, n'est identifié — limite assumée et signalée par deux ancres `<!-- RECHERCHE -->`.

## Ruptures
- 1989 (loi n° 89-9) : refonte complète du périmètre, seuil à plus de 50 %.
- 1994-2001 (lois n° 94-102 puis n° 2001-33) : extension aux banques et assurances détenues à 34 %, puis retrait.
- 1996 (loi n° 96-74) : restriction aux établissements non administratifs inscrits sur liste.
- 2006 (loi n° 2006-36, art. 22 ter) : tutelle allégée pour les entreprises en concurrence ou en restructuration.
- 2019 (loi organique du budget, 13 février 2019) : rapport annuel sur les entreprises publiques rendu obligatoire.
- 2020 (loi organique n° 2019-41) : transfert du contentieux des fautes de gestion à la Cour des comptes.

## Affirmations lourdes
- « Aucun texte qui modifierait cette loi après 2006 n'est identifié ici » et « aucun décret modifiant la liste des établissements après 2007 » : jugement de recherche négatif, correctement balisé par deux ancres `<!-- RECHERCHE -->`, pas présenté comme certitude absolue.
- Nombre d'entreprises publiques recensées (110 pour 2020-2021, 111 pour 2022-2023, 114 pour 2024, 115 pour 2025) : chiffre qui engage l'ampleur du périmètre décrit dans tout le volume.
- Le décret de 2022 « renverse deux règles de 2020 » en matière de gouvernance (membres indépendants, cumul de mandats) : jugement explicite sur un recul de gouvernance, à vérifier comme neutre de ton.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi n° 89-9 du 1er février 1989, p. 203-205 | sqlite3 jort_cache.db | confirmé | numéro, date, pages identiques |
| Loi n° 2006-36 du 12 juin 2006, art. 22 ter, p. 1533 | sqlite3 jort_cache.db | confirmé | date et page identiques |
| Loi n° 94-102 du 1er août 1994, p. 1290-1291 | sqlite3 jort_cache.db | confirmé | date et pages identiques |
| Loi n° 85-74 du 20 juillet 1985 (Cour de discipline financière), p. 963-964 | sqlite3 jort_cache.db | confirmé | date et pages identiques |
| 111/114/115 entreprises recensées (LF 2022-2025) | tunisia-data/sources/entreprises-publiques.md, l.139 | confirmé | formulation quasi identique dans la fiche source |
| Loi organique n° 2019-15 du 13 février 2019 (loi organique du budget), art. 45-46, p. 400-401 | sqlite3 (numéro/date confirmés) ; PDF JORT n° 13/2019 | non_verifiable | le fascicule PDF disponible ne couvre que les pages 354-375 ; pages 400-401 hors de l'extrait local |
| Loi organique n° 2019-41 du 30 avril 2019 (Cour des comptes), art. 111 et 164-166 | sqlite3 jort_cache.db | non_verifiable | numéro introuvable dans la base (recherches par numéro et LIKE infructueuses) |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| CDF 1986-1989 : 1987=67, 1988=5, 1989=12 saisines ; 20 affaires tranchées, 6 condamnations | figdata/fig_ep_cdf.csv | aucun |
| Table tbl-ep-cdf (saisines/tranchées/condamnations 1990-2009, ex. 2001 : 9 saisines, 31 tranchées, 12 condamnations) | figdata/fig_ep_cdf.csv (non dépouillé ligne à ligne au-delà de l'échantillon) | non vérifié en totalité (cf. reports) |

## Forme
- Pas de section « En bref » (signal 2, cohérent avec le constat d'ensemble du volume).
- Plan clair : mise en place → grandes réformes → état du droit → gouvernance ; conforme à la règle 16, avec un bon équilibre entre texte principal et détail replié en `.chronologie-repliable`.
- Les tableaux d'activité de la Cour de discipline financière (1986-2009) sont denses mais correctement repliés ; le texte au-dessus (pics, reflux, catégories de parties lésées) reste lisible seul.
- Chiffres du PIB absents de ce chapitre (`pib: 0` dans les contrôles de forme) : cohérent, le sujet n'appelle pas de comparaison au PIB.
- Les tableaux de réforme (@tbl-ep-reformes, @tbl-ep-administrateurs) condensent bien l'essentiel en tête de chapitre — signal 2 : rien à corriger, bon exemple à citer pour les autres chapitres du volume.
- Une petite incohérence de forme : l'article 22 bis est dit imprimé « 12 (bis) » dans l'édition française par erreur typographique de la source (signalé dans le texte) — bien noté comme fait de la source, pas une erreur du chapitre.

## Questions pour l'humain
- Les deux constats négatifs (« aucun texte identifié après 2006 », « aucun décret après 2007 ») sont-ils encore valides à la date de relecture, ou faut-il relancer une recherche avant publication ?
- Le jugement « le décret de 2022 renverse deux règles de 2020 » est factuel mais pourrait être lu comme une appréciation du sens de la réforme (recul de gouvernance) : ton à valider.
- Le nombre d'entreprises recensées (110 à 115 selon l'année) dépend entièrement des rapports du ministère des Finances, dont le périmètre change d'une édition à l'autre (mentionné au chapitre) : le volume assume-t-il explicitement cette instabilité de dénominateur ailleurs (ex. annexe-liste) ?

## Reports et lacunes
- Deux citations (loi organique n° 2019-15, p. 400-401 ; loi organique n° 2019-41) non vérifiables avec les moyens locaux disponibles : fascicule PDF incomplet pour la première, entrée introuvable dans la base sqlite pour la seconde (pas de recherche web, conforme à la consigne).
- Le gros tableau d'activité de la Cour de discipline financière (21 rapports, ~20 lignes) n'a été recoupé avec figdata que sur le premier bloc (1986-1989) ; les lignes 1990-2009 n'ont pas été vérifiées une à une faute de budget.
- Le tableau des décrets d'application de l'article 22 ter (2006-2020) et celui des règles de désignation des administrateurs (1989-2022) n'ont pas fait l'objet d'une vérification source par source (seul un échantillon des lois-mères a été contrôlé).
