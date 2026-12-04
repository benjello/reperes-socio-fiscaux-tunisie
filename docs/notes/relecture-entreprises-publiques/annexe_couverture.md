# La couverture des données, entreprise par entreprise (`_annexe_couverture.qmd`)
Mots : 1 260 · TODO : 0 · Figures : 0 (tableaux générés par script) · Taux d'erreur de l'échantillon : 0 écart / 2 vérifiés (0 non vérifiable)

## Ce que le chapitre établit
- Annexe méthodologique auto-générée : dresse, pour 50 entreprises publiques (celles où le volume a au moins une source), la couverture par type de source (fiche ministérielle, Registre national, rapport annuel, Bourse/CMF, garanties BNA, dette croisée) et par exercice.
- Reconnaît explicitement ne pas pouvoir ancrer la matrice sur les 110 entreprises recensées par le ministère pour 2021, faute de lecture fiable de la liste nominative arabe — honnêteté méthodologique notable.
- Identifie la dette croisée par entreprise comme le trou le plus complet (aucune source ne la ventile entreprise par entreprise).

## Vérification des sources (max 3, demi-page)
| Affirmation | Source | Verdict |
|---|---|---|
| Périmètre de 50 entreprises (5 banques, 27 établissements publics, 18 sociétés anonymes) | `listes/couverture-sources.csv` | confirmé (50 lignes dans le fichier source du script) |
| 110 entreprises recensées par le rapport pour 2021, p. 7-8 | référence `minfin-entreprises-publiques-lf2021` (`references.json`) | confirmé (clé présente, titre cohérent : annexe 9 du PLF 2021) |

## Forme
- Chapitre « engendré par script » : aucune case saisie à la main, ce qui réduit fortement le risque d'erreur de transcription — bonne pratique pour une annexe technique.
- Pas de section « En bref », cohérent avec son statut d'annexe technique plutôt que de chapitre narratif.

## Questions pour l'humain
- L'annexe signale que 12 entreprises ont une fiche « source possible, non obtenue » au Registre national : juger si cette relance (un seul portail, sans achat) vaut la prochaine séance de travail suggérée par le texte.

## Reports et lacunes
- Conformément à la consigne pour les annexes, seules 2 affirmations ont été vérifiées (périmètre et référence au rapport 2021) ; le détail entreprise par entreprise de la matrice n'a pas été recompté ligne à ligne.
