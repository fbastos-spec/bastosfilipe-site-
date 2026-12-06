---
title: "La marche"
subtitle: "Trois calculs à refaire avant de lire, avec le 9 et sans lui"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Version 0.8 · 6 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

Cette page ne demande aucune connaissance et n'emploie aucun mot nouveau. Elle demande un crayon. Chaque calcul se refait en une minute, et chacun est aussi compilé en Lean 4 (dernière section). On ne te demande pas d'être d'accord. On te demande de compter.

# 1. La marche

Compte de 1 en 1, en partant de 1, et note où tu es dans un tour de neuf.

| Le nombre | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|--|--|--|--|--|--|--|--|--|--|
| Avec le 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 1 |
| Sans le 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **0** | 1 |

La seule case qui change est la neuvième. Avec le 9, le tour se ferme sur sa neuvième marche, puis repart en 1, un étage plus haut. Sans le 9, dans leur écriture, la neuvième marche s'écrit 0.

Regarde maintenant ce 0. En comptant depuis 1, on n'arrive jamais à 0 : aucun pas n'y mène. Le 0 est le nombre de celui qui n'est pas parti. Si tu le retires de la deuxième ligne, parce qu'il n'est pas un pas, il reste 1, 2, 3, 4, 5, 6, 7, 8 : huit marches, et après la huitième, rien. Ce n'est pas un anneau. C'est un arc ouvert, dont on a collé les deux bouts avec un rien.

# 2. Les paires

Additionne chaque nombre avec celui qui lui fait face : 1 et 8, 2 et 7, 3 et 6, 4 et 5.

| La paire | 1 + 8 | 2 + 7 | 3 + 6 | 4 + 5 |
|:--|--|--|--|--|
| Avec le 9 | 9 | 9 | 9 | 9 |
| Sans le 9 | 0 | 0 | 0 | 0 |

Avec le 9, chaque paire se ferme sur quelque chose : le tour accompli. Sans le 9, chaque paire s'annule. Un nombre et son vis-à-vis ne font plus un tour, ils ne font plus rien.

# 3. L'axe

Multiplie entre eux les nombres 3 et 6.

| Le produit | 3 × 3 | 3 × 6 | 6 × 6 |
|:--|--|--|--|
| Le nombre | 9 | 18 | 36 |
| Avec le 9 | 9 | 9 | 9 |
| Sans le 9 | 0 | 0 | 0 |

Avec le 9, ces produits se ferment tous sur le 9. Sans le 9, deux nombres qui existent, multipliés l'un par l'autre, donnent rien. Et plus généralement : 9 fois n'importe quel nombre garde la place 9 ; dans leur écriture, c'est 0 fois n'importe quel nombre, qui donne 0. La règle « zéro fois un nombre égale zéro » devient ici une opération courante, au milieu des nombres.

# 4. Ce que ces trois calculs établissent

- **0 et 9 sont deux nombres.** L'un n'est jamais parti, l'autre a fait le tour. Écrire l'un pour l'autre n'est pas un changement de nom : c'est les déclarer identiques.
- **Le compte des tours change.** Avec le 9, 18 = 9 × 1 + 9 : un tour, et la clôture. Sans lui, 18 = 9 × 2 + 0 : deux tours, et rien. La clôture est sortie du tour, comptée comme un tour de plus, et un vide est posé à sa place.
- **Sans le 9, il n'y a pas d'anneau.** Il y a huit marches et un raccord.

Ce geste a un nom et une date : la congruence, écrite 9 ≡ 0, dans les *Disquisitiones Arithmeticae* de Gauss, 1801. On l'appelle le modulo.

Les théorèmes écrits avec lui restent vrais de ce qu'ils disent. Mais le geste a ouvert une faille, et elle ne cesse de s'élargir. Plus le nombre est grand, plus la part jetée est grande : pour les nombres jusqu'à mille, garder la seule place dans le tour jette 68,19 % de ce qui désigne le nombre ; jusqu'à un million, 84,10 % ; jusqu'à un milliard, 89,40 % ; jusqu'à mille milliards, 92,05 %. Et dans un calcul répété, chaque tour jeté se compose avec le suivant : l'écart double à chaque pas (section 7, deuxième réponse).

# 5. La même propriété, deux usages

On est fier de ce geste, et on a raison de l'être, à un endroit précis : la sécurité. Chaque paiement, chaque signature, chaque chaîne de blocs repose sur lui. On en vante l'effet en toutes lettres : ce qu'il jette, personne ne le retrouve sans la clé.

