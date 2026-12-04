# Les garanties, les prêts et les arriérés (`_garanties.qmd`)

Mots : 11 448 · TODO : 4 · Figures : 5 · Taux d'erreur de l'échantillon : 0 écart / 6 vérifiés (2 non vérifiables)

## Ce que le chapitre établit
- Trois grandeurs distinctes : plafond légal, garanties accordées dans l'année, encours de la dette garantie en fin d'année.
- L'encours garanti double entre fin 2016 (11,3 Md DT, 11,8 % du PIB) et fin 2023 (21,4 Md DT, 14,3 % du PIB).
- Le plafond légal est retracé loi de finances par loi de finances depuis 1958-59 (registre complet, avec neuf relèvements en cours de gestion).
- Détail des garanties intérieures 2023 par objet (audit des banques, importations de produits de base, rééchelonnements).
- Table des emprunts garantis ratifiés au JORT, entreprise par entreprise, 1978-2026 (non exhaustive, limitée aux emprunts déjà cités dans le volume).
- Dettes et créances croisées entre l'État et 42 entreprises publiques fin 2023 : l'État leur doit un solde net de 714,4 MD.
- La Cour des comptes reprend l'encours du ministère des Finances depuis la gestion 2018, avec une révision pour fin 2018 (16 471 → 16 713,4 MD).
- Une créance de la STEG (3 151,6 MD fin 2023) n'est ni confirmée ni convenue par le ministère.

## Ruptures
- 1993 (arrêté du 3 avril) : commission de garantie instituée (0,5 % / 1,5 %).
- 2002 (loi n° 2002-90) : plafond porté en cours de gestion de 950 à 1 800 MD.
- 2011 (décret-loi n° 2011-56) : plafond porté de 1 800 à 4 000 MD.
- 2019-2020 : plafond relevé trois fois en cours de gestion (4 500→4 790 ; 5 000→7 000 ; 7 000→8 000 en 2023).
- 2019 (loi organique du budget) : le plafond des garanties et des prêts du Trésor devient un objet de loi de finances à part entière.

## Affirmations lourdes
- Encours garanti fin 2023 : 21,4 Md DT, 14,3 % du PIB (confirmé, figdata).
- Garanties intérieures 2023, 3 055,7 MD, dont 1 550,4 MD pour l'audit des banques publiques (confirmé, figdata).
- Dettes et créances croisées fin 2023 : solde net dû par l'État aux entreprises, 714,4 MD (confirmé, figdata) — le ministère précise lui-même ne pas garantir la fiabilité des déclarations des entreprises.
- La créance STEG « complément de subvention » n'est pas confirmée par le ministère : nuance correctement rapportée dans le texte, à garder au premier plan (déjà le cas).

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Loi n° 2020-45 du 14/12/2020, art. 10 nouveau : plafond garantie 7 000 000 000 D pour 2020 ; art. 9 nouveau : prêts Trésor 550 000 000 D | PDF JORT n° 123/2020, p. 2932 (pdftotext) | confirmé | Texte identique au mot près |
| Fin 2023 encours 21,4 Md DT / 14,3 % PIB ; fin 2016 11,3 Md DT / 11,8 % PIB | figdata/fig_ep_encours.csv | confirmé | 21383,3 et 14,275 % ; 11269,5 et 11,827 % |
| Garanties intérieures 2023 par objet (1 550,4 / 1 215,2 / 141,0 / 124,0 / 25,1 MD, total 3 055,7) | figdata/fig_ep_garanties.csv | confirmé | Total « dont intérieur » = 3055,7 |
| Dettes/créances croisées fin 2023 : 11 246,3 / 11 960,7 / solde 714,4 MD, 7,5 % et 8,0 % du PIB | figdata/fig_ep_croisees.csv | confirmé | Valeurs exactes au dixième |
| Loi n° 93-111 du 8/11/1993 (plafond 500→900 MD) | sqlite3 jort_cache.db (numéro, date, p. 1900 confirmés) ; PDF JORT n° 86/1993 | non_verifiable | PDF numérisé sans couche texte (OCR non fait, hors périmètre de la relecture) |
| Arrêté du 3 avril 1993 (commission 0,5 %/1,5 %) | sqlite3 (date, p. 507 confirmés) ; PDF JORT n° 28/1993 | non_verifiable | Même limite : PDF image sans texte |
| Clés de citation (@loi93-111-garantie-1993, @arrete1993-04-03-commission-garantie, et ~75 autres clés « lf-YYYY » / « loiXX-YY-lfYYYY ») | references.json du chapitre, puis `../references.json` (site) | confirmé | Absentes du fichier local mais résolues par le fallback de bibliographie du `_quarto.yml` (`references.json` puis `../references.json` puis `../references.bib`) — pas un défaut de fond, mais une dépendance peu visible |

