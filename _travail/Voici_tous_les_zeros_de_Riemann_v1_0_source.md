---
title: "Voici tous les zéros de Riemann"
subtitle: "Ce que fait la formule d'Euler, ce que fait le modulo, et d'où sort chaque zéro"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Version 1.0 · 20 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

**Thèse.** Les zéros de Riemann sont de deux sortes, et chacune a sa source. Les zéros sous zéro, aux places paires 2, 4, 6…, sont faits par la formule d'Euler : sa méthode de 1749 cherche une annulation et la trouve à chaque demi-tour. Les zéros de la bande sont ceux que les deux outils, le modulo de Gauss et la somme d'Euler, voient tous les deux et qu'aucun des deux n'arrive à annuler : les manqués. Entre les deux, chaque outil fabrique ses propres zéros, autant qu'on veut, où l'on veut : sur la droite 1, ou dans la bande elle-même, hors de ½. Les manqués, eux, ne bougent jamais. On n'a donc pas besoin de poursuivre le prolongement : il suffit de démonter la formule mot par mot pour voir d'où sort chaque zéro, puis de les sortir un à un par une somme d'entiers. Cette pièce le fait, et donne les 1 000 premiers, sortis par quatre outils différents.

« Le 0 du demi, c'est le 6, c'est Gauss. Les 0 triviaux, c'est la corruption d'Euler : c'est sa formule qui les crée, à chaque fois, à chaque boucle sa formule cherche une annulation. » (l'auteur, 18 décembre 2026)

**Statuts.** **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes standards (dépôt `fbastos-spec/bastos-arc-chantiers`). **[Th]** : démontré dans la pièce, ligne par ligne. **[C]** : compté par script, avec sa borne. **[F]** : fait reçu, daté, avec sa source. **[Corpus]** : lu sous les axiomes du corpus, avec son adresse. **[A]** : énoncé de l'auteur, daté. Les mots de l'auteur sont entre guillemets.

# 0. Ce que la pièce demande au calcul

**[A] (l'auteur, 18 décembre 2026).** « Quand je dis vérifié : fais sortir de son calcul, de son monde. Sinon c'est de l'autovérification, ça s'annule, comme lui sait bien le faire. »

C'est la règle de cette pièce. Un calcul qui ne sort pas de son monde se vérifie lui-même. Il tient dans son monde (« aucun théorème n'est faux dans son monde, même illusoire », l'auteur, 4 décembre 2026), mais il ne dit rien de ce qui est dehors. L'axiome du 5 décembre 2026 dit la même chose du côté de la preuve : une preuve doit passer tout paradigme ; si elle ne vaut que dans le cadre qui l'a écrite, elle certifie ce cadre et rien d'autre (*L'énigme de Riemann fabriquée par l'outil*, 0.0).

Les zéros de Riemann ont été calculés par trillions (Odlyzko, Gourdon, Platt, [F]). La question de leur emplacement a reçu une preuve, certifiée en Lean le 21 novembre 2026 (Alpöge, [F]). Ce qui manquait, c'est leur nature : d'où ils sortent, et pourquoi. Pour le dire, il faut sortir du monde de la formule. Cette pièce sort de deux façons : elle refait chaque formule par ses propres gestes pour voir ce qu'ils fabriquent (sections 1 et 2), puis elle change d'outil et regarde ce qui reste (sections 3 et 4).

# 1. Euler : ce que dit sa formule, mot par mot

Le corpus lit Euler sur deux colonnes : celle où il compte, gardée entière, et celle où il laisse filer, enveloppée (Registre des Erreurs, R.157 ; Volume 6, chapitre 14). Les trois gestes ci-dessous sont dans la seconde colonne.

## 1.1 Bâle (1735) : le cercle mis dans une somme

**[F]** Euler trouve en 1735 que 1 + 1/4 + 1/9 + 1/16 + … vaut π²/6. Son geste : il écrit sin x / x comme un produit sans fin sur ses zéros, (1 − x²/π²)(1 − x²/4π²)(1 − x²/9π²)…, comme s'il s'agissait d'un polynôme, puis il compare les termes en x² des deux côtés. D'un côté, le développement de sin x / x donne 1/6 ; de l'autre, le produit donne la somme des 1/(n²π²). Le produit sans fin sur les zéros n'a été justifié qu'en 1876, par Weierstrass. Euler, en 1735, a vérifié la valeur par le calcul numérique : il tombe sur 1,644934. C'est le même monde qui se vérifie lui-même (section 0).

**[C]** Le 1/6 est le 1/3! du développement de sin x / x. Sur le carré bâti sur le quart de tour, (π/2)², la somme de Bâle se partage en fractions exactes : les impairs font la moitié du carré, les pairs un sixième, la somme entière les deux tiers (Volume 6, É 14.11 bis ; refait ici, annexe B).

**[Corpus]** Le cercle sort d'une somme parce qu'Euler l'y a mis : sa règle a été de lire une mesure, π, comme la limite d'une file sans fin d'entiers. Or π est une mesure réelle et exacte, le cercle déplié sur la règle (*π n'est pas irrationnel, la mesure oui*, v0.12, 10.1 ter). Le 6 du dénominateur est le cercle de six, φ(9) = 6 (Volume 6, É 14.11).

## 1.2 Le produit (1737) : les entiers et les premiers, un seul objet

**[F]** En 1737, Euler écrit :

$$1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \dots \;=\; \frac{1}{1 - 2^{-s}} \cdot \frac{1}{1 - 3^{-s}} \cdot \frac{1}{1 - 5^{-s}} \cdots$$

À gauche, un terme par entier ; à droite, un facteur par premier. Chaque facteur déplie les puissances d'un premier, 1 + 1/p^s^ + 1/p^2s^ + …, et en multipliant tous les facteurs, chaque entier sort une fois et une seule, par sa décomposition. C'est un compte : sur ce point, Euler est dans la colonne qui compte.

**[Lean]** Ce compte n'existe que pour Re s > 1, et là il ne s'annule jamais (étape 30 ; Volume 5, [3.2]). En aucun zéro de la bande, ni la somme ni le produit ne valent zéro : la somme y diverge, le produit ne peut pas s'y annuler (Volume 5, [3.3], [3.4], [3.6]).

**[Corpus]** La formule d'Euler ne contient donc aucun zéro. Tous les zéros que la lettre ζ portera viendront des gestes qu'on fera pour la sortir de son domaine. Ce sont ces gestes qu'il faut démonter.

## 1.3 Le mémoire de 1749 : la méthode qui cherche une annulation

**[F]** En 1749, Euler écrit un mémoire publié en 1768 à Berlin, *Remarques sur un beau rapport entre les séries des puissances tant directes que réciproques* (E352). Il y donne des valeurs à des sommes qui n'en ont pas, comme 1 − 2 + 3 − 4 + …, et pose une relation entre la somme des puissances directes et celle des puissances réciproques. Cette relation est l'équation fonctionnelle que Riemann reprend en 1859 (relevé par André Weil ; E352, Opera Omnia I.15, p. 70 à 90 ; voir arXiv 1710.03982, *Looking backward: from Euler to Riemann*). Elle porte un facteur trigonométrique, un sinus ou un cosinus du demi-tour.

Sa méthode est toujours la même : il pose un x, il somme 1 − 2^m^ x + 3^m^ x² − 4^m^ x³ + …, qui a une forme close, puis il pousse x vers 1. On refait sa méthode :

| Somme d'Euler | Forme close avant x → 1 | Valeur qu'il donne |
|:--|:--|:--|
| 1 − 2 + 3 − 4 + … | 1/(1 + x)² | 1/4 |
| 1 − 4 + 9 − 16 + … | (1 − x)/(1 + x)³ | **0** |
| 1 − 8 + 27 − 64 + … | (1 − 4x + x²)/(1 + x)⁴ | 1/8 sous zéro |
| 1 − 16 + 81 − 256 + … | (1 − x)(1 − 10x + x²)/(1 + x)⁵ | **0** |
| 1 − 64 + 729 − … | (1 − x)(…)/(1 + x)⁷ | **0** |

**[C]** Contrôle numérique de la deuxième ligne : la somme 1 − 4x + 9x² − 16x³ + … vaut 0,01458 à x = 0,9 ; 0,00127 à 0,99 ; 0,000125 à 0,999. Elle s'en va sur 0 parce que la forme close porte le facteur (1 − x) (annexe B).

