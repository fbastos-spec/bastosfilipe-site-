---
title: "Le radical démonté"
subtitle: "La conjecture abc, étape par étape"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Version 0.5 · 9 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

# Avant les étapes

**Ce que fait cette pièce.** Elle refait, pas à pas, le chemin de la conjecture abc : ce qu'est un polynôme et d'où il vient, d'où vient la question, pourquoi elle est posée, ce qu'est un radical, ce qu'il apporte, pourquoi et de quelle façon il a été bâti. Pour chaque objet elle dit ce qu'il garde et ce qu'il jette. Puis elle montre ce qu'on lit quand le nombre est écrit avec son poids et ses tours.

**Statuts.** **[F]** : fait reçu, daté, avec sa source. **[Th]** : démontré dans la pièce, ligne par ligne. **[C]** : compté par script, avec sa borne. **[Lean]** : compilé en Lean 4. **[Corpus]** : lu sous les axiomes du corpus, avec son adresse. Une ligne sans statut relie des lignes qui en ont un.

**L'énoncé [F].** On prend trois entiers positifs a, b, c, sans facteur premier commun, avec a + b = c. Le radical d'un entier est le produit de ses facteurs premiers distincts, chacun pris une fois : le radical de 72 = 2³ × 3² est 6. La conjecture dit : pour tout ε > 0, il n'y a qu'un nombre fini de tels triples où c dépasse le radical de abc élevé à la puissance 1 + ε. Une forme équivalente le dit sans ε : le radical de abc vaut au moins c à la puissance 1 − o(1). Elle est posée par Joseph Oesterlé et David Masser en 1985.

**L'annonce [F].** Le 7 décembre 2026, Levent Alpöge a annoncé, avec un collègue non nommé et l'aide de Claude, une preuve de la conjecture abc et d'autres résultats. Les 41 fichiers Lean rendus publics donnent les énoncés ; au 8 décembre, chaque théorème s'y termine par `sorry`, la marque d'une preuve absente. Rien n'en est vérifié à cette date.

# Étape 0 · D'où vient le polynôme

Le corpus a déjà tracé ce chemin, en détail : *Le Chaos Fabriqué*, Partie I, chapitre 5, « Viète, la lettre qui remplace la position » (Volume 3, chapitre 22), et la lignée des gestes datés (Volume 6, chapitre 1). Cette étape en reprend ce qui sert à abc, dans l'ordre des dates.

**Vers 300 avant notre ère, Euclide : le geste et le nom.** [Lean] Le procédé d'Euclide (*Éléments*, VII.1 et VII.2), retrancher tant qu'il demeure davantage, donne l'adresse d'un nombre sur le cercle de 9 : ce qui demeure, de 1 à 9, le 9 gardé comme 9, et le nombre de retraits, ses tours (`Adresse.lean`, `helix`, `helix_unique`). Le procédé finit sur l'unité, jamais sur 0 (étape 1). [F] Au livre X, Euclide appelle une somme de deux lignes « faite de deux noms » (ἐκ δύο ὀνομάτων) ; le latin *binomium*, puis *polynomium*, en viennent. Ces deux lignes ne se fondent pas en une : la somme garde ses deux noms.

**Vers 820, al-Khwārizmī : la balance.** [F] Son livre s'intitule *al-jabr wa al-muqābala*. *Al-jabr* fait passer une quantité en défaut d'un côté de l'équation à l'autre ; *al-muqābala*, la mise en balance, réduit les quantités de même sorte qui se trouvent des deux côtés. Il n'emploie aucun symbole : l'inconnue est *shay'*, « la chose », son carré *māl*, « le bien », la première puissance *jidhr*, « la racine », l'unité le *dirham*. L'équation a deux plateaux, et la racine est le côté d'un carré. Traduit en latin par Robert de Chester en 1145, ce livre demeure le manuel des universités d'Europe jusqu'au XVIᵉ siècle ; *jidhr* y devient *radix*.

**1202, Fibonacci : l'adresse rangée en contrôle.** [F] La preuve par neuf, qui lit l'adresse d'un nombre sur le cercle de 9, est dans le *Liber abaci* et chez les teneurs de livres. Elle y sert à vérifier un calcul, puis on la laisse. [Corpus] La 1-9, qui s'équilibre partout par ses paires 1-8, 2-7, 3-6, 4-5 et son centre 4,5 vide (`Birch15.four_pairs_of_inversions`, `Riemann3.empty_centre`, [Lean]), est prise pour une astuce de comptable, non pour une structure.

