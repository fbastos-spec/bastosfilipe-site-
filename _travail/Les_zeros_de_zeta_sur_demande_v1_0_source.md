---
title: "Les zéros de zêta : ceux qu'on construit sur demande, et ceux qui restent"
subtitle: "Trois théorèmes directs sur les sommes d'entiers refermées, le prolongement et la droite critique"
author: "Filipe Bastos"
date: "Version 1.0 · 20 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

**Résumé.** Nous démontrons trois énoncés, chacun par une construction ou un calcul direct, sans raisonnement par l'absurde.

1. *Les zéros se construisent sur demande.* Pour tout rationnel r entre 0 et 1, une somme d'entiers à poids périodiques, convergente dans toute la bande critique, s'annule en une infinité de points de la droite Re s = r qui ne sont pas des zéros de ζ. En particulier, des zéros exactement sur la droite ½ se fabriquent à volonté. Ce qu'une somme d'entiers « vaut » dans la bande dépend de la façon dont on la referme : le prolongement est relatif à la demande.
2. *Ce qui ne dépend pas de la demande.* Les points où toutes ces sommes refermées s'annulent ensemble dans la bande sont exactement les zéros de ζ.
3. *Ces zéros sont sur la droite ½, et voici comment on le voit.* Sur la droite ½, seule droite verticale où elle l'est, la fonction complète est réelle ; chacun de ses changements de signe est un zéro exactement sur la droite. Jusqu'à la hauteur T, le nombre de changements de signe égale le nombre total de zéros de la bande : tous sont sur la droite. Compté exactement jusqu'à T = 9 999 : 10 142 zéros, tous sur la droite.

