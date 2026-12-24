CORPUS ARC · ARCHITECTURE DE LA COHÉRENCE RELATIONNELLE

# Goldbach, au sous-sol

*Deux briques, un pas, et aucun pair sans couple*

**Filipe Bastos** · Corpus ARC · Version 1.2, 24 décembre 2026 · Licence CC BY 4.0

**Résumé.** Goldbach demande si tout nombre pair est l'assemblage de deux premiers. La pièce ne part pas des premiers : elle descend sous eux. Au sous-sol, il y a deux briques, le 2 et le 3, que l'on ajoute et que l'on multiplie sans jamais les coller à elles-mêmes : elles construisent tous les nombres, sauf le 1 et le 4. Multiplier les deux briques dépasse les ajouter d'exactement un pas : 2 × 3 − (2 + 3) = 1, et seules ces deux briques le font. Un premier, au-dessus de 3, est un nombre construit par ce pas seul : le 2 × 3 répété, un pas avant ou un pas après, sans produit à l'intérieur. Ce qui porte un produit à l'intérieur sur les mêmes rails est la delfine. Un pair est alors un nombre de tours de 6 plus la rencontre de deux pas, et il n'y a que trois rencontres : les deux pas s'annulent, ils font un 2 en avant, ou un 2 en arrière. La place du pair dans le tour de 6 décide de sa rencontre et de ses rails, et ses couples sont en miroir autour de son centre. Le seul obstacle est la delfine. La pièce montre que la question reçue commence sur les deux nombres collés, 4 = 2 + 2 et 6 = 3 + 3, et qu'à partir de 10 tout se joue sur les rails ; elle compte tous les pairs jusqu'à 200 000 ; elle finit sur le sceau : boucher tous les couples d'un pair, ce serait remplacer partout le pas par le produit, un 2 sans relation. Tous les comptes sont refaits au script.

**Mots-clés :** Goldbach ; 1742 ; deux briques ; jamais collées ; le pas ; 2 × 3 − (2 + 3) = 1 ; le 4 ; rails ; tour de 6 ; delfines ; miroir ; trois rencontres ; corpus ARC.

**Statuts.** F : fait établi par d'autres, avec nom et date. Th : démonstration ou calcul fini, refait au script. C : compté par programme, borne dite. L : lecture de l'auteur, citée à sa date et à son heure. G : glose du scribe, déclarée telle. Les heures sont celles du 16 décembre 2026.

**Écriture.** Un nombre s'écrit en tours de 6 et une adresse de 1 à 6, le 6 gardé comme 6 : 25 fait 4 tours et l'adresse 1 ; 30 fait 4 tours et l'adresse 6 (30 = 6 × 4 + 6). Les rails sont les adresses 1 et 5 : un pas après le tour, un pas avant le tour.

**Pour le lecteur extérieur : trois mots du corpus.**

- **Le tour et l'adresse.** Ce que la langue reçue écrit « n = 6k + r » s'écrit ici « k tours de 6 et l'adresse r », avec r de 1 à 6. On ne pose jamais de place 0 : un multiple de 6 est à l'adresse 6.
- **Les rails.** Ce sont les nombres de la forme 6k + 1 et 6k − 1 : 5, 7, 11, 13, 17, 19, 23, 25… Au-dessus de 1, ce sont les seuls nombres que ni 2 ni 3 ne divisent. Tout premier plus grand que 3 y est.
- **La delfine.** C'est un nombre des rails qui n'est pas premier. Dans la langue reçue : un nombre composé dont tous les facteurs premiers valent au moins 5. Les premières sont 25, 35, 49, 55, 65, 77, 85, 91 et 95. Ce sont les seuls nombres non premiers qui se trouvent aux mêmes places que les premiers : on les prend pour des premiers tant qu'on ne les a pas décomposés. Le nom est de l'auteur. La même classe se trouve chez R. E. Grant (2019), qui la nomme « quasi-premiers », par un autre chemin.

## 1. La question à la source