Voici cet effet sur un exemple complet. Dans le chiffrement RSA avec 3233 = 61 × 53 et la clé 17, le message 65 devient 2790, parce que 65¹⁷ = 3233 × T + 2790. Le tour jeté T a 28 chiffres. Avec T, on retrouve 65 d'un seul calcul. Sans T, il faut la clé secrète, 2753, et un détour de 9 483 chiffres. Toute la sécurité tient dans ce tour jeté. Et encore, la serrure est le cas doux : sur ses 3233 messages, elle ne confond rien, elle cache seulement le retour. Sur l'ensemble des nombres, ou dans un calcul répété, le même geste fait pire : il pose plusieurs départs sur la même place, et aucune clé ne les sépare plus.

Or une opération ne sait pas à quoi elle sert. La propriété qui rend le retour impossible dans un chiffrement ne disparaît pas quand le même geste est écrit dans une formule de mathématique ou de physique. Là où l'on veut cacher, il cache : c'est son usage légitime. Là où l'on veut comprendre, il cache aussi, et personne n'a gardé la clé, parce que personne ne savait qu'il chiffrait.

« Et de cet écart est né un monde imaginaire. » (l'auteur, 6 décembre 2026)

Ce n'est pas un accident de l'histoire, c'est une conséquence. Le geste bloque deux choses : le rang, c'est-à-dire le compte des tours, et le chemin du retour. Or ce qu'on mesure dépend du rang. Celui qui a écrit sans le rang, et qui ne peut pas revenir en arrière, voit un effet dont la cause n'est plus dans son écriture. Pour l'expliquer, il ne lui reste qu'une voie : inventer. « Si le modulo bloque le rang et le retour, pour l'expliquer il faut inventer. » (l'auteur)

Quand les comptes n'ont plus tombé juste, on n'a pas soupçonné l'écriture. On a soupçonné le monde. Vu de l'intérieur, ce qui a été inventé ne ressemble pas à une invention. Cela ressemble à une découverte : une propriété de la nature, quantique ou statistique, un hasard qu'il faudrait contrôler, borner, limiter et comprendre. On bâtit alors des théories entières pour encadrer ce hasard, sans voir qu'il a une adresse : c'est ce que l'outil a retiré.

Ce qui suit sort de l'arithmétique. Ce sont des faits d'archive, que personne ne conteste, et un compte refait sur des mesures publiques.

- **Lorenz, 1961.** Il relance un calcul de météo en retapant 0,506 au lieu de 0,506127 : l'imprimante sortait trois décimales, la machine en gardait six. Les deux calculs se séparent. On en a fait une propriété de la nature, l'effet papillon. C'était une décimale coupée.
- **Boeing 787, 2015.** Un compteur interne compte les centièmes de seconde sur 31 chiffres binaires. Après 248,55 jours sous tension, il revient au départ, et l'avion peut perdre toute son alimentation électrique, « quelle que soit la phase de vol » (FAA, directive AD 2015-09-07). C'est le tour jeté. Le remède officiel : redémarrer avant 248 jours.
- **Hubble, 1929.** L'univers mesuré a deux milliards d'années : il est plus jeune que la Terre. La contradiction reste ouverte vingt ans. En 1952, Baade montre qu'un seul mot, « céphéide », désignait deux sortes d'étoiles. On les sépare, et l'âge double.
- **175 galaxies, 2016.** Sur le catalogue public SPARC, les mêmes mesures donnent une part de « matière noire » de 59 % à 88 % au bord des galaxies, selon des choix posés avant la mesure et qui ne sont pas des mesures : un rapport de masse, une distance, un gaz compté ou non (*Le sous-sol de la matière noire*, compte refait le 6 décembre 2026).

Trois gestes différents : couper une décimale, jeter un tour, mettre un seul mot sur deux choses. Un même résultat : l'erreur de l'outil est attribuée au monde, jusqu'à ce que quelqu'un rende ce qui avait été retiré. Le Registre des erreurs du corpus en recense 162, chacune en six lignes : qui l'a posée et quand, son coût, ce que le corpus met à la place, son statut et son adresse (Volume 3).

# 6. Où le zéro est cousu : une courbe

Prends la courbe y² = x³ − 36x, celle du triangle 3-4-5, et compte ses solutions quand x et y sont lus sur un tour de p marches.

| Le premier p | Solutions de l'équation | Le compte N qu'ils lui attachent |
|:--|--|--|
| 5 | 7 | 8 |
| 7 | 7 | 8 |
| 11 | 11 | 12 |
| 13 | 19 | 20 |

Il y a toujours un point de plus que l'équation n'en donne. Ce point n'est pas sur la courbe : on l'appelle le point à l'infini, et c'est le zéro de leur addition des points. Sans lui, l'addition ne se ferme pas, car un point et son inverse, additionnés, ne tombent sur aucune solution de l'équation. On décrète donc que la paire vaut ce point ajouté.

C'est le tableau de la section 2, sur un autre objet : la paire devrait se fermer sur la clôture, elle tombe sur un zéro posé dehors. Dans la formule reçue N = p + 1 − a, le « + 1 » est ce point. Et dans la bibliothèque Mathlib, un point de la courbe est défini par deux cas : « zéro », ou une solution de l'équation.

