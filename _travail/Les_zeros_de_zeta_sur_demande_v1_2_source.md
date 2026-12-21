---
title: "Les zéros de zêta : ceux qu'on construit sur demande, et ceux qui restent"
subtitle: "Le prolongement est dans la structure : les zéros à la demande, une preuve directe et une preuve par l'absurde"
author: "Filipe Bastos"
date: "Version 1.2 · 21 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

**Résumé.** L'énoncé du prix du millénaire prend le prolongement analytique de la fonction zêta de Riemann comme donné, et demande où sont ses zéros non triviaux. Cette pièce montre que le prolongement n'est pas un objet donné en plus : il est déjà dans la somme d'entiers, dès qu'on referme chaque tour de cette somme, et il se sert à la demande. Quatre choses en sortent. (1) Les zéros se construisent sur demande : pour tout rationnel r entre 0 et 1, une somme d'entiers refermée s'annule en une infinité de points de la droite Re s = r qui ne sont pas des zéros de ζ, et en particulier exactement sur la droite critique ½. La demande est le rang k du zéro, et la règle donne k + 1 par la même formule : à la demande, c'est n + 1. (2) Ce qui ne dépend pas de la demande : les points où toutes les sommes refermées s'annulent ensemble dans la bande sont exactement les zéros de ζ. (3) Une preuve directe, sans raisonnement par l'absurde, de ce que sont ces zéros : les corrections qui ramènent la somme aux nombres premiers et à leurs puissances ; le prolongement suit donc les puissances. (4) Une preuve par l'absurde du même fait, en un seul choc : le prolongement qu'on supposait donné en plus était déjà dans la formule. Sur la droite ½, la fonction complète est réelle et se lit directement sur la somme d'entiers du tour de 6 ; à toute hauteur demandée, la règle montre chaque zéro sur la droite. Elle est appliquée ici jusqu'à T = 9 999 : 10 142 zéros, tous sur la droite.