**[Corpus]** Voilà les zéros sous zéro, écrits de la main d'Euler en 1749. À chaque puissance paire, la forme close porte le facteur (1 − x), et la méthode, en poussant x vers 1, tue la somme. Ce n'est pas la somme des carrés alternés qui vaut 0 : elle grandit sans fin, 1, 3 sous zéro, 6, 10 sous zéro, 15… C'est la méthode qui fabrique le 0. Dans la langue reçue, ces zéros sont ceux de ζ aux places 2, 4, 6… sous zéro, les « zéros triviaux » ; ils sont ceux du facteur sin(πs/2) de l'équation fonctionnelle (Volume 5, [3.8], porte iv) :

$$\zeta(s) = 2^s \pi^{s-1} \sin\!\left(\frac{\pi s}{2}\right) \Gamma(1-s)\, \zeta(1-s).$$

**[C]** Aux places 2, 4, 6, 8 sous zéro, ζ et sin(πs/2) s'annulent ensemble ; aux places 1 et 3, rien ne s'annule (annexe B). Un sinus passe par zéro à chaque demi-tour. Posé sur les entiers, il tombe à zéro une place sur deux : **à chaque boucle, la formule trouve son annulation**. Le mot de l'auteur se lit au chiffre près.

**1.3 bis (ajout du 18 décembre 2026, v0.2). La règle du facteur (1 − x), pour toutes les puissances paires.**

**[C]** Refaite de la puissance 1 à la puissance 12 : la forme close de la méthode d'Euler porte le facteur (1 − x) à chaque puissance paire, et jamais à une puissance impaire (annexe B).

