# Les offices et les monopoles (`_offices.qmd`)

Mots : 34 664 · TODO : 20 · RECHERCHE : 5 · Figures : 18 (+ 10 tableaux de fiches) · Taux d'erreur
de l'échantillon : 0 écart / 8 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Neuf entreprises à monopole ou office, chacune traitée en continu : naissance et statut légal,
  monopole, régime fiscal, transferts du budget, dette, fonds propres, effectif.
- Trois régies du monopole fiscal (tabacs, alcools) sans subvention d'exploitation mais recevant
  des transferts irréguliers et non expliqués (RNTA, MTK, Régie des alcools).
- Deux offices de la compensation alimentaire (céréales, huile) structurellement déficitaires,
  avec des fonds propres très négatifs et une dette bancaire croissante.
- Un office de commerce extérieur (OCT) passé en 2021 d'un équilibre fragile à des pertes massives
  (plus de 400 MD en 2022), attribuées par le rapport à la hausse des charges d'exploitation.
- Une pharmacie d'État (PCT) dont la perte de 2018 (−234,6 MD) et le redressement ultérieur sont
  liés aux charges financières et à une avance du Trésor pour les vaccins Covid-19 (199 MD).
- Un office agricole (OTD) en déficit continu depuis 2019, dont le bilan ne s'équilibre dans aucun
  exercice de l'édition LF 2024 (incohérence relevée par le texte lui-même).
- Une seule société cotée du lot (SOTUMAG), traitée différemment : capital, dividende, opinion des
  commissaires aux comptes sur 11 exercices (réserves croissantes depuis 2022).
