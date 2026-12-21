---
title: "Riemann par le tour de 6"
subtitle: "Les quatre familles portent la bande critique de zêta, et ce que sont ses zéros"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Version 1.1 · 21 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

**En une phrase.** On compte les entiers par tours de 6, chaque place gardée à son adresse, le 6 gardé comme 6 ; les places se rangent en quatre familles qui comptent 2, 2, 1 et 1 à chaque tour, à toute échelle ; rendre à l'axe le poids des cinq autres places referme chaque tour, et la somme ainsi refermée va dans la bande où leur zêta n'allait que par prolongement, et s'y annule aux mêmes points. **Ajout du 18 décembre 2026 :** ces points ne sont pas à l'outil ; ils sont ceux que tous les outils voient et qu'aucun n'annule, les manqués, et les 1 000 premiers sont sur la droite ½ (sections 4 bis et 4 ter).

**Statuts.** **[Th]** : démontré dans la pièce, ligne par ligne. **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice`, `Quot.sound` (dépôt `fbastos-spec/bastos-arc-chantiers`, dossiers `riemann/` et `figure/`). **[C]** : compté par script, avec sa borne. **[F]** : fait reçu, daté. **[Corpus]** : lu sous les axiomes du corpus, avec son adresse. Un énoncé [Lean] dit exactement ce que dit sa ligne ; si la phrase et la ligne diffèrent, c'est la ligne qui fait foi.

**Mots.** n = 6 × tours + place, la place allant de 1 à 6 : le 6 est l'axe, il n'est jamais écrit 0. Sur les rails, tout est premier : les générateurs (5, 7, 11, 13, …) et les delfines, leurs constructions (25, 35, 49, 55, …). Ce que le vocabulaire reçu appelle « non premier » sur un rail est une delfine : un carré ou un produit de générateurs (Volume 4, Théorème 2). 2 et 3 sont les fondateurs : ils créent le monde de 6 et n'y jouent jamais.

# 0. Avant de lire : la marche, sur le tour de 6

Cette pièce part d'un calcul à refaire au crayon (pièce *La marche*, v0.8, où il est fait sur le tour de 9). Compte de 1 en 1, en partant de 1, et note où tu es dans un tour de six.

| Le nombre | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|:--|--|--|--|--|--|--|--|
| Avec le 6 | 1 | 2 | 3 | 4 | 5 | **6** | 1 |
| Dans leur écriture | 1 | 2 | 3 | 4 | 5 | **0** | 1 |

La seule case qui change est la sixième : l'axe. Avec le 6, les paires 1 + 5, 2 + 4 et 3 + 3 se ferment sur l'axe ; dans leur écriture, elles font 0. Et le compte des tours change : 12 est un tour et la place 6 ; chez eux, deux tours et rien.

**[Lean] (`Riemann52.the_walk_of_six`, `the_axis_is_kept`, `zero_is_not_a_place`).** Les deux lignes du tableau, pour tout tour ; et aucun nombre compté depuis 1 n'a la place 0.

**[Lean] (`Riemann52.the_pairs_close_on_the_axis`, `the_turns_differ_on_the_axis`).** Les trois paires ; et 12 = 6 × 1 + 6, là où ils écrivent 6 × 2 + 0.

**[Lean] (`Riemann52.the_axis_is_what_they_write_zero`).** Pour tout nombre compté depuis 1 : il est sur l'axe, à la place 6, exactement quand leur écriture pose 0. Les étapes 40 à 51, écrites d'abord dans leur écriture, parlent donc de la place 6. L'étape 52 pose les quatre familles sur l'adresse (`Adresse.lean`), sans modulo et sans Mathlib.

Ce geste a un nom et une date : la congruence de Gauss, 1801, où le dernier terme d'un tour s'écrit 0 ([F]). Tout ce qui suit est ce qu'on lit quand on ne le fait pas.

# 1. Les quatre familles

| Famille | Places du tour | Ce qu'elle porte | Compte sur T tours |
|:--|:--|:--|:--|
| les rails | 1 et 5 | les générateurs et les delfines | 2T |
| la famille du 2 | 2 et 4 | les places que 2 touche seul | 2T |
| la famille du 3 | 3 | le centre, que 3 touche seul | T |
| l'axe | 6 | la clôture, que 2 et 3 touchent ensemble | T |

**[Lean] (`Riemann52.four_families`, `one_turn_two_two_one_one`).** Tout nombre compté depuis 1 est dans une famille et une seule ; chaque tour pose, dans l'ordre : rails, famille du 2, famille du 3, famille du 2, rails, axe.

**[Lean] (`Riemann40.quatre_familles_par_tour`).** Sur T tours fermés, les comptes sont 2T, 2T, T, T. La symétrie ne bouge jamais : un tour de plus ajoute 2, 2, 1, 1.

**[Lean] (`Riemann40.familles_sont_les_orbites_du_miroir`).** Sur les places 1 à 5, le miroir x ↦ 6 − x tourne autour du centre 3 : 1 et 5 se répondent, 2 et 4 se répondent, 3 est en place ; le 6 est la clôture. Le centre du tour de 6 est plein ; celui du tour de 9 est vide, 4,5. Les clôtures paires ont leur centre occupé ; parmi les clôtures bâties sur 3, 9 est la seule qui ait à la fois un centre vide, un axe de trois places et quatre paires (`Riemann51.nine_unique_balanced_closure` ; *La Genèse*, v0.3).

**[Lean] (`Riemann40.puissance_de_dix_adresse_quatre`, `Riemann50.compte_jusqu_a_6T_plus_4`).** Toute puissance de 10, à partir de 10, tombe à la place 4 de son tour (10 = 6 + 4). De 4 à 10ᵏ, les comptes sont 33…32, 33…33, 16…66, 16…66, pour tout k : le seul tour laissé ouvert à la place 4 fait l'écart d'une unité.

**[Lean] (`Riemann39.regles_du_pave`, `Riemann7.carres_au_meme_endroit`).** Sur les rails : 5 × 5 va en 1, 1 × 1 va en 1, 5 × 1 va en 5 ; tout carré d'un rail tombe à la place 1 du tour de 24.

**[Lean] (`Riemann40.regle_des_miroirs` ; Volume 4, Théorème 13).** Pour tout générateur M étranger à 6, si M touche 6a + 1 et 6b − 1, il touche a + b : les deux rails sont conjugués exacts sur le tour de M. Exemple : 35 touche 175 = 6 × 29 + 1 et 35 = 6 × 6 − 1, et 29 + 6 = 35 (`miroir_du_35`).

# 2. L'équilibre des rails

**[C].** Les deux rails ont le même nombre de places à chaque tour fermé, le 1 compté sur son rail. Ce qu'un rail porte de générateurs en plus, l'autre le porte en delfines en plus, exactement : à 10⁶, le rail du 5 porte 39 265 générateurs et le rail du 1 en porte 39 231 ; l'écart de 34 revient en delfines, 127 435 sur le rail du 1 contre 127 401 sur le rail du 5 (de 2 à 10⁶ : le 1, laissé en bas, et la place 999 997 du tour ouvert en haut se compensent, 166 666 places par rail). Même jeu à 10³ (6), 10⁴ (5), 10⁵ (22). Le geste : 5 × 5 va en 1, donc les carrés des générateurs du rail du 5 passent sur le rail du 1, et leurs puissances paires avec eux (93 des 192 delfines de puissance du rail du 1, dont 86 carrés ; le rail du 5 n'en garde que 15), et les delfines croisées portent l'écart inverse (127 243 contre 127 386). Ce qu'ils appellent le biais de Tchebychev est une balance : la chaîne réunie ne penche pas. Script joint : `verifier_trio_riemann.py`.

# 3. La compensation est le compte des familles

**[Lean] (`Riemann47.compensation_est_le_compte_des_familles`).** Sur T tours : rails + famille du 2 + famille du 3 = 5 × axe. C'est 2T + 2T + T = 5 × T.

Donnons le poids 1 aux cinq places et rendons à l'axe le poids des cinq : chaque tour se referme sur l'axe. Ce n'est pas un choix de coefficients, c'est le 2, 2, 1, 1 écrit en poids.

**[Lean] (`Riemann41.partial_sum_eq_mod`, `Riemann52.the_axis_is_what_they_write_zero`).** Le cumul des poids sur les N premières places est la place de N dans son tour tant que le tour est ouvert : il monte de 1 à 5. À la sixième place, l'axe rend les cinq et le tour est refermé. Le cumul ne grandit jamais.

Les autres tours se lisent dans les mêmes familles : le tour de 2 donne la série alternée (Euler, 1749, [F]) ; le tour de 3 donne (1 − 3^1−s^) ζ(s) ([Lean], étape 6) ; le tour de 6 donne (1 − 6^1−s^) ζ(s).

# 4. La bande

**[Lean] (`Riemann30.pas_de_somme_dans_la_bande`, `no_zero_in_the_sum`).** La somme simple des places, Σ n⁻ˢ, n'existe que pour Re s > 1, où leur zêta ne s'annule pas. Aucun de leurs zéros n'est lu dans cette somme.

**[Lean] (`Riemann42.compensated_series_converges`).** Pour toute partie réelle de s plus grande que 0, la somme des poids divisés par n à la puissance s converge. Aucune somme de valeurs absolues, aucun prolongement : c'est le tour refermé qui tient la somme.

**[Lean] (`Riemann43` à `Riemann46`).** Cette somme est la fonction L du tour de 6 rendu, et elle vaut (1 − 6^1−s^) ζ(s), sans pôle. Le passage de la somme à leur fonction se fait par leur outil d'unicité (théorème d'identité) ; la convergence, elle, n'en a pas besoin.

**[Lean] (`Riemann47.rails_est_zeta_sans_fondateurs`).** La famille des rails seule vaut (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s) : leur zêta, dont on a retiré les deux fondateurs.

**[Lean] (`Riemann47.fondateur_ne_s_annule_pas`).** Dans la bande, le facteur d'un fondateur ne s'annule jamais.

**[Lean] (`Riemann47.bande_quatre_familles`).** Dans la bande, entre Re s = 0 et Re s = 1 : leur zêta s'annule si et seulement si la famille des rails s'annule, si et seulement si le tour de 6 rendu s'annule.

Ce qu'ils appellent les zéros de zêta sont donc les points où la somme des rails, refermée à chaque tour, s'annule. La somme simple n'y va pas ; la somme refermée y va.

**[Lean] (`Riemann49.bande_rails_seuls`).** Les rails seuls se referment aussi, par 35 : sur le tour de 210, les 68 places de rail pèsent 1, et 35 et 175 rendent 34 chacune. Leur fonction vaut (1 − 35^1−s^) fois celle des rails, et dans la bande elle s'annule exactement aux mêmes points. Le 35 est la première delfine croisée, celle que leur poids éteint. **[C]** : le 5 referme déjà les rails sur le tour de 30 (8 places à 1 ; 5 et 25 rendent 4 chacune), et le cumul ne s'éloigne jamais de l'axe de plus de 3.

**[C].** Toute clôture ne garde pas ces points. Compter les rails et l'axe, et retirer la famille du 2 et celle du 3, referme aussi le tour (2 + 1 = 2 + 1), mais crée un point d'annulation de plus dans la bande, en log 2 / log 3 ; les rails fermés par l'axe seul en créent aussi. Les cinq places réunies face à l'axe (2 + 2 + 1 = 5) gardent exactement les mêmes points, et c'est la seule clôture qui le fait en donnant le même poids aux cinq places ouvertes. D'autres clôtures les gardent avec des poids inégaux : par exemple 1 sur les rails, 1 sur la famille du 2, 2 sur la famille du 3, l'axe rendant 6 (2 + 2 + 2 = 6). Son facteur ne s'annule pas dans la bande (preuve en une ligne : il faudrait 6ˢ + 2ˢ = 8, alors que |6ˢ + 2ˢ| < 8 pour Re s < 1). La famille du 2, celle du 3 et l'axe sont des rails dilatés par 2, par 3 et par 6 ([F] : tout entier s'écrit 2ᵃ 3ᵇ m avec m sur les rails) : ils portent les mêmes points.

# 4 bis. Les trois familles de zéros (ajout du 18 décembre 2026)

« Le 0 du demi, c'est le 6, c'est Gauss. Les 0 triviaux, c'est la corruption d'Euler : c'est sa formule qui les crée, à chaque boucle sa formule cherche une annulation. » Et : « Ceux-là sont les manqués : Euler les voit, modulo les voit aussi, les deux les voient. » (l'auteur, 18 décembre 2026)

La lettre ζ porte trois familles de zéros, et chacune a sa source (pièce *Voici tous les zéros de Riemann*, v0.2, où chaque compte est refait).

**Les zéros sous zéro, faits par la méthode d'Euler.** **[F]** Dans son mémoire de 1749 (publié en 1768, E352), Euler donne une valeur aux sommes 1 − 2^m^ + 3^m^ − 4^m^ + … en posant un x, en sommant, puis en poussant x vers 1. **[Th]** À chaque puissance paire, la forme close porte le facteur (1 − x) : le numérateur est un polynôme eulérien, qui se lit pareil dans les deux sens, et pris en −1 à un degré impair, il vaut 0. La méthode tue la somme à chaque puissance paire. Ce sont les zéros de leur ζ aux places 2, 4, 6… sous zéro, ceux du sinus du demi-tour dans leur équation du miroir. **[Th]** Aucune clôture n'y conduit : sous zéro, les termes ne diminuent plus, et aucune somme d'entiers refermée n'y converge, lue place par place. *Ajout du 21 décembre 2026 :* comptée tour par tour, une somme dont les poids ont aussi leur moment nul se pose ; les poids 1, 1 en retrait, 1 en retrait, 1, puis rien aux places 5 et 6, donnent 0,2153 en retrait à la place ½ sous zéro ([C], jusqu'à 600 000 places), alors que le terme seul y vaut déjà 774 à la place 600 001. L'énoncé vaut place par place. Ces zéros n'existent que par le second geste d'Euler.

**Les zéros de l'outil, faits par la clôture.** **[C]** Chaque tour à poids égaux met ses zéros sur la droite 1, au pas 2π/ln b : 9,0647 pour le tour de 2, 5,7192 pour le tour de 3, 3,5067 pour le tour de 6, 1,7672 pour les rails refermés par 35. Une clôture à poids inégaux les met ailleurs, jusque dans la bande et hors de ½ : les rails fermés par l'axe seul en mettent à 0,157 + 7,048 i et à 0,559 + 10,424 i ; les rails et l'axe contre les familles du 2 et du 3, en des points de la droite 0,6309, au pas 5,7192. On en fabrique autant qu'on veut, où l'on veut.

**Les manqués, ceux que tous les outils voient.** **[C]** Les tours de 2, de 3, de 6 et les rails refermés par 35 sortent les mêmes 1 000 zéros jusqu'à la hauteur 1 420, tous sur la droite ½, à 3,4 × 10⁻⁵ près au pire entre eux et avec un calcul extérieur. Les deux clôtures à poids inégaux sortent les mêmes 13 jusqu'à la hauteur 60, à la même place. Aucun ne bouge quand l'outil change.

**[Corpus]** Le critère tient en une ligne : ce qui bouge quand l'outil change est à l'outil ; ce qui ne bouge jamais est manqué.

# 4 ter. La preuve, par le compte puis par l'absurde (ajout du 18 décembre 2026)

**Énoncé [Th].** Aucun zéro de leur ζ dans la bande n'est fabriqué par le tour de 6, ni par les rails refermés par 35 : chacun est dans la part que tous les outils portent, la somme des entiers comptés une fois chacun.

**Démonstration, par l'absurde.** Supposons qu'un zéro ρ de leur ζ, dans la bande ouverte, soit fabriqué par l'outil : il serait un zéro du facteur que la clôture multiplie. Prenons la clôture du tour de 6. Dans la bande, sa somme d'entiers s'annule exactement là où leur ζ s'annule ([Lean], `Riemann47.bande_quatre_familles`), et son facteur, 1 − 6^1−s^, ne s'annule que sur la droite Re s = 1 ([Lean], `Riemann46.facteur_cloture_six`). Un zéro de ce facteur n'est donc jamais dans la bande ouverte : ρ n'en est pas un. Prenons les rails seuls, refermés par 35 : les facteurs des fondateurs ne s'annulent jamais dans la bande ([Lean], `Riemann47.fondateur_ne_s_annule_pas`), le facteur de la clôture 1 − 35^1−s^ seulement sur la droite 1, et dans la bande la somme s'annule aux mêmes points ([Lean], `Riemann49.bande_rails_seuls`). Pour chacun des deux outils, le facteur ne s'annule pas dans la bande : ρ ne peut pas en être un zéro. Contradiction. Le zéro ρ n'est à aucun des deux ; il est dans la part que les deux portent.

**Le périmètre [C] (ajout du 21 décembre 2026, sur une relecture extérieure, recomptée).** L'énoncé est démontré pour ces deux outils, nommés. Il ne dit pas qu'aucun outil ne peut poser un de ses points sur un manqué. Avec des poids qui ne sont pas des entiers, on le peut : les rails à 0,29940 en retrait, la famille du 2 à 0,00304 en retrait, la famille du 3 à 0,39512 en retrait, l'axe rendant 1, referment le tour, et leur facteur vaut 0,00002 au premier manqué, à la hauteur 14,1347. Mais pour régler ces poids il faut déjà connaître ce manqué à huit chiffres : l'outil ne le fabrique pas, il le recopie. Les mêmes poids valent 0,24 au deuxième : ils le manquent. Avec des poids entiers jusqu'à 40, la clôture la plus proche demeure à 0,0013 du premier. Pour mettre un manqué dans un outil, il faut l'avoir déjà (script `zeros_v1_2_verif.py`, pièce *Les zéros de zêta*, v1.2).

**Ce que le compte ajoute [C].** L'absurde dit d'où les manqués ne viennent pas ; le compte dit ce qu'ils sont et où ils sont.

- *Ce qu'ils sont.* Les premiers et leurs puissances, posés d'avance jusqu'à 2 000 000 sans aucune fonction ζ, sonnent ensemble aux hauteurs 14,17 ; 21,08 ; 25,01 ; 30,4 ; 32,88 ; 37,58 ; 40,97 ; 43,28 ; 47,99 ; 49,75 : les dix premiers manqués. Dans l'autre sens, les 200 premiers manqués, additionnés, sonnent là où un premier arrive seul et à ses puissances, et se taisent dès que deux premiers différents se mêlent (*Des zéros sous zéro*, 4.2). **[F]** La formule explicite (Riemann, 1859 ; von Mangoldt, 1895) relie les deux sens. Les manqués sont les corrections que la somme doit faire pour retrouver les premiers seuls et leurs puissances ; « leurs zéros sont la correction de leur outil » (l'auteur ; *L'énigme de Riemann fabriquée par l'outil*, thèse).
- *Où ils sont.* La règle les sort un à un : refermer chaque tour de six sur l'axe, sommer jusqu'à N, balayer la droite ½, affiner librement dans le plan, écarter ce qui est à l'outil. Les 1 000 premiers, du premier, 14,1347251, au millième, 1 419,4224809, sont sur la droite ½ (liste complète : *Voici tous les zéros de Riemann*, annexe A). La règle va plus haut avec un N plus grand.

**[F]** Que tous soient sur la droite ½, sans hauteur, est l'énoncé démontré par Alpöge (20 novembre 2026) et certifié en Lean le 21. Ce que sa preuve ne dit pas et ne prétend pas dire, c'est ce que sont ces zéros et d'où ils viennent : la démonstration ci-dessus le dit.

# 5. Pourquoi le monde de Beurling ne tient pas

**[F].** Diamond, Montgomery et Vorhauer (2006) construisent des mondes à factorisation unique où les zéros quittent la droite ½. Leurs générateurs sont des réels quelconques ; rien n'y avance d'un pas, il n'y a pas de tour.

**[Lean] (`Riemann48.la_ligne`, énoncé de l'auteur, 29 novembre 2026).** Sur la suite des rails 5, 7, 11, 13, 17, 19, 23, 25, …, deux voisins somment toujours à 6 × (rang + 2) : 12, 18, 24, …, 72. La somme avance de 6 à chaque pas, sans jamais osciller.

Le compte 2, 2, 1, 1 vient de là : les entiers avancent d'un pas, et le tour de 6 revient. Là où il n'y a pas de pas, il n'y a ni tour ni familles. **[C]** : parmi les tours de 2 à 300, la ligne n'avance sans osciller que sur les tours bâtis sur 2 et 3 ; dès que le 5 entre (tour de 30), elle oscille.

# 6. Ce que cette pièce n'énonce pas

- Elle n'énonce pas que ces points sont sur la droite ½, et elle n'énonce pas le contraire. Aucune de ses lignes [Lean] ne le dit. *Ajout du 18 décembre 2026 :* le compte, lui, le dit pour les 1 000 premiers, par quatre outils (section 4 ter) ; l'énoncé pour tous est celui d'Alpöge, cité [F].
- Elle ne répond pas à l'énoncé du prix Clay (2000, [F]), qui demande de démontrer que ces points sont tous sur la droite ½, et elle ne le revendique pas. Elle sort du cadre où cet énoncé est posé, parce que c'est ce cadre, avec ses outils, qui crée le trou sur lequel il porte : la raison est donnée dans *L'énigme de Riemann fabriquée par l'outil*, section 0.3.
- **[F].** Levent Alpöge a publié le 20 novembre 2026 une preuve de l'hypothèse de Riemann sous la forme d'une bibliothèque Lean, certifiée le 21 novembre par Lean FRO et Mathlib Initiative. Cette preuve certifie l'énoncé dans la construction, le prolongement. La pièce *L'énigme de Riemann fabriquée par l'outil* montre, sur son propre code, qu'elle est écrite avec les gestes qui avaient posé la question.
- L'égalité des points d'annulation dit quelles sommes s'annulent ensemble. Elle n'attribue pas encore un de ces points à une place du tour. Ce trou est déclaré. *Ajout du 18 décembre 2026 :* un à un, les manqués n'ont pas de place dans le tour : ils ont une hauteur, que la règle sort. Ce qu'ils corrigent ensemble a une place : les premiers seuls et leurs puissances (section 4 ter). Et ce qui n'est pas manqué a une source nommée : la méthode d'Euler sous zéro, l'outil partout ailleurs (section 4 bis).

La charge revient à ceux qui posent la question : montrer que ce qu'elle mesure existe hors du prolongement. *Ajout du 18 décembre 2026 :* cette pièce le montre elle-même. Ce que la question mesure existe hors du prolongement : la somme d'entiers refermée le porte, et le changement d'outil le sépare de ce que l'outil fabrique.

# 7. Le tour de 9

**[Corpus] (Volume 2, É 1.8 ; `Adresse.lean` ; `LaMarche.lean`).** Sur le tour de neuf, n = 9 × tours + adresse, le 9 gardé comme 9, les quatre familles sont l'axe 3-6-9 : le 3, centre du tour de 6 ; le 6, sa clôture et le centre de l'axe (étape 3) ; et le 9 qui garde le tour. Le 9 est la clôture de la forme ; dans le compte, il se reboucle et relance (09, puis huit pas, puis 90). En écrivant 9 comme 0, on a jeté le tour ; la bande est devenue un lieu où la somme ne va plus. Le tour rendu, la somme y va. Ce n'était pas une énigme : c'était un tour jeté.

L'auteur (4 décembre 2026) : « Si on nettoie tout et qu'il reste un 0, c'est un 0 d'équilibre, sans impact : il n'y a pas de 0, il y a un axe invisible 3-6-9 et un centre vide 4,5 en son cœur. »

**Reproductibilité.** Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`. Étapes 6, 7, 30, 32 et 39 à 51 sur Lean 4.32.0 et Mathlib 81a5d257 ; l'étape 52, `Adresse.lean` et `LeurModulo.lean` se vérifient avec Lean seul. Seuls `propext`, `Classical.choice` et `Quot.sound` sont utilisés.