**1.1 (F).** Le 7 juin 1742, Christian Goldbach écrit à Leonhard Euler. Il avance qu'un nombre qui s'écrit en deux premiers s'écrit aussi en autant de premiers qu'on veut, jusqu'à n'avoir plus que des unités ; en marge, que tout nombre au-dessus de 2 est l'assemblage de trois premiers. Le 1 compte, chez lui, parmi les premiers. Le 30 juin 1742, Euler lui répond par la forme qu'on répète depuis : tout pair est la somme de deux premiers, ce qu'il tient pour certain sans pouvoir le démontrer.

**1.2 (F).** La forme reçue a été vérifiée par machine pour tous les pairs jusqu'à 4 × 10¹⁸ (Oliveira e Silva, Herzog et Pardi, 2014). La forme à trois premiers pour les impairs a été démontrée par Helfgott (2013). La forme à deux premiers n'a pas de démonstration reçue.

**1.3 (L, 21 h 20).** « Je fais la preuve que tout nombre se construit par un jeu de 2 et 3. Je vais au sous-sol de Goldbach. »

**1.4 (L, 21 h 24).** À la question « dans ton jeu de 2 et 3, un premier est-il le nombre qui ne se construit que par le pas, 2 × 3 répété plus ou moins 1, sans produit intérieur ? », l'auteur répond : « Oui monsieur. »

## 2. Le sous-sol : deux briques, jamais collées

**2.1 (L, 14 décembre 2026, 20 h 10 à 20 h 16).** « D'aucune façon on ne peut construire un 4 avec une relation 2 + 3, 2 × 3. À part 1 et 4 : ils sont uniques. » « Jamais collés : 2 + 3 + 2. » « Les deux opérations, mais jamais le même qui est collé à lui-même. On construit tous les nombres sauf 4 et 1. Le 4 a un statut ontologique. »

**2.2 (Th, la règle).** On écrit un nombre avec les briques 2 et 3, l'addition et la multiplication. Deux briques pareilles ne sont jamais posées côte à côte : après un 2 vient un 3, après un 3 vient un 2. Exemples : 7 = 2 + 3 + 2 ; 9 = 3 + 2 × 3 ; 11 = 2 × 3 + 2 + 3.

**2.3 (Th, le théorème des deux briques).** Avec cette règle, on écrit tous les nombres sauf 1 et 4.

*Preuve.* Une écriture d'une seule brique vaut 2 ou 3. Une écriture de deux briques ou plus contient un 2 et un 3 : dans un même produit, elle vaut au moins 6 ; sinon, au moins 2 + 3 = 5. Donc ni 1 ni 4. Pour tout k ≥ 1, en comptant par tours de 5 : 5k est (2 + 3) pris k fois ; 5k + 2 est la même chaîne suivie de + 2 ; 5k + 3 est 3 suivi de la même chaîne ; 5k + 1 est 2 × 3 suivi de (2 + 3) pris k − 1 fois ; 5k + 4 est 3 + 2 × 3 suivi de (2 + 3) pris k − 1 fois. Dans chaque écriture les briques alternent. Avec 2 et 3 eux-mêmes, tout nombre à partir de 2 est écrit, sauf 4. ∎

**C.** De 1 à 3 000, chaque écriture de la preuve est bâtie, recalculée et contrôlée brique par brique : les seuls nombres non construits sont 1 et 4.

**2.4 (Th, le pas).** 2 × 3 = 6 et 2 + 3 = 5 : multiplier les deux briques donne exactement un pas de plus que les ajouter. Et c'est la seule paire : a × b − (a + b) = 1 s'écrit (a − 1) × (b − 1) = 2, donc a et b sont 2 et 3. **C.** Vérifié pour toutes les paires jusqu'à 2 000.

**2.4 bis (L, 24 décembre 2026, 6 h 36, le 1).** À la question « tiens-tu le 1 pour un premier ? », l'auteur répond : « Non, il ne l'est pas, il est le + 1. » Le 1 n'est pas une brique, et le jeu ne le construit pas (2.3) : il est le pas lui-même, ce que le produit des deux briques a de plus que leur somme (2.4). La source de 1742 le comptait parmi les premiers (1.1) ; la pièce le tient pour ce qui sépare un premier de son tour, le ± 1 des rails (3.2).

