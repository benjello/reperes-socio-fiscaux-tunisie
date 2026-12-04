# L'industrie (`_industrie.qmd`)

Mots : 22 805 · TODO : 16 · Figures : 17 (+ 7 tableaux) · Taux d'erreur de l'échantillon : 0 écart / 10 vérifiés (0 non vérifiable sur les métadonnées JORT ; montants non recoupés en PDF)

## Ce que le chapitre établit
- Présente sept entreprises publiques de l'industrie une par une : CPG, GCT, El Fouladh, Ciments de Bizerte, Ciments d'Oum El Kélil, SNCPA, Agence foncière industrielle (AFI).
- Pour chacune : apports de l'État au capital depuis la création, transferts du budget, dette et créances envers l'État, garanties de l'État aux emprunts, résultats et fonds propres 2018-2023 (trois éditions du rapport du ministère des Finances), emploi.
- Deux entreprises (El Fouladh, Ciments de Bizerte) ont une sous-section sur les rapports annuels en ligne et l'opinion des commissaires aux comptes, faute de quoi pour les cinq autres (lacune documentée par TODO, pas de rapport trouvé en ligne).
- Montre un secteur très endetté et déficitaire : GCT et SNCPA à fonds propres négatifs, El Fouladh en perte chaque année 2018-2023, Ciments d'Oum El Kélil et Ciments de Bizerte aussi en perte sur la période récente ; seules la CPG (bénéficiaire en 2019, 2021-2023) et l'AFI (quasi à l'équilibre) sortent du lot.
- Documente systématiquement les divergences entre éditions successives du rapport (LF2022/LF2024/LF2025) pour chaque entreprise, avec les écarts chiffrés.
- Relie le ministère de tutelle (industrie, mines, énergie) et des dispositifs fiscaux récents (allègements CPG 2021/2026, exonérations El Fouladh, suspension de TVA SNCPA 2026).
- Documente neuf décrets de cession de terrains au dinar symbolique à l'AFI (2023-2026), hors période budgétaire couverte par les fiches.

## Ruptures
- **1993** (loi n° 93-79) : l'État convertit en capital les dettes de la SIAPE et de la SAEPA (451,5 et 227,7 MD), à l'origine du Groupe chimique tunisien.
- **1996** (loi n° 96-31) : l'État souscrit 153,6 MD à l'augmentation de capital de la CPG par conversion de dettes croisées (Trésor, CNSS, banques, STEG, SNDP).
- **2013** (loi n° 2012-27, art. 16, LF 2013) : l'État prend en charge 47,645 MD de principal et 12,644 MD d'intérêts de dettes bancaires d'El Fouladh liées à son activité d'importation de ronds à béton.
- **1991** (loi n° 91-37) : recréation de l'Agence foncière industrielle comme établissement public autonome, après son absorption en 1987 par l'Agence de promotion de l'industrie.
- **2000** (loi n° 2000-36) : assainissement financier des Ciments d'Oum El Kélil, 33,97 MD convertis en capital et 19,07 MD de dettes fiscales abandonnées.
- **1988** (loi n° 88-86) : assainissement de la SNCPA, 4,95 MD convertis en capital et 2,65 MD de participation réduite.

## Affirmations lourdes
- El Fouladh : pertes cumulées de 448,3 MD en 2023, plus de huit fois le capital (53,34 MD) ; fonds propres négatifs croissants (−235,2 MD fin 2018 à −395,8 MD fin 2023, chiffre probable) ; réserves des commissaires aux comptes sur 10 des 11 exercices lus (2013-2018, 2020-2023), dont doute explicite sur la continuité d'exploitation.
- GCT : fonds propres négatifs de fin 2020 à fin 2022 (jusqu'à −423,3 MD) ; dette totale de 1 723 MD fin 2020 (édition LF 2022) ; dix garanties de l'État depuis 1999, dont quatre conventions de Mourabaha récentes (2021-2026).
- Ciments de Bizerte : incertitude sur la continuité d'exploitation signalée par les commissaires de 2021 à 2024 (litige foncier non résolu, arrêt de production de 248 jours en 2023, dont 199 faute de coke de pétrole).
- SNCPA : activité quasi arrêtée (produits d'exploitation de 21,6 MD en 2018 à 0,4 MD en 2022, chiffre probable) ; fonds propres négatifs atteignant −481,3 MD fin 2021 ; dette envers l'État de 320 MD fin 2023, septième montant du classement des entreprises.
- Ciments d'Oum El Kélil : fonds propres négatifs croissants depuis fin 2020 (−134,9 MD fin 2023, chiffre probable) ; aucun rapport annuel ni état financier trouvé en ligne.
- Chapitre entier : pour cinq entreprises sur sept, aucune opinion de commissaire aux comptes n'est disponible (rapports non publiés ou non trouvés en ligne), ce qui limite la portée indépendante des chiffres du ministère des Finances, seule source pour ces cinq entités.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Décret-loi n° 60-25 du 22/09/1960, CPG, souscription 2 552 127 D, JO du 30/09/1960, p. 1276 | jort_cache.db (table textes) | confirme | numero, date_signature, date_publication, page concordent |
| Loi n° 93-68 du 05/07/1993, garantie CPG/UTB/CIC, dépôt JO le 09/07/1993 | jort_cache.db | confirme | date_publication = date de dépôt citée ; titre confirme les deux créanciers |
| Loi n° 93-79 du 19/07/1993, GCT, SIAPE/SAEPA, JO du 23/07/1993, p. 1028 | jort_cache.db | confirme | date, page et objet (titre) concordent |
| Loi n° 2012-27 (LF 2013) art. 16, El Fouladh, dettes bancaires | jort_cache.db (titre arabe du chapitre art. 16) | confirme | chapitre arabe de l'art. 16 nomme explicitement El Fouladh et la reprise de dette ; montants (47,645/12,644 MD) non recoupés en PDF |
| Loi n° 2019-78 (LF 2020) art. 50, El Fouladh, exonération taxe export ferraille | jort_cache.db (titre arabe du chapitre art. 50) | confirme | chapitre art. 50 nomme explicitement El Fouladh et l'exonération ; plafond de 100 000 tonnes non recoupé en PDF |
| Loi n° 75-30 du 28/04/1975, Ciments de Bizerte, rachat 126 844 actions | jort_cache.db | confirme | date, page 844 et objet concordent ; montant (162 286,104 D) non recoupé en PDF |
| Loi n° 2000-36 du 21/03/2000, assainissement Ciments d'Oum El Kélil | jort_cache.db | confirme | titre, date et page (680) concordent exactement |
| Loi n° 88-86 du 16/07/1988, assainissement SNCPA | jort_cache.db | confirme | titre, date et pages (1055-1056) concordent exactement |
| Loi n° 73-21 du 14/04/1973, création des agences foncières | jort_cache.db | confirme | titre, date et page (633) concordent |
| Décret présidentiel n° 2022-501 du 23/05/2022, vente au dinar symbolique à l'AFI | jort_cache.db | confirme | date de signature, JO n° 60 du 27/05/2022 et pages (1667-1668) concordent exactement |

Citations : clés de citation vérifiées pour un sondage de dix références (lois et rapports), toutes trouvées soit dans `entreprises_publiques/references.json`, soit dans le `references.json` du volume FR (clés génériques `lf-xxxx`) ; URL des textes JORT de la forme `pist.tn/jort/<année>/<année>F/Jo...pdf` attendue, non ouvertes.

## Chiffres contre figdata
| Chiffre du texte | figdata (`fiches_entreprises_2018_2023.csv`) | Écart |
|---|---|---|
| CPG, résultat net 2019 : 639,4 MD | LF2022, cpg, 2019, resultat_net = 639,4 | aucun |
| CPG, résultat net 2020 : −293,2 MD | LF2024, cpg, 2020, resultat_net_apres/avant modifications = −293,2 | aucun |
| GCT, fonds propres fin 2020/2021/2022 : −423,3 / −262,8 / −198,7 MD | LF2024 (2020) et LF2025 (2021, 2022), gct, capitaux_propres_avant_affectation : mêmes valeurs | aucun |
| El Fouladh, résultat net 2023 : −64,5 MD, chiffre probable | LF2025, el_fouladh, 2023, resultat_net (avant et après modifications) = −64,5 | aucun |
| SNCPA, dette envers l'État fin 2018/2019/2020 : 217,9 / 250,2 / 259,7 MD | LF2022, sncpa, dette_etat : mêmes valeurs | aucun |

Couverture partielle : Ciments de Bizerte, Ciments d'Oum El Kélil et l'AFI non croisés faute de temps (budget de l'échantillon atteint sur les quatre autres entreprises).

## Forme
- Absence de section « En bref » (constat d'ensemble du volume, confirmé ici : `en_bref=false`). **Signal 1.**
- Aucun montant en dinars constants alors que plusieurs séries s'étendent sur des décennies à forte inflation (CPG depuis 1960, GCT depuis 1993, SNCPA depuis 1957) : règle 9 non respectée systématiquement. **Signal 1.**
- Plan en catalogue par entreprise (sept sous-chapitres à structure identique : apports au capital, transferts, fiscalité, résultats, fonds propres/dette/emploi, éditions discordantes) plutôt qu'un plan thématique transversal (dette du secteur, garanties, pertes) ; proche d'une base de données rédigée plutôt que d'un texte continu au sens de la règle liminaire (« un chapitre est un texte rédigé, pas une chronologie »). **Signal 2.**
- Mélange, dans un même paragraphe, de grandeurs budgétaires (transferts du tableau par entreprise) et de grandeurs comptables (subvention d'exploitation de la fiche), sans toujours distinguer les deux familles de chiffres (règle 10) — par exemple la section CPG « Ce que le budget verse et ce qu'il reçoit ». **Signal 2.**
- Les ruptures, étapes et ajustements sont bien classés dans les tableaux repliés (règle 15), mais leur nombre total dépasse largement les « trois à six par chapitre » attendus une fois cumulé sur les sept entreprises (environ 25 textes classés rupture/étape/ajustement) : cohérent avec un chapitre-catalogue, mais à trancher si le format cible est un texte plus resserré. **Signal 2.**
- Les blocs TODO (documentaliste) sont denses et parfois très longs (jusqu'à 300 mots), mais correctement ancrés en commentaires HTML invisibles au rendu (règle 3 respectée) ; leur volume signale un chapitre encore loin d'être stabilisé sur les sources primaires (comptes publiés, rapports annuels).
- Pas de récit de recherche infructueuse dans le texte publié (verdict négatif documenté en TODO uniquement), conforme à la règle 4.

## Questions pour l'humain
- Le plan en catalogue par entreprise convient-il au format « chapitre court », ou faut-il le retravailler en thèmes transversaux (dette du secteur, garanties, pertes, emploi) ?
- Faut-il une section de synthèse chiffrée en tête de chapitre (dette cumulée des sept entreprises, pertes totales, emploi total) ?
- Les montants historiques (1957-2026) doivent-ils être convertis en dinars constants, vu l'ampleur de l'inflation sur la période, ou est-ce hors de portée pour un chapitre-catalogue de ce type ?
- Pour cinq entreprises sur sept, aucune opinion de commissaire aux comptes n'est disponible : faut-il le signaler explicitement en tête de chapitre comme limite de la source (rapport du ministère des Finances seul), plutôt que de le laisser aux TODO repliés ?
- Le luxe de détail sur les divergences d'une édition à l'autre du rapport (utile pour la fiabilité) alourdit chaque section : faut-il le déplacer systématiquement en bloc replié plutôt que dans le texte principal ?

## Reports et lacunes
- Vérification des sources juridiques limitée aux métadonnées sqlite (`numero`, dates, pages, titre) pour les dix affirmations de l'échantillon ; les montants précis en dinars/francs/devises cités dans le texte n'ont pas été recoupés avec le corps des PDF JORT (tentative sur `Jo05193.pdf`, page imprimée 955 : la pagination PDF ne correspond pas directement à la pagination imprimée citée dans le texte, et établir la correspondance aurait dépassé le budget alloué).
- Échantillon de 10 affirmations sur un chapitre qui en comporte largement plus de 150 (143 citations) : couverture nécessairement partielle, concentrée sur les lois de capital, de garantie et d'assainissement les plus structurantes.
- Chiffres contre figdata : seulement 4 des 7 entreprises couvertes (CPG, GCT, El Fouladh, SNCPA) ; Ciments de Bizerte, Ciments d'Oum El Kélil et l'Agence foncière industrielle non croisés avec `fiches_entreprises_2018_2023.csv`.
- N'ai pas ouvert les PDF des rapports des commissaires aux comptes (`bvmt-ef-cimbiz-*`, `es-fouladh-*`) : la vérification de ce pan du chapitre repose sur la seule lecture du texte publié, sans recoupement direct.
- N'ai pas vérifié l'intégralité des 143 clés de citation ni la forme exacte des URL pist.tn au-delà d'un sondage de dix clés et de cinq URL d'exemple.
- N'ai pas vérifié les chiffres de production physique (tonnes de phosphate, d'engrais, de ciment, de fer laminé) mentionnés dans les TODO comme « non relevés » : hors échantillon, et le chapitre lui-même les signale déjà comme lacunes à sa propre source.