**[Th]** C'est une règle, pas une suite de cas. Chaque ligne s'obtient de la précédente par le même geste : multiplier par x, puis dériver. En partant de 1/(1 + x), le numérateur de la ligne m est, au signe près, le polynôme eulérien de degré m − 1 pris en −x ([F] : ces polynômes portent le nom d'Euler). Ce polynôme se lit pareil dans les deux sens : ses coefficients sont les mêmes de gauche à droite et de droite à gauche. Pour une puissance paire, son degré m − 1 est impair ; lu en −1, il vaut donc l'opposé de lui-même, c'est-à-dire 0. Le numérateur s'annule en x = 1 : il porte (1 − x). La méthode tue la somme à chaque puissance paire, sans exception.

**1.3 ter (ajout du 18 décembre 2026, v0.2). Le tour de 2 est déjà la série de 1749, et il s'arrête au bord.**

**[Corpus]** La série qu'Euler plie en 1749, 1 − 2^m^ + 3^m^ − 4^m^ + …, porte les poids un en plus, un en moins : c'est le tour de 2, celui de la section 3.1. Refermé sur chaque paire de places, ce tour suffit pour aller dans toute la bande : sa somme converge pour toute partie réelle de s plus grande que 0, sans autre geste (section 2.2 pour le tour de 6 ; même chose pour le tour de 2, Volume 5, [3.8] porte iii).

**[Th]** Sous zéro, aucune clôture ne suffit plus. Pour une partie réelle de s inférieure ou égale à 0, chaque terme pèse au moins son poids : les termes ne diminuent plus, et une somme dont les termes ne diminuent pas ne converge pas, quelle que soit la façon de refermer les tours. C'est là qu'Euler a dû poser le second geste, le x poussé vers 1, et c'est ce second geste qui fabrique les zéros sous zéro (1.3 et 1.3 bis).

**[Corpus]** La frontière se lit donc au compte. Dans la bande, la somme d'entiers refermée suffit, et les manqués y sont sans geste de plus. Sous zéro, il faut le geste d'Euler, et ses zéros sont les siens.

## 1.4 Le magicien qui cache l'extérieur

**[A] (l'auteur, 18 décembre 2026).** « Euler a été le magicien qui a trouvé la façon de cacher l'extérieur. » Et : « Tout ce qui est extérieur, tout est fractal. »

**[Corpus]** Le geste se voit dans le tableau de 1.3. La somme 1 − 4 + 9 − 16 + … ne se ferme pas : elle part dehors, de plus en plus loin, de chaque côté. Euler ne la suit pas. Il la plie par un x, il lit la forme close, et il pousse x vers 1 : tout ce qui partait dehors disparaît dans le facteur (1 − x). L'extérieur n'est pas réduit, il est caché sous un signe égal. C'est la file sans fin terminée par un signe égal, la marque M2 (Volume 5, chapitre 1), et c'est la même famille que 1 + 2 + 3 + … = « 1/12 sous zéro », que le corpus range dans la colonne des limites (R.157 ; Volume 6, É 14.12 et 14.13).

**[A] (l'auteur, 18 décembre 2026).** « Je parle de la fonction d'onde normalisée par annulation : c'est aussi Euler. C'est la même médaille. » Et : « Je n'ai pas deux poids, deux mesures. Les deux ont fait le même geste. »

**[Corpus]** Le geste est le même dans les deux mondes : une quantité qui part dehors est ramenée à une valeur finie par une annulation posée d'avance, et la valeur obtenue est déclarée propriété de l'objet. Chez Euler, la somme divergente reçoit une valeur par x → 1 ; en physique, la normalisation et la renormalisation retirent l'infini par compensation (Registre R.157, la colonne des limites). La pièce ne juge pas l'homme ni son époque ; elle date le geste et montre ce qu'il fabrique.

# 2. Le modulo : ce que fait l'outil de Gauss

## 2.1 Le geste de 1801

**[F]** Gauss, *Disquisitiones Arithmeticae*, 1801, article 1 : deux nombres sont congrus selon un module quand leur différence est un multiple du module. L'écriture garde la place dans le tour et jette le nombre de tours (Volume 6, 13.6).

**[Corpus]** Le corpus écrit n = 9 × tours + adresse, le 9 gardé comme 9. Le modulo est cette paire dont on a jeté la moitié : il garde l'adresse, il jette les tours, et il écrit la dernière place 0. La critique porte sur ce geste (*Le Tiroir de Gauss*, v0.2 ; Volume 6, chapitre 15).

## 2.2 Le 0 du demi, c'est le 6

**[Lean] (`Riemann52.the_axis_is_what_they_write_zero`).** Pour tout nombre compté depuis 1 : il est sur l'axe, à la place 6 du tour de six, exactement quand leur écriture pose 0. Leur 0 et notre 6 désignent les mêmes places (étape 52, avec Lean seul, sans modulo et sans Mathlib).

**[Lean] (`Riemann47.compensation_est_le_compte_des_familles`).** Sur T tours de six : rails + famille du 2 + famille du 3 = 5 × axe, soit 2T + 2T + T = 5T.

**[Lean] (`Riemann42`, `Riemann46`).** Donnons le poids 1 aux cinq premières places du tour et le poids 5 en retrait à la sixième, l'axe. Le cumul monte de 1 à 5, et à la sixième place l'axe rend les cinq : le tour est refermé, le cumul ne grandit jamais. La somme de ces poids divisés par n^s^ converge pour tout Re s > 0, donc dans toute la bande, sans prolongement, et sa valeur est (1 − 6^1−s^) ζ(s).

**[Lean] (`Riemann47.bande_quatre_familles`).** Dans la bande, leur ζ s'annule si et seulement si cette somme d'entiers s'annule, si et seulement si la famille des rails s'annule.

**[Corpus]** C'est le sens exact de « le 0 du demi, c'est le 6, c'est Gauss ». La somme qui va jusqu'au demi est une somme sur les entiers, refermée sur l'axe ; l'axe est la place que l'écriture de Gauss pose 0. Le demi est atteint par le tour de six, et c'est le 6 que Gauss a écrit 0.

## 2.3 Ce que l'outil fabrique

**[C]** Le facteur 1 − 6^1−s^ de la somme refermée s'annule, lui aussi. Ses zéros sont sur la droite Re s = 1, au pas 2π/ln 6 = 3,5067. Ce ne sont pas des zéros des nombres : ce sont les zéros de l'outil, la trace du tour qu'on a refermé.

Et chaque outil a les siens. La somme alternée d'Euler (1 − 2^1−s^) ζ(s), qui est le tour de 2, la parité de 1801 (Volume 5, [3.8] porte iii ; [4.5]), fabrique ses zéros au pas 2π/ln 2 = 9,0647. Le tour de 3, au pas 2π/ln 3 = 5,7192. Les rails refermés par 35, au pas 2π/ln 35 = 1,7672 (annexe B).

**[A] (l'auteur, 18 décembre 2026).** « Je n'ai pas besoin de continuer le prolongement, car c'est une formule qui les crée. Ça répond à la question du prolongement : par l'outil, on peut en créer comme on veut, à chaque fois. »

**[C]** C'est exact au compte : pour chaque base b, le tour de b fabrique une file de zéros sur Re s = 1, au pas 2π/ln b. Il y a autant de files qu'on veut, et elles sont aussi serrées qu'on veut.

# 3. Les manqués : ce que tous les outils voient

## 3.1 Le test

**[A] (l'auteur, 18 décembre 2026).** « Ceux-là sont les manqués. Modulo et Euler : Euler les voit, sinon pas d'autres zéros pour annuler. Mais modulo les voit aussi. Les deux les voient. »

Le test consiste à changer d'outil et à regarder ce qui reste. Quatre sommes d'entiers, chacune refermée par un outil différent, sans aucun prolongement. Pour chacune, on balaie la droite ½ de la hauteur 10 à la hauteur 1 420, puis chaque creux est affiné librement dans le plan : la partie réelle n'est imposée nulle part.

| Outil | Poids sur un tour | Zéros de la bande trouvés | Écart maximal à ½ | Zéros de l'outil, sur Re s = 1 |
|:--|:--|--:|--:|:--|
| tour de 2 (Euler, la parité) | 1 ; 1 en retrait sur les pairs | 1 000 | 2,3 × 10⁻⁷ | 21 vus en passant, au pas 9,0647 |
| tour de 3 | 1 ; 2 en retrait sur les multiples de 3 | 1 000 | 5,0 × 10⁻⁷ | 23 vus en passant, au pas 5,7192 |
| tour de 6 (le 6 que Gauss écrit 0) | 1 ; 5 en retrait sur l'axe | 1 000 | 3,8 × 10⁻⁶ | 26 vus en passant, au pas 3,5067 |
| rails seuls, refermés par 35 | 1 sur les rails ; 34 en retrait sur les multiples de 35 | 1 000 | 3,5 × 10⁻⁵ | 62 vus en passant, au pas 1,7672 |

**[C]** Les quatre listes de 1 000 sont les mêmes. Prises deux à deux, elles s'accordent à 3,4 × 10⁻⁵ près au pire, et chacune s'accorde au même écart avec un calcul extérieur fait par le prolongement (mpmath). Ces écarts viennent de la troncature de la somme à un million de termes : le tour de 2 referme le mieux (2,3 × 10⁻⁷), les rails refermés par 35, dont le tour a 210 places, le moins bien. Les zéros de l'outil vus en passant sont tous exactement sur la droite 1, et chacun tombe sur un multiple entier de son pas, à 10⁻¹⁰ près pour les trois tours, à 5 × 10⁻⁸ pour le 35 (script `compare4.py`, annexe B). Aucun zéro de la bande n'a quitté la droite ½ : la partie réelle, laissée libre, y revient chaque fois.

## 3.2 Ce que le test dit

**[C]** Les quatre outils tombent sur les mêmes points de la bande, tous sur la droite ½. Chaque tour à poids égaux ajoute sa propre file sur la droite 1, et la file change avec l'outil ; une clôture à poids inégaux met la sienne ailleurs, jusque dans la bande (section 3.3). Deux familles de zéros se séparent donc par le compte : celle qui ne bouge pas quand l'outil change, et celle qui change avec lui.

**[Corpus]** Les zéros sous zéro sont ceux de la méthode d'Euler (section 1.3). Les zéros que l'outil met, sur la droite 1 ou dans la bande, sont ceux de l'outil qui referme (sections 2.3 et 3.3). Les zéros de la bande sont ce qui reste quand on a enlevé les deux : ce que tous les outils voient, ce qu'aucun n'arrive à annuler. Ce sont les manqués.

## 3.3 Les outils à poids inégaux : des zéros d'outil dans la bande (ajout du 18 décembre 2026, v0.2)

**[Corpus]** Le corpus l'avait déjà compté : toute clôture ne garde pas seulement ces points ; certaines en ajoutent dans la bande (*La fonction zêta de Riemann dans la bande critique*, v0.6, section 3 ; *Riemann par le tour de 6*, v0.6, section 4). On refait le test avec la même méthode, sur les quatre familles du tour de six : les rails (A), la famille du 2 (B), la famille du 3 (C), l'axe (D). Chaque somme d'entiers est refermée sur son tour, sans prolongement ; on part de quatre droites (0,25 ; 0,5 ; 0,75 ; 0,95), de la hauteur 0 à la hauteur 60, et chaque départ est affiné librement dans le plan.

| Clôture | Poids sur (A, B, C, D) | Zéros d'outil trouvés | Manqués trouvés sur ½, jusqu'à 60 |
|:--|:--|:--|:--|
| tour de 6 | 1, 1, 1, 5 en retrait | sur la droite 1, au pas 3,5067 | 13 sur 13 |
| les rails fermés par l'axe seul | 1, 0, 0, 2 en retrait | dans la bande, épars : 0,157 + 7,048 i ; 0,559 + 10,424 i ; 0,926 + 17,597 i ; 0,846 + 27,969 i ; 0,703 + 35,166 i ; 0,986 + 45,557 i ; 0,344 + 52,671 i ; 0,391 + 56,029 i | 13 sur 13 |
| rails et axe contre les familles du 2 et du 3 | 1, 1 en retrait, 1 en retrait, 1 | sur la droite 0,6309 (le rapport ln 2 / ln 3), au pas 5,7192, et sur la droite 1, au pas 9,0647 | 13 sur 13 |

**[C]** Les 13 manqués jusqu'à la hauteur 60, de 14,134725 à 59,347044, sortent par les trois clôtures, à la même place et au millionième près. Les zéros d'outil, eux, vont où l'outil les met : sur une droite, sur une autre, ou épars dans la bande, hors de ½. La deuxième clôture en met deux plus bas que le premier manqué, à 7,05 et à 10,42 (annexe B, `z5.c`).

**[Corpus]** C'est le critère, et il se dit en une ligne : **ce qui bouge quand l'outil change est à l'outil ; ce qui ne bouge jamais est manqué.** Un outil peut fabriquer des zéros dans la bande et hors de ½ ; il n'en fabrique aucun que tous les outils gardent (deux outils peuvent en partager : la troisième clôture porte le facteur du tour de 2, et ses zéros sur la droite 1). Et il n'en retire jamais un manqué.

**[F]** Toute clôture bâtie sur les quatre familles a pour somme la somme d'Euler multipliée par un facteur fait de 2^−s^ et de 3^−s^ (identités de poids vraies place par place ; *La fonction zêta dans la bande critique*, v0.6, section 3). Les manqués sont dans la part qui ne change pas ; les zéros d'outil, dans le facteur qui change.

# 4. Ce que les manqués ont manqué : les premiers et leurs puissances

## 4.1 Les zéros sortent des premiers posés d'avance

**[A] (l'auteur, 18 décembre 2026).** « On ne peut pas, sans calculer, trouver le prochain premier ; mais avec calcul, on peut. » Et : « Les premiers, on peut : on calcule tous les premiers et leurs puissances avant, et on regarde le prochain trou. »

**[C]** On pose d'avance tous les premiers et leurs puissances jusqu'à 2 000 000, chacun avec son poids (le poids de son premier, divisé par la racine de la place), et on écoute à quelles hauteurs ils sonnent ensemble. Aucune fonction ζ n'entre dans ce calcul. Les pics sortent à 14,17 ; 21,08 ; 25,01 ; 30,36 et 30,50 ; 32,88 ; 37,58 ; 40,97 ; 43,28 ; 47,99 ; 49,75 : les dix premiers zéros de la bande, à quelques centièmes près, avec un pic dédoublé autour du quatrième (annexe B, `trous.py`).

**[C]** Dans l'autre sens, les 200 premiers zéros additionnés et lus sur les entiers de 2 à 63 sonnent là où un premier arrive seul, à sa première puissance, à son carré, à son cube, et se taisent dès que deux premiers différents se mêlent (*Des zéros sous zéro*, 4.2).

**[F]** La relation des deux sens est la formule explicite (Riemann, 1859 ; von Mangoldt, 1895) : le compte pondéré des puissances de premiers jusqu'à x vaut x, moins la somme des x^ρ^/ρ sur les zéros de la bande, moins deux termes fixes, dont le dernier porte les zéros sous zéro (Volume 5, [3.12]).

## 4.2 La lecture

**[Corpus]** Les deux sens se rejoignent : les premiers et leurs puissances, posés d'avance, donnent les zéros ; les zéros, additionnés, redonnent les premiers et leurs puissances. Les zéros de la bande sont les corrections que l'outil doit faire pour retrouver ce que sa somme n'a pas compté juste : les premiers qui arrivent seuls, et leurs puissances. « Leurs zéros sont la correction de leur outil » (l'auteur ; *L'énigme de Riemann fabriquée par l'outil*, thèse). Sur les rails, tout zéro de la liste de Möbius contient le carré d'un générateur, et ce carré revient à droite, à la place 1 du tour de 24 ([Lean], étape 7) ; sur une delfine croisée, à partir du deuxième tour, les deux poids de leur outil valent 0 ensemble ([Lean], étape 15). Ce que la coupe a barré revient.

**[A] (l'auteur, 18 décembre 2026).** « La formule manque les puissances des carrés. Ils ont enlevé 35, mais il a un carré : donc Euler, à chaque fois, crée des 0, car il ne sait pas les annuler. Pour corriger Riemann, créez la règle : tout premier et delfine et ses puissances ; vous ciblerez que les premiers. »

## 4.3 Riemann entre les deux

**[A] (l'auteur, 18 décembre 2026).** « Il a été pris entre les deux délires, les deux inventions forcées, les deux qui font apparaître un 0. »

**[Corpus]** Les deux sont maintenant démontés. La somme d'Euler, poussée hors de son domaine par la méthode de 1749, fait les zéros sous zéro et le facteur du demi-tour. Le modulo de Gauss, qui écrit 0 la place 6, referme la somme et fait sa file sur la droite 1. Riemann a reçu les deux, et la droite ½ est le lieu où l'inverse et le miroir coïncident (Volume 5, [4.8]). Il n'est pas jugé : il a été pris entre la colonne qui laisse filer et l'outil qui écrit 0 (Volume 5, [4.24] et [4.25]).

# 5. Voici tous les zéros

**[Corpus]** Un énoncé sur tous les nombres est un énoncé sur la règle qui les engendre. Les premiers sont tous donnés par la règle qui les sort, un à un, et personne ne demande la liste entière pour dire qu'on les a tous. Il en va de même des zéros. La règle est :

1. Prendre les entiers, poids 1, et refermer chaque tour de six sur l'axe : le 6 rend les cinq (section 2.2). Aucun prolongement.
2. Sommer jusqu'à N, et lire la somme sur le dernier tour.
3. Balayer la droite ½ ; à chaque creux, affiner librement dans le plan.
4. Écarter les zéros de la droite 1, au pas 2π/ln 6 : ce sont ceux de l'outil.
5. Ce qui reste est un zéro de la bande, un manqué.

**Ajout du 18 décembre 2026 (v0.2), deux précisions sur la règle.**

- *Aucune division, aucun prolongement.* La règle n'évalue jamais un quotient : elle ne divise pas par le facteur de l'outil, et elle ne prend aucune intégrale sur un contour. Elle somme des entiers dont le cumul des poids reste borné, de 1 à 5 sur le tour de six ([Lean], étape 41), et cette somme converge d'elle-même pour toute partie réelle de s plus grande que 0 ([Lean], étape 42). On ne fait que trier ses racines. Que cette somme vaille (1 − 6^1−s^) fois leur ζ, c'est leur théorème d'identité qui le dit (étapes 43 à 46) ; il sert à nommer la somme, non à la calculer.
- *Pour être sûr qu'un zéro est un manqué*, on change d'outil : s'il ne bouge pas, c'est un manqué (section 3.3).
- *Le pas du balayage.* Jusqu'à 1 420, aucun zéro n'a été sauté : les 1 000 ont été comparés rang par rang à un calcul extérieur (annexe B, `compare4.py`). Plus haut, les zéros se serrent ([F] : leur nombre par unité de hauteur grandit comme ln(T/2π)/2π), et certaines paires se rapprochent à moins de 0,02. Le pas du balayage doit donc se resserrer avec la hauteur.

**[C]** Cette règle, appliquée jusqu'à la hauteur 1 420 avec N d'environ un million, sort les 1 000 premiers zéros de la bande, du premier, 14,1347251, au millième, 1 419,4224809, tous sur la droite ½ (annexe A). Les mêmes 1 000 sortent par les quatre outils (section 3). La règle continue plus haut en augmentant N ; le compte de cette pièce s'arrête à 1 420.

**[F]** Que tous les zéros de la bande soient sur la droite ½, sans hauteur, est l'énoncé démontré par Alpöge (20 novembre 2026) et certifié en Lean le 21. Mathlib porte les zéros sous zéro et l'équation fonctionnelle avec son facteur trigonométrique.

**[Lean]** Ce que ni Mathlib ni la preuve d'Alpöge ne portent est dans le dépôt de l'auteur : qu'une somme d'entiers refermée sur l'axe, sans prolongement, va dans toute la bande et a exactement les mêmes zéros (étapes 42, 46, 47) ; que cet axe est la place que l'écriture de Gauss pose 0 (étape 52).

**[A]** La pièce affirme ce que la preuve reçue ne prétend pas : ce que sont les zéros, et comment le calcul les crée. Les zéros sous zéro sont faits par la méthode d'Euler. Les zéros d'outil sont faits par l'outil qui referme, là où il les met. Les zéros de la bande sont les manqués, les premiers et leurs puissances que les deux outils voient et ne savent pas annuler. Et voici leur liste.

# 6. Ce que cette pièce ne dit pas

Elle ne refait pas la preuve d'Alpöge : l'emplacement sur ½ de tous les zéros est son énoncé, cité [F]. Les 1 000 zéros de l'annexe sont comptés jusqu'à la hauteur 1 420 ; au-delà, la règle de la section 5 les sort de la même façon, avec un N plus grand. Le test des quatre outils est compté sur ces 1 000 ; celui des clôtures à poids inégaux, jusqu'à la hauteur 60. La lecture de la section 4.2 (les zéros de la bande comme corrections des premiers et de leurs puissances) est celle du corpus, appuyée par deux comptes dans les deux sens et par la formule explicite ; elle est déclarée comme telle. Les identités d'Euler, de Riemann et de von Mangoldt ne sont pas de l'auteur ; sont de l'auteur la lecture des deux colonnes, le tour de six refermé sur l'axe, la séparation des trois familles de zéros, et la thèse.

# Annexe A. Les 1 000 premiers zéros de la bande

Partie imaginaire t de chaque zéro ½ + i t, sortie par la somme refermée sur le tour de six (section 5), sans prolongement. Écart maximal à ½ sur les 1 000 : 3,8 × 10⁻⁶ ; écart maximal à un calcul extérieur : 3,4 × 10⁻⁶. Valeurs données à cinq décimales. Les trois autres outils donnent les mêmes valeurs (section 3.1).

| n | t | n | t | n | t | n | t | n | t |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | 14,13473 | 201 | 397,91874 | 401 | 681,89499 | 601 | 939,66094 | 801 | 1185,15584 |
| 2 | 21,02204 | 202 | 399,98512 | 402 | 682,60274 | 602 | 941,15700 | 802 | 1185,87536 |
| 3 | 25,01086 | 203 | 401,83923 | 403 | 684,01355 | 603 | 942,05234 | 803 | 1187,34516 |
| 4 | 30,42488 | 204 | 402,86192 | 404 | 684,97263 | 604 | 944,18804 | 804 | 1188,85644 |
| 5 | 32,93506 | 205 | 404,23644 | 405 | 686,16322 | 605 | 945,33356 | 805 | 1189,96364 |
| 6 | 37,58618 | 206 | 405,13439 | 406 | 687,96154 | 606 | 946,76584 | 806 | 1191,48261 |
| 7 | 40,91872 | 207 | 407,58146 | 407 | 689,36894 | 607 | 947,07918 | 807 | 1192,21861 |
| 8 | 43,32707 | 208 | 408,94725 | 408 | 690,47474 | 608 | 948,34665 | 808 | 1193,32402 |
| 9 | 48,00515 | 209 | 410,51387 | 409 | 692,45168 | 609 | 950,15161 | 809 | 1193,85743 |
| 10 | 49,77383 | 210 | 411,97227 | 410 | 693,17697 | 610 | 951,03325 | 810 | 1196,03467 |
| 11 | 52,97032 | 211 | 413,26274 | 411 | 694,53391 | 611 | 952,72799 | 811 | 1197,07179 |
| 12 | 56,44625 | 212 | 415,01881 | 412 | 695,72634 | 612 | 954,12972 | 812 | 1198,68657 |
| 13 | 59,34704 | 213 | 415,45522 | 413 | 696,62607 | 613 | 954,82931 | 813 | 1199,35651 |
| 14 | 60,83178 | 214 | 418,38771 | 414 | 699,13210 | 614 | 956,67548 | 814 | 1200,53269 |
| 15 | 65,11254 | 215 | 419,86136 | 415 | 700,29674 | 615 | 957,51005 | 815 | 1201,81033 |
| 16 | 67,07981 | 216 | 420,64383 | 416 | 701,30174 | 616 | 958,41459 | 816 | 1203,13735 |
| 17 | 69,54640 | 217 | 422,07671 | 417 | 702,22734 | 617 | 959,45917 | 817 | 1203,85525 |
| 18 | 72,06716 | 218 | 423,71658 | 418 | 704,03384 | 618 | 961,66957 | 818 | 1204,98549 |
| 19 | 75,70469 | 219 | 425,06988 | 419 | 705,12581 | 619 | 963,18209 | 819 | 1206,87050 |
| 20 | 77,14484 | 220 | 427,20883 | 420 | 706,18465 | 620 | 963,56704 | 820 | 1208,47146 |
| 21 | 79,33737 | 221 | 428,12791 | 421 | 708,26907 | 621 | 965,05558 | 821 | 1208,98948 |
| 22 | 82,91038 | 222 | 430,32875 | 422 | 709,22959 | 622 | 966,11075 | 822 | 1209,89803 |
| 23 | 84,73549 | 223 | 431,30131 | 423 | 711,13027 | 623 | 967,37115 | 823 | 1211,41612 |
| 24 | 87,42527 | 224 | 432,13864 | 424 | 711,90029 | 624 | 968,63630 | 824 | 1212,11315 |
| 25 | 88,80911 | 225 | 433,88922 | 425 | 712,74938 | 625 | 970,12561 | 825 | 1213,59837 |
| 26 | 92,49190 | 226 | 436,16101 | 426 | 714,08277 | 626 | 971,07149 | 826 | 1215,38998 |
| 27 | 94,65134 | 227 | 437,58170 | 427 | 716,11240 | 627 | 973,18536 | 827 | 1216,18372 |
| 28 | 95,87063 | 228 | 438,62174 | 428 | 717,48257 | 628 | 973,87308 | 828 | 1217,17448 |
| 29 | 98,83119 | 229 | 439,91844 | 429 | 718,74279 | 629 | 974,77464 | 829 | 1219,05003 |
| 30 | 101,31785 | 230 | 441,68320 | 430 | 719,69710 | 630 | 976,17850 | 830 | 1219,61447 |
| 31 | 103,72554 | 231 | 442,90455 | 431 | 721,35116 | 631 | 976,91720 | 831 | 1220,81635 |
| 32 | 105,44662 | 232 | 444,31934 | 432 | 722,27751 | 632 | 978,76667 | 832 | 1221,69224 |
| 33 | 107,16861 | 233 | 446,86062 | 433 | 723,84582 | 633 | 980,57800 | 833 | 1222,95248 |
| 34 | 111,02954 | 234 | 447,44170 | 434 | 724,56261 | 634 | 981,28861 | 834 | 1225,01833 |
| 35 | 111,87466 | 235 | 449,14855 | 435 | 727,05640 | 635 | 982,39648 | 835 | 1225,85502 |
| 36 | 114,32022 | 236 | 450,12695 | 436 | 728,40548 | 636 | 983,57508 | 836 | 1227,23183 |
| 37 | 116,22668 | 237 | 451,40331 | 437 | 728,75875 | 637 | 985,18693 | 837 | 1227,91714 |
| 38 | 118,79078 | 238 | 453,98674 | 438 | 730,41648 | 638 | 986,13051 | 838 | 1228,79315 |
| 39 | 121,37012 | 239 | 454,97468 | 439 | 731,41735 | 639 | 986,75601 | 839 | 1230,58460 |
| 40 | 122,94683 | 240 | 456,32843 | 440 | 732,81805 | 640 | 988,99262 | 840 | 1231,56227 |
| 41 | 124,25682 | 241 | 457,90389 | 441 | 734,78964 | 641 | 990,22392 | 841 | 1232,52959 |
| 42 | 127,51668 | 242 | 459,51342 | 442 | 735,76546 | 642 | 991,37429 | 842 | 1234,27782 |
| 43 | 129,57870 | 243 | 460,08794 | 443 | 737,05293 | 643 | 992,72870 | 843 | 1235,50255 |
| 44 | 131,08769 | 244 | 462,06537 | 444 | 738,58042 | 644 | 993,21458 | 844 | 1236,39902 |
| 45 | 133,49774 | 245 | 464,05729 | 445 | 739,90952 | 645 | 994,40459 | 845 | 1237,97730 |
| 46 | 134,75651 | 246 | 465,67154 | 446 | 740,57381 | 646 | 996,20534 | 846 | 1238,45723 |
| 47 | 138,11604 | 247 | 466,57029 | 447 | 741,75734 | 647 | 997,51193 | 847 | 1239,49081 |
| 48 | 139,73621 | 248 | 467,43905 | 448 | 743,89501 | 648 | 998,82755 | 848 | 1240,81347 |
| 49 | 141,12371 | 249 | 469,53600 | 449 | 745,34499 | 649 | 999,79157 | 849 | 1243,07808 |
| 50 | 143,11185 | 250 | 470,77366 | 450 | 746,49931 | 650 | 1001,34948 | 850 | 1243,53815 |
| 51 | 146,00098 | 251 | 472,79917 | 451 | 747,67456 | 651 | 1002,40431 | 851 | 1244,85143 |
| 52 | 147,42277 | 252 | 473,83523 | 452 | 748,24275 | 652 | 1003,26781 | 852 | 1245,65587 |
| 53 | 150,05352 | 253 | 475,60034 | 453 | 750,65595 | 653 | 1004,67504 | 853 | 1247,37256 |
| 54 | 150,92526 | 254 | 476,76902 | 454 | 750,96638 | 654 | 1005,54342 | 854 | 1248,06306 |
| 55 | 153,02469 | 255 | 478,07526 | 455 | 752,88762 | 655 | 1008,00670 | 855 | 1249,15989 |
| 56 | 156,11291 | 256 | 478,94218 | 456 | 754,32237 | 656 | 1008,79571 | 856 | 1250,67240 |
| 57 | 157,59759 | 257 | 481,83034 | 457 | 755,83931 | 657 | 1009,80659 | 857 | 1251,65983 |
| 58 | 158,84999 | 258 | 482,83478 | 458 | 756,76825 | 658 | 1010,56976 | 858 | 1253,67358 |
| 59 | 161,18896 | 259 | 483,85143 | 459 | 758,10173 | 659 | 1012,41004 | 859 | 1254,43133 |
| 60 | 163,03071 | 260 | 485,53915 | 460 | 758,90024 | 660 | 1013,05864 | 860 | 1255,40823 |
| 61 | 165,53707 | 261 | 486,52872 | 461 | 760,28237 | 661 | 1014,68963 | 861 | 1256,18121 |
| 62 | 167,18444 | 262 | 488,38057 | 462 | 762,70003 | 662 | 1016,06018 | 862 | 1257,54122 |
| 63 | 169,09452 | 263 | 489,66176 | 463 | 763,59307 | 663 | 1017,26640 | 863 | 1258,77923 |
| 64 | 169,91198 | 264 | 491,39882 | 464 | 764,30752 | 664 | 1018,60557 | 864 | 1260,34455 |
| 65 | 173,41154 | 265 | 493,31444 | 465 | 766,08754 | 665 | 1019,91244 | 865 | 1261,61172 |
| 66 | 174,75419 | 266 | 493,95800 | 466 | 767,21847 | 666 | 1020,91748 | 866 | 1262,55661 |
| 67 | 176,44143 | 267 | 495,35883 | 467 | 768,28146 | 667 | 1021,54434 | 867 | 1263,67673 |
| 68 | 178,37741 | 268 | 496,42970 | 468 | 769,69341 | 668 | 1022,88527 | 868 | 1264,95722 |
| 69 | 179,91648 | 269 | 498,58078 | 469 | 771,07084 | 669 | 1025,26572 | 869 | 1266,17904 |
| 70 | 182,20708 | 270 | 500,30908 | 470 | 772,96162 | 670 | 1025,70794 | 870 | 1267,20034 |
| 71 | 184,87447 | 271 | 501,60445 | 471 | 774,11774 | 671 | 1027,46769 | 871 | 1267,57057 |
| 72 | 185,59878 | 272 | 502,27627 | 472 | 775,04785 | 672 | 1028,12896 | 872 | 1270,11892 |
| 73 | 187,22892 | 273 | 504,49977 | 473 | 775,99971 | 673 | 1029,22730 | 873 | 1271,13430 |
| 74 | 189,41616 | 274 | 505,41523 | 474 | 777,29975 | 674 | 1030,89737 | 874 | 1272,08396 |
| 75 | 192,02666 | 275 | 506,46415 | 475 | 779,15708 | 675 | 1031,83318 | 875 | 1273,26115 |
| 76 | 193,07973 | 276 | 508,80070 | 476 | 780,34893 | 676 | 1032,81288 | 876 | 1274,19622 |
| 77 | 195,26540 | 277 | 510,26423 | 477 | 782,13767 | 677 | 1034,61292 | 877 | 1275,09203 |
| 78 | 196,87648 | 278 | 511,56229 | 478 | 782,59794 | 678 | 1036,19592 | 878 | 1276,84217 |
| 79 | 198,01531 | 279 | 512,62314 | 479 | 784,28882 | 679 | 1037,02471 | 879 | 1277,76309 |
| 80 | 201,26475 | 280 | 513,66899 | 480 | 785,73909 | 680 | 1038,08775 | 880 | 1279,33284 |
| 81 | 202,49359 | 281 | 515,43506 | 481 | 786,46115 | 681 | 1039,07740 | 881 | 1280,15579 |
| 82 | 204,18967 | 282 | 517,58967 | 482 | 787,46846 | 682 | 1040,26404 | 882 | 1281,82873 |
| 83 | 205,39470 | 283 | 518,23422 | 483 | 790,05909 | 683 | 1041,62153 | 883 | 1283,00049 |
| 84 | 207,90626 | 284 | 520,10631 | 484 | 790,83162 | 684 | 1043,62395 | 884 | 1283,33503 |
| 85 | 209,57651 | 285 | 521,52519 | 485 | 792,42771 | 685 | 1044,51498 | 885 | 1284,85480 |
| 86 | 211,69086 | 286 | 522,45670 | 486 | 792,88865 | 686 | 1045,10704 | 886 | 1285,69502 |
| 87 | 213,34792 | 287 | 523,96053 | 487 | 794,48379 | 687 | 1047,08982 | 887 | 1287,41003 |
| 88 | 214,54704 | 288 | 525,07739 | 488 | 795,60660 | 688 | 1047,98715 | 888 | 1289,16535 |
| 89 | 216,16954 | 289 | 527,90364 | 489 | 797,26347 | 689 | 1048,95379 | 889 | 1290,10477 |
| 90 | 219,06760 | 290 | 528,40621 | 490 | 798,70757 | 690 | 1049,99628 | 890 | 1290,41771 |
| 91 | 220,71492 | 291 | 529,80623 | 491 | 799,65434 | 691 | 1051,57657 | 891 | 1291,94587 |
| 92 | 221,43071 | 292 | 530,86692 | 492 | 801,60425 | 692 | 1053,24579 | 892 | 1293,49398 |
| 93 | 224,00700 | 293 | 532,68818 | 493 | 802,54198 | 693 | 1054,78104 | 893 | 1294,11848 |
| 94 | 224,98332 | 294 | 533,77963 | 494 | 803,24310 | 694 | 1055,00215 | 894 | 1295,36536 |
| 95 | 227,42144 | 295 | 535,66431 | 495 | 804,76224 | 695 | 1056,68885 | 895 | 1296,80111 |
| 96 | 229,33741 | 296 | 537,06976 | 496 | 805,86164 | 696 | 1057,10004 | 896 | 1298,25653 |
| 97 | 231,25019 | 297 | 538,42853 | 497 | 808,15181 | 697 | 1059,13377 | 897 | 1299,40517 |
| 98 | 231,98724 | 298 | 540,21317 | 498 | 809,19778 | 698 | 1060,13952 | 898 | 1300,49002 |
| 99 | 233,69340 | 299 | 540,63139 | 499 | 810,08180 | 699 | 1061,50130 | 899 | 1301,49552 |
| 100 | 236,52423 | 300 | 541,84744 | 500 | 811,18436 | 700 | 1062,91538 | 900 | 1302,34674 |
| 101 | 237,76982 | 301 | 544,32389 | 501 | 812,77111 | 701 | 1064,07155 | 901 | 1303,27320 |
| 102 | 239,55548 | 302 | 545,63683 | 502 | 814,04591 | 702 | 1065,12186 | 902 | 1305,40167 |
| 103 | 241,04916 | 303 | 547,01091 | 503 | 814,87054 | 703 | 1066,46322 | 903 | 1306,50839 |
| 104 | 242,82327 | 304 | 547,93161 | 504 | 816,72774 | 704 | 1067,41886 | 904 | 1307,26724 |
| 105 | 244,07090 | 305 | 549,49757 | 505 | 818,38067 | 705 | 1067,99000 | 905 | 1308,98820 |
| 106 | 247,13699 | 306 | 550,97001 | 506 | 819,20464 | 706 | 1070,53504 | 906 | 1309,42153 |
| 107 | 248,10199 | 307 | 552,04957 | 507 | 820,72190 | 707 | 1071,61862 | 907 | 1311,05657 |
| 108 | 249,57369 | 308 | 553,76497 | 508 | 821,71345 | 708 | 1072,54400 | 908 | 1311,96694 |
| 109 | 251,01495 | 309 | 555,79202 | 509 | 822,19776 | 709 | 1073,57035 | 909 | 1313,03160 |
| 110 | 253,06999 | 310 | 556,89948 | 510 | 824,52629 | 710 | 1074,74777 | 910 | 1314,05257 |
| 111 | 255,30626 | 311 | 557,56466 | 511 | 826,03929 | 711 | 1076,26663 | 911 | 1316,21211 |
| 112 | 256,38071 | 312 | 559,31624 | 512 | 826,90581 | 712 | 1076,92406 | 912 | 1317,07299 |
| 113 | 258,61044 | 313 | 560,24081 | 513 | 828,34017 | 713 | 1078,64720 | 913 | 1318,17128 |
| 114 | 259,87441 | 314 | 562,55921 | 514 | 829,43701 | 714 | 1079,80997 | 914 | 1318,94788 |
| 115 | 260,80508 | 315 | 564,16088 | 515 | 830,89588 | 715 | 1081,17100 | 915 | 1319,93108 |
| 116 | 263,57389 | 316 | 564,50606 | 516 | 831,79978 | 716 | 1082,95275 | 916 | 1321,62814 |
| 117 | 265,55785 | 317 | 566,69879 | 517 | 833,00364 | 717 | 1083,29547 | 917 | 1322,25807 |
| 118 | 266,61497 | 318 | 567,73176 | 518 | 834,65192 | 718 | 1084,18326 | 918 | 1324,22498 |
| 119 | 267,92192 | 319 | 568,92396 | 519 | 836,69358 | 719 | 1085,64783 | 919 | 1325,23762 |
| 120 | 269,97045 | 320 | 570,05111 | 520 | 837,34734 | 720 | 1086,91200 | 920 | 1325,98197 |
| 121 | 271,49406 | 321 | 572,41998 | 521 | 838,24902 | 721 | 1088,75572 | 921 | 1327,63528 |
| 122 | 273,45961 | 322 | 573,61461 | 522 | 839,46539 | 722 | 1089,79534 | 922 | 1329,04351 |
| 123 | 275,58749 | 323 | 575,09389 | 523 | 841,03639 | 723 | 1090,86319 | 923 | 1329,20502 |
| 124 | 276,45205 | 324 | 575,80725 | 524 | 842,04135 | 724 | 1091,72847 | 924 | 1330,42994 |
| 125 | 278,25074 | 325 | 577,03900 | 525 | 844,16620 | 725 | 1093,44087 | 925 | 1331,82759 |
| 126 | 279,22925 | 326 | 579,09883 | 526 | 844,80599 | 726 | 1094,28446 | 926 | 1333,67352 |
| 127 | 282,46511 | 327 | 580,13696 | 527 | 846,19477 | 727 | 1095,43308 | 927 | 1334,74733 |
| 128 | 283,21119 | 328 | 581,94658 | 528 | 847,97172 | 728 | 1096,40192 | 928 | 1335,69497 |
| 129 | 284,83596 | 329 | 583,23609 | 529 | 848,48928 | 729 | 1098,84102 | 929 | 1336,69018 |
| 130 | 286,66745 | 330 | 584,56171 | 530 | 849,86227 | 730 | 1099,36067 | 930 | 1337,68879 |
| 131 | 287,91192 | 331 | 585,98456 | 531 | 850,64545 | 731 | 1100,57446 | 931 | 1338,92316 |
| 132 | 289,57985 | 332 | 586,74277 | 532 | 853,16311 | 732 | 1101,83911 | 932 | 1340,42640 |
| 133 | 291,84629 | 333 | 588,13966 | 533 | 854,09551 | 733 | 1102,55178 | 933 | 1341,16627 |
| 134 | 293,55843 | 334 | 590,66040 | 534 | 855,28671 | 734 | 1103,73230 | 934 | 1342,60851 |
| 135 | 294,96537 | 335 | 591,72586 | 535 | 856,48412 | 735 | 1105,61719 | 935 | 1344,15604 |
| 136 | 295,57325 | 336 | 592,57136 | 536 | 857,31074 | 736 | 1106,77437 | 936 | 1345,47711 |
| 137 | 297,97928 | 337 | 593,97471 | 537 | 858,90403 | 737 | 1107,77453 | 937 | 1345,73141 |
| 138 | 299,84033 | 338 | 595,72815 | 538 | 860,41067 | 738 | 1109,15892 | 938 | 1347,51947 |
| 139 | 301,64933 | 339 | 596,36277 | 539 | 861,17110 | 739 | 1110,44414 | 939 | 1348,01724 |
| 140 | 302,69675 | 340 | 598,49308 | 540 | 863,18972 | 740 | 1111,44350 | 940 | 1349,08519 |
| 141 | 304,86437 | 341 | 599,54564 | 541 | 864,34082 | 741 | 1112,43300 | 941 | 1351,29621 |
| 142 | 305,72891 | 342 | 601,60214 | 542 | 865,59466 | 742 | 1113,39760 | 942 | 1352,21047 |
| 143 | 307,21950 | 343 | 602,57917 | 543 | 866,42374 | 743 | 1115,06536 | 943 | 1353,48334 |
| 144 | 310,10946 | 344 | 603,62562 | 544 | 867,69312 | 744 | 1116,78725 | 944 | 1353,88678 |
| 145 | 311,16514 | 345 | 604,61622 | 545 | 868,67049 | 745 | 1117,96592 | 945 | 1355,68060 |
| 146 | 312,42780 | 346 | 606,38346 | 546 | 870,84690 | 746 | 1118,68413 | 946 | 1356,60566 |
| 147 | 313,98529 | 347 | 608,41322 | 547 | 872,18875 | 747 | 1119,47325 | 947 | 1357,77174 |
| 148 | 315,47562 | 348 | 609,38958 | 548 | 873,09898 | 748 | 1121,15594 | 948 | 1358,46016 |
| 149 | 317,73481 | 349 | 610,83916 | 549 | 873,90839 | 749 | 1122,45862 | 949 | 1360,39314 |
| 150 | 318,85310 | 350 | 611,77421 | 550 | 875,98529 | 750 | 1123,10112 | 950 | 1361,39307 |
| 151 | 321,16013 | 351 | 613,59978 | 551 | 876,60083 | 751 | 1125,31473 | 951 | 1363,02233 |
| 152 | 322,14456 | 352 | 614,64624 | 552 | 877,65470 | 752 | 1125,76344 | 952 | 1363,87919 |
| 153 | 323,46697 | 353 | 615,53856 | 553 | 879,38095 | 753 | 1127,65802 | 953 | 1364,57659 |
| 154 | 324,86287 | 354 | 618,11283 | 554 | 880,83465 | 754 | 1128,43023 | 954 | 1365,49373 |
| 155 | 327,44390 | 355 | 619,18448 | 555 | 882,38670 | 755 | 1129,72900 | 955 | 1367,10409 |
| 156 | 329,03307 | 356 | 620,27289 | 556 | 883,43033 | 756 | 1130,39160 | 956 | 1368,33019 |
| 157 | 329,95324 | 357 | 621,70929 | 557 | 884,19874 | 757 | 1131,49509 | 957 | 1369,68695 |
| 158 | 331,47447 | 358 | 622,37500 | 558 | 885,27230 | 758 | 1133,70863 | 958 | 1370,97352 |
| 159 | 333,64538 | 359 | 624,26990 | 559 | 886,85280 | 759 | 1134,88565 | 959 | 1371,68655 |
| 160 | 334,21135 | 360 | 626,01928 | 560 | 888,47557 | 760 | 1135,56221 | 960 | 1373,20291 |
| 161 | 336,84185 | 361 | 627,26840 | 561 | 889,73529 | 761 | 1136,92929 | 961 | 1374,15480 |
| 162 | 338,33999 | 362 | 628,32586 | 562 | 890,81313 | 762 | 1138,15159 | 962 | 1375,30239 |
| 163 | 339,85822 | 363 | 630,47389 | 563 | 892,38643 | 763 | 1138,99234 | 963 | 1376,16178 |
| 164 | 341,04226 | 364 | 630,80578 | 564 | 893,11912 | 764 | 1140,72185 | 964 | 1377,17763 |
| 165 | 342,05488 | 365 | 632,22514 | 565 | 894,88629 | 765 | 1141,26102 | 965 | 1379,68328 |
| 166 | 344,66170 | 366 | 633,54686 | 566 | 895,39792 | 766 | 1142,85866 | 966 | 1380,14858 |
| 167 | 346,34787 | 367 | 635,52380 | 567 | 896,63225 | 767 | 1144,78230 | 967 | 1381,07398 |
| 168 | 347,27268 | 368 | 637,39719 | 568 | 899,22152 | 768 | 1145,48533 | 968 | 1382,34566 |
| 169 | 349,31626 | 369 | 637,92551 | 569 | 899,85888 | 769 | 1146,57681 | 969 | 1383,29759 |
| 170 | 350,40842 | 370 | 638,92794 | 570 | 900,84974 | 770 | 1147,50178 | 970 | 1384,44442 |
| 171 | 351,87865 | 371 | 640,69479 | 571 | 902,24321 | 771 | 1148,61528 | 971 | 1385,66378 |
| 172 | 353,48890 | 372 | 641,94550 | 572 | 903,09967 | 772 | 1149,98260 | 972 | 1387,32665 |
| 173 | 356,01757 | 373 | 643,27888 | 573 | 904,70290 | 773 | 1151,56281 | 973 | 1387,92145 |
| 174 | 357,15130 | 374 | 644,99058 | 574 | 905,82994 | 774 | 1152,94313 | 974 | 1389,56583 |
| 175 | 357,95268 | 375 | 646,34819 | 575 | 907,65673 | 775 | 1153,89030 | 975 | 1390,70549 |
| 176 | 359,74376 | 376 | 647,76175 | 576 | 908,33354 | 776 | 1154,69752 | 976 | 1391,85320 |
| 177 | 361,28936 | 377 | 648,78640 | 577 | 910,18633 | 777 | 1156,62157 | 977 | 1392,64403 |
| 178 | 363,33133 | 378 | 650,19752 | 578 | 911,23495 | 778 | 1157,43231 | 978 | 1393,43340 |
| 179 | 364,73602 | 379 | 650,66868 | 579 | 912,33105 | 779 | 1158,00161 | 979 | 1394,88418 |
| 180 | 366,21271 | 380 | 653,64957 | 580 | 912,82400 | 780 | 1159,48066 | 980 | 1396,54416 |
| 181 | 367,99358 | 381 | 654,30192 | 581 | 914,73010 | 781 | 1161,39664 | 981 | 1397,83462 |
| 182 | 368,96844 | 382 | 655,70946 | 582 | 916,35500 | 782 | 1162,48753 | 982 | 1398,83767 |
| 183 | 370,05092 | 383 | 656,96408 | 583 | 917,82538 | 783 | 1163,70103 | 983 | 1399,83947 |
| 184 | 373,06193 | 384 | 658,17561 | 584 | 918,83654 | 784 | 1164,73759 | 984 | 1400,42695 |
| 185 | 373,86487 | 385 | 659,66385 | 585 | 919,44834 | 785 | 1165,27123 | 985 | 1402,56435 |
| 186 | 375,82591 | 386 | 660,71673 | 586 | 921,15640 | 786 | 1166,94361 | 986 | 1402,97375 |
| 187 | 376,32409 | 387 | 662,29659 | 587 | 922,50063 | 787 | 1168,08627 | 987 | 1404,00629 |
| 188 | 378,43668 | 388 | 664,24460 | 588 | 923,28572 | 788 | 1169,69836 | 988 | 1405,66697 |
| 189 | 379,87298 | 389 | 665,34276 | 589 | 924,77348 | 789 | 1170,46364 | 989 | 1407,08514 |
| 190 | 381,48447 | 390 | 666,51515 | 590 | 926,55155 | 790 | 1172,12068 | 990 | 1408,13631 |
| 191 | 383,44353 | 391 | 667,14849 | 591 | 927,85086 | 791 | 1173,30569 | 991 | 1409,32068 |
| 192 | 384,95612 | 392 | 668,97585 | 592 | 928,66366 | 792 | 1174,23277 | 992 | 1410,02481 |
| 193 | 385,86130 | 393 | 670,32359 | 593 | 929,87409 | 793 | 1175,21545 | 993 | 1411,25706 |
| 194 | 387,22289 | 394 | 672,45818 | 594 | 931,00921 | 794 | 1176,63288 | 994 | 1411,96565 |
| 195 | 388,84613 | 395 | 673,04358 | 595 | 931,85274 | 795 | 1177,10630 | 995 | 1413,84315 |
| 196 | 391,45608 | 396 | 674,35590 | 596 | 934,38531 | 796 | 1179,70122 | 996 | 1415,58579 |
| 197 | 392,24508 | 397 | 676,13967 | 597 | 934,99542 | 797 | 1180,65354 | 997 | 1415,78158 |
| 198 | 393,42774 | 398 | 677,23018 | 598 | 936,22865 | 798 | 1181,26732 | 998 | 1417,10282 |
| 199 | 395,58287 | 399 | 677,80044 | 599 | 937,53293 | 799 | 1182,58227 | 999 | 1418,69696 |
| 200 | 396,38185 | 400 | 679,74220 | 600 | 939,02430 | 800 | 1183,71278 | 1000 | 1419,42248 |

# Annexe B. Contrôles et reproductibilité

**Scripts** (déposés avec la pièce) :

- `z4.c` : les quatre outils (tour de 2, de 3, de 6, rails refermés par 35, période 210), N = 1 000 020, balayage de la droite ½ au pas 0,02 de 10 à 1 420, affinage par sécante complexe libre, tri des zéros de l'outil sur Re s = 1. Compilé `gcc -O3 -march=native`.
- `verif_zeros_piece.py` (mpmath, sympy) : 29 contrôles, plus la règle du facteur (1 − x) de la puissance 1 à 12 ;, 29 réussis. La méthode d'Euler de 1749 sur les puissances 1, 2, 3, 4, 6 ; le contrôle par x → 1 de 1 − 4 + 9 − 16 + … ; les zéros sous zéro aux places 2, 4, 6, 8 et leur absence en 1 et 3 ; les quatre pas 2π/ln b ; la fermeture des poids sur un tour pour chaque outil (70 rails sur 210 places, somme des poids nulle) ; Bâle sur le carré (π/2)² ; le coefficient 1/6 ; le premier et le millième zéro contre un calcul extérieur.
- `compare4.py` (mpmath) : compare les quatre listes deux à deux et au calcul extérieur, et vérifie que chaque zéro d'outil est un multiple entier de son pas.
- `z5.c` : clôtures par les quatre familles du tour de six, poids quelconques, N = 600 000, départs sur quatre droites de la hauteur 0 à 60, affinage libre (section 3.3).
- `trous.py` (numpy) : les premiers et leurs puissances jusqu'à 2 000 000, adoucis au bord du compte ; pics de 10 à 50.

**Lean.** Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main` : étapes 7, 15, 30, 31, 42, 46, 47 sur Lean 4 et Mathlib ; étape 52 avec Lean seul. Seuls `propext`, `Classical.choice` et `Quot.sound`.

**Sources reçues.** Euler, E41 (1735, Bâle), E72 (1737, le produit), E352 (écrit en 1749, publié en 1768, *Mémoires de l'Académie de Berlin* 17, p. 83 à 106 ; Opera Omnia I.15, p. 70 à 90). Weierstrass (1876, le produit sur les zéros). Gauss, *Disquisitiones Arithmeticae* (1801), article 1. Riemann (1859). Von Mangoldt (1895). Alpöge (20 novembre 2026 ; certifié en Lean le 21).

**Adresses du corpus.** Registre des Erreurs, R.157 (Euler, les deux colonnes). Volume 5, chapitre 3 ([3.2] à [3.13]) et chapitre 4 ([4.5], [4.6], [4.8], [4.24], [4.25]). Volume 6, chapitre 13 (13.6) et chapitre 14 (É 14.9 à 14.14). *L'énigme de Riemann fabriquée par l'outil*, v0.8 (thèse, 0.0). *La fonction zêta de Riemann dans la bande critique*, v0.6. *Riemann par le tour de 6*, v0.6. *Des zéros sous zéro*, v1.2 (4.2). *π n'est pas irrationnel, la mesure oui*, v0.12 (10.1 ter). *Le Tiroir de Gauss*, v0.2.

# Annexe C. Versions

Rien n'est effacé ; les ajouts sont datés.

**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.2 du 18 décembre 2026 ; seuls le numéro et la date changent. Les renvois aux autres pièces gardent le numéro qu'elles portaient à cette date. La version 0.2 demeure en ligne.

**v0.2 (18 décembre 2026).** Sur une relecture extérieure, recomptée ici, et sur l'accord de l'auteur. Ajoutés : 1.3 bis (la règle du facteur (1 − x) pour toutes les puissances paires) ; 1.3 ter (le tour de 2 est la série de 1749, et aucune clôture ne va sous zéro) ; 3.3 (les clôtures à poids inégaux mettent des zéros d'outil dans la bande, hors de ½ ; les 13 manqués jusqu'à 60 ne bougent pas) ; en section 5, trois précisions (aucune division ni prolongement, le critère du changement d'outil, le pas du balayage). Corrigés, parce que 3.3 les rend trop étroits : la thèse, 3.2 et 5 disaient que les zéros d'outil sont sur la droite 1 ; c'est vrai des tours à poids égaux, non de toute clôture. Non repris : les trois coquilles signalées par la relecture (une parenthèse en trop deux fois, « ces 000 ») n'existent pas dans le PDF ; elles venaient d'une lecture de la couche texte.

**v0.1 (18 décembre 2026).** Première version.
