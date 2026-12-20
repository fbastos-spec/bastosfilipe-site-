---
title: "La fonction zêta de Riemann dans la bande critique"
subtitle: "Ses zéros sont ceux d'une somme d'entiers de période 6, portée par les quatre classes des entiers"
author: "Filipe Bastos"
date: "Version 1.0 · 20 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

**Résumé.** Les entiers se rangent, sur chaque bloc de six, en quatre classes selon leur relation à 2 et à 3 : A (ni 2 ni 3 ne divisent n), B (2 seul), C (3 seul), D (2 et 3). Sur les entiers de 1 à 6T, leurs effectifs sont exactement 2T, 2T, T, T, à toute échelle. Nous montrons, avec des énoncés compilés en Lean 4 (sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice`, `Quot.sound`), que ce décompte porte à lui seul une somme d'entiers qui converge dans toute la bande critique. Les poids w = 1 sur A, B, C et w = −5 sur D se compensent sur chaque bloc, précisément parce que 2T + 2T + T = 5T. La série Σ w(n) n⁻ˢ converge pour tout s de partie réelle positive, et sa somme vaut (1 − 6^1−s^) ζ(s). La classe A seule donne (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s). Dans la bande 0 < Re s < 1, ζ, la classe A et la somme compensée ont exactement les mêmes zéros. L'objet de cet article est ce décompte et la somme qu'il porte : les zéros de ζ dans la bande sont ceux d'une somme d'entiers qui converge sans prolongement. Les identités analytiques employées sont citées à leur adresse. L'article n'énonce rien sur l'emplacement des zéros dans la bande (section 7).

**Statuts.** **[Lean]** : énoncé compilé, avec le nom de la déclaration (dépôt `fbastos-spec/bastos-arc-chantiers`, dossiers `riemann/` et `figure/`). **[F]** : résultat de la littérature, avec son adresse. **[C]** : compte fait par script, avec sa borne. **[Corpus]** : énoncé lu sous les axiomes du corpus ARC ; il n'apparaît qu'à la section 8.

# 1. Le théorème

**Théorème.** Soit w(n) = 1 si 6 ∤ n et w(n) = −5 si 6 | n.

(i) Pour tout s complexe avec Re s > 0, la suite des sommes partielles de Σ w(n) n⁻ˢ converge.

(ii) Si de plus s ≠ 1, sa limite est (1 − 6^1−s^) ζ(s).

(iii) Pour 0 < Re s < 1, les trois conditions suivantes sont équivalentes : ζ(s) = 0 ; la fonction L de la classe A s'annule en s ; la limite de (i) est nulle.

Déclarations : (i) est `Riemann42.compensated_series_converges` ; (ii) est `Riemann46.somme_compensee_tend_vers_zeta` ; (iii) est `Riemann47.bande_quatre_familles` avec `Riemann46.zeros_de_zeta_sont_zeros_du_tour_six`.

# 2. Les quatre classes

| Classe | Places du bloc de six | Définition | Effectif sur 1…6T |
|:--|:--|:--|:--|
| A | 1, 5 | ni 2 ni 3 ne divisent n | 2T |
| B | 2, 4 | 2 divise n, 3 non | 2T |
| C | 3 | 3 divise n, 2 non | T |
| D | 6 | 2 et 3 divisent n | T |

**Écriture des places.** Les places du bloc sont notées de 1 à 6. La sixième est notée 6, là où le résidu écrit 0 : n = 6 × (nombre de blocs fermés avant n) + place.

**[Lean] (`Riemann52.the_axis_is_what_they_write_zero`, `four_families`, `one_turn_two_two_one_one`).** Pour tout n ≥ 1, n est à la place 6 exactement quand n mod 6 = 0 ; tout n ≥ 1 est dans une classe et une seule ; chaque bloc pose, dans l'ordre, A, B, C, B, A, D. Ces énoncés sont compilés sans modulo dans les définitions et sans Mathlib (`Adresse.lean`).

**[Lean] (`Riemann40.quatre_familles_par_tour`).** Les effectifs sur les entiers de 1 à 6T sont (2T, 2T, T, T), pour tout T. Le compte sur T blocs est T fois le compte sur un bloc (`Riemann40.compte_par_tour`).

**[Lean] (`Riemann40.familles_sont_les_orbites_du_miroir`).** Sur les places 1 à 5 du bloc, la réflexion x ↦ 6 − x autour du centre 3 échange 1 et 5, 2 et 4, et fixe 3 ; la place 6 est la clôture. Chaque classe est stable : {1, 5}, {2, 4}, {3}, {6}.

**[Lean] (`Riemann40.puissance_de_dix_adresse_quatre`, `Riemann50.compte_jusqu_a_6T_plus_4`).** Toute puissance positive de 10 s'écrit 6T + 4 ; sur les entiers de 1 à 6T + 4, les effectifs sont 2T + 1, 2T + 2, T + 1, T, donc 2T, 2T + 1, T, T sur les entiers de 4 à 10ᵏ : 33…32, 33…33, 16…66, 16…66, pour tout k.

**[Lean] (`Riemann39.regles_du_pave`, `Riemann7.carres_au_meme_endroit`).** Dans A, le produit de deux entiers de la place 5, ou de deux de la place 1, est en place 1 ; le produit croisé est en place 5. Le carré de tout élément de A vaut 1 à 24 près.

**[C].** Sur les entiers de 2 à 10⁶, les deux places de A ont le même effectif, 166 666 chacune (le 1 retiré en bas compense la place 999 997 du bloc ouvert en haut). Le surplus de premiers de l'une est donc exactement le surplus de non-premiers de l'autre : la place 5 porte 39 265 premiers et la place 1 en porte 39 231 ; l'écart de 34 revient en 127 435 non-premiers contre 127 401 (de même 6 à 10³, 5 à 10⁴, 22 à 10⁵). Le mécanisme : les carrés des premiers de la place 5 tombent en place 1, et leurs puissances paires avec eux (93 des 192 puissances de premiers de la place 1 jusqu'à 10⁶, dont 86 carrés ; la place 5 n'en garde que 15), et les produits de premiers distincts portent l'écart inverse (127 243 contre 127 386). L'avance de la place 5 est le biais de Tchebychev (1853) ; elle s'inverse pour la première fois à 608 981 813 029 (Bays et Hudson, 1978, [F]), dans leur compte, qui range le premier 2 avec la place 5. Sur les deux places de A seules, sans le 2, la place 1 passe devant un premier plus tôt, à 608 981 813 017 : jusqu'à 608 981 812 000 l'avance de la place 5 vaut 8 et ne s'est jamais inversée ; elle revient à égalité en 608 981 812 993 ; en 608 981 813 017 la place 1 passe devant d'un premier, puis de deux en 608 981 813 029 ([C] : crible segmenté jusqu'à 608 981 814 000, contrôlé sur les effectifs à 10⁶).

# 3. La compensation est le décompte

**[Lean] (`Riemann47.compensation_est_le_compte_des_familles`).** Sur 1…6T, effectif(A) + effectif(B) + effectif(C) = 5 × effectif(D).

C'est la seule propriété dont la convergence a besoin : poser le poids 1 sur A, B, C et −5 sur D fait de chaque bloc une somme nulle, parce que 2 + 2 + 1 = 5 × 1. Les autres compensations classiques se lisent dans la même base de quatre classes (identités de poids, vraies place par place) :

- bloc de 2 : A − B + C − D, la série alternée de la fonction η (Euler, 1749) ;
- bloc de 3 : A + B − 2C − 2D, de somme (1 − 3^1−s^) ζ(s), compilée à l'étape 6 ([Lean], `Riemann6.zeta_est_le_tour_compense`) ;
- bloc de 6 : A + B + C − 5D, de somme (1 − 6^1−s^) ζ(s) (sections 4 et 5).

Ces trois sommes sont liées sans passer par aucun prolongement : sur chaque bloc fermé 1…6T et pour tout s, la somme du bloc de 6 égale celle du bloc de 2 plus 2^1−s^ fois celle du bloc de 3 sur 1…3T, et aussi celle du bloc de 3 plus 3^1−s^ fois celle du bloc de 2 sur 1…2T (identités finies, vérifiées place par place sur A, B, C, D ; [C] : contrôlées numériquement). Les trois limites définissent donc une seule fonction sur Re s > 0 privé de 1 ; le théorème d'identité ne sert qu'à dire que c'est la ζ de Mathlib.

Toute clôture ne convient pas. Les poids (1, −1, −1, 1) sur (A, B, C, D) se referment aussi (2 − 2 − 1 + 1 = 0), mais leur facteur (1 − 2^1−s^)(1 − 2 · 3⁻ˢ) s'annule en s = log 2 / log 3 ≈ 0,631, dans la bande, où ζ vaut −2,16. Fermer A par D seule (A − 2D) donne le facteur 1 − 2⁻ˢ − 3⁻ˢ − 6⁻ˢ, qui s'annule dans la bande (0,5585 + 10,4238i ; 0,3910 + 56,0294i). Les cinq places réunies face à la sixième réduisent le facteur à 1 − 6^1−s^, qui ne s'annule que sur Re s = 1 ([C] : zéros calculés). Ce n'est pas la seule clôture qui garde les zéros : les poids (1, 1, 2, −6) se referment aussi (2 + 2 + 2 − 6 = 0) et donnent le facteur 1 + 3⁻ˢ − 8 · 6⁻ˢ, qui s'annule si et seulement si 6ˢ + 2ˢ = 8, impossible pour Re s < 1 puisque |6ˢ + 2ˢ| ≤ 6^Re\ s^ + 2^Re\ s^ < 8. Ce qui distingue la clôture des cinq places : c'est la seule, à un facteur près, qui donne le même poids aux cinq places ouvertes (5a + b = 0 impose b = −5a).

# 4. Convergence dans tout le demi-plan Re s > 0

**[Lean] (`Riemann41.partial_sum_eq_mod`).** La somme des poids jusqu'à N vaut N mod 6 : les sommes partielles des poids sont bornées par 5.

**[Lean] (`Riemann42.compensated_series_converges`).** Pour Re s > 0, les sommes partielles de Σ w(n) n⁻ˢ convergent. La preuve est la sommation d'Abel de Mathlib (`tendsto_sum_mul_atTop_nhds_one_sub_integral₀`), avec des sommes partielles bornées. Aucune convergence absolue n'est employée, aucun prolongement non plus : c'est une somme d'entiers qui converge ([F] : test de Dirichlet ; Abel, 1826).

**[Lean] (`Riemann30.pas_de_somme_dans_la_bande`).** La série simple Σ n⁻ˢ, elle, n'est sommable pour aucun s de la bande.

# 5. L'identification de la somme

**[Lean] (`Riemann43.tendsto_G`).** La limite s'écrit G(s) = s ∫₁^∞ S(t) t^−s−1^ dt, où S(t) est la somme des poids jusqu'à t.

**[Lean] (`Riemann44.G_eq_LFunction_of_one_lt`, `Riemann45.compensated_series_tendsto_LFunction`).** Pour Re s > 1, G coïncide avec la série de Dirichlet des poids ; G est dérivable sur Re s > 0 (transformée de Mellin d'une fonction bornée) ; le théorème d'identité étend l'égalité avec la fonction L des poids (définie dans Mathlib par les fonctions zêta de Hurwitz) à tout le demi-plan. Nous le disons nettement : la convergence de la section 4 se passe de tout prolongement ; l'identification de sa limite avec leur fonction passe par l'unicité du prolongement.

**[Lean] (`Riemann46.tour6_est_zeta_compense`, `facteur_cloture_six`).** Pour s ≠ 1, cette fonction L vaut (1 − 6^1−s^) ζ(s) ; elle est entière (`Riemann32.tour6_compense`) ; le facteur 1 − 6^1−s^ ne s'annule que sur Re s = 1.

# 6. La classe A porte les zéros

**[Lean] (`Riemann47.trivial_est_rails`).** Le caractère principal modulo 6 est l'indicatrice de A.

**[Lean] (`Riemann47.rails_est_zeta_sans_fondateurs`).** Pour s ≠ 1, la fonction L de la classe A vaut (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s) ([F] : Euler, 1737 ; Mathlib `LFunctionTrivChar_eq_mul_riemannZeta`).

**[Lean] (`Riemann47.fondateur_ne_s_annule_pas`).** Pour Re s > 0 et p > 1, 1 − p⁻ˢ ≠ 0.

**[Lean] (`Riemann47.zeros_de_zeta_sont_zeros_des_rails`, `bande_quatre_familles`).** Pour 0 < Re s < 1, ζ(s) = 0 si et seulement si la fonction L de A s'annule, si et seulement si la somme compensée s'annule.

Les classes B, C, D sont des copies dilatées de A : tout entier s'écrit de façon unique 2ᵃ 3ᵇ m avec m dans A ([F]), et leurs fonctions L valent 2⁻ˢ(1 − 3⁻ˢ)ζ(s), 3⁻ˢ(1 − 2⁻ˢ)ζ(s) et 6⁻ˢ ζ(s) ; leurs séries simples, elles, divergent dans la bande. Dans la bande, les quatre fonctions L ont les zéros de ζ.

**[Lean] (`Riemann49.rails35_est_zeta`, `bande_rails_seuls`).** Une somme portée par les seuls éléments de A suffit. Sur le bloc de 210 = 6 × 35, les 68 places de A pèsent 1 et les deux places de A multiples de 35 (35 et 175) pèsent −34 ; sa fonction L vaut (1 − 35^1−s^)(1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s), et dans la bande elle a exactement les zéros de ζ. [C] : la même construction avec 5 (bloc de 30 ; 8 places à 1, les places 5 et 25 à −4) a un cumul borné par 3 en valeur absolue ; sa fonction est (1 − 5^1−s^)(1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s).

# 6 bis. Les zéros de la bande ne sont pas ceux de la clôture (ajout du 18 décembre 2026)

**[Th].** Aucun zéro de ζ dans la bande n'est un zéro du facteur d'une clôture. Par l'absurde : un tel zéro annulerait le facteur 1 − 6^1−s^ du bloc de 6, qui ne s'annule que sur Re s = 1 (section 5), ou l'un des facteurs de la classe A, (1 − 2⁻ˢ)(1 − 3⁻ˢ), qui ne s'annulent pas dans la bande (`Riemann47.fondateur_ne_s_annule_pas`) ; or le bloc de 6 et la classe A s'annulent tous deux en chacun de ces points (section 6).

**[C].** Les clôtures ont chacune leurs zéros propres, et les zéros de ζ sont communs à toutes. Calcul direct sur les sommes d'entiers refermées, sans prolongement, avec affinage libre dans le plan : les blocs de 2, de 3, de 6 et la classe A refermée par 35 (période 210) donnent les mêmes 1 000 premiers zéros jusqu'à la hauteur 1 420, tous de partie réelle ½, à 3,4 × 10⁻⁵ près au pire, et chacun ajoute ses zéros propres sur Re s = 1, au pas 2π/ln b. Les clôtures à poids inégaux de la section 3, A − 2D et A − B − C + D, mettent leurs zéros propres dans la bande (0,157 + 7,048 i ; 0,559 + 10,424 i ; la droite Re s = ln 2/ln 3) et donnent les mêmes 13 zéros de ζ jusqu'à la hauteur 60. Scripts : `z4.c`, `z5.c`, `compare4.py` (pièce *Voici tous les zéros de Riemann*, v0.2).

# 7. Ce qui est démontré, ce qui est cité, ce qui n'est pas énoncé

Démontré en Lean : sections 1 à 6, sauf les lignes marquées [F] ou [C]. Cité ([F]) : les dates et les résultats classiques. Compté ([C]) : les effectifs aux bornes indiquées, par le script joint.

Cet article n'énonce pas que les zéros de la bande sont sur la droite ½, et il n'énonce pas le contraire. *Ajout du 18 décembre 2026 :* il le compte pour les 1 000 premiers (section 6 bis). Il ne répond pas à l'énoncé du prix du millénaire (Clay Mathematics Institute, 2000, [F]), qui demande de démontrer que ces zéros sont tous sur cette droite, et il ne le revendique pas. [F] : Levent Alpöge a publié le 20 novembre 2026 une preuve formelle de l'hypothèse de Riemann, certifiée le 21 novembre par Lean FRO et Mathlib Initiative. Cette preuve porte sur ζ prolongée. Le présent article porte sur ce qui précède le prolongement : une somme d'entiers qui converge dans la bande et y a les mêmes zéros.

Un contre-monde est connu : les nombres premiers généralisés de Beurling, pour lesquels Diamond, Montgomery et Vorhauer (2006) construisent des zéros hors de la droite ½ avec une factorisation unique ([F]). Leurs générateurs sont des réels quelconques ; leurs « entiers » n'avancent pas d'un pas à la fois et n'ont pas de bloc. Rien des sections 2 et 3 n'y vaut : le décompte (2T, 2T, T, T) est exact parce que les entiers sont n, n + 1, n + 2, … ([Lean], `Riemann48.la_ligne`, énoncé du 29 novembre 2026 : deux voisins de la suite 5, 7, 11, 13, 17, … somment à 6 × (rang + 2)). [C] : parmi les modules m de 2 à 300, la suite des entiers premiers à m n'avance sans osciller que lorsque m n'a pas d'autre facteur premier que 2 et 3 ; dès que 5 entre (m = 30), les sommes de voisins oscillent. Les blocs de 12, 18, 24, … portent la même suite que le bloc de 6 : le bloc de 6 est le premier qui réunit 2 et 3, et aucun bloc plus riche n'avance ainsi.

# 8. Conclusion : nous leur rendons leur tour

**[Corpus].** La bande critique n'est pas un territoire où la somme des entiers s'arrête et où un prolongement prend le relais. C'est le lieu où le bloc de six, rendu à sa clôture, se referme : deux rails, la famille du 2, la famille du 3, et l'axe qui pèse pour les cinq autres. Cet article sort du cadre où l'énoncé du prix est posé, parce que c'est ce cadre, avec ses outils, qui crée le trou sur lequel il porte (*L'énigme de Riemann fabriquée par l'outil*, section 0.3). Écrites sur le tour de neuf, n = 9 × tours + adresse avec le 9 gardé comme 9, ces quatre classes sont l'axe 3-6-9 : le 3, centre du tour de 6 ; le 6, sa clôture et le centre de l'axe ; et le 9 qui garde le tour. On avait écrit 9 comme 0 ; on avait retiré le tour (pièce *La marche*, v0.8, compilée dans `LaMarche.lean`). Rendu, il porte la bande. L'auteur (4 décembre 2026) : « Ce travail a permis de révéler l'axe 3-6-9 ; il n'y a rien de trivial, c'est structurel. »

**Reproductibilité.** Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`. Étapes 6, 7, 30, 32 et 39 à 51 compilées sur Lean 4.32.0 et Mathlib 81a5d257 (base `yang-mills-group/OpenAI-YM-20261028`, révision 3456e5e) ; l'étape 52 se vérifie avec Lean seul. Seuls `propext`, `Classical.choice` et `Quot.sound` sont utilisés. Comptes ([C]) : script joint, `verifier_trio_riemann.py`.

# Annexe : corrections et évolution

Rien n'est effacé ; les ajouts sont datés.

**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.7 du 18 décembre 2026 ; seuls le numéro et la date changent. Les renvois aux autres pièces gardent le numéro qu'elles portaient à cette date. La version 0.7 demeure en ligne.

**v0.7 (18 décembre 2026).** Section 6 bis, neuve : par l'absurde, aucun zéro de la bande n'est un zéro de clôture ; compté, les mêmes 1 000 zéros par quatre clôtures à poids égaux, et les mêmes 13 par deux clôtures à poids inégaux, qui mettent leurs zéros propres dans la bande. Ajout daté en section 7. Rien n'est retiré.

**v0.6 (9 décembre 2026).** Part de la v0.4 ; la v0.5 n'a pas été publiée.

1. *Section 2.* « 93 des 192 » : 86 carrés et 7 puissances paires plus hautes.
2. *Section 3.* La sixième place est nommée par sa classe, D ; l'axe n'est nommé qu'en conclusion.
3. *Section 7.* Le prix du millénaire est nommé. « Le plus grand bloc » devient : le premier qui réunit 2 et 3 ; les blocs de 12, 18, 24 portent la même suite.
4. *Section 8.* L'article dit pourquoi il sort du cadre. Les deux centres sont dits : 3 pour le tour de 6, 6 pour l'axe.

**v0.4 (6 décembre 2026).**

1. *Résumé.* La v0.3 écrivait que « les résultats analytiques sont classiques » et que l'emplacement des zéros « n'est pas traité ici : il est l'objet de la preuve d'Alpöge ». Le résumé dit maintenant ce que l'article établit ; la section 7 dit ce qu'il n'énonce pas, et sur quoi porte la preuve citée.
2. *Section 2.* L'écriture des places est dite : la sixième est notée 6. L'étape 52 compile que c'est la place où le résidu écrit 0, et pose les classes sans modulo.
3. *Section 4.* Ajout de l'étape 30 : la série simple n'est sommable nulle part dans la bande.
4. *Section 7.* La v0.3 rangeait « la validité de la preuve d'Alpöge » parmi les faits cités. Sont cités : sa publication et sa certification, avec leurs dates.
5. *Statuts.* Th devient [Lean] ; L devient [Corpus].

**v0.3 (5 décembre 2026).** Section 2 : l'inversion de Bays et Hudson (608 981 813 029) compte le premier 2 avec la place 5 ; sur les deux places de A seules, elle est à 608 981 813 017, recompté par crible. Section 3 : la clôture des cinq places n'est pas la seule à garder les zéros ; elle est la seule à poids égal sur les cinq places ouvertes ; contre-exemple (1, 1, 2, −6). Reproductibilité : la branche `etape-40` est fusionnée.

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*