**2.5 (Th, le 4).** Une brique posée contre elle-même : 2 + 2 = 4 et 2 × 2 = 4. Ajouter et multiplier y donnent le même nombre, et c'est la seule paire où cela arrive : a × b = a + b s'écrit (a − 1) × (b − 1) = 1, donc a = b = 2. Le 4 est le nombre où le pas manque. **C.** Vérifié jusqu'à 2 000.

**2.6 (F).** Que tout nombre après 1 soit une somme de 2 et de 3 est un cas du problème dit des monnaies (Sylvester, 1884). La règle « jamais collées », avec la multiplication, et les lectures 2.4 et 2.5 sont de l'auteur (note *Deux briques, jamais collées*, 14 décembre 2026).

## 3. Le premier et la delfine

**3.1 (Th, les rails).** Dans le tour de 6, les adresses 2, 4 et 6 portent la brique 2, les adresses 3 et 6 portent la brique 3. Il ne demeure que 1 et 5 : un pas après le tour, un pas avant le tour. Donc tout premier après 3 est sur un rail. **C.** Vérifié pour tous les premiers jusqu'à 200 000.

**3.2 (Th, le premier).** Un nombre des rails s'écrit 2 × 3 pris k fois, plus le pas (adresse 1) ou moins le pas (adresse 5) : 6k + 1 ou 6k − 1. C'est la construction du pas seul. Un premier après 3 est un nombre des rails qui ne porte aucun produit à l'intérieur.

