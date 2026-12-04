# L'habitat et l'équipement (`_habitat.qmd`)

> **Note du coordinateur (2026-12-04).** Les signaux « clé de citation absente de `references.json` » de ce dossier sont des **faux positifs** : ces clés sont dans la bibliographie commune `site/fr/references.json` (cascade déclarée dans le `_quarto.yml` du volume). Contrôle par script sur tout le volume : 0 clé absente, 0 citation non résolue dans le rendu. Ces signaux sont retirés du tableau de bord.


Mots : 13 942 · TODO : 11 · Figures : 6 · Taux d'erreur de l'échantillon : 0 écart / 6 vérifiés (0 non vérifiable)

## Ce que le chapitre établit

- Présente cinq entreprises publiques de l'habitat (AFH, SPROLS, SNIT, ARRU, SOGEMT), chacune
  selon le même plan : naissance/statut, ce que l'État apporte, ce que le budget verse et reçoit,
  comptes, bilan/dette/emploi, puis les désaccords entre éditions du rapport sur les entreprises
  publiques (LF 2022, LF 2024, LF 2025).
- AFH et SNIT : résultats nets positifs et réguliers 2018-2023, aucune subvention d'exploitation,
  fonds propres en hausse.
- SPROLS : résultats négatifs la plupart des années, fonds propres qui s'érodent (30,4 → 18,7 MD).
- ARRU : résultat d'exploitation négatif depuis 2019 mais résultat net positif grâce aux produits
  de placement ; un total de passifs (1 630 à 1 776 MD) dont la composition n'est pas
  expliquée par la fiche.
- SOGEMT : seule entreprise déficitaire chaque année, fonds propres négatifs qui s'aggravent
  (−67,3 à −146,1 MD), dette essentiellement envers l'État ; la LF 2024 convertit 73,7 MD de
  créances fiscales en capital.
- Chaque section documente aussi, par un tableau chronologique replié, les textes de création, de
  statut, de capital et de cession de terrains de l'entreprise, de 1957 (SNIT) à 2026.
- Aucun chiffre en dinars constants ; pas de section « En bref » (constat valable pour tout le
  volume, cf. consigne).

## Ruptures

- 1957 (SNIT) : l'État rachète la Compagnie immobilière de Tunisie et crée la société nationale
  immobilière, dotée d'un capital de 110 millions de francs.
- 1977 (SPROLS) : création par les caisses de sécurité sociale (CNSS, CAVIS) pour loger les
  assurés sociaux ; capital de 750 000 dinars.
- 1987 (AFH) : conversion en dotation en capital des prêts de l'État à l'agence, 5,59 MD.
- 2021 (AFH) : changement de statut (EPIC → EPNA), nouvelle tutelle (ministère de l'Habitat),
  abrogation du décret de 1974.
- 2024 (SOGEMT) : la LF 2024 convertit en capital le principal des créances fiscales sur la
  société, 73,7 MD, avec abandon des pénalités — opération d'assainissement d'une entreprise aux
  fonds propres très négatifs.
- 2026 (SNIT, SPROLS) : deux lois de février 2026 autorisent la vente des logements sociaux du
  fonds de promotion du logement pour les salariés par paiement échelonné ou en location-vente.

## Affirmations lourdes

- SOGEMT : conversion de 73 741 096,709 dinars de dettes fiscales en capital (LF 2024, art. 43),
  fonds propres de −146,1 MD fin 2023 ; dette envers l'État, premier créancier (71 à 80,4 MD
  2018-2020).
- ARRU : total des passifs hors fonds propres de 1 630 à 1 776 MD, dont moins de 350 MD sont
  détaillés par la fiche — le chapitre le signale lui-même comme inexpliqué (TODO).
- Garanties de l'État : pour les cinq entreprises, aucune ligne dans les paiements de dette
  garantie relevés par la Cour des comptes (2010-2024) — affirmation négative répétée cinq fois,
  cohérente avec les TODO qui disent n'avoir trouvé aucune garantie dans jort_cache.db.
- SPROLS : fonds propres qui passent de 30,4 à 18,7 MD en six ans, effectif qui baisse de 180 à
  124 agents — seule entreprise du lot en display de décroissance structurelle.

## Vérification des sources

| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Décret n° 74-33 du 21 janvier 1974, JORT du 25 janvier 1974, p. 173-175 (création AFH) | jort_cache.db, table textes (numero='74-33') | confirme | Date de signature, de publication, n° et pages exacts |
| Loi n° 87-28 du 12 juin 1987, JORT du 16 juin 1987, p. 767 (dotation en capital AFH) | jort_cache.db | confirme | Titre, dates et page correspondent exactement |
| Loi n° 77-53 du 3 août 1977, JORT du 5 août 1977, p. 2098 (création SPROLS) | jort_cache.db | confirme | Numéro, date de signature et page exacts ; la datation d'effet du texte (« entre le 7 et le 11 août ») relève de la convention du jour franc du volume, non vérifiée en détail |
| Loi n° 81-69 du 1er août 1981, JORT du 7 août 1981, p. 1788 (création ARRU) | jort_cache.db | confirme | Date de signature, de publication et page exacts |
| Loi n° 57-19 du 10 septembre 1957, JORT du 13 septembre 1957, p. 137-141 (statuts SNIT) | jort_cache.db | confirme | Correspond exactement (numéro, dates, pages) |
| Loi n° 2023-13 du 11 décembre 2023 (LF 2024), art. 43, conversion des dettes fiscales SOGEMT | jort_cache.db (confirmé indirectement par un arrêté qui la cite) | confirme | Le texte lui-même n'est pas indexé isolément dans la table, mais un arrêté de janvier 2024 le cite avec la même date (11 décembre 2023) |

Clés de citation et bibliographie (`references.json`) : contrôle plus préoccupant que l'échantillon
chiffré — plusieurs clés citées dans le texte sont absentes de `references.json` :
- **`minfin-ep`, `minfin-ep-2022`, `minfin-ep-2023`, `minfin-ep-2024`, `minfin-ep-2025`** : la
  source principale du chapitre, citée environ 80 fois (chaque fiche, chaque figure), **n'existe
  dans aucune entrée de `references.json`** du volume (vérifié : seules des clés `minfin-transferts-*`
  et `minfin-dette-*` y figurent). Toutes les notes de bas de page du chapitre vers le rapport sur
  les entreprises publiques sont donc des citations orphelines.
- `@loi73-82-lf1974`, `@decret2010-3170`, `@loi84-84-lf1985`, `@lfc-2012`, `@lf-2024`, `@lf-2026` :
  également absentes. Pour `@lf-2024`, une entrée existe bien pour la même loi sous un autre
  identifiant (`loi2023-13-lf2024`) — la clé de citation utilisée dans le texte ne correspond pas
  à celle de la bibliographie.
Les clés vérifiées par ailleurs (`decret74-33`, `loi87-28-afh`, `loi77-53`, `loi81-69-arru`,
`loi57-19`, `decret-gouv2021-327`, `decret2023-584-afh`, `arrete2025-prix-afh`, `loi2026-2`,
`decret2012-1224`, `decret-gouv2020-1034`, `decret2007-1330-sogemt`, `loi2026-1`, `loi57-22-snit`,
`loi58-47-snit`, `loi59-58-snit`, `loi59-64-snit`, `loi59-85-snit`, `loi61-29-snit`,
`loi61-57-snit`, `loi78-28-snit`, `decret92-2235-snit`, `decret2025-204/205/206-snit`,
`decret77-926`, `decret92-1818`, `loi93-78`, `loi93-78-rectificatif`, `decret-gouv2017-840`,
`decret2019-487-arru`) existent et leurs URL ont la forme `https://www.pist.tn/jort/<année>/...`
attendue (non ouvertes).

## Chiffres contre figdata

| Chiffre du texte | figdata | Écart |
|---|---|---|
| AFH, fonds propres fin 2023 : 249,8 MD | `fig_ep_afh_fiches.csv`, 2023/LF2025 : 249,8 | aucun |
| AFH, résultat net 2022/2023 : 12,6 / 12,0 MD | `fig_ep_afh_fiches.csv` : 12,6 / 12,0 | aucun |
| SNIT, fonds propres fin 2018 : 85,2 MD ; résultat net 2018 : 7,7 MD | `fig_ep_snit_fiches.csv` : 85,2 ; 7,7 | aucun |
| SNIT, total des passifs hors fonds propres 245,0 MD (2020) → 198,1 MD (2023) | `fig_ep_snit_fiches.csv` : 245,0 (2020/LF2024) ; 198,1 (2023/LF2025) | aucun |
| SNIT, concours bancaires 15,6 MD fin 2021 → 0,3 MD fin 2023 | `fig_ep_snit_fiches.csv` : 15,6 (2021) ; 0,3 (2023) | aucun |
| SOGEMT, effectif et charges de personnel (tableau des éditions discordantes) | `fig_ep_sogemt_budget.csv` | aucun — la note de methode du CSV documente elle-même la discordance que le texte relate |

Aucun écart trouvé sur les six confrontations faites ; les chiffres du texte reprennent fidèlement
les figdata (le fichier figdata documente lui-même, en commentaire, les discordances entre
éditions que le texte signale).

## Forme

