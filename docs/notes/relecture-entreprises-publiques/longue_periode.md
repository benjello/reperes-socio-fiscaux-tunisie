# La longue période (`_longue_periode.qmd`)
Mots : 1500 (1733 selon fidélité) · TODO : 1 · Figures : 1 · Taux d'erreur de l'échantillon : 0 écart / 3 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Met côte à côte, 2010-2024, quatre flux de clôture budgétaire touchant les entreprises publiques : versements au budget (dont profits de la BCT), remboursement de dette garantie, remboursements de prêts rétrocédés, recettes de privatisation.
- Identifie un basculement : la part du budget dans les profits de la Banque centrale dépasse les bénéfices des entreprises dans les versements depuis 2017.
- Montre la disparition des recettes de cession dans les tableaux de clôture depuis 2017.
- Documente une rupture de présentation en 2020 (la Cour n'imprime plus de total consolidé).
- Signale les trous de série : rien avant 1987 pour les flux, rien avant 2016-2017 pour les transferts par entreprise et l'encours de la dette garantie ; effectifs connus pour quatre exercices seulement.
- Pose une note de méthode complète (tableau des ruptures de présentation par flux et par gestion).

## Ruptures
- 2017 : la part BCT dans les versements dépasse les bénéfices des entreprises (texte, non datée par un acte juridique — constat statistique).
- 2017 : le principal de dette garantie payé par l'État devient marginal (vs pic 2013-2015, raffinage).
- 2017 : plus aucune ligne de recettes de privatisation dans les tableaux de clôture.
- 2020 : rupture de nomenclature — la Cour cesse d'imprimer un total consolidé des versements au budget ; les prêts rétrocédés extérieurs basculent des recettes extraordinaires vers les ressources d'emprunt.
- 2016-2017 : début des séries de transferts par entreprise et d'encours de la dette garantie dans les annexes du ministère des Finances.

## Affirmations lourdes
- Encours de la dette garantie : « augmente chaque année en dinars » depuis 2017, pas vérifié en valeur absolue ici (hors échantillon retenu).
- Les rapports de clôture ne ventilent jamais la dépense par entreprise bénéficiaire — limite méthodologique assumée et répétée, structurante pour tout le volume.
- Mention en TODO (non publiée) d'une reprise de dette Tunisair de 165 MD autorisée en 2014 : reste un report, pas une affirmation du texte publié.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| « 2013 reprend 1 000 MD du solde [...] cession de 35 % de Tunisie Télécom de 2006 » | `entreprises-publiques-privatisation.csv` (tunisia-data) et note méthode de `fig_ep_cessions.csv.yml` | confirme | La note de figdata donne explicitement « 2013 : 1 070,402 MD et 1 000 MD » — les deux valeurs sont attestées, le texte retient 1 000 MD. |
| Cession de 35 % de Tunisie Télécom datée de 2006 | `fig_ep_cessions.csv` : ligne 2006 = 3 110,48 MD, note « UNE OPÉRATION FAIT LA MOITIÉ DU TOTAL : 2006, 3 110,5 MD » | confirme | Date et ordre de grandeur cohérents avec la bibliographie DGPV. |
| « De 2021 à 2024, [les prêts rétrocédés remboursés] dépassent chaque année ceux de 2013 à 2019 » | `cdc-cloture-entreprises-publiques-2010-2024.csv` (lignes retroces_exterieurs) | confirme | 2021 : 323,9 MD ; 2022 : 219,8 MD ; 2023 : 257,0 MD ; 2024 : 303,0 MD — tous supérieurs au maximum 2013-2019 (186,0 MD en 2018). |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| « 1 000 MD » (cession 2013) | `fig_ep_cessions.csv` ligne 2013 = 1070,402 MD (édition CdC) | Le texte retient la valeur alternative (1 000 MD) documentée en note ; cohérent, pas un écart de fait. |
| Cession 2006 « pour l'essentiel » Tunisie Télécom | `fig_ep_cessions.csv` ligne 2006 = 3110,48 MD | Cohérent (texte ne chiffre pas précisément ce point). |

## Forme
- Respecte le plan attendu pour un chapitre de synthèse transversale : état des lieux puis lacunes, pas de récit de recherche dans le texte publié (les ancres `<!-- RECHERCHE ... -->` sont correctement hors texte).
- Pas de section « En bref » (constat général du volume, signal 2 — à corriger au niveau du volume, pas spécifique à ce chapitre).
- Chiffres toujours en série datée, pas de valeur isolée ; cohérent avec la règle 9 malgré l'absence quasi générale de dinars constants dans le volume (signal 2, hérité du volume).
- Le TODO documentaliste est long et dense (reprises de dette Tunisair, fonds de restructuration) : contenu utile mais à vérifier qu'il ne contient aucune affirmation implicite non sourcée (signal 2, suivi en relecture du backlog).

## Questions pour l'humain
- Le chapitre assume une limite forte (pas de ventilation par entreprise avant 2016-2017) : faut-il une mention plus visible en tête de chapitre (pas seulement en synthèse de section) pour le lecteur pressé ?
- Rapport de clôture de la gestion 2010 absent du catalogue de la Cour, gestion 2017 au catalogue sans fichier : l'écriture à la Cour ou la recherche à l'Assemblée mentionnée en TODO a-t-elle été tentée ?

## Reports et lacunes
- Je n'ai pas vérifié l'encours de la dette garantie en valeur absolue (série longue, hors échantillon retenu faute de budget).
- Le TODO documentaliste mentionne une reprise de dette Tunisair de 165 MD (2014) : aucune source locale trouvée rapidement (`grep` sur les CSV tunisia-data sans résultat ciblé) ; reste un report du chapitre lui-même, non vérifié ici, pas de recherche web faite (hors périmètre).
- Je n'ai pas confronté le tableau replié (`tbl-ep-cdc-flux`) poste par poste aux rapports PDF originaux ; seule la cohérence avec les CSV de transcription a été contrôlée.
