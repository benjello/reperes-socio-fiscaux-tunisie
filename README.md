# reperes-socio-fiscaux-tunisie

Repères socio-fiscaux de la **Tunisie** : chronologie des textes, fiscalité (impôt sur le revenu des
personnes physiques), sources. Bâti sur le cœur réutilisable
[`socle-socio-fiscal`](https://github.com/benjello/socle-socio-fiscal) — ce dépôt ne contient que le
spécifique Tunisie.

Ce dépôt sert aussi de **preuve** que le cœur générique, extrait du précis socio-fiscal tunisien et
du POC Afrique de l'Ouest, sert bien la Tunisie : le site est produit par les mêmes commandes du
socle (`socle-volume`, `socle-rendre`) et les mêmes modules (`socle.dispositif`, `socle.bareme`,
`socle.openfisca_params`, `socle.glossaire`, `socle.references`).

## Contenu

| Élément | Rôle |
|---|---|
| `dispositifs/irpp.yml` | lignée datée de l'IRPP (étapes, ruptures, textes JORT), validée par `socle.dispositif` |
| `glossaire.yml` | notions (impôt cédulaire, contribution personnelle d'État, barème progressif) |
| `site/` | volume Quarto « Fiscalité (Tunisie) » scaffoldé par `socle-volume` |
| `site/references.json` | références admissibles (CSL-JSON), reprises du précis socio-fiscal tunisien |

## Installation

```bash
uv sync --extra site   # tire le cœur (git SSH) + openfisca-tunisia (dépôt local, pour le barème)
```

## Build du site

```bash
uv run socle-rendre --racine . --site site
# puis servir : python -m http.server -d site/_site 8000
```

Le barème de l'IRPP est **lu** dans le modèle OpenFisca de la Tunisie (paramètre
`impot_revenu.bareme`), mais la page publiée ne cite que la **loi** (code de l'IRPP et de l'IS,
lois de finances), jamais le modèle.

## Tests

```bash
uv run --extra dev pytest -q
```