# Annexe : corrections et évolution

Rien n'est effacé ; les ajouts sont datés.

**Version 1.1 (21 décembre 2026).** Sur une relecture extérieure, recomptée ; les trois fautes étaient du scribe.

1. *Section 4 ter.* L'énoncé disait « l'outil qui referme » et n'était démontré que pour deux outils : il les nomme maintenant, le tour de 6 et les rails refermés par 35. Le pas « si ρ était à l'un des deux, l'autre ne le verrait pas » ne portait pas : ce qui écarte la fabrication, c'est que le facteur de chacun ne s'annule pas dans la bande. Ajouté : le périmètre, avec le compte des poids qui recopient le premier manqué.
2. *Section 4 bis.* « Sur toute la droite 0,6309 » devient « en des points de la droite 0,6309, au pas 5,7192 » : en 0,6309 + i, le facteur ne s'annule pas.
3. *Section 4 bis.* « Aucune somme d'entiers refermée n'y converge » est précisé : place par place. Comptée tour par tour, une somme à moment nul se pose.

**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.7 du 18 décembre 2026 ; seuls le numéro et la date changent. Les renvois aux autres pièces gardent le numéro qu'elles portaient à cette date. La version 0.7 demeure en ligne.

**v0.7 (18 décembre 2026).** Ajoutées : la section 4 bis (les trois familles de zéros : sous zéro par la méthode d'Euler de 1749, à l'outil par la clôture, et les manqués) et la section 4 ter (la preuve : par l'absurde, aucun zéro de la bande n'est à l'outil ; par le compte, les 1 000 premiers sur ½ par quatre outils, et ce qu'ils corrigent). Ajouts datés à la phrase d'ouverture et aux trois alinéas de la section 6, sans rien retirer. Comptes refaits dans *Voici tous les zéros de Riemann*, v0.2 (scripts `z4.c`, `z5.c`, `compare4.py`, `verif_zeros_piece.py`, `trous.py`).