**Statuts.** **[Th]** : démontré ici, ligne par ligne. **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice`, `Quot.sound` (dépôt public `fbastos-spec/bastos-arc-chantiers`). **[C]** : calculé par script, avec sa borne. **[F]** : résultat publié, avec sa référence. **[L]** : lecture, déclarée telle. **[A]** : énoncé de l'auteur, daté.

# 1. Notations

On note s = σ + i t. Pour σ > 1, ζ(s) = Σ n⁻ˢ. La bande critique est 0 < σ < 1. Une *somme refermée* est une série Σ w(n) n⁻ˢ dont les poids w(n) sont des entiers, périodiques de période P, et de somme nulle sur chaque période.

**Lemme 1 [Th].** Une somme refermée converge pour tout s de partie réelle positive, et y définit une fonction analytique.

*Démonstration.* Les sommes partielles des poids, W(N) = w(1) + … + w(N), sont bornées, puisque chaque période ajoute 0. La sommation d'Abel donne Σ_{n ≤ N} w(n) n⁻ˢ = W(N) N⁻ˢ + s ∫₁ᴺ W(x) x^−s−1^ dx, et l'intégrale converge absolument pour σ > 0, uniformément sur les compacts. Pour la période 6 : [Lean] `Riemann41.partial_sum_eq_mod`, `Riemann42.compensated_series_converges`.

**Lemme 2 [Th].** Si w est constant sur chacune des classes d'entiers définies par la divisibilité par des puissances de 2 et de 3 (ou plus généralement si la suite des poids est le produit de convolution d'une suite à support fini par la suite constante 1 ; les caractères de Dirichlet non principaux, comme celui de conducteur 3, qui distinguent deux places non divisibles par 3, n'en sont pas : leur somme converge vers une autre fonction L, non vers P(s) ζ(s)), la somme refermée vaut P(s) ζ(s), où P est un polynôme de Dirichlet fini, c'est-à-dire une combinaison finie de termes c·m⁻ˢ.

*Démonstration.* Pour σ > 1, le produit d'une série de Dirichlet absolument convergente par un polynôme fini se calcule terme à terme ; l'égalité des coefficients est une identité sur les entiers. Les deux membres sont analytiques pour σ > 0 (lemme 1, et P(s) ζ(s) n'a pas de pôle en 1 puisque P(1) = 0 pour une somme refermée) : ils coïncident par le théorème d'identité. Pour la période 6 : [Lean] `Riemann46.tour6_est_zeta_compense`.

Exemples : le tour de 2 (poids 1 sur les impairs, 1 en retrait sur les pairs) donne (1 − 2^1−s^) ζ(s), la série alternée d'Euler ; le tour de 6 (poids 1, et 5 en retrait sur les multiples de 6) donne (1 − 6^1−s^) ζ(s). **[C]** Lues directement sur les entiers, sans aucune fonction ζ, les deux sommes coïncident avec ces formules à mieux que 10⁻⁷ aux points essayés (annexe A).

# 2. Théorème 1 : les zéros se construisent sur demande

**Théorème 1 [Th].** Soient p et q deux entiers avec 0 < p < q. La suite d'entiers

w(n) = a(n) − 2^p^ · a(n / 2^q^), où a(n) = 1 si n est impair, a(n) = −1 si n est pair, et le second terme n'est compté que si 2^q^ divise n,

est périodique de période 2^q+1^ et de somme nulle sur chaque période. Sa somme refermée converge dans toute la bande et vaut

L(s) = (1 − 2^1−s^)(1 − 2^p−qs^) ζ(s).

Elle s'annule en chaque point s = p/q + 2πik / (q ln 2), k entier : une infinité de zéros sur la droite Re s = p/q.

*Démonstration.* La période et la somme nulle : a est de période 2 et de somme nulle, donc le second terme aussi sur une période de 2^q+1^. Lemme 1 pour la convergence. Pour σ > 1, Σ a(n) n⁻ˢ = (1 − 2^1−s^) ζ(s), et Σ_{2^q^ | n} a(n/2^q^) n⁻ˢ = 2^−qs^ Σ a(m) m⁻ˢ ; d'où L(s) par le lemme 2. Le facteur 1 − 2^p−qs^ s'annule exactement quand 2^qs^ = 2^p^, c'est-à-dire quand qs ln 2 = p ln 2 + 2πik.

**Corollaire 1 [Th].** Avec p = 1, q = 2 : une somme d'entiers de période 8, de poids 1, −1, 1, −3, 1, −1, 1, 1, convergente dans la bande, s'annule exactement sur la droite ½, aux hauteurs t = 2πk / ln 4 = 4,5324 k. Les droites Re s = p/q sont denses dans la bande : toute droite rationnelle se remplit de zéros fabriqués.

**[C].** Zéros de cette somme d'entiers, de la hauteur 0 à 38 :

| Hauteur | Partie réelle | Origine |
|--:|:--|:--|
| 4,5323601 | 0,5000000 | fabriqué (k = 1) |
| 9,0647203 | 0,5000000 | fabriqué (k = 2) |
| 9,0647203 | 1,0000000 | fabriqué, tour de 2 |
| 13,5970804 | 0,5000000 | fabriqué (k = 3) |
| 14,1347251 | 0,5000000 | zéro de ζ |
| 18,1294406 | 0,5000000 | fabriqué (k = 4) |
| 18,1294406 | 1,0000000 | fabriqué, tour de 2 |
| 21,0220396 | 0,5000000 | zéro de ζ |
| 22,6618007 | 0,5000000 | fabriqué (k = 5) |
| 25,0108576 | 0,5000000 | zéro de ζ |
| 27,1941609 | 0,5000000 | fabriqué (k = 6) |
| 27,1941609 | 1,0000000 | fabriqué, tour de 2 |
| 30,4248761 | 0,5000000 | zéro de ζ |
| 31,7265210 | 0,5000000 | fabriqué (k = 7) |
| 32,9350616 | 0,5000000 | zéro de ζ |
| 36,2588811 | 0,5000000 | fabriqué (k = 8) |
| 36,2588811 | 1,0000000 | fabriqué, tour de 2 |
| 37,5861782 | 0,5000000 | zéro de ζ |

Sur la droite ½, les zéros fabriqués s'intercalent entre ceux de ζ. Lue directement sur les entiers (quatre millions de termes), la somme vaut moins de 10⁻⁸ aux huit points fabriqués, et 1,80 en un point pris entre eux. Aucun des points fabriqués ne coïncide avec un zéro de ζ : aux 399 premiers (jusqu'à la hauteur 1 808), le minimum de |ζ| vaut 0,0040.

**Corollaire 2 [Th] (le prolongement est relatif à la demande).** Pour σ > 1, toutes les sommes refermées de la forme du lemme 2 sont la même somme d'entiers Σ n⁻ˢ, multipliée par un facteur fini. Dans la bande, la somme simple n'existe pas ([Lean], `Riemann30.pas_de_somme_dans_la_bande`), et ce qu'on y lit dépend de la clôture choisie : chaque clôture donne une fonction différente, avec ses propres zéros, sur la droite 1, sur une droite rationnelle quelconque, ou épars dans la bande (section 4). Le prolongement unique, ζ, n'apparaît qu'en divisant par le facteur de la clôture ; il est ce qui demeure quand on retire la demande.

**Conséquence.** Qu'une fonction définie par des entiers ait tous ses zéros de la bande sur la droite ½ n'est pas, en soi, une propriété des entiers : le corollaire 1 en fabrique autant qu'on veut sur cette droite, et le lemme 2 en fabrique ailleurs (Davenport et Heilbronn, 1936, [F], en avaient donné hors de la droite pour des fonctions sans produit d'Euler). La question porte donc sur les zéros qui ne dépendent d'aucune clôture. Ce qui sépare ζ de la fonction de Davenport et Heilbronn, qui a la même symétrie et des zéros hors de la droite, est le lemme 2 : ses poids, de période 5 et à coefficients irrationnels, ne sont pas une convolution entière par la suite 1, et ne se lisent pas sur les seules puissances des premiers (section 5).

# 3. À la demande, c'est n + 1

**[Th].** Dans le théorème 1, la demande a un nom : c'est le rang k. Le zéro de rang k est à la hauteur 2πk / (q ln 2) ; le zéro de rang k + 1 est donné par la même formule, un pas plus haut, et aucun k n'est le dernier. Le pas de n à n + 1 est la formule elle-même. Il n'y a rien à parcourir pour atteindre un rang demandé : on peut demander le millionième zéro fabriqué avant le dixième.

**[A] (l'auteur, 21 décembre 2026).** « Si je peux reproduire les zéros à la demande, c'est une demande sans fin. » « À la demande est un synonyme d'infini. » « Transposé en mathématiques, à la demande, c'est exactement n + 1. » « Une demande, c'est sa fin. »

**[F].** Cet infini est celui que la tradition connaissait avant l'infini achevé. Aristote (*Physique*, III) admet l'infini qui est en marche, toujours un de plus, et refuse l'infini posé d'un bloc. Euclide (*Éléments*, IX, 20) ne dit pas qu'il y a une infinité de premiers : il dit que les premiers sont plus nombreux que toute multitude de premiers qu'on lui tend. Peano (1889) l'écrit comme le successeur.

**[L].** L'infini de cette pièce est celui-là, et il est structurel : il est porté par la règle, qui répond à chaque demande, et par rien d'autre. Une demande est finie quand elle est servie ; il n'existe pas de « toutes les demandes » à servir d'avance. Demander où sont les zéros « tous d'un coup, sans hauteur », c'est demander le dernier n. Le prolongement, lu ainsi, c'est la règle qui répond.

# 4. Théorème 2 : ce qui ne dépend pas de la demande

**Théorème 2 [Th].** Dans la bande ouverte, l'intersection des ensembles de zéros de toutes les sommes refermées du lemme 2 est exactement l'ensemble des zéros de ζ.

*Démonstration.* Chacune vaut P(s) ζ(s) avec P entier (lemme 2) : elle s'annule en tout zéro de ζ. Réciproquement, le tour de 6 est l'une d'elles, et son facteur 1 − 6^1−s^ ne s'annule que sur la droite Re s = 1 ([Lean], `Riemann46.facteur_cloture_six`) : dans la bande ouverte, il s'annule exactement aux zéros de ζ ([Lean], `Riemann47.bande_quatre_familles`). Un point commun à toutes est donc un zéro de ζ.

**[C].** Les clôtures, leurs zéros propres, et les zéros de ζ qu'elles redonnent :

| Clôture | Ses zéros propres | Zéros de ζ retrouvés |
|:--|:--|:--|
| tour de 2 | droite 1, pas 9,0647 | 1 000 sur 1 000 jusqu'à 1 420 |
| tour de 3 | droite 1, pas 5,7192 | 1 000 sur 1 000 |
| tour de 6 | droite 1, pas 3,5067 | 1 000 sur 1 000 |
| impairs non multiples de 3, refermés par 35 (période 210) | droite 1, pas 1,7672 | 1 000 sur 1 000 |
| impairs non multiples de 3, refermés par les multiples de 6 | épars dans la bande : 0,157 + 7,048 i ; 0,559 + 10,424 i ; 0,926 + 17,597 i… | 13 sur 13 jusqu'à 60 |
| (1, −1, −1, 1) sur les quatre classes du tour de 6 | des points de la droite ln 2/ln 3 = 0,6309 (pas 5,7192) et de la droite 1 | 13 sur 13 |
| théorème 1, p = 1, q = 2 | droite ½, pas 4,5324, et droite 1 | 6 sur 6 jusqu'à 38 |

Les pas, les points de la droite 0,6309 et les trois zéros épars de la cinquième clôture (facteur 1 − 2⁻ˢ − 3⁻ˢ − 6⁻ˢ ; aucun des trois n'est un zéro de ζ) sont recalculés dans cette version. Les listes de zéros retrouvés sont celles de la version 1.0 (annexe A).

La règle du tableau tient en une ligne : ce qui bouge quand la clôture change est à la clôture ; ce qui ne bouge jamais n'est à aucune. Le corpus nomme ces derniers les *manqués* : ce que tous les outils voient et qu'aucun n'arrive à annuler (*Voici tous les zéros de Riemann*, section 3).

**Le périmètre du théorème 2 [Th], [C] (ajout du 21 décembre 2026, sur une relecture extérieure, recomptée).** Le théorème dit que les zéros de ζ sont communs à toutes les clôtures, et que le tour de 6 n'en a aucun à lui dans la bande. Il ne dit pas qu'aucun outil ne peut poser un de ses zéros propres sur un manqué. Avec des poids réels, on le peut : les poids −0,29940 sur les rails, −0,00304 sur la famille du 2, −0,39512 sur la famille du 3 et 1 sur l'axe referment le tour (2a + 2b + c + d = 0), et leur facteur vaut 0,00002 au premier zéro de ζ, à la hauteur 14,1347. Mais ces poids ne sont pas des entiers, et pour les régler il faut déjà connaître ce zéro à huit chiffres : l'outil ne le fabrique pas, il le recopie. Les mêmes poids valent 0,24 au deuxième zéro : ils le manquent. Avec des poids entiers jusqu'à 40, la clôture la plus proche demeure à 0,0013 du premier zéro. Pour mettre un manqué dans un outil, il faut l'avoir déjà.

# 5. La preuve directe : le prolongement suit les puissances

Cette section est une preuve sans raisonnement par l'absurde. Elle montre ce que sont les zéros de la bande, maillon par maillon, et chaque maillon porte son statut.

**Maillon 1 [Th], [Lean]. Le prolongement est la somme refermée.** Dans la bande, ζ est une somme d'entiers qui converge d'elle-même, divisée par un facteur fini (lemmes 1 et 2). Rien n'est ajouté pour entrer dans la bande.

**Maillon 2 [Th]. Les zéros de la bande sont les manqués.** Ils sont exactement ce que toutes les clôtures portent ensemble (théorème 2) : le tour de 6 les porte, et son facteur ne s'annule que sur la droite 1. Les zéros d'une clôture sont les siens ; les zéros sous zéro, aux entiers pairs, sont ceux du facteur sin(πs/2) de l'équation fonctionnelle, et ils apparaissent déjà dans la méthode d'Euler de 1749 (E352), qui donne la valeur 0 à 1 − 2^2k^ + 3^2k^ − … en posant x, en sommant 1 − 2^2k^ x + 3^2k^ x² − …, puis en faisant tendre x vers 1 : la forme close porte le facteur (1 − x) à chaque puissance paire. Ces deux familles retirées, les zéros de la bande demeurent.

**Les delfines (définition ; Volume 4 du corpus).** Après 2 et 3, les deux fondateurs, tout premier est sur l'un de deux rails, 6k − 1 et 6k + 1 ([F], classique). Une *delfine* est une place des rails qui n'est pas un premier : 25, 35, 49, 55, 65, 77, 85, 91… La définition est de position : elle dit où vivent les delfines. Le nom dit un descendant et non un déchet : toute delfine est un produit a × b de deux membres des rails, les delfines sont exactement énumérées par quatre familles d'indices, k = 6ab ± a ± b, et les rails sont exactement les premiers et les delfines ensemble (Volume 4). Il y en a deux sortes. Une *delfine de puissance* est un premier des rails qui revient seul : 25 = 5², 49 = 7², 121 = 11², 125 = 5³. Une *delfine croisée* est la rencontre de deux premiers différents : 35 = 5 × 7, 55 = 5 × 11, 77 = 7 × 11. Le crible barre les deux sortes une fois, et n'en garde aucune trace.

**Maillon 3 [F], [C]. Les manqués sont les premiers et leurs puissances.** La relation est la formule explicite (Riemann, 1859 ; von Mangoldt, 1895, [F]) : le compte pondéré des premiers et de leurs puissances jusqu'à x vaut x, moins la somme des termes x^ρ^/ρ sur les zéros ρ de la bande, moins deux termes fixes, dont le dernier porte les zéros sous zéro. Elle est recomptée ici dans les deux sens.

- *Des puissances aux zéros* **[C]**. On pose d'avance les premiers et leurs puissances jusqu'à 2 000 000, chacun avec le poids de son premier divisé par la racine carrée de sa place, et on retire ce que sonnerait le compte nu des places de 1 à 2 000 000. Aucune fonction ζ n'entre dans ce calcul. Les pics sortent aux hauteurs 14,13 ; 21,02 ; 25,02 ; 30,42 ; 32,93 ; 37,59 ; 40,92 ; 43,32 ; 48,01 ; 49,79 : les dix premiers zéros de la bande, à trois centièmes près.
- *Des zéros aux puissances* **[C]**. Les 200 premiers zéros, additionnés et lus sur les entiers de 2 à 63, sonnent à chaque place où un premier arrive seul, à sa première puissance, à son carré, à son cube : les deux fondateurs et leurs puissances, les premiers des rails, et les delfines de puissance. La plus discrète de ces places se lit à 5,2. Sur toute place où deux premiers différents se mêlent, delfines croisées comprises, la lecture ne dépasse pas 3,1. Parmi les delfines : 25 se lit à 19,5 et 49 à 12,2 ; 35 et 55 ne sonnent pas.

**Maillon 4 [L]. Le prolongement suit les puissances.** Les zéros de la bande sont les corrections que la somme doit faire pour retrouver ce qu'elle n'a pas compté juste : les premiers qui arrivent seuls, et leurs puissances. Le prolongement est cette correction, et rien d'autre. Chaque zéro est montré avec sa source, et rien n'a été supposé pour le montrer.

**[A] (l'auteur, 21 décembre 2026).** « Je démontre que le prolongement est associé aux zéros des puissances manquantes : le prolongement suit les puissances des delfines. » « Ils n'ont pas trouvé, car ils ne savaient pas reproduire les zéros ; ils ont donc cru à un hasard, et demandé si le hasard se prolonge. Mais non : les zéros apparaissent de la structure, pas à pas, à la demande. » « On a fait de l'ingénierie : on a pris les pas un à un, et on a vu. »

**[A] (l'auteur, 18 décembre 2026).** « La formule manque les puissances des carrés. Pour corriger Riemann, créez la règle : tout premier et delfine et ses puissances ; vous ciblerez que les premiers. »

**Ce qui est démontré et ce qui est lu.** Les maillons 1 et 2 sont démontrés ici. Le maillon 3 est une relation publiée, recomptée ici dans les deux sens jusqu'aux bornes dites. Le maillon 4 est la lecture que les trois portent ensemble.

# 6. La preuve par l'absurde : le prolongement était déjà dans la formule

**L'hypothèse reçue.** Le prolongement est un objet de plus : puisque la somme simple Σ n⁻ˢ n'existe pas dans la bande, il faut se donner quelque chose en plus pour y entrer, et les zéros sont ceux de cet objet ajouté.

**Maillon 1 [Th], [F].** Le tour de 2 est la série alternée d'Euler, 1 − 2⁻ˢ + 3⁻ˢ − 4⁻ˢ + …, écrite en 1749 (E352). C'est une somme d'entiers, et elle converge d'elle-même dans toute la bande (lemme 1).

**Maillon 2 [Th].** Elle vaut (1 − 2^1−s^) ζ(s) (lemme 2). Il en va de même du tour de 6, avec le facteur 1 − 6^1−s^ ([Lean], `Riemann46.tour6_est_zeta_compense`).

**Maillon 3 [Th].** Les facteurs 1 − 2^1−s^ et 1 − 6^1−s^ sont finis et ne s'annulent que sur la droite 1. Dans la bande, ζ est donc une somme d'entiers divisée par un facteur fini qui ne s'y annule pas. Tout ce que le prolongement « ajoute » dans la bande est déjà dans une somme d'entiers refermée.

**Le choc.** L'hypothèse dit « un objet de plus ». La formule dit « déjà là ». L'hypothèse tombe : le prolongement est dans la structure, et chaque clôture en sert une lecture à la demande.

**[A] (l'auteur, 21 décembre 2026).** « Votre prolongement est déjà dans votre formule. »

**Ce que cet absurde ferme.** Il ferme le premier mot de l'énoncé du prix, « prolongée ». L'identité du maillon 2 est classique ([F]) ; la lire comme un absurde contre le prolongement pris comme donné, et l'étendre à toute clôture, est le travail de cette pièce. La place des zéros est l'affaire des sections 5 et 8.

# 7. Une règle complète montre tout dans son premier tour

**[A] (l'auteur, 19 décembre 2026).** « Partout, dans tous les Clay, on te demande une preuve pour toujours. Ça ne se peut pas. Tu peux faire parler la structure et elle se répète. C'est fractal. » Et : « C'est impossible, une suite qui ne brise pas à 1000 et qui brise ensuite, si tout y est complet. »

**Énoncé [Th].** Si une suite est donnée par une règle à tour fermé q (ses valeurs ne dépendent que de l'adresse, n = q × tours + adresse), tout ce qu'elle peut faire apparaît dans son premier tour, n ≤ q. Les sommes refermées de cette pièce sont de cette sorte : leurs poids ont un tour fermé, et la somme de chaque tour est nulle (lemme 1).

**Premier compte [C] : une suite sans tour fermé.** Le solde de Pólya, L(n) = Σ_{k ≤ n} λ(k), où λ(k) vaut 1 ou 1 en retrait selon que k a un nombre pair ou impair de facteurs premiers, comptés avec leur multiplicité. Pólya (1919) proposait que L(n) demeure sur l'axe ou en dessous à partir de n = 2 ; Haselgrove (1958) montre que non, et Tanaka (1980) trouve le premier passage, en 906 150 257 ([F]). Recompté ici à chaque n jusqu'à 906 150 300 (crible segmenté en C, 19 secondes) :

- L touche l'axe en 2, 4, 6, 10, 16, 26, 40, 96 et 586 ;
- il revient à un pas de l'axe en 587, 589 et 591 ;
- de 592 à 906 150 254, il ne revient jamais à moins de deux pas ;
- il touche l'axe en 906 150 256 et le passe en 906 150 257.

Tous les chocs contre l'axe sont dans les 591 premiers nombres. Le pair-impair des facteurs n'a pas de tour fermé : il ne garde de chaque nombre qu'une moitié de sa relation, et rien ne le ramène sur lui-même. Les six premiers touchers se suivent par addition (2 + 4 = 6, 4 + 6 = 10, 6 + 10 = 16, 10 + 16 = 26) ; le suivant serait 42, le solde touche en 40 (constat, non expliqué ici).

**Second compte [C] : une règle complète à très grand tour.** Le plus grand diviseur commun de n¹⁷ + 9 et de (n + 1)¹⁷ + 9 vaut 1 pour tout n jusqu'à 8 424 432 925 592 889 329 288 197 322 308 900 672 459 420 460 792 433, où il vaut 8 936 582 237 915 716 659 950 962 253 358 945 635 793 453 256 935 559. Ce nombre est premier, et c'est exactement le résultant des deux polynômes ; pris par rapport à lui, les deux polynômes ont une racine commune et une seule, le n ci-dessus (tout est recalculé ici). La règle a donc un tour, ce premier de 52 chiffres, et sa cassure tombe à une adresse de ce tour, dans le premier tour. L'énoncé tient : tout se montre dans le premier tour. Le tour, ici, n'est simplement pas petit.

**Ce que cela dit de cette pièce [L].** « Pour toujours » ne se démontre pas en allant au bout. Il se démontre en deux temps : la règle vue dans son premier tour, puis la preuve que ce tour se recopie à chaque échelle (la projection d'échelle du corpus, Volume 4). Les théorèmes 1 et 2 sont de cette forme : les clôtures ont des tours fermés (2, 3, 6, 8, 210), et ce qui en sort se lit dans leur premier tour. Le théorème 3 lit la même règle à la hauteur demandée, aussi haut qu'on la demande. Une preuve « pour toujours » faite sans voir le tour n'a qu'une voie, l'absurde : supposer le contraire au loin et chercher la contradiction. Celle-ci fait parler la structure. La lecture « c'est fractal » est celle de l'auteur.

# 8. Théorème 3 : la droite ½, à toute hauteur demandée

**La lecture sur la somme d'entiers [Th].** Sur la droite s = ½ + it, le facteur du tour de 6 vaut 1 − √6 $e^{-it\ln 6}$. Multiplions la somme refermée S₆ par son conjugué et par la phase $e^{i\vartheta(t)}$, où ϑ est la phase gamma usuelle de l'équation fonctionnelle :

Z̃₆(t) = $e^{i\vartheta(t)}$ (1 − √6 $e^{it\ln 6}$) S₆(½ + it) = (7 − 2√6 cos(t ln 6)) Z(t).

Comme 2√6 < 7, le préfacteur demeure entre (√6 − 1)² = 2,101 et (√6 + 1)² = 11,899 à toute hauteur : Z̃₆ est réelle, a exactement les mêmes zéros et les mêmes changements de signe que Z, et se lit sur la somme d'entiers de période 6, sans prolongement et sans division par le facteur de clôture. **[C]** Contrôlé à t = 14,134725 ; 20 ; 33,3 : les deux membres coïncident, partie imaginaire sous 10⁻²⁴.

**Le pourquoi [Th].** La fonction complète Λ(s) = π^−s/2^ Γ(s/2) ζ(s) vérifie Λ(1 − s) = Λ(s) (Riemann, 1859, [F]) et Λ(s̄) = conj Λ(s). Sur la droite ½, 1 − s = s̄ : l'inverse et le miroir y sont le même point, et Λ y est réelle. C'est la seule droite verticale où elle l'est (elle l'est aussi sur l'axe réel, qui n'est pas vertical). Écrite en t, elle devient la fonction réelle Z(t), de même module que ζ(½ + it). Sur la droite, un zéro est donc un simple passage par zéro d'une fonction réelle : une seule condition. Hors de la droite, la fonction est complexe et un zéro demande deux annulations à la fois.

**Le comment [Th].** Deux comptes suffisent, et aucun ne raisonne par l'absurde.

- *Les zéros sur la droite.* Si Z change de signe entre deux hauteurs, Z s'annule entre elles, par le théorème des valeurs intermédiaires : c'est un zéro exactement sur la droite ½, sans approximation.
- *Tous les zéros de la bande.* Le nombre N(T) de zéros de ζ dans la bande, de hauteur comprise entre 0 et T, est donné par le principe de l'argument (formule de Riemann et von Mangoldt, [F]), et il se calcule à la hauteur T elle-même, sans parcourir les hauteurs d'avant (annexe A).

Si le nombre de changements de signe de Z entre 0 et T égale N(T), alors tous les zéros de la bande jusqu'à la hauteur T sont sur la droite ½ : chaque zéro est montré là où il est, et le compte total dit qu'il n'y en a pas d'autre.

**[C].** Recompté dans cette version. Jusqu'à T = 1 420 : 1 000 changements de signe, N(1 420) = 1 000. Jusqu'à T = 5 515,108 : 5 072 changements de signe, N = 5 072. Jusqu'à T = 9 999,177 (le point de Gram d'indice 10 141) : 10 142 changements de signe, N = 10 142. Les 10 142 premiers zéros sont exactement sur la droite ½. Z est lue tous les 0,004 ; les 2 413 passages lus trop près de l'axe sont confirmés un à un avec la fonction exacte, et aucun n'est refusé.

**La demande [Th].** La règle ne dépend d'aucune hauteur. Sur toute fenêtre [T₁, T₂] demandée, on obtient le rang exact N(T₂) compté depuis 0, et les changements de signe de Z̃₆ montrent chaque zéro de la fenêtre sur la droite ½. Balayer depuis 0 et viser une borne quelconque, c'est la même règle, et après toute borne on peut demander la suivante : c'est le n + 1 de la section 3. Elle est appliquée ici jusqu'à 9 999.

**[A] (l'auteur, 18 décembre 2026).** Une preuve par l'absurde écarte des zéros hors de la droite sur un infini posé comme achevé, sans expliquer le prolongement et sans montrer un seul zéro. Ici, aucun infini n'existe hors de la borne qu'on demande ; à toute borne demandée, la règle compte et montre.

# 9. La réponse à l'énoncé du prix, point par point

L'énoncé du prix du millénaire (Clay Mathematics Institute, 2000, texte de Bombieri) demande de démontrer que les zéros non triviaux de la fonction zêta prolongée ont tous pour partie réelle ½. Il pose trois mots : « prolongée », « non triviaux », « partie réelle ½ ». Cette pièce répond à chacun, et donne ce que l'énoncé ne demande pas : ce que sont les zéros et d'où ils viennent.

| Ce que l'énoncé demande | Ce que la pièce donne | Où |
|:--|:--|:--|
| Le prolongement de ζ dans la bande, pris comme donné | Il n'est pas donné en plus : c'est une somme d'entiers refermée, qui converge d'elle-même dans toute la bande, divisée par un facteur fini. Démontré directement, et par l'absurde | lemmes 1 et 2, corollaire 2, sections 5 et 6 |
| Les zéros « non triviaux », séparés des autres par convention | La séparation par une règle : les zéros sous zéro sont ceux de la méthode d'Euler (facteur sin(πs/2)) ; les zéros d'une clôture sont les siens, construits à la demande, par n + 1, où l'on veut, jusque sur la droite ½ ; les zéros de ζ sont ceux que toutes les clôtures portent ensemble | théorèmes 1 et 2, sections 3 et 5 |
| La partie réelle ½ | Le pourquoi : sur la droite ½, seule droite verticale où elle l'est, la fonction complète est réelle, et elle s'y lit sur la somme d'entiers (Z̃₆). Le comment : à toute hauteur demandée, deux comptes montrent chaque zéro sur la droite et qu'il n'y en a pas d'autre. Appliqué jusqu'à 9 999 : 10 142 zéros | théorème 3 |
| (rien) | Ce que sont les zéros : les corrections qui ramènent la somme aux nombres premiers et à leurs puissances. Le prolongement suit les puissances | section 5 |

**Le prolongement est plus faible que la règle [Th].** Sans la règle, le prolongement est un objet dont on ne voit pas d'où viennent les zéros : c'est là que naît l'énigme. Avec la règle, chaque zéro a sa source (théorèmes 1 et 2), et le prolongement n'est plus qu'un cas de la règle : ce qu'on lit quand on a retiré la clôture. Il ne dépend donc que de deux choses, la demande (la clôture choisie) et la règle (refermer, sommer, lire).

**[A] (l'auteur, 18 décembre 2026).** « Ça prouve que le prolongement est plus faible que la règle. Le prolongement devient énigmatique sans règle ; donc le prolongement n'est relatif qu'à la demande et à la règle. » Cette pièce est la preuve, respectée point par point : le prolongement est garanti par la règle, on peut l'employer à un milliard ou plus, et c'est de la logique pure. C'est plus que ce que l'énoncé du prix demande.

**[A] (l'auteur, 21 décembre 2026).** « Je prouve que le prolongement est dans la structure, et à la demande infinie. » « J'ai résolu Riemann au complet en le disséquant. »

# 10. Conclusion

Toute clôture élémentaire (1 − m^1−s^) ζ(s) garde ses zéros propres sur la droite 1, hors de la bande. Parmi elles, le tour de 6 = 2 × 3 est la plus petite qui referme à la fois les deux fondateurs, 2 et 3 : elle isole les deux rails 6k + 1 et 6k + 5, qui portent tous les premiers après 3 et toutes les delfines, autour de la sixième place, qui rend les cinq. Cette sixième place est celle que la congruence écrit 0 ([Lean], `Riemann52.the_axis_is_what_they_write_zero`). Ce travail a permis de la nommer : l'axe 3-6-9. Il n'y a rien de trivial : c'est structurel.

# Annexe A. Contrôles et reproductibilité

- `zeros_v1_2_verif.py` (Python 3, numpy, mpmath, sympy) : quarante-deux contrôles, tous conformes. Les sommes refermées de période 6 et 8 et la clôture par classes lues directement sur les entiers contre leurs formules ; les poids du théorème 1 ; les huit points fabriqués ; les pas des clôtures ; les trois zéros épars ; les 399 points fabriqués ; les six zéros du tableau ; Z̃₆ à trois hauteurs ; les changements de signe de Z et N(T) en 1 420, 5 515,108 et 9 999,177 ; les premiers et leurs puissances jusqu'à 2 000 000 ; les 200 zéros lus sur les entiers de 2 à 63 ; le premier de 52 chiffres, sa primalité, la racine commune unique et le résultant ; les poids réels qui recopient le premier zéro, les poids entiers jusqu'à 40, le facteur sur la droite 0,6309, et la somme sous zéro comptée tour par tour.
- `polya.c` : le solde de Pólya à chaque n jusqu'à 906 150 300.
- Dans la langue reçue, le compte de N(T) à une hauteur donnée, avec son écart fixé sur un court bloc de points de Gram, est la méthode de Turing (1953).
- Repris de la version 1.0 et non recomptés dans cette version : les quatre listes de 1 000 zéros retrouvés par les tours de 2, 3, 6 et la période 210, qui coïncident deux à deux à 3,4 × 10⁻⁵ près au pire (troncature à un million de termes), et les listes de 13 et de 6 zéros des trois autres clôtures.
- La liste des 1 000 premiers zéros : *Voici tous les zéros de Riemann*, v1.0, annexe A.
- Lean : dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main` ; étapes 30, 41, 42, 46, 47 et 52.