**1591, Viète : la lettre à la place du nombre.** [F] Dans *In artem analyticem isagoge*, les consonnes désignent les connues, les voyelles les inconnues ; le calcul sur les lettres (*logistice speciosa*) est distingué du calcul sur les nombres (*logistice numerosa*). Les puissances s'écrivent par un mot, A *quadratus*, A *cubus*, et une quantité à plusieurs membres est dite *polynomia magnitudo*. [Corpus] Une lettre n'a ni adresse, ni tours, ni rang. Le degré donné à la lettre lui rend un poids que le nombre avait par lui-même : ses tours (*1 + 1 = 3. Point final.*, 2.6 : une puissance est une répétition du même).

**1631 et 1637, Harriot et Descartes : un plateau écrit 0.** [F] Harriot construit ses équations en multipliant des binômes, et tire un second degré de (a − b)(a + c) = 0. Descartes, dans *La Géométrie*, recommande de mettre tous les termes d'un seul côté et de les égaler à 0, pour faciliter la résolution. La raison est une recette : si un produit vaut 0, l'un de ses facteurs vaut 0 ; trouver la chose devient défaire la pile en facteurs, pour tous les cas d'un coup. La « racine » n'est plus le côté d'un carré : c'est la valeur où la pile vaut 0.

**[Corpus] Ce que le chemin a gardé et jeté.** La balance d'al-Khwārizmī avait deux plateaux, et la 1-9 s'équilibrait par ses paires. La recette a gardé la portée et jeté la lecture : le second plateau, écrit 0 ; l'adresse, laissée au contrôle ; les tours, remis à la lettre sous le nom de degré. *Le Chaos Fabriqué* le dit : il faut pouvoir écrire les deux, la formule pour la portée, la position pour le reçu.

# Étape 1 · La condition : « premiers entre eux »

**[F] Euclide, *Éléments*, VII.1.** Deux nombres étant posés, on retranche sans cesse le plus petit du plus grand. Si ce qui demeure ne mesure jamais le précédent jusqu'à ce qu'il demeure **une unité**, les deux nombres sont premiers entre eux. Le procédé finit sur l'unité. Il ne finit jamais sur « rien » : Euclide n'a pas de 0.

**[F] Le procédé enseigné sous son nom.** L'algorithme dit « d'Euclide » divise, garde ce qui demeure, et s'arrête quand il obtient **0**. Qui a récrit le procédé pour le faire finir sur 0 n'est pas établi : la case est vide dans la feuille de travail sur Euclide (état 2, 8 décembre 2026).

**[C] Sur leur triple 5 + 27 = 32.**

| Euclide, VII.1 | Le procédé enseigné |
|:--|:--|
| 27 − 5 − 5 − 5 − 5 − 5 = 2 | 27 = 5 × 5 + 2 |
| 5 − 2 − 2 = 1 | 5 = 2 × 2 + 1 |
| il demeure une unité : fin | 2 = 2 × 1 + 0 : fin |

La condition de leur énoncé est celle d'Euclide, avec un pas de plus qui écrit 0.

**[Corpus] (*1 + 1 = 3. Point final.*, 4.3).** Les *Principia* exigent déjà que les deux classes n'aient rien en commun avant de poser la somme. Le tiers est dans l'hypothèse ; il n'est plus dans le résultat. Dans abc, ce tiers est le pgcd de a et b, posé égal à 1, puis absent de l'énoncé.

# Étape 2 · L'origine : a + b + c = 0

**[F]** La conjecture abc est la transposition aux entiers d'un théorème sur les polynômes. Stothers l'a démontré en 1981, Mason l'a retrouvé en 1983. Dans ce théorème, les trois polynômes sont pris sans facteur commun et posés pour que **a + b + c = 0**. Oesterlé et Masser, en 1985, ont cherché son analogue pour les entiers. La question a une seconde source : Oesterlé cherchait à comprendre la conjecture de Szpiro sur les courbes elliptiques, qui borne le discriminant d'une courbe par une puissance de son conducteur, le nombre bâti sur les premiers où la courbe se dégrade. abc est la forme qui réunit les deux.

La somme d'origine est fermée sur 0. Pour qu'elle le soit, l'un des trois termes doit porter un signe moins : c est écrit comme l'opposé de a + b. Sur les entiers, on revient ensuite à a + b = c. L'égalité d'arrivée garde la forme ; le cadre d'où elle sort est celui du 0.

