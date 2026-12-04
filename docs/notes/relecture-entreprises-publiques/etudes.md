# Le Livre blanc de 2018 et les études extérieures (`_etudes.qmd`)
Mots : 1 260 · TODO : 1 · Figures : 0 (tableaux générés par script) · Taux d'erreur de l'échantillon : 0 écart / 3 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Cinq documents extérieurs (Présidence du gouvernement 2018, Banque mondiale 2014 et 2020, FMI 2021, ITCEQ 2010) donnent des chiffres d'ensemble que les rapports budgétaires ne donnent pas ou donnent autrement — présentés chacun avec sa méthode, sans raccord forcé aux séries budgétaires du volume (conforme à la règle 10).
- Le Livre blanc de 2018 compte 102 entreprises publiques en 2018 (contre « environ 190 » au milieu des années 1980) et s'appuie sur des données certifiées de 2014 faute de comptes consolidés plus récents.
- La Banque mondiale (2014) relève un défaut chronique de consolidation des comptes : aucune donnée consolidée après 2006, dernière publication de ce type en 2007.
- La Banque mondiale (2020) situe le poids des entreprises publiques entre 9 et 10 % du PIB, sans en donner la méthode (chiffre explicitement attribué au gouvernement, pas calculé par la Banque).
- Le FMI (2021) chiffre à fin juin 2020 les arriérés croisés : 6,2 Md DT dus par les entreprises à l'État, 8,8 Md DT dus par l'État aux entreprises — périmètre et date explicitement distingués du chiffre budgétaire de fin 2021 (8,4 et 9,9 Md DT, 42 entreprises).
- L'ITCEQ (2010) documente 219 entreprises cédées, contre 217 selon la Direction générale de la privatisation au 31 janvier 2009 — écart mineur signalé sans trancher.

## Ruptures
- Mars 2018 : publication du Livre blanc de la Présidence du gouvernement sur la réforme de la gouvernance des entreprises publiques.
- 2007 : dernière consolidation de comptes identifiée par la Banque mondiale (rupture de suivi, non une réforme).
- Février 2021 : rapport du FMI (consultation au titre de l'article IV) consacrant une annexe aux entreprises publiques.

## Affirmations lourdes
- Part des entreprises publiques dans le PIB (9-10 %) : chiffre gouvernemental non méthodé, repris avec la précaution voulue par le texte (« sans en donner la méthode »).
- Arriérés croisés FMI (6,2 / 8,8 Md DT, juin 2020) comparés aux dettes/créances croisées du ministère (8,4 / 9,9 Md DT, fin 2021) : le texte prend soin de dire que les deux mesures ne sont pas comparables (périmètre, date, définition) — bon traitement, évite une fausse impression de divergence.

## Vérification des sources
| Affirmation | Source consultée | Verdict | Remarque |
|---|---|---|---|
| Clé `pm-livre-blanc-ep-2018` | `references.json` du volume (fichier global `../references.json`) | confirmé | absente du `references.json` local du dossier, présente dans le fichier global cité en bibliographie par `_quarto.yml` (`bibliography: [references.json, ../references.json, ../references.bib]`) — pas un trou réel |
| Clé `imf-tunisia-art4-2020` | idem | confirmé | présente dans `../references.json` |
| Clé `wb-tunisia-gouvernance-ep-2014` | `references.json` local | confirmé | présente, URL Banque mondiale en forme standard |

## Chiffres contre figdata
Sans objet : les tableaux de ce chapitre (`ep.tableau_etude`, `ep.tableau_bm_2014`) sont générés depuis des données embarquées propres à chaque étude, pas depuis des CSV `figdata/` partagés — aucun fichier `figdata` ne porte sur `_etudes.qmd`.

## Forme
- Pas de section « En bref » (constat d'ensemble du volume). **Signal 2.**
- Chapitre exemplaire sur la règle 10 (familles de chiffres jamais mêlées) et sur la prudence des jugements (« sans méthode », « périmètre différent ») — pas de signal de fond.
- Un TODO technique mineur (numérotation de page non imprimée pour le rapport de la Banque mondiale 2020) correctement isolé hors texte.
- Peu de chiffres isolés : chaque étude est présentée avec sa date, son périmètre et sa méthode, conformément au plan « qui/quoi, données, calcul ».

## Questions pour l'humain
- Le chapitre traite des sources avec un statut différent des rapports budgétaires (études externes, non raccordées). Faut-il, en tête de volume, mieux signaler au lecteur que ce chapitre ferme intentionnellement le volume sur des évaluations non officielles ?
- Vérifier, lors d'une relecture éditoriale, que la bibliographie à trois niveaux (`references.json` local, global, `.bib`) ne produit pas de clé dupliquée ou de confusion lors de la compilation Quarto — point de robustesse technique, pas de contenu.

## Reports et lacunes
- Je n'ai vérifié que 3 affirmations (clés de citation), conformément au plafond fixé pour les chapitres hors index/annexes qui restent courts (1 260 mots, N minimum = 3) ; je n'ai pas recoupé les chiffres eux-mêmes (102 entreprises, 9-10 % du PIB, 6,2/8,8 Md DT) avec les PDF sources — hors périmètre (pas de téléchargement, rapports internationaux non locaux dans le catalogue `tunisia-data`).
- Je n'ai pas vérifié si `pm-livre-blanc-ep-2018` et `imf-tunisia-art4-2020` sont bien repris dans la version compilée du site (dépend de la configuration Quarto réelle, non testée ici) — signalé comme point de robustesse, pas comme erreur avérée.