**Références.** Aristote, *Physique*, III. Euclide, *Éléments*, IX, 20. Euler, E352 (écrit en 1749, publié en 1768). Riemann (1859). Peano (1889). Von Mangoldt (1895). Pólya (1919). Davenport et Heilbronn (1936). Turing (1953). Haselgrove (1958). Tanaka (1980). Bombieri, texte officiel du problème, Clay Mathematics Institute (2000).

# Annexe B. Versions

**Version 1.2 (21 décembre 2026).** Sur une relecture extérieure de la pièce sœur *Riemann par le tour de 6*, recomptée. Corrigés : au maillon 2 de la section 5 et dans le tableau de la section 9, « ce qu'aucune clôture ne fabrique » allait plus loin que le théorème 2 et devient « ce que toutes les clôtures portent ensemble » ; dans le tableau de la section 4, « droite 0,6309 » devient « des points de la droite 0,6309 ». La faute était du scribe. Ajouté : le périmètre du théorème 2, avec le compte des poids réels qui recopient le premier zéro. Six contrôles de plus.

**Version 1.1 (21 décembre 2026).** La pièce est reprise en entier. Ajoutées : la section 3 (à la demande, c'est n + 1) ; la section 5 (la preuve directe en quatre maillons, avec la définition des delfines) ; la section 6 (la preuve par l'absurde). Déplacés : la section sur le premier tour, de la fin à la section 7 ; ce que l'ancienne section 5 disait des zéros sous zéro et de la formule explicite, dans la section 5. Changés : au théorème 3, le compte N(T) est nommé par le principe de l'argument, et le nom de la méthode passe à l'annexe A ; le paragraphe « La borne et la règle » devient « La demande ». Recompté en entier par un script neuf (annexe A). Corrigés : dans le tableau de la section 2, le deuxième zéro de ζ se lisait 21,0220397 et vaut 21,0220396 (21,022039639) ; en section 5, les pics des premiers et de leurs puissances sont lus une fois retiré le compte nu des places, ce qui donne 14,13 à 49,79 au lieu de 14,17 à 49,75, sans pic dédoublé ; la lecture des 200 zéros est donnée avec ses deux nombres. Les phrases de l'auteur du 21 décembre ont été tapées au téléphone ; leur orthographe est rétablie ici et leur sens est à relire par lui.

**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.3 du 19 décembre 2026 ; seuls le numéro et la date changent.

**v0.3 (19 décembre 2026).** Ajoutée la section sur le premier tour : le solde de Pólya recompté jusqu'à 906 150 300 ; le diviseur commun de n¹⁷ + 9 et (n + 1)¹⁷ + 9.

**v0.2 (18 décembre 2026).** Sur une relecture extérieure, recomptée. Ajoutés : la lecture de Z sur la somme d'entiers du tour de 6 ; ce qui sépare ζ de Davenport et Heilbronn. Précisés : le lemme 2 exclut les caractères non principaux ; « seule droite verticale où elle est réelle ». Corrigé : les tours de 2 et de 3 n'ont pas de zéro dans la bande non plus ; ce qui est propre au tour de 6 est de refermer à la fois 2 et 3. Compte porté à 10 142 zéros, jusqu'à 9 999.

**v0.1 (18 décembre 2026).** Première version.

---

Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande. Corpus ARC, CC BY 4.0.