# Étape 3 · Le radical : un compte de zéros

**[F] Dans les polynômes.** Le radical d'un polynôme est le produit de ses facteurs du premier degré distincts. Son degré est le nombre de **zéros distincts** du polynôme. Le théorème de Stothers et Mason borne le degré de a, b et c par ce compte de zéros.

**[F] Le nom.** En algèbre, le radical d'un idéal réunit les éléments dont une puissance tombe dans l'idéal. C'est l'objet qui, chez Hilbert, correspond aux polynômes qui s'annulent sur un ensemble donné.

**[F] Sur les entiers.** Le radical de n garde chaque facteur premier une fois et jette les exposants. 72 = 2³ × 3² a pour radical 6 ; 9 = 3² a pour radical 3 ; 8 = 2³ a pour radical 2.

**[Corpus] (*Le Produit d'Euler, lu par ARC*, v0.2 ; *La marche*, v0.8).** L'exposant d'un premier est le nombre de fois que ce premier est employé : ses tours. Le produit d'Euler les garde tous. Le radical les jette et garde le premier seul. C'est le geste de 1801 que *La marche* fait refaire : garder l'adresse, jeter les tours.

**Ce qu'il apporte.** Le radical est l'outil qui fait passer le théorème des polynômes aux entiers. Au degré d'un polynôme répond la taille d'un entier ; au nombre de ses zéros distincts répond le produit de ses premiers distincts. Il rend les deux mondes comparables. Il le fait en jetant les exposants : c'est le prix de la traduction.

**[Lean] (`Adresse.helix`, `helix_unique`).** Le nombre porte déjà les deux : n = 9 × tours + adresse, d'une seule façon. Et ses premiers distincts sont déjà dans n avec leurs tours (*Le Produit d'Euler, lu par ARC*, v0.2). Pour lire les premiers distincts, il n'y a rien à retirer : il suffit de ne pas jeter les tours.

**La preuve des polynômes, pas à pas, et ce qu'elle devient sur les entiers.** [F] La preuve courte du théorème de Stothers et Mason passe par le wronskien W(A, B) = A·B′ − A′·B, où ′ est la dérivée (N. Snyder, 2000). Elle a sept pas. Pour chacun, on dit s'il passe aux entiers. [C] Les comptes portent sur les 341 890 triples sans facteur commun dont c est inférieur à 1 500 ; sur les entiers, la dérivée prise est la dérivée arithmétique (p′ = 1 pour tout premier p, et (mn)′ = m′n + mn′).

| Pas dans les polynômes | Sur les entiers |
|:--|:--|
| 1. A + B = C, sans facteur commun | passe |
| 2. On dérive : A′ + B′ = C′ | **coupé** |
| 3. Donc W(A, B) = W(A, C) | **coupé** |
| 4. W n'est pas nul | passe (W nul 2 fois) |
| 5. Les tours de chaque terme divisent W | passe pour a et b, **perdu pour c** |
| 6. Dériver baisse le degré d'exactement 1 | **coupé** |
| 7. Chaque zéro pèse 1 dans le radical | **coupé** |

- **Pas 2. [Th]** Sur les entiers, aucune dérivée n'est à la fois additive et de Leibniz : D(1) = D(1 × 1) = 2 D(1) donne D(1) = 0, puis D(n) = D(1 + … + 1) = 0 pour tout n. La dérivée arithmétique garde Leibniz et perd l'addition dès la première somme : (1 + 1)′ = 2′ = 1, alors que 1′ + 1′ = 0.
- **Pas 3. [Th, C]** Avec Δ = c′ − a′ − b′, on a W(a, c) = W(a, b) + a·Δ (développer). Les deux diffèrent dans 341 740 triples.
- **Pas 5. [Th, C]** Si p à la puissance e divise n, p à la puissance e − 1 divise n′ (Leibniz). Donc les tours jetés de a et de b divisent W(a, b) : 341 888 cas sur 341 888 où W n'est pas nul. Ceux de c ne passent pas, à cause du pas 3 : quand c porte des tours, ils ne divisent pas W(a, b) dans 78 099 cas sur 99 897.
- **Pas 6. [C]** Pour n jusqu'à 10 000, n′ n'est plus petit que n que 6 822 fois, et n′ ÷ n monte jusqu'à 6,5. Il n'y a pas de baisse fixe.
- **Pas 7. [F]** Dans les polynômes sur les complexes, chaque facteur premier est du premier degré : chaque zéro distinct pèse 1. Sur les entiers, chaque premier pèse sa taille, et aucun prolongement ne les ramène tous à 1.

