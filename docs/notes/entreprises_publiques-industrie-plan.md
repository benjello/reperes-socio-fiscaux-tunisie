# Plan de restructuration — « L'industrie » (`site/fr/entreprises_publiques/_industrie.qmd`)

Chantier « forme » du volume Entreprises publiques, chapitre pilote. **Restructuration
conservatrice** : on déplace, on replie, on retire les seules redites listées au § 4 ; seule la
prose d'encadrement du § 3 est neuve, et elle ne dit que des faits déjà présents dans le chapitre.
Les blocs de code ne sont ni réécrits ni renommés (le contrôle compare leur empreinte) ; toutes les
ancres `{#…}`, clés `@…`, liens `#g-…` et commentaires `<!-- TODO … -->` restent, où qu'ils aillent.

Contrôle : `uv run python scripts/conservation_chapitre.py site/fr/entreprises_publiques/_industrie.qmd
--exemptions docs/notes/entreprises_publiques-industrie-exemptions.yml --detail`.
Les numéros de ligne sont ceux de l'état actuel du fichier (873 lignes).

**Déplacement (2026-12-05, portage du précis, option 1).** Le chapitre est désormais
`site/fr/industrie/_industrie.qmd` (livre « L'industrie et les mines ») ; le volume « Les entreprises
publiques » n'en garde qu'un renvoi (`{#sec-ep-industrie-renvoi}`). Au déplacement, le titre est
devenu « Les entreprises publiques de l'industrie et des mines », `from figures import` est devenu
`from figures.ep import`, et les renvois `@sec-ep-…`/`@tbl-ep-…` vers les autres chapitres du volume
sont devenus des liens explicites (ils ne se résolvent plus d'un livre à l'autre). Le contrôle de
conservation se lance donc sur le nouveau chemin avec l'ancien fichier extrait de git
(`git show ec6fd4e:site/fr/entreprises_publiques/_industrie.qmd > /tmp/ancien.qmd`, puis
`--ancien /tmp/ancien.qmd`) ; les clés `@sec-ep-…` qu'il dira « disparues » sont ces liens.

**Contrôle relancé après le déplacement (2026-12-05).** (1) Pilote, sur la version d'avant le
déplacement (`ec6fd4e`) contre celle d'avant la restructuration (`d1fc76b^`), avec les exemptions :
**OK** (27 retraits, tous exemptés ; blocs de code, ancres, clés, liens de glossaire, TODO conservés).
(2) Déplacement, `site/fr/industrie/_industrie.qmd` contre `ec6fd4e` : « ÉCHEC » attendu, dont tous
les écarts sont mécaniques — 28 phrases dont un renvoi `@sec-ep-…`/`@tbl-ep-…` est devenu un lien
explicite (dont celui du TODO de la ligne 119, texte inchangé), titre du chapitre, et 26 lignes
`from figures import` → `from figures.ep import` (blocs identiques hors import).

## 1. Diagnostic

- Pas de vue d'ensemble : le chapitre s'ouvre directement sur la CPG, le lecteur ne sait ni qui sont
  les sept entités, ni ce qu'elles pèsent, ni ce que l'État leur verse.
- Sept sections au même gabarit, dans le même ordre de rubriques, sans hiérarchie : le juridique
  (capital, garanties) passe souvent avant les comptes (règle 20 non tenue).
- Les ruptures (1959, 1988, 1991, 1993, 1996, 2000, 2013) sont enfouies dans les tableaux repliés,
  alors qu'elles font l'histoire du secteur (règle 15).
- Redite lourde : les sept blocs « … : source » répètent mot pour mot quatre phrases de méthode.
- Redite légère : les paragraphes de renvoi en tête de section répètent les mêmes aiguillages
  (dividendes, croisées, dette garantie, transferts) — lignes 9, 107, 209, 642, 756.
- Trop déplié : les sept pavés « Des éditions qui ne concordent pas » (détail de fiabilité), et le
  détail année par année des réserves des commissaires (El Fouladh, lignes 341-345 ; Ciments de
  Bizerte, lignes 510-515) — relèvent du repli (règles 18-19), leur phrase-clé restant en tête.
- Trop replié : rien ; les figures de fiches d'El Fouladh, des Ciments de Bizerte, de la SNCPA et de
  l'AFI sont dans les blocs repliés alors que le texte principal les appelle — à laisser où elles
  sont (déplacer le code n'apporte rien et risque le contrôle), mais à appeler explicitement.
- Familles de chiffres non nommées : fiches du ministère et états financiers de la société se
  suivent sans que le lecteur sache qu'il change de source (règle 10).

## 2. Nouvel ordre du chapitre

### Arbre

```
# L'industrie {#sec-ep-industrie .domicile-unique}            (titre et ancre inchangés)
  ## En bref {#sec-ep-ind-en-bref}                            (neuf)
  ## Le secteur sur la longue période {#sec-ep-ind-longue-periode}   (neuf)
  ## La CPG {#sec-ep-ge-cpg}
  ## Le Groupe chimique tunisien {#sec-ep-ge-gct}
  ## El Fouladh {#sec-ep-ge-fouladh}
     ### Les rapports annuels en ligne {#sec-ep-ge-fouladh-rapports}
     ### L'opinion des commissaires aux comptes {#sec-ep-ge-fouladh-cac}
  ## Les Ciments de Bizerte {#sec-ep-ge-cimbiz}
     ### L'opinion des commissaires aux comptes {#sec-ep-ge-cimbiz-cac}
     ### Des comptes individuels seulement {#sec-ep-ge-cimbiz-perimetre}
  ## Les Ciments d'Oum El Kélil {#sec-ep-ge-cimoek}
  ## La SNCPA {#sec-ep-ge-sncpa}
  ## L'Agence foncière industrielle {#sec-ep-ge-afi}
  ## D'où viennent les chiffres {#sec-ep-ind-source}           (neuf : mutualise les sept « source »)
  ## Ce que le secteur coûte et rapporte {#sec-ep-ind-cout-rapport}  (neuf)
```

L'ordre des sept entités ne change pas (il va des plus grosses aux plus petites et évite un
remaniement inutile). Le paragraphe liminaire actuel (ligne 3, « Ce chapitre présente, une par
une… ») reste juste sous le titre, avant « En bref », avec le TODO rédacteur de la ligne 5.

### Gabarit d'une section d'entité (appliqué aux sept)

1. **phrase-clé** (le paragraphe en gras existant) — en tête, rien avant ;
2. **figures** déjà là (valeur ajoutée, puis budget ou fiches), blocs de code inchangés ;
3. **une phrase d'aiguillage des chiffres** (prose neuve, § 3.3) nommant la famille employée ;
4. **l'économique** : résultats → fonds propres, dette, emploi → ce que le budget verse et reçoit ;
5. **le juridique** : capital et reprises de dettes → fiscalité → garanties ;
6. le cas échéant, **les comptes de l'entreprise** (sous-sections rapports annuels / commissaires) ;
7. **repli** : le pavé « Des éditions qui ne concordent pas » entre dans le bloc replié des fiches,
   en tête de celui-ci ; puis registre des textes, TODO, mini-bloc « source ».

### Reprise, section par section

**La CPG** (lignes 7-103) — ordre : 24 (phrase-clé) · 11-22 (`fig-ep-cpg-va`) · 26-48
(`fig-ep-cpg-fiches`) · *phrase d'aiguillage* · 55 (« Des résultats qui suivent les ventes ») · 56
(« Fonds propres, dette et emploi ») · 51 (« Ce que le budget verse et ce qu'il reçoit ») · 53 (« Une
dette envers l'État ») · 50 (« Ce que l'État apporte au capital ») · 52 (« Deux allègements
fiscaux ») · 54 (« Ce que l'État garantit ») · bloc replié 59-92, dont **57 passe en tête**
(« Des éditions qui ne concordent pas ») · TODO 94 · bloc « source » 96-100 réduit (§ 4) · TODO 103.
La phrase de renvoi de la ligne 9 part à `#sec-ep-ind-cout-rapport`.

**Le Groupe chimique tunisien** (105-205) — 122 · 109-120 (`fig-ep-gct-va`) · 124-147
(`fig-ep-gct-fiches`) · *aiguillage* · 153 (« Des pertes, puis deux bénéfices ») · 154 · 150 ·
151 · 149 (« Ce que l'État a repris de ses dettes ») · 152 (« Ce que l'État garantit ») · bloc replié 157-194 avec **155 en tête** ·
TODO 196 · « source » 198-202 réduit · TODO 205. La ligne 107 est supprimée (redite de la ligne 9).

**El Fouladh** (207-385) — 224 · 211-222 (`fig-ep-fouladh-va`) · 226-249 (`fig-ep-fouladh-budget`) ·
*aiguillage* · 255 · 256 · 253 · 254 · 251 · 252 · bloc replié 259-318 (il porte
`fig-ep-fouladh-fiches` et le registre) avec **257 en tête** · TODO 320 · « source » 322-326 réduit ·
`### Les rapports annuels en ligne` : 331 (phrase-clé) puis **333-335 repliés** dans un nouveau bloc
`.chronologie-repliable titre="El Fouladh : ce que le Conseil du marché financier met en ligne"` ·
`### L'opinion des commissaires aux comptes` : 339 (phrase-clé) · 347-366 (`fig-ep-fouladh-cac`) ·
**341-345 versés en tête du bloc replié 368-383** · TODO 385. La ligne 209 part au § coût/rapport.

**Les Ciments de Bizerte** (388-559) — 405 · 407 (détention de l'État) · 392-403
(`fig-ep-ciments-va`) · 409-431 (`fig-ep-cimbiz-budget`) · *aiguillage* · 435 · 436 · 437 · 434 ·
433 · bloc replié 440-495 avec **438 en tête** · TODO 497 · « source » 499-503 réduit ·
`### L'opinion des commissaires aux comptes` : 508 · 517-534 (`fig-ep-cimbiz-cac`) · **510-515 versés
en tête du bloc replié 536-551** · TODO 553 · `### Des comptes individuels seulement` : 557 ·
TODO 559 · puis la phrase de renvoi 390 (cessions, statut), à la fin de la section.

**Les Ciments d'Oum El Kélil** (561-638) — 565 · 567-591 (`fig-ep-cimoek-fiches`) · *aiguillage* ·
596 · 597 · 595 (dernière phrase retirée, § 4) · 594 · 593 · bloc replié 600-627 avec **598 en
tête** · TODO 629 · « source » 631-635 réduit · TODO 638 · puis la phrase de renvoi 563, à la fin.

**La SNCPA** (640-752) — 644 · 646-670 (`fig-ep-sncpa-budget`) · *aiguillage* · 674 · 675 · 673 ·
672 · 676 · bloc replié 679-741 (il porte `fig-ep-sncpa-fiches`) avec **677 en tête** · TODO 743 ·
« source » 745-749 réduit · TODO 752. La ligne 642 est supprimée (redite, § 4).

**L'Agence foncière industrielle** (754-872) — 758 · 760-781 (`fig-ep-afi-budget`) · *aiguillage* ·
787 · 786 · 785 · 790 · 783 · 784 · bloc replié 792-862 (il porte `fig-ep-afi-fiches`) avec **788 en
tête** · TODO 864 · « source » 866-870 réduit · TODO 872. La ligne 756 part au § coût/rapport.

### Les deux sections neuves de fin

- `## D'où viennent les chiffres {#sec-ep-ind-source}` : recueille les quatre phrases de méthode
  communes aux sept blocs « source » (texte intégral conservé, une seule fois) ; chaque entité garde
  dans son mini-bloc replié la ou les phrases qui lui sont propres, suivies du renvoi
  `(@sec-ep-ind-source)`.
- `## Ce que le secteur coûte et rapporte {#sec-ep-ind-cout-rapport}` : prose neuve (§ 3.5) puis les
  phrases de renvoi conservées des lignes 9, 209 et 756.

## 3. Prose d'encadrement à écrire

Règle commune : phrases courtes, aucun vocabulaire de dépouillement (« fiche », « édition »,
« série » sont admis, ils nomment la source ; « versé dans une série », « relevé », « non recoupé »
ne le sont pas). **Aucun total, aucune moyenne, aucun ratio calculé** : additionner deux chiffres du
chapitre serait un fait neuf. Chaque phrase ne peut dire qu'un fait de la liste ci-dessous, avec la
citation que porte déjà la ligne d'origine.

### 3.1 « En bref » (≈ 12 lignes : une phrase d'ouverture, puis quatre points)

Consigne : dire en une phrase ce qu'est ce secteur public (sept entreprises, deux filières :
phosphate et chimie d'un côté, sidérurgie, ciment, papier et foncier de l'autre), puis quatre
points : *qui*, *ce qu'elles gagnent ou perdent*, *ce que l'État leur verse*, *ce qu'il en reçoit et
ce qu'elles lui doivent*. Chaque point renvoie à la section de l'entité (`@sec-ep-ge-…`).

Faits autorisés (ligne actuelle → fait) :

- l. 3 : les sept entités du chapitre et leur nom complet ; les secteurs voisins renvoyés ailleurs.
- l. 24 : CPG, extraction du phosphate ; rien du budget 2018-2020 ; perte de 293,2 MD en 2020,
  bénéfice de 639,4 MD en 2019 ; 50 MD versés au titre des exercices 2021 à 2023.
- l. 51 : les 50 MD valent 9,2 % des 545,6 MD que l'État reçoit de l'ensemble des entreprises
  [@minfin-ep-2025, p. 126].
- l. 122 : GCT, engrais phosphatés ; rien du budget 2018-2020 ; fonds propres négatifs de fin 2020 à
  fin 2022 ; perte de 593,3 MD en 2020, bénéfice de 148,9 MD en 2021.
- l. 224 : El Fouladh, fer laminé, fils tréfilés, structures métalliques ; 10,0 MD du budget en
  2019 ; perte chaque année de 2018 à 2023 ; fonds propres de −235,2 MD fin 2018 à −395,8 MD
  fin 2023 (chiffre probable).
- l. 405 : Ciments de Bizerte, clinker et ciment ; au plus 0,1 MD par an de 2018 à 2020 ; résultat
  net négatif chaque année de 2018 à 2023 ; effectif de 499 à 364 agents.
- l. 407 : l'État détient 79,81 % du capital, de 44,0 MD, au 24 juin 2025 [@bvmt-ciments-de-bizerte].
- l. 565 : Ciments d'Oum El Kélil, ciment et chaux artificielle ; rien du budget 2018-2022 ; perte
  chaque année de 2018 à 2023 ; fonds propres négatifs depuis fin 2020.
- l. 644 : SNCPA, pâte d'alfa et papier ; 7,7 à 35,0 MD par an du budget de 2017 à 2022 ; produits
  d'exploitation de 21,6 MD en 2018 à 0,4 MD en 2022 ; fonds propres négatifs.
- l. 758 : AFI, établissement public qui achète, aménage et cède des terrains industriels ; 3,4 à
  6,0 MD par an du budget de 2018 à 2022 ; résultat net entre −2,3 et 4,4 MD.
- l. 53, 151, 256, 675, 786 : dettes envers l'État fin 2023 — SNCPA 320,0 MD (septième montant),
  CPG 290,0 MD (huitième), GCT 181,3 MD (quatorzième), El Fouladh 67,9 MD (vingt-cinquième),
  AFI 13,1 MD [@minfin-ep-2025, p. 118-119 et 122-123].
- l. 56, 154, 256, 437, 597, 674, 787 : effectifs du dernier exercice donné — CPG 6 677 (2023),
  GCT 4 726 (2022), El Fouladh 866 (2023), Ciments de Bizerte 364 (2023), Ciments d'Oum El Kélil
  353 (2023), SNCPA 786 (2022), AFI 191 (2023). **Les citer un à un, ne pas les additionner.**
- l. 339, 508 : deux sociétés seulement publient des comptes contrôlés par des commissaires aux
  comptes (El Fouladh, Ciments de Bizerte) ; renvoyer à `@sec-ep-ind-source` pour le reste.

### 3.2 « Le secteur sur la longue période » (≈ 15 lignes : une phrase, puis six ruptures datées)

Consigne : une phrase d'ouverture (depuis les années 1950, l'État entre au capital, puis convertit
en capital les dettes qu'il détient), puis six ruptures, une ligne chacune, dans l'ordre des dates,
chacune terminée par le renvoi à la section où elle est racontée en entier. Ne pas répéter les
montants de détail : une rupture, une date, un texte, un renvoi.

| Rupture | Fait autorisé (ligne) | Renvoi |
|---|---|---|
| 1959 | l'État reprend à titre provisoire la gestion de la cimenterie de Bizerte, puis rachète en 1975 les actions du groupement français ([1959](#r-ep-cimbiz-1959), [1975](#r-ep-cimbiz-1975)) — l. 433 | @sec-ep-ge-cimbiz |
| 1988 | loi d'assainissement de la SNCPA : 4,95 MD convertis en capital, participation réduite de 2,65 MD ([1988](#r-ep-sncpa-1988)) — l. 672 | @sec-ep-ge-sncpa |
| 1991 | l'Agence foncière industrielle, absorbée en 1987, est recréée ([1987](#r-ep-afi-1987), [1991](#r-ep-afi-1991)) — l. 783 | @sec-ep-ge-afi |
| 1993 et 1996 | l'État convertit en capital les dettes de la SIAPE et de la SAEPA (451,5 et 227,7 MD), puis 153,6 MD de dettes de la CPG ([1993](#r-ep-gct-1993), [1996](#r-ep-cpg-1996)) — l. 149, 50 | @sec-ep-ge-gct, @sec-ep-ge-cpg |
| 2000 | assainissement des Ciments d'Oum El Kélil : 33,97 MD convertis en capital, 19,07 MD de dettes fiscales abandonnées ([2000](#r-ep-cimoek-2000)) — l. 594 | @sec-ep-ge-cimoek |
| 2013 | l'État prend en charge les dettes bancaires d'El Fouladh nées de l'importation de ronds à béton ([2013](#r-ep-fouladh-2013)) — l. 252 | @sec-ep-ge-fouladh |

Une phrase de clôture est permise, tirée des lignes 24, 122, 224, 405, 565, 644, 758 : l'État n'a
pas cessé d'apporter du capital, et six des sept entités sont en perte sur les derniers exercices.
Ne pas écrire « depuis trente ans » ni aucune durée non écrite dans le chapitre.

### 3.3 Phrase d'aiguillage des chiffres, en tête de chaque entité (une ou deux phrases)

Consigne : avant la première série de chiffres, dire d'où ils viennent, et ne jamais mêler les deux
familles dans un même point.

- Pour les cinq entités sans comptes publiés (CPG, GCT, Ciments d'Oum El Kélil, SNCPA, AFI) :
  « Les chiffres qui suivent viennent tous des fiches du rapport du ministère des Finances sur les
  entreprises publiques, d'une édition à l'autre (@sec-ep-ind-source). » Pour la CPG, le GCT et les
  Ciments d'Oum El Kélil, ajouter que la contribution aux ressources propres de l'État vient du même
  rapport, mais d'un autre tableau (faits aux lignes 51, 150, 595).
- Pour El Fouladh et les Ciments de Bizerte : « Deux familles de chiffres se suivent ici et ne se
  mélangent pas : les fiches du rapport du ministère des Finances, puis les comptes de la société,
  publiés avec le rapport de ses commissaires aux comptes (@sec-ep-ge-fouladh-cac / 
  @sec-ep-ge-cimbiz-cac). » Faits : l. 331 (états financiers du Conseil du marché financier),
  l. 508 et 557 (Bourse de Tunis, comptes individuels).
- Dans les deux cas, renvoyer une fois à `@sec-ep-ge-rapprochement` pour la différence entre
  transferts du budget, subvention d'exploitation et dette envers l'État (ce renvoi existe déjà dans
  le volume ; ne rien dire de plus sur son contenu).

### 3.4 Transitions

- Entre les sections d'entités : aucune transition. Chaque entité s'ouvre sur sa phrase-clé.
- En tête des blocs repliés qui reçoivent « Des éditions qui ne concordent pas » : aucune phrase
  neuve ; le pavé existant ouvre le bloc tel quel.
- En tête des blocs repliés qui reçoivent le détail des réserves (El Fouladh, Ciments de Bizerte) :
  aucune phrase neuve ; le titre du bloc, lui, peut être réécrit (les titres de bloc ne sont pas
  comparés par le contrôle).

### 3.5 « Ce que le secteur coûte et rapporte » (≈ 8 lignes)

Consigne : deux phrases d'ouverture, puis les trois renvois conservés. Dire ce que le chapitre
porte, et dire aussi ce qu'il ne porte pas : il ne donne, pour le secteur pris ensemble, ni total
des transferts, ni total des dettes — chaque chiffre y est une entreprise à la fois.

Faits autorisés : l. 24 et 51 (les 50 MD de la CPG, 9,2 % des 545,6 MD reçus de l'ensemble des
entreprises) ; l. 644 et 758 (SNCPA et AFI, seules à recevoir régulièrement du budget) ; l. 224 et
405 (El Fouladh en 2019, Ciments de Bizerte au plus 0,1 MD) ; l. 24, 122, 565 (CPG, GCT et Ciments
d'Oum El Kélil ne reçoivent rien). Puis, telles quelles, les phrases des lignes 9 (dividendes et
versements), 209 (dette garantie et dettes croisées) et 756 (transferts du budget).

## 4. Redites à supprimer

Quatre phrases de méthode répétées sept fois (un seul exemplaire conservé, dans
`#sec-ep-ind-source`), deux phrases de renvoi en double, une phrase d'aiguillage en double :
neuf entrées. Le contrôle compare des occurrences : une entrée d'exemption couvre toutes les
occurrences retirées d'une même phrase.

| Phrase retirée | Occurrences retirées | Occurrence conservée |
|---|---|---|
| « La source est le rapport… en trois éditions. » | l. 200, 324, 501, 633, 747, 868 | l. 98, versée dans `#sec-ep-ind-source` |
| « Le dernier exercice de chaque édition… le révise souvent. » | l. 200, 324, 501, 633, 747, 868 | l. 98, idem |
| « Les textes de création… du *Journal officiel*. » | l. 200, 324, 501, 633, 747, 868 | l. 98, idem |
| « Ce que l'État paie à la place de l'entreprise… cités à part. » | l. 200, 324, 501, 633, 747, 868 | l. 98, idem |
| « La part de l'État dans les bénéfices… (@sec-ep-dividendes-part, @sec-ep-versements). » | l. 107 | l. 9 (occurrence plus complète) |
| « Les dettes et les créances croisées… au @tbl-ep-cdc-garantie. » | l. 642 | l. 209 et l. 53 |
| « Les dettes et créances croisées de l'ensemble des entreprises sont exposées à la @sec-ep-croisees. » | fin de l. 595 | l. 53 |

Bloc prêt à copier dans `docs/notes/entreprises_publiques-industrie-exemptions.yml` (le rédacteur
crée le fichier) :

```yaml
retraits:
  - phrase: "La source est le rapport sur les entreprises publiques que le ministère des Finances joint au projet de loi de finances : la fiche de l'entreprise, exercices 2018 à 2023, en trois éditions."
    motif: "redite : six des sept occurrences retirées, phrase conservée une fois dans la section « D'où viennent les chiffres » (sec-ep-ind-source)"
  - phrase: "Le dernier exercice de chaque édition y est le plus souvent provisoire, estimé ou probable, et l'édition suivante le révise souvent."
    motif: "redite : idem, conservée dans sec-ep-ind-source"
  - phrase: "Les textes de création, de statut, de dotation et de garantie viennent du *Journal officiel*."
    motif: "redite : idem, conservée dans sec-ep-ind-source"
  - phrase: "Ce que l'État paie à la place de l'entreprise au titre de sa dette garantie vient d'une autre source, les rapports de la Cour des comptes sur la clôture du budget, cités à part."
    motif: "redite : idem, conservée dans sec-ep-ind-source"
  - phrase: "La part de l'État dans les bénéfices des entreprises publiques et leurs versements au budget sont exposés au chapitre « Les dividendes et les versements au budget » (@sec-ep-dividendes-part, @sec-ep-versements)."
    motif: "redite de l'occurrence plus complète de la section CPG (ligne 9), versée dans sec-ep-ind-cout-rapport"
  - phrase: "Les dettes et les créances croisées de l'ensemble des entreprises avec l'État sont exposées à la @sec-ep-croisees ; les paiements de dette garantie que la Cour des comptes relève, entreprise par entreprise, au @tbl-ep-cdc-garantie."
    motif: "redite des renvois des lignes 209 et 53, regroupés dans sec-ep-ind-cout-rapport"
  - phrase: "Les dettes et créances croisées de l'ensemble des entreprises sont exposées à la @sec-ep-croisees."
    motif: "redite : une occurrence retirée (section Ciments d'Oum El Kélil), conservée à la section CPG"
```

Vérifications à faire après coup : `@tbl-ep-cdc-garantie` reste cité (l. 54, 152, 676, 786) ;
`@sec-ep-croisees` reste cité (l. 53, 151, 209) ; `@sec-ep-transferts` reste cité (l. 756, déplacée) ;
aucune clé ni ancre ne disparaît — le contrôle le dit.

## 5. Signaux de relecture

Dossier `docs/notes/relecture-entreprises-publiques/industrie.md`.

| Signal | Traité ? | Comment |
|---|---|---|
| Absence d'« En bref » (signal 1) | oui | § 3.1 |
| Dinars constants (règle 9, signal 1) | non | hors périmètre du chantier de forme (dépend de l'indice des prix) ; reste au backlog |
| Plan en catalogue (signal 2) | oui, en partie | « En bref » + « longue période » + ruptures au premier plan ; les sept sections restent, c'est le format décidé pour les chapitres EP |
| Familles de chiffres mêlées (règle 10, signal 2) | oui | § 3.3, et renvoi à `@sec-ep-ge-rapprochement` |
| Plus de six ruptures cumulées (signal 2) | oui | six ruptures au niveau du secteur (§ 3.2) ; les classements « rupture / étape / ajustement » des tableaux repliés ne changent pas |
| TODO documentalistes très longs | non | invisibles au rendu ; le contrôle exige leur conservation mot pour mot |
| Détail des écarts entre éditions trop présent | oui | les sept pavés passent en tête des blocs repliés |
| Cinq entités sans commissaires aux comptes à signaler en tête | oui | dernier point de l'« En bref » (§ 3.1) et section `#sec-ep-ind-source` |
| Synthèse chiffrée du secteur (dette, pertes, emploi cumulés) | non | additionner serait un fait neuf ; l'« En bref » cite entité par entité, et la section coût/rapport le dit (§ 3.5) ; question à l'humain au § 7 |

## 6. Gabarit réutilisable (transports, offices, secteur financier, énergie)

1. Garder l'ordre des entités et toutes les ancres ; ne toucher ni au contenu ni au label des blocs
   de code ; déplacer seulement.
2. Trois sections neuves par chapitre : « En bref », « Le secteur sur la longue période »,
   « Ce que le secteur coûte et rapporte » ; plus « D'où viennent les chiffres » dès que les blocs
   « … : source » se répètent d'une entité à l'autre (c'est le cas partout).
3. Dans chaque entité : phrase-clé → figures → phrase d'aiguillage des chiffres → l'économique
   (résultats, bilan, emploi, ce que le budget verse) → le juridique (capital, fiscalité, garanties)
   → repli.
4. Passent systématiquement en repli : « Des éditions qui ne concordent pas », le détail année par
   année des réserves des commissaires, les listes de documents en ligne. Restent au premier plan :
   la phrase-clé, les figures, les renvois.
5. Les redites typiques du volume sont les quatre phrases de méthode des blocs « source » et les
   phrases de renvoi en tête de section : les traiter en premier, elles font l'essentiel du gain.
6. Les faits de l'« En bref » se prennent dans les phrases-clés des entités : si une phrase-clé ne
   dit ni le métier, ni ce que l'État verse, ni le résultat, le chapitre a une lacune à signaler.
7. Jamais de total, de moyenne ou de ratio calculé dans la prose neuve.
8. Un fichier d'exemptions par chapitre, une entrée par phrase retirée, motif explicite.
9. Lancer le contrôle avant de rendre ; viser zéro retrait non exempté, zéro code perdu ou modifié,
   zéro ancre, clé ou commentaire perdus.

## 7. Reports et lacunes

- **Non tranché : la scission.** Le chapitre fait environ 23 000 mots, sous le seuil de 25 000 ; le
  plan ne scinde pas. À confirmer après rendu (poids de la page en Mo).
- **Question à l'humain : faut-il des totaux de secteur** (dette, pertes, emploi des sept entités) ?
  Le chapitre ne les porte pas et les calculer sort de la restructuration conservatrice. Si oui,
  c'est un travail de documentaliste (série à construire), pas de rédacteur.
- **Question à l'humain : l'ordre des entités.** Conservé tel quel. Un ordre par poids (CPG, GCT,
  El Fouladh, SNCPA, Ciments de Bizerte, Ciments d'Oum El Kélil, AFI) serait défendable mais le
  chapitre ne donne pas de grandeur commune non calculée pour le justifier.
- **Non vérifié : le rendu des blocs repliés imbriqués.** Les blocs reçoivent de nouveaux paragraphes
  (pavés d'écarts, réserves détaillées) ; les niveaux de deux-points (`::::`, `:::::`) devront être
  relus au rendu.
- **Lacune de source, inchangée :** cinq entités sur sept n'ont ni rapport annuel ni rapport de
  commissaires aux comptes en ligne (TODO des lignes 103, 205, 638, 752, 872). La restructuration ne
  la comble pas ; elle la rend visible dans l'« En bref ».
- **Report :** les dinars constants (règle 9) et le second passage de vérification des montants sur
  les PDF restent au backlog `docs/notes/backlog-entreprises-publiques.md`.
- **Non fait ici :** l'inventaire des ancres des autres chapitres du volume pointant vers
  `_industrie.qmd` ; le plan conserve toutes les ancres, donc le risque est nul, mais un
  `grep -rn "sec-ep-ge-" site/fr` après restructuration reste prudent.