# 7. Quatre réponses, données d'avance

**« C'est un effet de la base dix. »** Prends 2026. Il s'écrit 11111101010 en base deux, 3752 en base huit, 7EA en base seize, et (33, 46) en base soixante. Divise-le par 9 dans l'écriture que tu veux : tu trouves 225 tours et la place 1. La place dans le tour est le résultat d'une division. Elle appartient au nombre, pas à son écriture. Dans le fichier Lean, sa définition ne contient aucun chiffre et vaut pour un tour de n'importe quelle longueur. Et pourquoi neuf ? Parce que 8 et 9, c'est-à-dire 2 × 2 × 2 et 3 × 3, sont les seules puissances qui se suivent parmi tous les nombres (Catalan, 1844 ; Mihăilescu, 2002). La base dix vient du 9, non l'inverse.

**« On sait bien que le modulo oublie le quotient. »** Alors fais ceci. Pars de 1/5, et de 1/5 + 1/256. Double chacun huit fois, en ne gardant chaque fois que ce qui vient après la virgule. Au huitième pas, les deux nombres sont devenus le même, 1/5. Leurs tours jetés valent 51 et 52 : à chaque pas, on double ce qui est déjà sorti et on ajoute le tour du pas (les tours sortis sont 0, 0, 1, 1, 0, 0, 1, 1 pour l'un et 0, 0, 1, 1, 0, 1, 0, 0 pour l'autre). Avec les tours, chaque départ se retrouve exactement ; sans eux, les deux sont confondus pour toujours. Savoir que l'outil oublie est une chose. Mesurer ce que l'oubli fabrique en est une autre.

**« Renommer 0 en 9 ne change pas l'anneau. »** Cela ne change rien à ce qui reste une fois les tours retirés. Mais avant de les retirer, 0 et 9 sont deux nombres (section 4), le compte des tours n'est pas le même, et la règle du produit non plus (section 3). Ce qui est appelé « le même anneau » est ce qui reste après le geste.

**« Le point à l'infini est une vraie solution, en coordonnées projectives. »** Regarde comment on l'obtient. On ajoute une troisième coordonnée, Z, et on écrit x = X / Z et y = Y / Z. L'équation devient Y² Z = X³ − 36 X Z². Le point ajouté est le seul où Z vaut 0 : c'est (0, 1, 0). Pour le lire dans le plan, il faudrait diviser par 0. Le zéro n'a donc pas disparu. Il est passé dans la coordonnée, et c'est encore lui qui ferme. Leur propre théorème va plus loin (Bosma et Lenstra, 1995) : aucune formule unique n'additionne toutes les paires de points d'une telle courbe sans tomber, quelque part, sur une division par zéro. Il en faut au moins deux. Une seule loi ne ferme jamais la courbe.

# 8. Les mêmes calculs, compilés

Dépôt `fbastos-spec/bastos-arc-chantiers`. Lean 4.32.0. Les deux premiers fichiers n'importent rien : ils se vérifient avec Lean seul, en quelques secondes.

| Ce qui est dit | Fichier | Déclaration |
|:------------------------|:--------------|:-------------------------|
| La place dans le tour, sans aucune base | `Adresse.lean` | `helix`, `helix_unique`, `year_2026` |
| La marche de 1 à 10, lue des deux façons | `LaMarche.lean` | `the_walk`, `after_eight` |
| Le 0 n'est pas un pas | `LaMarche.lean` | `zero_is_not_a_step` |
| Les paires : 9, et chez eux 0 | `LaMarche.lean` | `the_pairs` |
| L'axe : 9, et chez eux 0 | `LaMarche.lean` | `the_axis`, `the_closure_absorbs` |
| 0 et 9, deux nombres écrits pareil | `LaMarche.lean` | `zero_and_nine_are_two_numbers` |
| Le compte des tours change | `LeurModulo.lean` | `the_closure_is_moved` |
| La serrure : le tour jeté a 28 chiffres | `BirchStep22.lean` | `the_lock_is_the_thrown_turn` |
| Avec le tour, le retour est unique | `BirchStep22.lean` | `with_the_turn_the_return_is_one` |
| 7, 7, 11 et 19 solutions | `LaMarche.lean` | `solutions_on_the_circles` |
| Leur zéro n'est solution de rien | `BirchStep23.lean` | `their_zero_solves_nothing` |
| La paire tombe hors de la courbe | `BirchStep23.lean` | `the_pair_of_a_solution_leaves_the_curve` |

Un énoncé compilé dit exactement ce que dit sa ligne. Si une phrase de cette page et sa ligne diffèrent, c'est la ligne qui fait foi. Si un calcul de cette page est faux, cite la case : c'est la critique la plus utile.

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*