## Chiffres contre figdata
| Chiffre du texte | figdata | Écart |
|---|---|---|
| Garanties accordées 2016-2023 : 2,4 à 5,2 Md DT, 1,8 % à 3,9 % du PIB | fig_ep_garanties.csv : min 2362,2 (2016), max 5155,0 (2023) ; 1,835 %-3,852 % | aucun |
| Encours intérieur 2,0→8,8 Md ; extérieur 9,3→12,5 Md (2016-2023) | fig_ep_encours.csv | aucun |
| Deux parts du PIB citées : 13,5 % imprimé vs 14,3 % calculé (fin 2023) | fig_ep_encours.csv.yml (méthode) | aucun, l'écart est documenté comme tel par le chapitre lui-même |

## Forme
- Le chapitre mêle de façon assumée et bien balisée plusieurs familles de chiffres (budgétaire, rapports du ministère, Cour des comptes) en les distinguant explicitement — conforme à la règle 10.
- Pas de section « En bref » (signal 2 : à ajouter, comme pour l'ensemble du volume).
- La table des emprunts garantis (~90 lignes) et le registre du plafond (1958-2026, ~70 lignes) sont denses mais correctement repliés en `.chronologie-repliable` ; le texte principal au-dessus reste lisible seul (signal 2 : aucune action requise, déjà conforme à la règle 18-19).
- Quelques chiffres isolés sans série explicite dans le corps de texte (ex. « 1 550,4 MD au titre de l'audit complet des banques publiques ») sont en fait adossés à un tableau replié : acceptable.
- Le PIB est utilisé sans mention systématique de dinars constants (règle 9) : uniquement du PIB courant et des parts de PIB, jamais de montant en dinars constants pour suivre l'encours dans le temps — signal 2, cohérent avec le constat d'ensemble du volume.
- Le TODO sur l'article 36 de la loi n° 77-81 et l'arrêté pré-1993 est explicite et correctement ancré (`<!-- TODO (documentaliste) -->`), conforme à la règle 3.

## Questions pour l'humain
- Le chapitre documente ~90 emprunts garantis avec montants dans leur devise d'origine (USD, EUR, FRF, DEM, JPY, KWD) sans aucune conversion en dinars : est-ce le choix éditorial voulu (fidélité à la source) ou faut-il une colonne de conversion indicative ?
- Le désaccord non tranché entre les deux dénominateurs de PIB (13,5 % imprimé vs 14,3 % calculé pour fin 2023) est bien expliqué, mais implique une marge de lecture laissée au lecteur : à valider.
- Deux citations de 1993 reposent sur des JORT numérisés sans OCR (confirmées seulement par les métadonnées, pas par le texte) : accepter ce niveau de confiance ou prioriser un OCR ciblé avant publication ?

## Reports et lacunes
- Pas d'OCR possible dans le périmètre de cette relecture (consigne : pas de téléchargement, pas de web) pour les fascicules JORT 1993 n° 28 et n° 86 : vérification des deux affirmations correspondantes limitée aux métadonnées (numéro, date, page), pas au texte intégral.
- Échantillon limité à 8 affirmations sur un chapitre à 190 citations ; le gros registre des plafonds 1958-2026 (plus de 70 lignes) n'a été vérifié que par recoupement indirect (texte du chapitre cohérent en interne et avec le registre replié), sans relecture individuelle de chaque loi de finances citée.
- Le TODO du documentaliste (article 36 de la loi n° 77-81, arrêté pré-1993) reste un report assumé par le chapitre lui-même, pas un ajout de cette relecture.