- **Signal 1 (à corriger avant publication)** : citations orphelines massives — la famille
  `minfin-ep*` (environ 80 occurrences) et six autres clés (`loi73-82-lf1974`, `decret2010-3170`,
  `loi84-84-lf1985`, `lfc-2012`, `lf-2024`, `lf-2026`) ne sont pas dans `references.json` ; un
  rendu Quarto laissera des points d'interrogation ou des erreurs de citation partout dans le
  chapitre. À régénérer ou corriger avant toute publication, même en brouillon.
- **Signal 1** : absence de section « En bref » (règle 16), constat valable pour tout le volume
  mais qui prive ce chapitre dense (14 000 mots, 5 entreprises) d'un point d'entrée synthétique.
- **Signal 2 (à retravailler)** : structure très répétitive — chaque section reproduit presque
  mot pour mot le motif « Des éditions qui ne concordent pas » ; utile pour la rigueur mais pèse
  sur la lecture suivie ; un paragraphe de synthèse en tête de chapitre (ce que les cinq
  entreprises ont en commun / ce qui les distingue) allégerait la redondance.
- **Signal 2** : grandeurs non expliquées laissées en l'état dans le texte publié (total des
  passifs de l'ARRU, 1 630 à 1 776 MD, détaillé à moins de 20 %) — le chapitre le signale
  en note de figure, ce qui est conforme à la règle 21 (le texte principal averti), mais la
  grandeur reste si imposante qu'elle risque d'être citée hors contexte.
- **Signal 2** : aucun montant en dinars constants (règle 9), cohérent avec le constat d'ensemble
  du volume ; peu critique ici vu la fenêtre courte (2018-2023) des séries chiffrées comparées,
  sauf pour les montants historiques (1957-1987) rapprochés implicitement des montants récents.
- Plan : pas de plan type règle 16 (pas de « mécanique de calcul », pas de section finale
  « ce que ça rapporte/coûte ») — attendu, le chapitre est un catalogue d'entreprises, pas un
  dispositif de prélèvement ou de prestation.
- TODO (11) : contenus très longs (plusieurs centaines de mots chacun), avec un inventaire
  minutieux des textes non lus et des séries non versées — utile pour la suite du travail mais à
  envisager de déplacer vers un backlog plutôt que de rester en commentaires HTML dans le fichier
  publié.

## Questions pour l'humain

- La famille de clés `minfin-ep*` est-elle absente de `references.json` par un incident
  isolé à ce chapitre, ou le problème touche-t-il tout le volume (à vérifier auprès des autres
  lots) ? Un rapport aussi central ne peut pas rester hors bibliographie.
- Faut-il clarifier, avant publication, la composition des passifs de l'ARRU (1 630 à 1 776 MD
  ) ou accepter de la laisser en l'état avec son avertissement actuel ?
- Le choix éditorial de raconter cinq entreprises selon un gabarit identique (y compris la
  rubrique méthodologique « éditions qui ne concordent pas ») est cohérent et rigoureux, mais
  allonge beaucoup le chapitre : faut-il resserrer certaines fiches secondaires (SOGEMT,
  entreprise de travaux, est moins centrale pour « l'habitat » que les quatre autres) ?

## Reports et lacunes

- Échantillon de vérification limité à 6 affirmations chiffrées/datées (textes juridiques) parmi
  les dizaines du chapitre, conformément au budget de la consigne (N = mots/2500, ici 5,6 → 6) ;
  les transferts budgétaires, contributions aux ressources propres de l'État et dettes croisées
  (très nombreux chiffres par édition) n'ont pas été recoupés individuellement avec les PDF du
  rapport (hors budget, et la consigne exclut le téléchargement).
- Je n'ai pas pu confronter la loi n° 2023-13 (LF 2024) directement dans `jort_cache.db` : elle
  n'y est indexée qu'indirectement (citée par un arrêté d'application) ; la date et le numéro
  concordent, mais je n'ai pas ouvert le PDF de la LF 2024 pour vérifier la page 3478 et le
  montant au centime.
- Je n'ai pas vérifié les montants historiques (francs de 1957-1959, dinars de 1974-1987) auprès
  des PDF JORT eux-mêmes (seulement les métadonnées de la base) ; la consigne limite cette tâche
  aux pages ciblées et je n'ai pas eu besoin d'y recourir vu la concordance des métadonnées.
- Je n'ai pas recoupé les contenus des 11 TODO (documentaliste) avec les sources externes qu'ils
  mentionnent (sites des entreprises, tunisia-data) ; ce travail relève du documentaliste, pas de
  cette relecture.
- Je n'ai pas vérifié si l'absence de la famille `minfin-ep*` dans `references.json` touche
  aussi d'autres volumes/chapitres hors de mon lot ; signalé comme question pour l'humain, à
  recouper par qui traite les autres chapitres du volume « Entreprises publiques » (le rapport
  sur les entreprises publiques y est la source numéro un, citée partout).