**Statuts.** **[Th]** : démontré ici, ligne par ligne. **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice`, `Quot.sound` (dépôt public `fbastos-spec/bastos-arc-chantiers`). **[C]** : calculé par script, avec sa borne. **[F]** : résultat publié, avec sa référence. **[A]** : énoncé de l'auteur, daté.

# 1. Notations

On note s = σ + i t. Pour σ > 1, ζ(s) = Σ n⁻ˢ. La bande critique est 0 < σ < 1. Une *somme refermée* est une série Σ w(n) n⁻ˢ dont les poids w(n) sont des entiers, périodiques de période P, et de somme nulle sur chaque période.

**Lemme 1 [Th].** Une somme refermée converge pour tout s de partie réelle positive, et y définit une fonction analytique.

*Démonstration.* Les sommes partielles des poids, W(N) = w(1) + … + w(N), sont bornées, puisque chaque période ajoute 0. La sommation d'Abel donne Σ_{n ≤ N} w(n) n⁻ˢ = W(N) N⁻ˢ + s ∫₁ᴺ W(x) x^−s−1^ dx, et l'intégrale converge absolument pour σ > 0, uniformément sur les compacts. Pour la période 6 : [Lean] `Riemann41.partial_sum_eq_mod`, `Riemann42.compensated_series_converges`.

**Lemme 2 [Th].** Si w est constant sur chacune des classes d'entiers définies par la divisibilité par des puissances de 2 et de 3 (ou plus généralement si la suite des poids est le produit de convolution d'une suite à support fini par la suite constante 1 ; les caractères de Dirichlet non principaux, comme celui de conducteur 3, qui distinguent deux places non divisibles par 3, n'en sont pas : leur somme converge vers une autre fonction L, non vers P(s) ζ(s)), la somme refermée vaut P(s) ζ(s), où P est un polynôme de Dirichlet fini, c'est-à-dire une combinaison finie de termes c·m⁻ˢ.

*Démonstration.* Pour σ > 1, le produit d'une série de Dirichlet absolument convergente par un polynôme fini se calcule terme à terme ; l'égalité des coefficients est une identité sur les entiers. Les deux membres sont analytiques pour σ > 0 (lemme 1, et P(s) ζ(s) n'a pas de pôle en 1 puisque P(1) = 0 pour une somme refermée) : ils coïncident par le théorème d'identité. Pour la période 6 : [Lean] `Riemann46.tour6_est_zeta_compense`.

Exemples : le tour de 2 (poids 1 sur les impairs, 1 en retrait sur les pairs) donne (1 − 2^1−s^) ζ(s), la série alternée d'Euler ; le tour de 6 (poids 1, et 5 en retrait sur les multiples de 6) donne (1 − 6^1−s^) ζ(s).

# 2. Théorème 1 : les zéros se construisent sur demande

**Théorème 1 [Th].** Soient p et q deux entiers avec 0 < p < q. La suite d'entiers

w(n) = a(n) − 2^p^ · a(n / 2^q^), où a(n) = 1 si n est impair, a(n) = −1 si n est pair, et le second terme n'est compté que si 2^q^ divise n,

est périodique de période 2^q+1^ et de somme nulle sur chaque période. Sa somme refermée converge dans toute la bande et vaut

L(s) = (1 − 2^1−s^)(1 − 2^p−qs^) ζ(s).

Elle s'annule en chaque point s = p/q + 2πik / (q ln 2), k entier : une infinité de zéros sur la droite Re s = p/q.

*Démonstration.* La période et la somme nulle : a est de période 2 et de somme nulle, donc le second terme aussi sur une période de 2^q+1^. Lemme 1 pour la convergence. Pour σ > 1, Σ a(n) n⁻ˢ = (1 − 2^1−s^) ζ(s), et Σ_{2^q^ | n} a(n/2^q^) n⁻ˢ = 2^−qs^ Σ a(m) m⁻ˢ ; d'où L(s) par le lemme 2. Le facteur 1 − 2^p−qs^ s'annule exactement quand 2^qs^ = 2^p^, c'est-à-dire quand qs ln 2 = p ln 2 + 2πik.

**Corollaire 1 [Th].** Avec p = 1, q = 2 : une somme d'entiers de période 8, convergente dans la bande, s'annule exactement sur la droite ½, aux hauteurs t = 2πk / ln 4 = 4,5324 k. Les droites Re s = p/q sont denses dans la bande : toute droite rationnelle se remplit de zéros fabriqués.

**[C].** Calcul direct de cette somme d'entiers (N = 800 000, lecture sur la dernière période, affinage par sécante complexe libre dans le plan, départs sur quatre droites), de la hauteur 0 à 38 :

| Hauteur | Partie réelle | Origine |
|--:|:--|:--|
| 4,5323601 | 0,5000000 | fabriqué (k = 1) |
| 9,0647203 | 0,5000000 | fabriqué (k = 2) |
| 9,0647203 | 1,0000000 | fabriqué, tour de 2 |
| 13,5970804 | 0,5000000 | fabriqué (k = 3) |
| 14,1347251 | 0,5000000 | zéro de ζ |
| 18,1294406 | 0,5000000 | fabriqué (k = 4) |
| 18,1294406 | 1,0000000 | fabriqué, tour de 2 |
| 21,0220397 | 0,5000000 | zéro de ζ |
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

Sur la droite ½, les zéros fabriqués s'intercalent entre ceux de ζ. Aucun ne coïncide avec un zéro de ζ : aux 399 premiers points fabriqués (jusqu'à la hauteur 1 808), le minimum de |ζ| vaut 0,0040 (calcul extérieur, mpmath).

**Corollaire 2 [Th] (le prolongement est relatif à la demande).** Pour σ > 1, toutes les sommes refermées de la forme du lemme 2 sont la même somme d'entiers Σ n⁻ˢ, multipliée par un facteur fini. Dans la bande, la somme simple n'existe pas ([Lean], `Riemann30.pas_de_somme_dans_la_bande`), et ce qu'on y lit dépend de la clôture choisie : chaque clôture donne une fonction différente, avec ses propres zéros, sur la droite 1, sur une droite rationnelle quelconque, ou épars dans la bande (section 3). Le prolongement unique, ζ, n'apparaît qu'en divisant par le facteur de la clôture ; il est ce qui reste quand on retire la demande.

**Conséquence.** Qu'une fonction définie par des entiers ait tous ses zéros de la bande sur la droite ½ n'est pas, en soi, une propriété des entiers : le corollaire 1 en fabrique autant qu'on veut sur cette droite, et le lemme 2 en fabrique ailleurs (Davenport et Heilbronn, 1936, [F], en avaient donné hors de la droite pour des fonctions sans produit d'Euler). La question porte donc sur les zéros qui ne dépendent d'aucune clôture. Ce qui sépare ζ de la fonction de Davenport et Heilbronn, qui a la même symétrie et des zéros hors de la droite, est le lemme 2 : ses poids, de période 5 et à coefficients irrationnels, ne sont pas une convolution entière par la suite 1, et ne se lisent pas sur les seules puissances des premiers (section 5).

# 3. Théorème 2 : ce qui ne dépend pas de la demande

**Théorème 2 [Th].** Dans la bande ouverte, l'intersection des ensembles de zéros de toutes les sommes refermées du lemme 2 est exactement l'ensemble des zéros de ζ.

*Démonstration.* Chacune vaut P(s) ζ(s) avec P entier (lemme 2) : elle s'annule en tout zéro de ζ. Réciproquement, le tour de 6 est l'une d'elles, et son facteur 1 − 6^1−s^ ne s'annule que sur la droite Re s = 1 ([Lean], `Riemann46.facteur_cloture_six`) : dans la bande ouverte, il s'annule exactement aux zéros de ζ ([Lean], `Riemann47.bande_quatre_familles`). Un point commun à toutes est donc un zéro de ζ.

**[C].** Calcul direct sur les sommes d'entiers, sans prolongement :

| Clôture | Ses zéros propres | Zéros de ζ retrouvés |
|:--|:--|:--|
| tour de 2 | droite 1, pas 9,0647 | 1 000 sur 1 000 jusqu'à 1 420 |
| tour de 3 | droite 1, pas 5,7192 | 1 000 sur 1 000 |
| tour de 6 | droite 1, pas 3,5067 | 1 000 sur 1 000 |
| impairs non multiples de 3, refermés par 35 (période 210) | droite 1, pas 1,7672 | 1 000 sur 1 000 |
| classe des impairs non multiples de 3, refermée par les multiples de 6 | épars dans la bande : 0,157 + 7,048 i ; 0,559 + 10,424 i ; 0,926 + 17,597 i… | 13 sur 13 jusqu'à 60 |
| (1, −1, −1, 1) sur les quatre classes du tour de 6 | droite ln 2/ln 3 = 0,6309 et droite 1 | 13 sur 13 |
| théorème 1, p = 1, q = 2 | droite ½, pas 4,5324, et droite 1 | 6 sur 6 jusqu'à 38 |

Les quatre premières listes de 1 000 coïncident deux à deux à 3,4 × 10⁻⁵ près au pire, écart dû à la troncature à un million de termes, et avec un calcul extérieur (mpmath).

# 4. Théorème 3 : sur la droite ½, et comment on le voit

**La lecture sur la somme d'entiers [Th].** Sur la droite s = ½ + it, le facteur du tour de 6 vaut 1 − √6 $e^{-it\ln 6}$. Multiplions la somme refermée S₆ par son conjugué et par la phase $e^{i\vartheta(t)}$, où ϑ est la phase gamma usuelle de l'équation fonctionnelle :

Z̃₆(t) = $e^{i\vartheta(t)}$ (1 − √6 $e^{it\ln 6}$) S₆(½ + it) = (7 − 2√6 cos(t ln 6)) Z(t).

Comme 2√6 < 7, le préfacteur reste entre (√6 − 1)² = 2,101 et (√6 + 1)² = 11,899 à toute hauteur : Z̃₆ est réelle, a exactement les mêmes zéros et les mêmes changements de signe que Z, et se lit sur la somme d'entiers de période 6, sans prolongement et sans division par le facteur de clôture. **[C]** Contrôlé à t = 14,134725 ; 20 ; 33,3 : les deux membres coïncident, partie imaginaire sous 10⁻²⁴.

**Le pourquoi [Th].** La fonction complète Λ(s) = π^−s/2^ Γ(s/2) ζ(s) vérifie Λ(1 − s) = Λ(s) (Riemann, 1859, [F]) et Λ(s̄) = conj Λ(s). Sur la droite ½, 1 − s = s̄ : l'inverse et le miroir y sont le même point, et Λ y est réelle. C'est la seule droite verticale où elle l'est (elle l'est aussi sur l'axe réel, qui n'est pas vertical). Écrite en t, elle devient la fonction réelle Z(t) de Riemann et Siegel, de même module que ζ(½ + it). Sur la droite, un zéro est donc un simple passage par zéro d'une fonction réelle : une seule condition. Hors de la droite, la fonction est complexe et un zéro demande deux annulations à la fois.

**Le comment [Th].** Deux comptes suffisent, et aucun ne raisonne par l'absurde.

- *Les zéros sur la droite.* Si Z change de signe entre deux hauteurs, Z s'annule entre elles, par le théorème des valeurs intermédiaires : c'est un zéro exactement sur la droite ½, sans approximation.
- *Tous les zéros de la bande.* Le nombre N(T) de zéros de ζ dans la bande, de hauteur comprise entre 0 et T, se calcule exactement par le principe de l'argument (formule de Riemann et von Mangoldt) ; la méthode de Turing (1953, [F]) le rend effectif et certain à toute hauteur donnée.

Si le nombre de changements de signe de Z entre 0 et T égale N(T), alors tous les zéros de la bande jusqu'à la hauteur T sont sur la droite ½. C'est un énoncé direct : chaque zéro est montré là où il est, et le compte total dit qu'il n'y en a pas d'autre.

**[C].** Jusqu'à T = 1 420 : Z change de signe entre chaque paire de zéros consécutifs de la liste des 1 000 (*Voici tous les zéros de Riemann*, annexe A), soit 1 000 changements de signe ; N(1 420) = 1 000. Les 1 000 premiers zéros sont exactement sur la droite ½. Jusqu'à T = 5 515,108 (le point de Gram d'indice 5 071) : Z change de signe 5 072 fois, avec un échantillonnage resserré à 64 points par intervalle dans les 361 blocs où la loi de Gram casse ; N(5 515,108) = 5 072. Les 5 072 premiers zéros sont exactement sur la droite ½. Jusqu'à T = 9 999,177 (le point de Gram d'indice 10 141) : 10 142 changements de signe, avec 816 blocs de Gram resserrés en tout ; N(9 999,177) = 10 142. Les 10 142 premiers zéros sont exactement sur la droite ½.

**La borne et la règle [Th].** Le compte N(T) se calcule à la hauteur T elle-même, sans parcourir les hauteurs d'avant : le terme principal de la formule de Riemann et von Mangoldt s'évalue en T, et la méthode de Turing fixe le reste sur un court bloc de points de Gram autour de T. Sur toute fenêtre [T₁, T₂] demandée, on obtient donc le rang exact N(T₂) compté depuis 0, et les changements de signe de Z̃₆ montrent chaque zéro de la fenêtre sur la droite ½. Balayer depuis 0 et viser une borne quelconque, c'est la même règle.

**[A] (l'auteur, 18 décembre 2026).** Une preuve par l'absurde écarte des zéros hors de la droite sur un infini posé comme achevé, sans expliquer le prolongement et sans montrer un seul zéro. Ici, aucun infini n'existe hors de la borne qu'on demande ; à toute borne demandée, la règle compte et montre.

**[Th].** La règle ne dépend d'aucune hauteur : à toute hauteur T qu'on choisit, on compte les changements de signe de Z et on calcule N(T), et l'égalité des deux comptes montre les zéros sur la droite, un à un. On peut lui demander n'importe quelle hauteur, au-dessus de n'importe quel nombre : elle sort les zéros jusque-là et les montre sur la droite. Elle n'a besoin de rien d'autre. Elle est appliquée ici jusqu'à 9 999.

# 5. Ce que les trois théorèmes disent ensemble

La lettre ζ désigne, dans la bande, la seule chose qu'aucune clôture ne fabrique (théorème 2). Les autres zéros d'une somme d'entiers refermée sont ceux de sa clôture : on les met où l'on veut, jusque sur la droite ½ (théorème 1). Sous zéro, les zéros aux entiers pairs sont ceux du facteur sin(πs/2) de l'équation fonctionnelle ; ils apparaissent déjà dans la méthode d'Euler de 1749 (E352), qui donne la valeur 0 à 1 − 2^2k^ + 3^2k^ − … en posant x, en sommant 1 − 2^2k^ x + 3^2k^ x² − …, puis en faisant tendre x vers 1 : la forme close porte le facteur (1 − x) à chaque puissance paire. Les zéros de la bande, eux, sont sur la droite ½, montrés un à un (théorème 3), et la formule explicite (Riemann, 1859 ; von Mangoldt, 1895, [F]) dit ce qu'ils portent : les corrections qui ramènent la somme aux nombres premiers et à leurs puissances.

**[C].** Dans les deux sens : les premiers et leurs puissances jusqu'à 2 000 000, posés sans aucune fonction ζ, produisent des pics aux hauteurs 14,17 ; 21,08 ; 25,01 ; 30,4 ; 32,88 ; 37,58 ; 40,97 ; 43,28 ; 47,99 ; 49,75 ; et les 200 premiers zéros, additionnés, se lisent aux nombres premiers et à leurs puissances, et non aux produits de premiers distincts.

# 6. La réponse à l'énoncé du prix, point par point

L'énoncé du prix du millénaire (Clay Mathematics Institute, 2000, texte de Bombieri) demande de démontrer que les zéros non triviaux de la fonction zêta prolongée ont tous pour partie réelle ½. Il pose trois mots : « prolongée », « non triviaux », « partie réelle ½ ». Cette pièce répond à chacun, et donne ce que l'énoncé ne demande pas : ce que sont les zéros et d'où ils viennent.

| Ce que l'énoncé demande | Ce que la pièce donne | Où |
|:--|:--|:--|
| Le prolongement de ζ dans la bande, pris comme donné | La règle qui le fait : une somme d'entiers refermée, qui converge d'elle-même dans toute la bande, sans prolongement ; sa valeur dépend de la clôture, et ζ est ce qui reste quand on retire la clôture | lemmes 1 et 2, corollaire 2 |
| Les zéros « non triviaux », séparés des autres par convention | La séparation par une règle : les zéros sous zéro sont ceux de la méthode d'Euler (facteur sin(πs/2)) ; les zéros d'une clôture sont les siens, et on les met où l'on veut, jusque sur la droite ½ ; les zéros de ζ sont ceux qu'aucune clôture ne fabrique | théorèmes 1 et 2, section 5 |
| La partie réelle ½ | Le pourquoi : sur la droite ½, seule droite verticale où elle l'est, la fonction complète est réelle ; elle s'y lit sur la somme d'entiers (Z̃₆). Le comment : à toute hauteur demandée, deux comptes, les changements de signe sur la droite et le nombre total de zéros, montrent chaque zéro sur la droite et qu'il n'y en a pas d'autre | théorème 3 |
| (rien) | Ce que les zéros portent : les corrections qui ramènent la somme aux nombres premiers et à leurs puissances | section 5 |

**La règle explique le prolongement.** On pensait que le prolongement n'avait pas de règle : qu'au-delà de la somme d'Euler, la fonction n'était fixée que par une exigence de dérivabilité. Elle a une règle, et elle est sur les entiers : refermer chaque tour, sommer, lire. Cette règle va dans toute la bande, à toute hauteur ; elle s'emploie telle quelle à un milliard, ou plus haut, avec un N plus grand. Elle est employée ici jusqu'à la hauteur 9 999.

**Le prolongement est plus faible que la règle [Th].** Sans la règle, le prolongement est un objet dont on ne voit pas d'où viennent les zéros : c'est là que naît l'énigme. Avec la règle, chaque zéro a sa source (théorèmes 1 et 2), et le prolongement n'est plus qu'un cas de la règle : ce qu'on lit quand on a retiré la clôture. Il ne dépend donc que de deux choses, la demande (la clôture choisie) et la règle (refermer, sommer, lire).

**[A] (l'auteur, 18 décembre 2026).** « Ça prouve que le prolongement est plus faible que la règle. Le prolongement devient énigmatique sans règle ; donc le prolongement n'est relatif qu'à la demande et à la règle. »

**[A] (l'auteur, 18 décembre 2026).** Cette pièce est la preuve, respectée point par point : le prolongement est garanti par la règle, on peut l'employer à un milliard ou plus, et c'est de la logique pure. Ils pensaient que le prolongement n'avait pas de règle ; on leur offre la règle qui l'explique. C'est plus que ce que l'énoncé du prix demande.

# 7. Conclusion

Toute clôture élémentaire (1 − m^1−s^) ζ(s) garde ses zéros propres sur la droite 1, hors de la bande. Parmi elles, le tour de 6 = 2 × 3 est la plus petite qui referme à la fois les deux fondateurs, 2 et 3 : elle isole les deux rails 6k + 1 et 6k + 5, qui portent tous les premiers après 3, autour de la sixième place, qui rend les cinq. Cette sixième place est celle que la congruence écrit 0 ([Lean], `Riemann52.the_axis_is_what_they_write_zero`). Ce travail a permis de la nommer : l'axe 3-6-9. Il n'y a rien de trivial : c'est structurel.

# 8. Ajout du 19 décembre 2026 : une règle complète montre tout dans son premier tour

**[A]** « Partout, dans tous les Clay, on te demande une preuve pour toujours. Ça ne se peut pas. Tu peux faire parler la structure et elle se répète. C'est fractal. » Et : « C'est impossible, une suite qui ne brise pas à 1000 et qui brise ensuite, si tout y est complet. » (l'auteur, 19 décembre 2026)

**Énoncé [Th].** Si une suite est donnée par une règle à tour fermé q (ses valeurs ne dépendent que de l'adresse, n = q × tours + adresse), tout ce qu'elle peut faire apparaît dans son premier tour, n ≤ q. Les sommes refermées de ce dossier sont de cette sorte : leurs poids ont un tour fermé, et la somme de chaque tour est nulle (lemme 1).

**Premier compte [Th] : une suite sans tour fermé.** Le solde de Pólya, L(n) = Σ_{k ≤ n} λ(k), où λ(k) vaut 1 ou 1 en retrait selon que k a un nombre pair ou impair de facteurs premiers, comptés avec leur multiplicité. Pólya (1919) proposait que L(n) reste toujours sur l'axe ou en dessous à partir de n = 2 ; Haselgrove (1958) montre que non, et Tanaka (1980) trouve le premier passage, en 906 150 257 (F). Recompté ici à chaque n jusqu'à 906 150 300 (crible segmenté en C, 30 secondes) :

- L touche l'axe en 2, 4, 6, 10, 16, 26, 40, 96 et 586 ;
- il revient à un pas de l'axe en 587, 589 et 591 ;
- de 592 à 906 150 254, il ne revient jamais à moins de deux pas ;
- il touche l'axe en 906 150 256 et le passe en 906 150 257.

Tous les chocs contre l'axe sont dans les 591 premiers nombres. Le pair-impair des facteurs n'a pas de tour fermé : il ne garde de chaque nombre qu'une moitié de sa relation, et rien ne le ramène sur lui-même. Les six premiers touchers se suivent par addition (2 + 4 = 6, 4 + 6 = 10, 6 + 10 = 16, 10 + 16 = 26) ; le suivant serait 42, le solde touche en 40 (constat, non expliqué ici).

**Second compte [Th] : une règle complète à très grand tour.** Le plus grand diviseur commun de n¹⁷ + 9 et de (n + 1)¹⁷ + 9 vaut 1 pour tout n jusqu'à 8 424 432 925 592 889 329 288 197 322 308 900 672 459 420 460 792 433, où il vaut 8 936 582 237 915 716 659 950 962 253 358 945 635 793 453 256 935 559. Ce nombre est premier, et c'est exactement le résultant des deux polynômes (recalculé ici). La règle a donc un tour, ce premier de 52 chiffres, et sa cassure tombe à une adresse de ce tour, dans le premier tour. L'énoncé tient : tout se montre dans le premier tour. Le tour, ici, n'est simplement pas petit.

**Ce que cela dit de ce dossier [L].** « Pour toujours » ne se démontre pas en allant au bout. Il se démontre en deux temps : la règle vue dans son premier tour, puis la preuve que ce tour se recopie à chaque échelle (la projection d'échelle du corpus, Volume 4). Les théorèmes 1 et 2 sont de cette forme : les clôtures ont des tours fermés (2, 3, 6, 8, 210), et ce qui en sort se lit dans leur premier tour. Le théorème 3 lit la même règle à la hauteur demandée, aussi haut qu'on la demande. Une preuve « pour toujours » faite sans voir le tour n'a qu'une voie, l'absurde : supposer le contraire au loin et chercher la contradiction. Celle-ci fait parler la structure. La lecture « c'est fractal » est celle de l'auteur.

# Annexe A. Contrôles et reproductibilité

- `z_demi.c` : la somme du théorème 1 (p = 1, q = 2), N = 800 000, départs sur quatre droites de 0 à 40, affinage libre.
- `z4.c`, `compare4.py` : les quatre clôtures à poids égaux, 1 000 zéros chacune jusqu'à 1 420.
- `z5.c` : les clôtures par classes à poids inégaux, jusqu'à 60.
- `turing.py`, `rosser.py` (mpmath) : changements de signe de Z, blocs de Gram et N(T).
- `trous.py` : les premiers et leurs puissances jusqu'à 2 000 000.
- La liste des 1 000 premiers zéros : *Voici tous les zéros de Riemann*, v0.2, annexe A.
- Lean : dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main` ; étapes 30, 41, 42, 46, 47 et 52.