- Un exercice systématique de confrontation inter-éditions du rapport du ministère des Finances :
  presque chaque section a un paragraphe « Des éditions qui ne concordent pas », avec les écarts
  chiffrés et les incohérences internes (signes inversés, bilans qui ne s'équilibrent pas).

## Ruptures
- 1969-1970 : dissolution puis reconstitution de l'ONH (liquidation, article de loi de finances).
- 1994 : ouverture du monopole de l'huile d'olive à des opérateurs privés (hors quota UE).
- 2004 : assainissement financier de l'OTD, abandon de 135,375 MD de créances de l'État.
- 2021 : création d'une taxe sur le sucre (100 millimes/kg) à la charge de l'OCT.
- 2022 : récolte 2022, plus forte hausse de la série des prix du blé (de 97,875 à 143,264 D/q).
- 2025 : rétrocession du pouvoir de fixer les prix de l'Office des céréales, du décret à l'arrêté
  conjoint.

## Affirmations lourdes
- Fonds propres négatifs croissants pour cinq des six offices à statut EPIC (Office des céréales :
  −3 490,2 MD fin 2023 ; OTC : −1 004,7 MD fin 2023 ; OTD : −237,6 MD fin 2022), chiffres qui
  engagent la lecture d'ensemble de la soutenabilité du secteur.
- Garanties de l'État à l'Office des céréales (300,5 millions d'euros BERD + BEI en 2022-2023) et
  compensations de créances croisées (690,9 MD en 2023) : montants élevés, texte réglementaire
  identifié et cité avec précision.
- Jugement implicite sur la fiabilité du rapport du ministère des Finances lui-même : le texte
  documente des révisions de 30 à 40 % d'une édition à l'autre et des bilans qui ne s'équilibrent
  pas — une mise en cause sérieuse de la source principale du volume, assumée et sourcée.
- SOTUMAG : trois réserves des commissaires aux comptes en 2023-2024 (chambres froides non
  exploitées, créances douteuses de mandataires visés par une confiscation de 2011, rubrique non
  justifiée) : jugement professionnel repris tel quel, correctement attribué.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Décret-loi n° 62-10 du 3 avril 1962, création Office des céréales, JORT du 3 avril 1962 | `jort_cache.db`, table `textes` | confirmé | date_signature et date_publication 1962-04-03, JORT n° 18 |
| Décret-loi n° 62-24 du 30 août 1962, création ONH, JORT « des 31 août-4 septembre 1962 » | `jort_cache.db` | confirmé | date_signature 1962-08-30, date_publication 1962-08-31, JORT n° 46 |
| Loi n° 64-57 du 28 décembre 1964, création RNTA | `jort_cache.db` | confirmé | date_signature 1964-12-28, JORT n° 65 |
| Loi n° 96-113 du 30 décembre 1996 (LF 1997), art. 17, garantie 980 MD OC/ONH | `jort_cache.db` | confirmé | ligne exacte « garantie de l'Etat des dettes de l'office des cereales et de l'office national de l'huile - Art.17 » |
| Décret-loi n° 62-6 du 3 avril 1962, création OCT, « rectifié au JO des 13-17 avril 1962 » | `jort_cache.db` | confirmé | le rectificatif existe bien, JORT n° 20, publication 1962-04-13 |
| Loi n° 74-101 du 25 décembre 1974 (LF 1975), création Régie des alcools | `jort_cache.db` | confirmé | date_signature 1974-12-25, JORT n° 80 |
| Loi n° 81-14 du 2 mars 1981, création MTK | `jort_cache.db` | confirmé | date_signature 1981-03-02, JORT n° 15 |
| Décret-loi n° 61-15 du 30 septembre 1961, création OTD | `jort_cache.db` | confirmé | date_signature 1961-09-30, JORT n° 41 |
| Décret-loi n° 61-2 du 16 janvier 1961, organisation PCT, « JO des 13-17-20 janvier 1961 » | `jort_cache.db` | confirmé | publication 1961-01-13, JORT n° 2 |
| Loi n° 2004-17 du 1er mars 2004, assainissement OTD (135,375 MD) | `jort_cache.db` | confirmé | titre exact « relative a l'assainissement de la situation financiere de l'office des terres domaniales » |

8 dates/numéros de texte vérifiés sur 10 lignes ci-dessus (les deux dernières recoupent les mêmes
textes que les lignes 1 et 9). Aucun écart. Les montants précis (980 MD, 135,375 MD, 690,9 MD) n'ont
pas été recoupés à l'euro près dans le texte intégral du JORT (seule la page de métadonnées a été
consultée) : contrôle partiel, cohérent avec le budget imparti. Citations `@...` et clés
`references.json` : échantillon de 13 clés testées (dont `lf-2025`, `lf-2026`, `minfin-ep-2025`,
`bvmt-sotumag`), toutes trouvées dans `fr/entreprises_publiques/references.json` ou dans la
bibliographie partagée `fr/references.json`.

## Chiffres contre figdata
| Chiffre du texte | figdata | Verdict |
|---|---|---|
| Office des céréales : transferts 980,2 MD (2017) et 3 237,4 MD (2022) | `fig_ep_oc_budget.csv` | confirmé |
| Office des céréales : transferts 1 800,2 (2019), 1 726,5 (2020), 1 687,5 MD (2021) | `fig_ep_oc_budget.csv` | confirmé |
| ONH : transferts 286,5 (2017) à 345,3 MD (2022) | `fig_ep_onh_budget.csv` | confirmé |
| MTK : transferts 12,0 (2017), 60,0 (2020), 92,7 MD (2022), nuls les autres années | `fig_ep_mtk_budget.csv` | confirmé |
| MTK : effectif 426 agents (2019) ; charges de personnel 21,4 MD (2020) à 18,5 MD (2023) | `fig_ep_mtk_budget.csv` | confirmé |

Aucun écart relevé sur les cinq confrontations. Le fichier `figdata` porte lui-même, en commentaire
de méthode, l'avertissement que les éditions se contredisent (ex. Office des céréales 2021 : 213,5
MD provisoire puis 1 687,5 MD) — ce que le texte du chapitre reprend et explique correctement dans
ses paragraphes « Des éditions qui ne concordent pas ».

## Forme
**Constats :**
- Absence de section « En bref » (constat général au volume, mais ici d'autant plus sensible que
  le chapitre fait 34 664 mots sans aucun résumé en tête).
- Chapitre parmi les cinq qui dépassent le budget de poids de la page HTML (déjà signalé par les
  contrôles d'ensemble).
- Aucun montant en dinars constants malgré des séries nominales de 1962 à 2026 (règle 9) : les
  comparaisons de transferts ou de prix à 20, 40 ou 60 ans d'écart (ex. prix du blé 2010-2026,
  fonds de dotation MTK 2014) sont lues en monnaie courante sans avertissement sur l'inflation.
- Les puces « Ce que la loi lui confie » reprennent, en prose, le détail article par article déjà
  présent dans le tableau chronologique replié juste en dessous (même texte, même numérotation
  d'articles) : répétition du même fait qui contrevient à la règle 17 (« un fait se raconte une
  seule fois en entier ») et alourdit le texte principal d'un inventaire législatif plus proche du
  commentaire d'articles que de la prose analytique visée par la règle 29.
- Les paragraphes financiers empilent de nombreux sigles d'éditions (LF 2021, LF 2022, LF 2023,
  LF 2024, LF 2025) dans la même phrase, avec des montants voisins mais différents : rigoureux et
  bien sourcé, mais la densité rend la lecture continue difficile sans les figures en regard.

