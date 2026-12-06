# Questions au relecteur arabophone : vocabulaire des comptes nationaux

Ouvert le 2026-12-06. **Destinataire : un relecteur arabophone qui connaît les comptes nationaux et
la langue administrative tunisienne.** Le responsable du dépôt ne tranche pas ces questions, faute
d'expertise en arabe. En attendant la réponse, le dépôt applique la **forme provisoire** indiquée
pour chaque question. Elle est marquée dans la table `site/ar/libelles-comptes.csv` (colonne
`decision`), ce qui permet de basculer mécaniquement vers l'autre forme.

Justification détaillée, sources et pages : `docs/notes/termes-comptes-ar.md`.

**Pour répondre** : écrire sous chaque question « Réponse : … » (forme retenue, et motif s'il y en a
un), avec la date et le nom du relecteur. Un « ni l'un ni l'autre » avec une troisième forme est
bienvenu.

---

## Question A. « national » dans le nom des agrégats : الوطني ou القومي ?

**Contexte.** Le dépôt a déjà décidé d'appeler les comptes **الحسابات الوطنية**, et non الحسابات
القومية : les titres de volumes et de parties, les pages et les libellés des figures sont passés à
cette forme le 2026-12-06. Il reste à savoir si l'adjectif « national » des **agrégats** suit la même
règle.

**Ce que disent les sources.**