Ce qui passe aux entiers donne T(a) × T(b) ≤ |W(a, b)| : une borne où c n'apparaît plus. La conclusion des polynômes, « c est sous le radical », ne passe pas (étape 5).

Le radical est donc un compte de zéros, venu des polynômes, posé sur les premiers. Il apporte la comparaison et il jette les tours. Il est bâti pour pallier ce qu'on ne savait plus lire dans le nombre entier.

# Étape 4 · Ce que leur question mesure

Appelons T le produit des tours jetés : pour chaque premier de abc, ce premier à la puissance (exposant − 1).

**[C] L'identité.** a × b × c = radical(abc) × T, pour tout triple. Il suit, en une ligne : c dépasse le radical **exactement quand T dépasse a × b**. (c > radical équivaut à a × b × c > radical × a × b, soit radical × T > radical × a × b.) Contrôlé sur les 341 890 triples dont c est inférieur à 1 500 : aucun écart.

**[C] Les huit triples où c dépasse le radical, pour c inférieur à 200.**

| a + b = c | radical | tours jetés T | a × b |
|:--|--:|--:|--:|
| 1 + 8 = 9 | 6 | 12 | 8 |
| 5 + 27 = 32 | 30 | 144 | 135 |
| 1 + 48 = 49 | 42 | 56 | 48 |
| 1 + 63 = 64 | 42 | 96 | 63 |
| 1 + 80 = 81 | 30 | 216 | 80 |
| 32 + 49 = 81 | 42 | 3 024 | 1 568 |
| 4 + 121 = 125 | 110 | 550 | 484 |
| 3 + 125 = 128 | 30 | 1 600 | 375 |

Leur question ne porte donc que sur une chose : la taille de ce que le radical a jeté.

# Étape 5 · La pyramide fabrique l'inégalité

**[F] Le triangle.** Pascal publie le *Traité du triangle arithmétique* en 1665 (rédigé en 1654) : la ligne n du triangle donne les nombres C(n, k) qui développent une puissance, (x + 1)ⁿ = Σ C(n, k) xᵏ. 11⁴ = 14 641 est la ligne 4 écrite telle quelle : 1, 4, 6, 4, 1.

**[Th] Théorème (la pyramide pose les tours).** Pour tout x ≥ 2 et tout j ≥ 0, x à la puissance j + 1 divise (x + 1) à la puissance xʲ, moins 1.

*Preuve.* Posons n = xʲ. Par le triangle, (x + 1)ⁿ − 1 = n·x + C(n, 2)·x² + … + xⁿ. Le premier terme vaut xʲ⁺¹. Pour k ≥ 2, k·C(n, k) = n·C(n − 1, k − 1), donc C(n, k)·xᵏ = xʲ⁺¹ × xᵏ⁻¹·C(n − 1, k − 1) / k. Ce quotient est entier : pour un premier p qui divise k, ou bien p divise x, et alors p porte au moins k − 1 tours dans xᵏ⁻¹, plus qu'il n'en porte dans k (car 2ᵏ⁻¹ ≥ k) ; ou bien p ne divise pas x, donc pas n, et l'égalité k·C(n, k) = n·C(n − 1, k − 1) met tous ses tours de k dans C(n − 1, k − 1). Chaque terme est donc un multiple de xʲ⁺¹. Fin de la preuve. [C] Vérifié pour x de 2 à 12 et j de 1 à 3 : aucun écart.

**[Th] Conséquence.** Prenons a = 1, c = (x + 1) à la puissance xʲ, b = c − 1 : le triple est sans facteur commun. Le radical de b garde au plus rad(x) des tours que le théorème y a posés, et le radical de c vaut au plus x + 1. Il suit : c divisé par le radical dépasse xʲ⁺¹ / (rad(x) × (x + 1)), sans borne quand j monte. Pour chaque x, la pyramide donne une infinité de triples où c dépasse le radical. C'est ce qui oblige leur énoncé à porter un ε : sans lui, il est faux.

# Étape 6 · La famille du 2, et où naît l'inégalité