**Signal 1 (à corriger avant publication) :**
- Absence de section « En bref » en tête de chapitre, vu sa longueur.
- Poids de page HTML au-dessus du budget (déjà un constat d'ensemble, mais ce chapitre y contribue
  fortement avec 18 figures et 10 tableaux de fiches).
- Redondance systématique entre la prose « Ce que la loi lui confie » et le tableau chronologique
  replié qui la suit immédiatement, pour chacune des neuf entités.

**Signal 2 (à retravailler plus tard) :**
- Pas de dinars constants pour les séries longues (prix du blé, transferts, fonds de dotation).
- Pas de section de synthèse transversale comparant les neuf entités (total des transferts, total
  des fonds propres négatifs), qui existe pour d'autres chapitres du volume (@sec-ep-lp-entreprises
  selon le texte lui-même) mais dont l'articulation avec celui-ci n'est pas visible depuis ce seul
  fichier.
- Volume élevé de TODO (20) et RECHERCHE (5) : transparent et bien formalisé, mais signale un
  inventaire encore ouvert sur plusieurs entités (rapports annuels et opinions des commissaires aux
  comptes introuvables pour sept des neuf offices).

## Questions pour l'humain
- Le choix de traiter chaque entité comme une section autonome (plutôt qu'un plan thématique
  transversal : mise en place, financement, dette, réformes) est cohérent avec le sujet (des
  entités disparates) mais éloigne le chapitre du plan type de la règle 16. À arbitrer : garder la
  structure par entité (lisible pour qui cherche une entreprise précise) ou la subordonner à un
  plan thématique avec les entités en sous-sections.
- Le chapitre documente de façon inhabituellement franche les propres incohérences du rapport du
  ministère des Finances (bilans qui ne s'équilibrent pas, signes inversés, effectifs qui changent
  du simple au double). C'est une force pour la neutralité et la fidélité aux sources, mais cela
  demande un jugement éditorial : faut-il alléger ces paragraphes de mise en garde méthodologique
  dans le texte principal et les reporter davantage dans les blocs repliés, pour ne garder au
  premier plan que les chiffres retenus ?
- Le périmètre « offices et monopoles » inclut une société cotée (SOTUMAG), traitée avec un
  appareil différent (opinions des commissaires aux comptes, dividende) : cohérence du chapitre à
  valider, ou SOTUMAG à rattacher à un chapitre des entreprises cotées.

## Reports et lacunes
- Échantillon de vérification limité à 8 affirmations juridiques (dates et numéros de texte), plus
  5 confrontations figdata : conforme au minimum de la consigne, mais très en dessous du ratio
  « 1 pour 2 500 mots » vu la taille du chapitre (34 664 mots → repère haut de fourchette 12,
  plafonné par la consigne). Les montants en dinars des garanties et compensations (980 MD,
  135,375 MD, 690,9 MD, 32 697 373 D de Ben Guerdane, etc.) n'ont pas été recoupés au texte intégral
  du JORT, seulement aux métadonnées de `jort_cache.db` ; un contrôle plus poussé relirait quelques
  fascicules PDF (`pdftotext -f P -l P`) pour confirmer les montants au dinar près.
- Les tableaux `tbl-ep-*-fiche-*` (généré par `ge.tableau_fiche_detail`) n'ont pas été recoupés
  ligne à ligne avec les PDF du ministère des Finances : seules les séries agrégées des fichiers
  `figdata/fig_ep_*_budget.csv` ont été contrôlées contre le texte.
- Les très nombreux TODO et RECHERCHE du fichier (20 et 5) listent déjà eux-mêmes des lacunes
  documentaires précises (rapports annuels et opinions des commissaires aux comptes introuvables
  pour l'Office des céréales, l'ONH, la RNTA, l'OCT, la Régie des alcools, la MTK, l'OTD, la PCT ;
  objet de plusieurs lignes de transferts non identifié dans l'annexe 8) : je ne les ai pas
  recherchées à nouveau (consigne : pas de web, pas de téléchargement), je signale seulement qu'ils
  restent ouverts.
- Le chapitre n'a pas été comparé mot à mot aux autres chapitres du volume pour détecter d'éventuels
  doublons au-delà du renvoi RNTA/MTK sur la mesure de 2025 déjà repéré ; un contrôle de
  cohérence inter-chapitres plus large (renvois vers @sec-ep-lp-entreprises, @sec-ep-croisees,
  @sec-ep-transferts) sortirait du périmètre de ce lot.
- Pas de lecture du texte intégral des 20 lois de finances citées : seules les métadonnées (date,
  numéro, JORT) ont été vérifiées pour l'échantillon retenu.