- L'INS écrit **القومي** pour les agrégats : « Revenu national / الدخل القومي الإجمالي », « Revenu
  national disponible brut / الدخل القومي المتاح الإجمالي », « Epargne nationale (brut) / الإدخار
  القومي (الخام) » (*Annuaire statistique de la Tunisie 2019-2023*, chap. 17, p. 280-282, bilingue ;
  site arabe de l'INS, tableau 74).
- Le titre arabe officiel du SCN est **نظام الحسابات القومية 2008** (ONU, version arabe de travail).
  Le glossaire cite aussi « نظام الحسابات القومية لسنة 1993 » : c'est un titre de document, qu'on ne
  modifie pas.
- L'usage administratif tunisien emploie les deux adjectifs selon l'époque des institutions :
  الصندوق القومي للضمان الاجتماعي (texte de 1960) mais الصندوق الوطني للتقاعد والحيطة الاجتماعية,
  الصندوق الوطني للتأمين على المرض.

**Options.**

| | Forme provisoire du dépôt : **الوطني** | Autre option : **القومي** (forme INS) |
|---|---|---|
| Revenu national brut | الدخل الوطني الإجمالي | الدخل القومي الإجمالي |
| Revenu national disponible brut | الدخل الوطني المتاح الإجمالي | الدخل القومي المتاح الإجمالي |
| Épargne nationale brute | الادخار الوطني الخام | الادخار القومي الخام |
| Solde des revenus primaires / Revenu national | رصيد الدخل الأولي الإجمالي / الدخل الوطني الإجمالي | … / الدخل القومي الإجمالي |

**Exemple en contexte** (phrase type d'une page de comptes) :

- forme provisoire : « يُقاس الدخل الوطني المتاح الإجمالي في الحسابات الوطنية بـ… » ;
- option INS : « يُقاس الدخل القومي المتاح الإجمالي في الحسابات الوطنية بـ… » (les deux adjectifs
  voisinent dans la même phrase).

**Pourquoi le dépôt propose الوطني** : cohérence avec « الحسابات الوطنية » dans la même page. La
forme INS serait signalée une fois, en variante, au glossaire.

**Ce qui en dépend.**

- `glossaire.yml` : `revenu-national-brut`, `revenu-national-disponible-brut`,
  `epargne-nationale-brute` (provisoires, déjà en الوطني) ;
- `site/ar/libelles-comptes.csv` : lignes marquées `A` ;
- aucune page arabe publiée n'emploie encore ces agrégats : la question porte sur les futures pages
  de comptes (`compte-apu`, `compte-secteurs`, `sommaire-comptes`, `series-longues`…). Les noms
  propres d'institutions (الصندوق القومي للضمان الاجتماعي, الشركات القومية…) ne sont pas concernés.

Réponse :

---

## Question B. « brut » : الإجمالي ou الخام ?

**Contexte.** Le français « brut » se rend de deux façons. Le glossaire du dépôt (provisoire) écrit
**الخام** partout : التكوين الخام لرأس المال الثابت, القيمة المضافة (الخام), الدخل المتاح الخام.
Les sources de comptes nationaux écrivent le plus souvent **الإجمالي**.

**Ce que disent les sources.**

- INS, annuaire 2019-2023, chap. 17 : الناتج المحلي الإجمالي, الدخل القومي المتاح الإجمالي
  (p. 280), تكوين رأس المال الثابت الإجمالي (p. 285, titre du tableau 17.14). **Mais** : الادخار
  الخام (p. 281).
- L'INS varie pour la FBCF : quatre rédactions, « تكوين رأس المال الثابت » sans adjectif
  (p. 277-282), « إجمالي تكوين رأس المال الثابت » (site, tableaux 73 et 76), « تكوين رأس المال
  الإجمالي الثابت » (p. 286), « تكوين رأس المال الثابت الإجمالي » (p. 285).
- SCN 2008 arabe : tous les soldes « g » en الإجمالي (B1g … B8g, p. PDF 813), y compris l'épargne
  (« الادخار الإجمالي »).
- La forme du glossaire « التكوين الخام لرأس المال الثابت » n'a été trouvée **dans aucune source**.

**Options.**

| fr | Forme provisoire du dépôt | Forme actuelle du glossaire |
|---|---|---|
| Formation brute de capital fixe | تكوين رأس المال الثابت الإجمالي | التكوين الخام لرأس المال الثابت |
| Valeur ajoutée brute | القيمة المضافة الإجمالية | القيمة المضافة (الخام) |
| Revenu disponible brut | الدخل المتاح الإجمالي | الدخل المتاح الخام |
| Revenu national (disponible) brut | الدخل الوطني (المتاح) الإجمالي | الدخل الوطني (المتاح) الخام |
| Épargne brute | **الادخار الخام** (exception, forme INS) | الادخار الخام |
| Salaires et traitements bruts (D.11) | الأجور والمرتبات الخام | — |

**Questions précises au relecteur.**

1. الإجمالي pour les agrégats et soldes, d'accord ?
2. L'épargne : garder l'exception INS **الادخار الخام**, ou aligner sur الإجمالي (SCN) pour la
   régularité ?
3. FBCF : laquelle des formes ci-dessus ? (« إجمالي تكوين رأس المال الثابت », en annexion, est la forme
   du site de l'INS.)

**Ce qui n'est pas concerné.** Le « brut » des textes fiscaux et sociaux reste **الخام**, forme légale
du JORT : المبلغ الخام, رقم المعاملات الخام, المقابيض الخام, الأجر الخام (environ 110 occurrences
dans 18 chapitres arabes, notamment fiscalité et retraites). La question ne porte que sur les agrégats
et soldes des comptes nationaux.

**Ce qui en dépend.** `glossaire.yml` : `formation-brute-capital-fixe`, `valeur-ajoutee-brute`,
`revenu-disponible-brut`, `revenu-national-disponible-brut`, `revenu-national-brut` ; table : lignes
marquées `B`.

Réponse :

---

## Question C. « impôts » : الأداءات ou الضرائب ?

**Contexte.** Le dépôt applique depuis le 2026-10-04 la règle « le JORT fait foi pour les impôts » :
« impôts » au sens générique = **الأداءات** ; les impôts nommés gardent leur nom légal
(الأداء على القيمة المضافة, المعاليم الديوانية, المعلوم على الاستهلاك, الضريبة على دخل الأشخاص
الطبيعيين, الضريبة على الشركات). Il faut confirmer que la règle s'étend aux **opérations des comptes
nationaux** (D.2, D.21, D.29, D.5, D.91), que le SCN arabe rend par الضرائب.

**Ce que disent les sources.**

- INS, annuaire 2019-2023, p. 283-284 : « Impôts indirects nets de subventions / الأداءات الصافية من
  الدعم » ; p. 287 : « Impôts directs / أداءات مباشرة ». **Mais** le site arabe de l'INS (tableau 72)
  écrit « الضرائب صافي الإعانات على المنتجات ».
- JORT arabe (lois de finances 2012-2013) : الأداءات, الأداءات المباشرة, عند التوريد.
- SCN 2008 arabe : « الضرائب على الإنتاج والواردات (D2) », « الضرائب الجارية على الثروة والدخل (D5) »,
  « الضرائب الرأسمالية ».

**Options.**

| fr (code) | Forme provisoire : **الأداءات** | Option SCN : **الضرائب** |
|---|---|---|
| Impôts sur la production et les importations (D.2) | الأداءات على الإنتاج والتوريد | الضرائب على الإنتاج والواردات |
| Impôts sur les produits (D.21) | الأداءات على المنتجات | الضرائب على المنتجات |
| Autres impôts sur la production (D.29) | أداءات أخرى على الإنتاج | ضرائب أخرى على الإنتاج |
| Impôts courants sur le revenu et le patrimoine (D.5) | الأداءات الجارية على الدخل والثروة | الضرائب الجارية على الدخل والثروة |
| Impôts en capital (D.91) | الأداءات على رأس المال | الضرائب على رأس المال |
| Impôts moins subventions sur les produits | الأداءات الصافية من الدعم على المنتجات | الضرائب على المنتجات صافية من الدعم |

**Questions liées.**

1. « importations » dans D.2 et D.212 : **التوريد** (terme fiscal du JORT) ou **الواردات** (terme des
   flux de produits, P.7, chez l'INS et au SCN) ?
2. **Incohérence déjà présente dans le site arabe** : le titre de la partie IV dit « الأداءات
   والمساهمات والمنافع », mais les trois sous-parties du volume fiscalité disent « الضرائب الجارية على
   الدخل والثروة (D.5) », « الضرائب على المنتجات وعلى الإنتاج (D.2)، والضرائب على رأس المال (D.91) »,
   « الآليات المشتركة بين الضرائب » (`structure-ar.yml`, l. 184-209). Les chapitres arabes emploient
   الضرائب 34 fois (8 fichiers), souvent dans un sens historique ou générique (« الضرائب النوعية »,
   « دافعي الضرائب », citations). Faut-il harmoniser vers الأداءات, ou admettre الضرائب dans le
   discours courant et réserver الأداءات aux libellés techniques ?

**Ce qui en dépend.** `glossaire.yml` : `impots-produits-nets-subventions` (« الضرائب على المنتجات
صافية من الدعم ») ; table : lignes marquées `C` ; titres des sous-parties de `fiscalite`.

Réponse :

---

## Autres points soumis à la même relecture

Termes sans attestation arabe sûre (statut « à vérifier » dans la table et dans
`termes-comptes-ar.md`) : compte d'exploitation (حساب الاستغلال ou حساب توليد الدخل), rémunération des
salariés D.1 (تأجير الأجراء), D.44, indemnités d'assurance-dommages D.72 (تعويضات, l'INS écrit
منح), solde des créances et dettes B.9f, raccord financier, administration de sécurité sociale
(الصناديق الاجتماعية ou صناديق الضمان الاجتماعي), et tous les libellés d'état des tableaux de
contrôle (§ 9 de la note).

## Vocabulaire des pages de comptes arabes (ajout du 2026-12-06)

Choisi par les rédacteurs des pages `compte-apu`, `compte-secteurs`, `correspondance-comptes`,
`sommaire-comptes` et `series-longues`, sans source arabe établie :
recueil = المؤلَّف ; poste = بند (poste chiffré = بند مرقَّم) ; résidu = الباقي ; justesse = الدقّة ;
part du montant / du compte couverte = حصة المبلغ / الحساب المغطّاة ; tableau économique d'ensemble
(TEE) = الجدول الاقتصادي الإجمالي (le SCN arabe dirait-il « المتكامل » ?) ; gestion (budgétaire) =
تصرّف ; exercice = دورة مالية ; recettes encaissées = المقابيض المستخلصة ; budget consolidé = الميزانية
الموحّدة ; fonds de concours = موارد الأموال المشاركة ; comptes spéciaux du Trésor = الصناديق الخاصة
للخزينة ; remboursement de crédit de TVA = استرجاع فائض الأداء ; péréquation, rachats, bonification
(CNRPS) = التعديل والاسترجاع والتنفيل.

## Libellés des postes (ajout du 2026-12-06)

43 libellés de postes (domaine `poste` de `site/ar/libelles-comptes.csv`, statuts et sources dans
la table) ; les pages affichent désormais ces libellés au lieu des identifiants. Points à trancher :

- titres budgétaires : « moyens des services » (وسائل المصالح, non relu au JORT), « dépenses
  d'équipement » (نفقات التجهيز), « rémunérations publiques » (تأجير أعوان …) : libellé officiel ?
- intérêts : فوائض (forme de la table, opération D.41) ou فوائد (glossaire des finances locales) ?
- soins de l'assurance maladie : « منافع العلاج للصندوق الوطني للتأمين على المرض » convient-il ?
- intitulés arabes de la balance des paiements de la BCT pour la rémunération des salariés
  (reçue du / versée au reste du monde) et les transferts personnels ;
- cotisations : « المساهمات الاجتماعية لفائدة + caisse » (la forme courte « مساهمات الصندوق » ferait
  croire que la caisse cotise) ; noms des caisses écrits en entier (pas de sigle latin).