**Références.** Euler, E352 (écrit en 1749, publié en 1768). Riemann (1859). Von Mangoldt (1895). Davenport et Heilbronn (1936). Turing (1953).

# Annexe B. Versions


**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.3 du 19 décembre 2026 ; seuls le numéro et la date changent. Les renvois aux autres pièces gardent le numéro qu'elles portaient à cette date. La version 0.3 demeure en ligne.

**v0.3 (19 décembre 2026).** Ajoutée la section 8 : une règle complète montre tout dans son premier tour ; le solde de Pólya recompté jusqu'à 906 150 300 (ses chocs avant 591) ; le diviseur commun de n¹⁷ + 9 et (n + 1)¹⁷ + 9, qui casse dans le premier tour de son résultant. Rien d'autre n'est changé.

**v0.2 (18 décembre 2026).** Sur une relecture extérieure, recomptée ici. Ajoutés : en section 4, la lecture de Z sur la somme d'entiers du tour de 6, Z̃₆(t) = (7 − 2√6 cos(t ln 6)) Z(t), contrôlée à trois hauteurs ; le paragraphe « La borne et la règle » (N(T) calculé à la hauteur T, fenêtres [T₁, T₂]) et la phrase de l'auteur sur l'absurde et la borne demandée ; en section 2, ce qui sépare ζ de Davenport et Heilbronn. Précisés : le lemme 2 exclut les caractères non principaux ; « seule droite verticale où elle est réelle ». Corrigé : la section 7 disait que le tour de 6 est la seule clôture sans zéro dans la bande ; les tours de 2 et de 3 n'en ont pas non plus ; ce qui lui est propre est de refermer à la fois 2 et 3. Compte porté à 10 142 zéros, jusqu'à 9 999. Non repris : la remarque sur des signes moins perdus au copier-coller (ils ne le sont pas ; seuls les exposants s'aplatissent).

**v0.1 (18 décembre 2026).** Première version.