**[Th] La famille du 2.** C'est le cas x = 2 de l'étape 5 : 3 = 2 + 1. Pour k = 1, 2, 3…, posons a = 1, c = 3 à la puissance 2ᵏ, et b = c − 1. Le nombre b se défait en (3 − 1)(3 + 1)(3² + 1)…(3 à la puissance 2ᵏ⁻¹, plus 1) : le premier facteur porte 2, le second 4, et chacun des k − 1 suivants est le double d'un impair, parce qu'un carré impair s'écrit 8m + 1, donc ce carré plus 1 vaut 2 × (4m + 1). b porte donc 2 à la puissance k + 2, pour tout k ([C] : vérifié de k = 1 à 6). Le radical de abc est 3 fois celui de b, et celui de b ne garde qu'un seul 2. Il suit que c divisé par le radical dépasse 2ᵏ⁺¹ / 3, sans borne.

**[C]**

| k | a + b = c | c ÷ radical | 2 dans b |
|--:|:--|--:|:--|
| 1 | 1 + 8 = 9 | 1,50 | 2³ |
| 2 | 1 + 80 = 81 | 2,70 | 2⁴ |
| 3 | 1 + 6 560 = 6 561 | 5,33 | 2⁵ |
| 4 | 1 + 43 046 720 = 43 046 721 | 10,67 | 2⁶ |
| 5 | 1 + 1 853 020 188 851 840 = 1 853 020 188 851 841 | 21,33 | 2⁷ |
| 6 | c à 31 chiffres | 42,67 | 2⁸ |

Sans le ε, leur énoncé est faux : il y a une infinité de triples où c dépasse le radical, et le dépassement double à chaque pas. Ce qui le fait doubler est un tour de 2 de plus dans b, que le radical jette.

**[C] Sur le tour de 9.** Dans toute cette famille, a = 1, c est une puissance de 9, donc d'adresse 9, et b = c − 1 est d'adresse 8. C'est la même rencontre à chaque étage : 1, une adresse 8, une adresse 9. (Pour tout m, 9m s'écrit 9 × (m − 1) + 9 et 9m − 1 s'écrit 9 × (m − 1) + 8 : c'est `address_of`, [Lean], `Adresse.lean`.)

**[C] Où naît l'inégalité.** Parmi les 234 triples sans facteur commun où c dépasse le radical, pour c jusqu'à 30 000 : 177 portent au moins deux tours sur le 3, donc un terme d'adresse 9 ; 54 portent leurs tours sur le 2 ; 3 seulement portent leurs tours ailleurs, et ce sont des lignes du triangle : 11⁴ = 14 641, dans 98 + 14 641 = 14 739 et 2 166 + 14 641 = 16 807 ; et 7⁵ = 16 807 = Σ C(5, k)·6ᵏ, dans ce même triple et dans 3 + 16 807 = 16 810. Le cas 4 + 121 = 125 porte 2² et 5³, et 5 = 2 + 3. Pour c jusqu'à 6 000, la triade d'adresses la plus fréquente parmi ces triples est 1, 8, 9 (13 fois sur 87, contre 2,8 % de tous les triples), et un terme d'adresse 9 se trouve dans 71 % d'entre eux, contre 25 % de tous les triples.

**[Corpus] (*1 + 1 = 3. Point final.*, 1.3).** « Somme 9 et écart 7 : c'est 1 et 8, sans autre possibilité. » Leur première exception et leur famille infinie sont cette paire, fermée sur 9, reprise de tour en tour.

# Étape 7 · Ce qu'on lit quand on garde les tours

Le corpus écrit chaque nombre n = 9 × tours + adresse, l'adresse de 1 à 9, le 9 gardé comme 9, et trouve l'adresse par le geste d'Euclide : retrancher la clôture tant qu'il demeure plus que la clôture (`Adresse.lean`, [Lean]).

**[C] L'adresse de c est transférée.** Pour tout triple a + b = c, l'adresse de c est l'adresse de (adresse de a + adresse de b). Si les deux adresses font 9 ou moins, l'adresse de c est leur somme et les tours s'additionnent. Si elles passent 9, l'adresse de c est leur somme moins 9, et c gagne exactement un tour : 9 + 1 = 10 repart à 1, un tour plus haut. Contrôlé sur les 1 367 693 triples sans facteur commun dont c est inférieur à 3 000 : aucun écart. Le dernier cas est passé 739 625 fois.

**Lean.** Ces trois énoncés sont écrits comme une étape, `figure/LaSomme.lean` (`sum_within`, `sum_beyond`, `address_transferred`, `their_triples`), sur le seul fichier `Adresse.lean`, sans Mathlib. **Ils ne sont pas encore compilés.** Leur statut est [C] jusqu'au journal du noyau.

Rien n'entre dans l'adresse de c qui n'était dans celles de a et de b. Ce que c a de plus est fait de tours, jamais d'adresse.