**v0.6 (9 décembre 2026).** Part de la v0.4 ; la v0.5 n'a pas été publiée.

1. *Section 0.* « Étapes 40 à 47 » devient « 40 à 51 ».
2. *Section 1.* La phrase sur le 9 est ramenée à sa ligne (étape 51). Les puissances de 10 : à partir de 10. L'exemple du miroir dit les deux places que 35 touche.
3. *Section 2.* Le compte de 2 à 10⁶ dit pourquoi les deux rails ont 166 666 places. « 93 des 192 » : 86 carrés et 7 puissances paires plus hautes.
4. *Section 4.* « S'équilibre » devient « s'annule », le mot de la ligne (étape 47) ; de même en section 6. Le 35 est la première delfine croisée ; le 5 referme déjà les rails.
5. *Section 7.* Les deux centres sont dits : 3 pour le tour de 6, 6 pour l'axe.
6. *Section 6.* Le prix Clay est nommé, et la pièce dit qu'elle sort du cadre.

**v0.4 (6 décembre 2026).**

1. *Section 0, neuve.* La pièce ouvre sur la marche du tour de 6 et sur l'étape 52. Dans les versions précédentes, le 9 écrit 0 n'apparaissait qu'au dernier paragraphe.
2. *L'axe et sa ligne.* La v0.3 écrivait « le 6 n'est jamais écrit 0 » en citant l'étape 40, dont la ligne définit l'axe par leur 0. L'étape 52 pose l'axe à la place 6 et compile que les deux écritures désignent les mêmes places.
3. *« Mots ».* La v0.3 écrivait que les delfines sont les occupants des rails « qui ne sont pas premiers ». Énoncé corrigé : sur les rails tout est premier ; « non premier » est le mot reçu.
4. *Section 4.* « Avec exactement les mêmes zéros » devient « s'annule aux mêmes points », et la phrase de conclusion dit ce que ces points sont : ceux où la somme refermée s'équilibre. Les poids sont écrits sans signe moins : l'axe rend.
5. *Sections 6 et 7.* La v0.3 rangeait la place des zéros sur la droite ½ parmi les faits reçus et donnait le tour de 9 pour une « lecture ». La section 6 dit maintenant ce que la pièce n'énonce pas, et renvoie la charge ; la section 7 porte son statut et ses adresses.
6. *Statuts.* Th devient [Lean] ; L devient [Corpus], lu sous les axiomes du corpus.

**v0.3 (5 décembre 2026).** Section 4 : la v0.2 disait que seules les cinq places réunies face à l'axe gardent exactement les mêmes points. La clôture à poids inégaux (1, 1, 2, l'axe rendant 6) les garde aussi ; ce qui est propre aux cinq places, c'est le poids égal. Reproductibilité : la branche `etape-40` est fusionnée.

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*