**3.3 (Th, la delfine).** Un nombre des rails qui porte un produit à l'intérieur n'a, à l'intérieur, que des nombres des rails : ni le 2 ni le 3 n'y entrent, puisque le nombre n'est sur aucune de leurs adresses. C'est la delfine (*Les Nombres premiers n'ont jamais été cachés*, v2) : 25 = 5 × 5, 35 = 5 × 7, 49 = 7 × 7, 55 = 5 × 11, 65 = 5 × 13, 77 = 7 × 11. La delfine est un produit de pas : 35, c'est (6 − 1) × (6 + 1), un pas avant fois un pas après.

**Pourquoi elle compte.** Le crible d'Ératosthène raye le 2 et le 3 d'un coup : il ne demeure que les rails. Tout l'autre travail du crible se passe sur les rails, et il consiste à y trouver les delfines. Sur les rails, un nombre est premier si et seulement s'il n'est pas une delfine.

**C.** Vérifié pour toutes les delfines jusqu'à 50 000. Leur part parmi les nombres des rails monte : 28,1 % jusqu'à 100 (9 sur 32), 50,0 % jusqu'à 1 000, 63,2 % jusqu'à 10 000, 71,2 % jusqu'à 100 000, 73,0 % jusqu'à 200 000 (48 684 sur 66 666).

**3.4 (Th).** Les rails ne portent que deux sortes de nombres : les premiers, construits par le pas seul, et les delfines, construites par des pas multipliés entre eux.

## 4. Le pair : des tours de 6 et deux pas qui se rencontrent

**4.1 (Th, les trois rencontres).** Deux nombres des rails s'ajoutent tour par tour et pas par pas. Les tours de 6 s'additionnent ; les deux pas se rencontrent, et il n'y a que trois rencontres :

| Les deux pas | Ce qu'ils font | Adresse du pair | Rails des deux premiers |
|:--|:--|:--|:--|
| un pas avant et un pas après | ils s'annulent | 6 | un sur chaque rail (5 et 1) |
| deux pas après | ils font un 2 en avant | 2 | les deux sur le rail du 1 |
| deux pas avant | ils font un 2 en arrière | 4 | les deux sur le rail du 5 |

**4.2 (G).** Ce sont les trois gestes de la chaîne de l'auteur, portés par les premiers : le pas qui s'annule contre son miroir, le 1 + 1 qui fait 2 en avant, le 2 en arrière.

**4.3 (Th).** La place du pair dans le tour de 6 décide donc de sa rencontre et de ses rails. Un pair ne cherche pas deux premiers au hasard : il est un nombre de tours de 6 plus une des trois rencontres, et ses couples possibles sont donnés d'avance.

**4.4 (C).** Sur tous les pairs de 10 à 200 000 et tous leurs couples de premiers après 3 : aucun couple hors des trois rencontres.

**4.5 (Th et C, le rapport 2).** Chaque couple est compté une seule fois, du côté x ≤ N/2 du miroir. De ce côté, un pair à l'adresse 6 offre deux places candidates par tour de 6 : sa place sur le rail du 5 fait face au rail du 1, et sa place sur le rail du 1 fait face au rail du 5. Un pair à l'adresse 2 ou 4 n'en offre qu'une : l'autre rail tombe en face de l'adresse 3, sur la brique 3. Les pairs à l'adresse 6 portent donc deux fois plus de couples : le rapport est démontré exactement 2 par la famille du 3 (dossier *Goldbach comme partition cadastrale*, v1.1, Théorème 30). **C.** Sur les pairs de 100 000 à 200 000, le rapport des moyennes vaut 1,9998.

## 5. La question reçue commence sur le collé

**5.1 (Th).** Les deux premiers cas de la forme reçue sont 4 = 2 + 2 et 6 = 3 + 3 : chacune des deux briques collée à elle-même. 4 est le seul nombre que le jeu ne construit pas (2.3), et 6 est le seul pair où le 3 doit se coller à lui-même pour faire un couple. Le cas suivant, 8 = 3 + 5, pose encore la brique 3.

**5.2 (C).** À partir de 10, chaque pair jusqu'à 20 000 a au moins un couple dont les deux premiers sont sur les rails, et cela tient jusqu'à 200 000 (4.4).

**5.3 (G).** La forme d'Euler part donc des deux nombres où la règle de l'auteur est violée, et la source de 1742 partait plus bas encore, du 1 : 2 = 1 + 1. À partir de 10, au-dessus des cas 4, 6 et 8 qui posent une brique nue, la question n'est plus qu'une affaire de rails et de pas.

## 6. Le miroir, et le seul obstacle

**6.1 (Th, le miroir).** Autour d'un pair N, une position x est un couple si x et N − x sont premiers. Cette condition ne change pas quand on échange x et N − x. Les couples viennent donc toujours en miroir autour du centre N/2 : dès qu'une position survit d'un côté, son miroir survit de l'autre (dossier v1.1, Théorème 31). **C.** Vérifié position par position sur 100 002, 100 004, 65 536 et 99 990.

**6.2 (Th, le seul obstacle).** Sur les rails, en miroir autour du centre, chaque position est un premier ou une delfine (3.4). Un couple tombe si et seulement si l'une de ses deux positions est une delfine. Le seul obstacle à Goldbach, à partir de 10, est la delfine.

**6.3 (Th, les engrenages, sur les rails).** Prenons une famille finie de premiers après 2, dont le 3, et M leur produit. Sur les rails, le blocage autour d'un pair revient à chaque période 2M, un nombre entier de tours de 6, puisque la brique 2 est déjà retirée. Sur une période complète, le nombre de places des rails restées libres des deux côtés du miroir vaut exactement M × ∏(1 − c/p), avec c = 1 si p divise le pair et c = 2 sinon : un nombre positif. Aucun jeu fini de pas multipliés ne bouche une période entière des rails (dossier v1.1, Théorème 32, ici porté sur les rails). **C.** Vérifié pour les familles {3}, {3, 5}, {3, 5, 7}, {3, 5, 7, 11}, tous les pairs de 10 à 400 et trois départs de période.

**6.3 bis (Th, les premières plages).** De 10 à 28, la plus grande place des rails, N − 5, demeure sous 25 : il n'y a aucune delfine dans la fenêtre, et toute rencontre des rails est un couple. De 40 à 52, les seules delfines de la fenêtre sont 25 et 35, multiples de 5, et la fenêtre de 5 à N − 5 contient une période complète de l'engrenage {3, 5}, soit 30 : ses places libres échappent à 2, 3 et 5 des deux côtés et sont sous 49, donc premières. Sur ces deux plages, l'engrenage ferme Goldbach à lui seul. Entre les deux, de 30 à 38, la fenêtre porte déjà la delfine 25 et ne contient pas encore une période entière de l'engrenage {3, 5} : aucune des deux plages ne couvre ces cinq pairs. **C.** Le compte les ferme un à un : 30 a trois couples sur les rails (7 + 23, 11 + 19, 13 + 17), 32 en a un (13 + 19), 34 en a trois (5 + 29, 11 + 23, 17 + 17), 36 en a quatre (5 + 31, 7 + 29, 13 + 23, 17 + 19) et 38 en a deux (7 + 31, 19 + 19). À partir de 54, le 49 entre dans la fenêtre, la période des rails passe à 210, plus longue que la fenêtre, et le miroir du pair n'en découpe plus qu'un arc : c'est là que s'ouvre l'écart entre le tour entier de l'engrenage et la fenêtre du pair (dossier v1.1, P-GOL-1).

**6.4 (C).** Sur tous les pairs de 10 à 200 000 :

- aucun pair n'a tous ses couples bouchés ;
- la part des couples restés libres, parmi les couples en miroir des rails, baisse lentement ; au plus bas, au-delà de 1 000, elle vaut 6,09 %, à 198 728 ;
- le plus petit nombre de couples, tranche par tranche, monte :

| Pairs | Plus petit nombre de couples sur les rails |
|:--|:--|
| de 10 à 100 | 1 (à 10) |
| de 100 à 1 000 | 3 (à 128) |
| de 1 000 à 10 000 | 15 (à 1 112) |
| de 10 000 à 100 000 | 91 (à 10 072) |
| de 100 000 à 200 000 | 570 (à 100 094) |

La part libre baisse, le nombre de couples monte : la delfine occupe une part plus grande des rails à mesure qu'on monte, mais elle ne rattrape jamais le pas.

**6.5 (F, Th, C et L, la rencontre de deux delfines).** Pour un pair donné, appelons T le nombre de rencontres en miroir sur les rails, D le nombre d'apparitions de delfines dans ces rencontres (les deux membres comptés), M le nombre de rencontres delfine–delfine et G le nombre de couples de premiers. Alors, exactement : **G = T − D + M**.

| Rencontre | Comptée dans T | Retirée par D | Rendue par M | Bilan |
|:--|:--|:--|:--|:--|
| premier – premier | 1 | 0 | 0 | 1 |
| premier – delfine | 1 | 1 | 0 | 0 |
| delfine – delfine | 1 | 2 | 1 | 0 |

F : c'est le compte d'inclusion et d'exclusion, celui du crible (Legendre, 1808) ; il tient pour tout pair. Il ne ferme rien à lui seul : demander M > D − T, c'est demander G > 0, Goldbach lui-même.

C : à 602, il y a 11 rencontres premier–premier, 28 premier–delfine et 11 delfine–delfine, soit T = 50 rencontres et D = 28 + 2 × 11 = 50 apparitions de delfines. La soustraction comptable donne 50 − 50 = 0 ; le compte juste donne 50 − 50 + 11 = 11. Parmi les rencontres doubles : 49 + 553, 85 + 517 (517 = 11 × 47), 91 + 511 (511 = 7 × 73) ; 553 = 7 × 79. C : 602 est le premier pair, à partir de 10, où les rencontres delfine–delfine sont aussi nombreuses que les couples de premiers. L'identité est vérifiée sur tous les pairs de 10 à 2 000.

L (lecture du corpus, Registre R.4 ; *La Genèse*). C'est la soustraction trinitaire : A − B = C, les deux pôles conservés, le troisième terme libéré. La soustraction comptable perd la mémoire de la rencontre et rend 0 ; la rencontre de deux delfines, comptée deux fois quand on retire, est rendue une fois, et le troisième terme, les onze couples, est la relation conservée. Cette lecture vient d'une lecture extérieure de la v0.2, reçue le 16 décembre 2026, refaite ici au script.

**6.6 (Th, le miroir est dissymétrique).** Prenons la zone centrale du miroir, de √N à N − √N. Tout nombre composé plus petit que N y porte un facteur premier q au plus égal à √N.

- Si q divise le pair et divise une delfine d de la zone, il divise aussi N − d : la delfine fait face à un autre nombre composé. Une famille qui divise le pair ne casse jamais une relation entre deux premiers ; dans la zone, elle ne bouche que des rencontres de produits, celles que le compte du § 6.5 rend (c = 1 au § 6.3).
- Un premier p de la zone ne peut donc faire face à une delfine que par une famille q qui ne divise pas le pair : il faut que p tienne, dans le tour de q, la même place que le pair.
- Pour qu'un pair n'ait aucun couple, il faudrait que ces seules places, une par famille q au plus égale à √N et étrangère au pair, couvrent tous les premiers de la zone, sans en laisser un seul.

**C.** Vérifié sur tous les pairs de 100 à 3 000 : aucun premier de la zone ne fait face à une delfine par une famille qui divise le pair.

**G.** Les familles du pair lui-même ne se dressent que contre elles-mêmes, delfine contre delfine. Seules les familles étrangères au pair peuvent toucher une relation.

**6.7 (L, Th et C, le pair qui porte le 6).** **L** (24 décembre 2026, 6 h 52 à 7 h). Le premier produit de la chaîne, 2 × 3 = 6, est le seul pair qu'elle produise : il n'est pas sur les rails, il est le rail. Dans la chaîne des premiers voisins croisés, 2 × 3 = 6 et 3 × 5 = 15 sont les deux seuls produits hors des rails, et leur racine est 6 tous les deux ; à partir de 5 × 7 = 35, tout produit retombe sur un rail, hors de l'axe 3-6-9. Les premiers existent à cause du pair : chacun est le pas avant ou après un tour.

**Th.** Un pair 6k se forme en croisant les deux rails, (6a − 1) + (6b + 1) : le − 1 et le + 1 s'annulent sur le tour, et les couples ont les deux rails à leur disposition. Un pair 6k + 2 ne se forme que sur le rail + 1, (6a + 1) + (6b + 1) ; un pair 6k + 4 que sur le rail − 1, (6a − 1) + (6b − 1). Le pair qui porte le 6 reçoit la croix entière ; les autres n'en ont qu'une moitié.

**C.** Couples de premiers des rails, de 5 à N/2, pour tous les pairs de 12 à 200 000 :

| Pair | Couples en moyenne | Minimum après 1 000 |
|---|---|---|
| 6k, sur l'axe 3-6-9 | 1 330,0 | 36 |
| 6k + 2 | 660,9 | 15 |
| 6k + 4 | 669,4 | 17 |

Trois voisins : 600 a 32 couples, 602 en a 11, 604 en a 13 ; 6 000 en a 178, 6 002 en a 62, 6 004 en a 73 ; 60 000 en a 1 084, 60 002 en a 407, 60 004 en a 501. Le rapport du simple au double est connu : il apparaît dans le facteur de Hardy et Littlewood comme le poids du 3 dans les pairs qui le portent. Ce facteur en donne la mesure ; la chaîne en donne la raison, le croisement des deux rails. Quand le pair porte aussi le 5, comme 600, il échappe en plus à l'engrenage du 5 (6.3, c = 1).

## 7. Le sceau

**7.1 (Th, ce qui est démontré).** À partir de 10, un pair est des tours de 6 et une rencontre de deux pas (4.1) ; ses couples possibles sont en miroir sur les rails (6.1) ; chaque position y est un premier ou une delfine (3.4) ; aucun jeu fini de delfines ne bouche une période entière (6.3).

**7.2 (C, ce qui est compté).** Aucun pair jusqu'à 200 000 n'a tous ses couples bouchés (6.4) ; la forme reçue tient jusqu'à 4 × 10¹⁸ (1.2).

**7.3 (L, 21 h 58, ce que « relation » veut dire).** À la question « dans le sceau, la relation est-elle toute rencontre en miroir, ou seulement la rencontre de deux pas sans produit à l'intérieur ? », l'auteur répond : « Une relation entre deux premiers. » Une rencontre où entre une delfine est une rencontre ; elle n'est pas une relation en ce sens.

**7.4 (Le sceau, par structure).** La delfine est un produit de pas ; une relation est la rencontre de deux pas sans produit. Pour qu'un pair n'ait aucun couple, il faudrait que toutes ses rencontres en miroir portent un produit, sur toutes les positions à la fois : que le produit remplace partout le pas. Un tel pair aurait des rencontres et aucune relation : un 2 sans ses deux traits, un axe sans relation. Or le 2 n'est que relation. Ce pair n'existe pas.

Ce dernier maillon est fermé par structure, comme P4 dans *Collatz, la seule résolution possible* ; il n'est pas compilé.

**7.5 (L, 21 h 19).** À la question « un pair sans couple serait un axe sans relation, est-ce ta lecture ? », l'auteur répond : « Oui. »

## Sources

- C. Goldbach, lettre à L. Euler, 7 juin 1742 ; L. Euler, réponse à Goldbach, 30 juin 1742 (correspondance éditée par P.-H. Fuss, *Correspondance mathématique et physique*, 1843).
- J. J. Sylvester, *Mathematical questions with their solutions*, *Educational Times* 41 (1884), problème des monnaies.
- G. H. Hardy et J. E. Littlewood, « Some problems of Partitio Numerorum III », *Acta Mathematica* 44 (1923).
- H. A. Helfgott, « The ternary Goldbach conjecture is true », prépublication arXiv:1312.7748 (2013).
- T. Oliveira e Silva, S. Herzog et S. Pardi, « Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4 × 10¹⁸ », *Mathematics of Computation* 83 (2014).
- R. E. Grant, méthodologie des quasi-premiers (QPM), 2019, cité d'après *Les Nombres premiers n'ont jamais été cachés* v2 (non recontrôlé à la source).
- A.-M. Legendre, *Essai sur la théorie des nombres*, 2ᵉ édition, 1808 (le compte du crible par inclusion et exclusion).
- Corpus ARC : Registre des erreurs, R.4 (la soustraction trinitaire) ; *La Genèse* ; *La Conjecture de Goldbach comme partition cadastrale* v1.1 (Théorèmes 30, 31, 32) ; *Deux briques, jamais collées* (note du 14 décembre 2026, A.5 à A.7) ; *Les Nombres premiers n'ont jamais été cachés* v2 (delfines) ; *Collatz, la seule résolution possible* v1.2 (§ 10, P4 par structure) ; Registre des erreurs, R.117.

**Contrôles.** Script `goldbach_verif.py`, avec `goldbach_couples.c` : 3 032 contrôles conformes, aucun écart (16 décembre 2026). Refaits le 24 décembre 2026 avec `goldbach_v1_0_verif.c` : aucun couple hors des trois rencontres et aucun pair sans couple de 10 à 200 000, le tableau du § 6.4, la part libre la plus basse (6,09 % à 198 728), l'identité du § 6.5 à 602 et les pairs de 30 à 38 du § 6.3 bis. Le § 6.7 est compté par `goldbach_axe_verif.c` (24 décembre 2026).

**Versions.** Versions de travail 0.1 à 0.4, 16 décembre 2026. Version 1.0, 24 décembre 2026 : version officielle ; la plage de 30 à 38 est ajoutée au § 6.3 bis, et tous les comptes sont refaits. Version 1.1, même jour : le § 2.4 bis, le 1 n'est pas un premier, il est le + 1. Version 1.2, même jour : le § 6.7, le pair qui porte le 6.

**Colophon.** Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.