**[Corpus].** Le troisième terme d'une rencontre n'est pas un total : il est « un 1 », marqué par les deux (*1 + 1 = 3. Point final.*, 3.3 ; Volume 1, chapitre 2, É 2.1 à 2.3 : « 1 + 2 = 3 en montée, 3 − 2 = 1 en retour »). Le tiers libéré « paie sur le budget de la paire » (Volume 3, chapitre 23). Leur c n'est pas ce troisième terme : c'est la pile (*1 + 1 = 3. Point final.*, 2.4). La pile peut dépasser ; le troisième, non.

# Ce que cette pièce ne prétend pas

- Elle ne démontre pas la conjecture abc et ne la réfute pas. L'inégalité avec ε n'est pas touchée.
- Elle ne dit d'aucune ligne d'Oesterlé, de Masser, de Stothers ou de Mason qu'elle est fausse.
- Elle ne juge pas l'annonce du 7 décembre, dont les preuves ne sont pas publiées.

**Deux registres.** La question est posée dans le registre de la taille : elle compare c au produit des premiers distincts. Pour y entrer, il a fallu ranger l'adresse en contrôle, mettre la lettre à la place du nombre et ramener la balance à un seul plateau (étape 0), une condition qui finit sur 0 (étape 1), une somme d'origine fermée sur 0 (étape 2), un radical qui compte des zéros et jette les tours (étape 3) ; un pas de la preuve des polynômes coupé à chaque passage aux entiers (étape 3) ; puis un ε, parce que les tours que la pyramide pose, et que le radical jette, reviennent sans fin (étapes 4 à 6). Chaque outil pallie le précédent.

Dans le registre du nombre entier, écrit avec son poids et ses tours, a + b = c est entier : l'adresse de c est celle de a et de b réunies, rien n'est ajouté, et ce que c a de plus est un tour (étape 7). On a coupé les tours, on a fait un trou, et la question a été posée sur le trou.

# Sources

J. Oesterlé, *Nouvelles approches du « théorème » de Fermat*, Séminaire Bourbaki, 1988 ; D. Masser, *Open problems*, 1985. W. W. Stothers, 1981 ; R. C. Mason, *Diophantine Equations over Function Fields*, 1984 (énoncé de 1983). Euclide, *Éléments*, X (les lignes « de deux noms »). Al-Khwārizmī, *Kitāb al-jabr wa al-muqābala*, vers 820 ; trad. Robert de Chester, 1145. F. Viète, *In artem analyticem isagoge*, Tours, 1591. R. Descartes, *La Géométrie*, 1637. A. Girard, *Invention nouvelle en l'algèbre*, 1629 ; T. Harriot, *Artis analyticae praxis*, 1631 (posthume). Fibonacci, *Liber abaci*, 1202. Euclide, *Éléments*, VII.1 et VII.2 (trad. Heath). B. Pascal, *Traité du triangle arithmétique*, 1665. N. Snyder, « An alternate proof of Mason's theorem », *Elemente der Mathematik* 55, 2000. Sur le radical d'un polynôme et le degré : A. Granville et T. Tucker, *It's as easy as abc*, 2002 ; arXiv:1409.2974. Sur le radical d'un idéal : *Encyclopedia of Mathematics*, « Radical of an ideal ». Sur l'annonce du 7 décembre 2026 : relevés publics du 8 décembre 2026 (examen hébergé à Waterloo, 41 fichiers, 7 424 lignes).

Corpus ARC : Volume 3, chapitre 22 (*Le Chaos Fabriqué*, Partie I, chapitre 5) ; Volume 6, chapitre 1 ; Volume 1, chapitre 2 ; Volume 3, chapitre 23 ; *1 + 1 = 3. Point final.* v1.9 (1.3, 2.4, 3.3, 4.3) ; *Le Produit d'Euler, lu par ARC* v0.2 ; *La marche* v0.8 ; feuille de travail sur Euclide, état 2 ; `Adresse.lean` ; `LaSomme.lean` (non compilé).

Comptes : script joint, refait le 9 décembre 2026.

# Corrections et évolution

- v0.5 (9 décembre 2026) : statut [Th] ajouté ; étape 3, la preuve de Stothers et Mason pas à pas avec ses coupures sur les entiers ; nouvelle étape 5, la pyramide ; la famille du 2 démontrée pour tout k ; compte des 234 triples jusqu'à 30 000 ; étapes renumérotées.

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*
