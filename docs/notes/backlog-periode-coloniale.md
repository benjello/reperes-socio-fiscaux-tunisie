# Backlog — période coloniale (1881-1956) dans les repères Tunisie

Ouvert le 12/12/2026, à partir du recoupement des séries de Cogneau, Dupraz et Mesplé-Somps (JEH 2021) avec les comptes
publiés du Protectorat (travail fait dans `~/projets/sources-afrique-ouest`).

## Acquis (à ne pas refaire)

- **Licence** : D. Cogneau, mail du 08/12/2026 — reprise des séries sous CC BY-SA 4.0 en citant l'article JEH 2021
  (« Fiscal Capacity and Dualism in Colonial States ») et le dépôt openICPSR 133361, pour chaque série. Fichiers :
  `FrEmpirePubFin.xlsx`, `FrEmpirePersonnel.xlsx`, `FrEmpireMiliSub.dta` (dossier de données de la diffusion,
  `~/precis-diffusion-donnees/pieces-recues/2026-12-0{7,8}-cogneau/` ; copies dans `sources-afrique-ouest/corpus/cogneau/`).
- **Recoupement** (détail : `sources-afrique-ouest/docs/notes/cogneau-finances-coloniales.md`, § « Écarts avec les
  comptes publiés : Tunisie », et `backlog-cogneau-tunisie.md`) :
  - pas d'omission notable : impôts + monopoles de la série ≥ ch. I + II + III publiés, 1893-1935 (sauf 1924 −0,5 %,
    1925 −5,5 %) ; 190 couples année-composante sur 266 reconstitués à moins de 100 F près ;
  - **timbre et enregistrement rangés dans les monopoles** (≈ 2-10 % des impôts avant 1911, 11-25 % en 1911-1934,
    29 % en 1941 ; mutations dans les impôts jusqu'en 1903 ; chiffres vérifiés le 13/12 par deux relectures) (définition des auteurs : « various
    registration fees ») → leur `tax_revenue` sous-estime les impôts indirects ; corriger avant tout usage de structure ;
  - 1924-1925 tirées en partie du budget prévisionnel (JORT arabe) ; 1922, 1931 (en partie), 1941 : reclassements
    probables entre composantes (hypothèses) ; 1928 inexpliqué ; après 1946 la série dépasse le publié (+27 % en 1946, +30 % en 1947) ;
  - surplus côté monopoles non attribué : +1 à +5 M F (1915-1919), +9 à +16 M F (1920-1934), 1928 +61,6.
  - Note aux auteurs (version vérifiée du 13/12) = référence pour les chiffres, pas la note de travail
    (qui contenait des erreurs, p. ex. 1892).
- **Série publiée continue 1893-1955**, sourcée page par page (rapports annuels, règlements, SGT, Annuaires) :
  `sources-afrique-ouest/docs/notes/tunisie-recettes-publiees-1893-1955.csv` ; BCT 1958-1969 :
  `cogneau-ecarts-tunisie-1958-1970.csv`. Classeur de synthèse : `~/Downloads/cogneau-tunisie-recoupement.xlsx`.
- **Calendrier budgétaire** : exercices hégiriens (1891 = 1308, période normale) → année civile ; 1930 = 15 mois ;
  1931-32 = avril-mars ; 1932 = 9 mois (avril-décembre) ; 1933 : retour à l'année civile + période complémentaire ;
  1947-1955 : exercices à cheval (1948-49 = 15 mois) ; 1960 : gestion de 9 mois.
- Sources : annexe de `~/precis-diffusion-donnees/pieces-jointes/2026-12-11-cogneau/note-cogneau-tunisie-courte.md`
  (titres, années, pages imprimées).

## Emplacements possibles (repérés le 13/12, à proposer à l'humain avant d'écrire)

- **A. Sections « antécédents » existantes** des pages de fiscalité : `fiscalite/_timbre_enregistrement.qmd`
  `#sec-te-antecedents`, `_droits_douane.qmd` `#sec-dd-antecedents`, `_patrimoine_immobilier.qmd`
  `#sec-pi-antecedents` (+ `_tva.qmd` `#sec-tva-origine`). On y ajoute le Protectorat comme amont.
- **B. Page `series-longues.qmd`** (déjà : lois de règlement, recettes BCT, balance des paiements) : nouvelle
  section « Les recettes du Protectorat, 1893-1955 » + raccord BCT 1958-1969 (point 6). Identifiants stables à ne
  pas toucher (voir commentaire en tête de page).
- **C. Page dédiée** (p. ex. `periode-coloniale.qmd`) : synthèse et renvois ; risque de doublon avec A et B.
- Proposition par défaut : B pour la série + A pour chaque impôt ; C seulement si le volume l'exige.

## À faire (ordre proposé)

1. **Décider l'emplacement** (architecte) : antécédents dans les pages de fiscalité (sections « histoire ») et/ou une
   note du compte des APU reconstruit (point 7 de `backlog-bascule-fiscalite.md`). Les repères couvrent
   « principalement depuis 1956 » : la période coloniale y entre comme antécédent et raccord de séries.
2. **Timbre et enregistrement** (`site/fr/fiscalite/_timbre_enregistrement.qmd`) : poids 1915-1934 (2,9 M F en 1915 →
   73 M F en 1931 ; 11-25 % des impôts en 1911-1934), sources publiées citées à la page.
3. **Droits de douane** (`_droits_douane.qmd`, RECHERCHE `r-douane-union-douaniere-protectorat`) : droits de sortie,
   phosphates et minerais, statistique douanière, reversement par le Trésor français des droits sur les vins (1934).
4. **Impôt sur le revenu / foncier** : medjba supprimée en 1913 (→ taxe personnelle), canoun, achour, mradjas, taxe
   locative, contribution personnelle d'État, impôt sur les valeurs mobilières, contribution sur les bénéfices de guerre.
5. **Consommation, monopoles** (tabacs, sels, allumettes, Régie) ; taxe sur les transactions (préhistoire de la TVA).
6. **Série longue des recettes publiques 1893-1969** (figure + table) : série publiée + BCT ; données Cogneau en
   complément (niveaux par tête, comparaison des colonies), avec la correction timbre/enregistrement.
7. Références : verser les sources publiées dans `references.json` (pas de renvoi au précis, déprécié).

## Garde-fous

- Citer les sources publiées (page imprimée), pas le classeur ; données Cogneau : citer JEH 2021 + openICPSR 133361.
- Dépôt partagé : ~1 600 changements non commités d'autres sessions → ne commiter que ses propres chemins.
- `uv sync --all-extras` ; `socle-verifier-tout --sans-rendu` avant commit.
