---
title: "L'énigme de Riemann fabriquée par l'outil"
subtitle: "Comment la question a été posée, coupe par coupe, et pourquoi la solution est faite des mêmes coupes"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Version 1.0 · 20 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

**Thèse : le prolongement est le gap.** Là où sont leurs zéros, la somme simple des entiers n'existe pas ([Lean], étape 30) ; leur fonction y est fixée par une exigence de dérivabilité, non par un compte ([Lean], étape 31). « Leurs zéros sont la correction de leur outil » (l'auteur). Le tour de 6 rendu, l'axe gardé comme 6, une somme d'entiers va dans toute la bande et s'y annule exactement aux mêmes points ([Lean], étapes 46, 47 et 52). Deux choses portent le mot zéro. Les premières ont une adresse. Sur une delfine croisée, à partir du deuxième tour, les deux poids de leur outil valent 0 ensemble, et les deux fondateurs demeurent ([Lean], étape 15) ; sur les rails, tout zéro de leur liste contient le carré d'un générateur, et ce carré tombe à droite, à la place 1 du tour de 24 ([Lean], étape 7). C'est ce que la coupe a barré qui revient. Les secondes sont les points où leur fonction s'annule dans la bande. Un à un, aucun n'a de place. Ensemble, ils sonnent là où un premier arrive seul, à ses puissances, et se taisent sur les delfines croisées ([C], *Des zéros sous zéro*, 4.2 : 200 zéros, de 2 à 63) : ils redessinent ce que le poids garde et ce qu'il éteint. Ils sont la correction de l'outil, non une propriété des nombres. L'énigme n'était pas dans les nombres : elle a été fabriquée par les coupes. *Ajout du 18 décembre 2026 :* ce que l'outil fabrique et ce qu'il manque se séparent au compte. L'outil fabrique les zéros sous zéro (la méthode d'Euler de 1749) et les zéros de sa clôture, où il veut, jusque dans la bande ; les zéros de la bande que tous les outils voient, et qu'aucun n'annule, sont les manqués : ce que l'outil corrige sans le savoir, les premiers seuls et leurs puissances (section 8). Cette pièce les suit une à une, montre que la preuve qui a répondu à la question (Alpöge, 20 novembre 2026, certifiée en Lean le 21) est écrite avec les mêmes coupes, et montre ce qu'on lit quand on ne coupe pas.

**Statuts.** **[Th]** : démontré dans la pièce ou dans la pièce citée, ligne par ligne. **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes standards (dépôt `fbastos-spec/bastos-arc-chantiers`). **[C]** : compté par script. **[F]** : fait reçu, daté. **[Corpus]** : lu sous les axiomes du corpus, avec son adresse. **[A]** : axiome de l'auteur, daté. Un énoncé [Lean] dit exactement ce que dit sa ligne.

# 0. Avant la preuve : ce que veut dire résoudre une question

Cette section ouvre chacune des preuves du corpus sur les problèmes du millénaire. Elle dit, dans les termes de la logique reçue, ce qu'une preuve certifie, et comment une question se résout quand c'est la question qui est en cause. Elle est la même, mot pour mot, dans chacune de ces preuves, sauf la sous-section 0.3, les renvois de section et les alinéas qui commencent par « Pour ce problème ».

## 0.0 L'axiome du 5 décembre 2026

**[A] (l'auteur, 5 décembre 2026).** « Une preuve n'existe jamais en dehors d'une structure réelle. »

Toute preuve a sa géométrie fermée, ses liaisons relationnelles, son volume et sa logique. Elle n'est pas une suite de signes qui tiendrait seule : elle tient dans une structure, et c'est la structure qui la porte. Une preuve doit donc passer tout paradigme : si elle ne vaut que dans le cadre qui l'a écrite, elle certifie ce cadre et rien d'autre. La règle de méthode qui en découle est de l'auteur aussi : rien ne se prouve par empilement de cas ; tout se prouve par la contrainte de structure.

L'axiome va plus loin que Popper et plus loin que Kuhn. Popper (*Logik der Forschung*, 1934, [F]) garde la chute et jette le relèvement : chez lui tout est conjecture, et le sol devient une décision (Volume 5, chapitre 11, [11.4]). Kuhn (*La Structure des révolutions scientifiques*, 1962, [F]) attache la preuve au paradigme qui la reçoit. L'axiome demande l'inverse : qu'elle passe d'un paradigme à l'autre sans se défaire, parce que la structure qui la porte n'appartient à aucun.

## 0.1 Ce qu'une preuve certifie

Une preuve est une chaîne. Elle part d'axiomes posés et avance pas après pas, chaque pas autorisé par une règle, jusqu'à une conclusion. Elle garantit que la conclusion découle des axiomes. Elle ne garantit rien des axiomes eux-mêmes : ils se posent (Volume 6, *L'Histoire de la Preuve*, É 3.2). Une preuve valide certifie donc qu'un énoncé est conforme à une construction ; elle ne certifie pas que la construction décrit l'objet. Si la construction est saine, la preuve certifie du sain. Si la construction a jeté une donnée, la preuve certifie ce qui manque de cette donnée, avec la même rigueur.

La logique l'a établi d'elle-même, en trois théorèmes ([F], Volume 6, É 3.5).

- **Gödel (1931).** Un système formel cohérent qui contient l'arithmétique ne démontre pas sa propre cohérence, et il existe des énoncés vrais qu'il ne démontre pas.
- **Gentzen (1936).** La cohérence de l'arithmétique se démontre, mais seulement par un principe pris hors du système et plus fort que lui.
- **Tarski (1933).** La vérité arithmétique ne se définit pas dans le langage de l'arithmétique.

La preuve ne fonde ni sa cohérence ni sa vérité ; elle se fonde toujours d'ailleurs. Juger une question, c'est donc d'abord juger la construction dans laquelle elle est posée.

## 0.2 Résoudre, et rendre non avenue

Une question se ferme de deux façons. Résoudre, c'est valider la question et lui donner la réponse qu'elle demande, dans son cadre. Rendre **non avenue** (Volume 5, *Les Grands Problèmes*, chapitre 12, §0), c'est démontrer que la question fut posée dans un cadre auquel il manquait une donnée, nommer cette donnée, la dater, démontrer ce qu'elle rend, et montrer qu'une fois rendue la question ne se pose plus sous sa forme reçue : elle interrogeait l'instrument et non l'objet. Le second geste est plus exigeant que le premier : quatre choses sont demandées, et les sections 1 à 5 les donnent.

## 0.3 Sortir du cadre pour juger la somme et son prolongement

Il faut dire pourquoi cette pièce regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur fonction ζ(s) est d'abord une somme, un terme par entier, et un produit, un facteur par nombre premier (Euler, 1737, [F]). Somme et produit ne sont définis que pour Re s > 1, où ζ ne s'annule pas ([Lean], étape 30). Leur question, elle, est posée dans la bande, là où ni la somme ni le produit ne parlent. Pour y parler, ils sortent de la somme : ils prennent le prolongement (Riemann, 1859, [F]), que fixe une exigence de dérivabilité et non un compte ([Lean], étape 31). Leur cadre commence donc par un pas hors de l'objet qu'il nomme. Dans Birch et Swinnerton-Dyer, ce pas est cité ; ici, il est compilé.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que calculer avec le prolongement, donc tenir pour acquis ce qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

C'est aussi ce qui situe la certification du 21 novembre 2026. Lean certifie qu'un énoncé découle des axiomes et des définitions de Mathlib ; dans Mathlib, ζ est le prolongement. La certification porte donc sur la construction, comme toute preuve (section 0.1). Elle ne dit pas, et ne prétend pas dire, que cette construction est le compte des entiers.

**Le prix Clay.** L'énoncé du prix du millénaire (Clay Mathematics Institute, 2000 ; texte officiel d'Enrico Bombieri, [F]) demande de démontrer que les zéros non triviaux de ζ ont tous pour partie réelle ½. Cette pièce ne répond pas à cette demande et ne la revendique pas. Elle sort du cadre où la demande est posée, pour une raison qu'elle montre aux sections 1 à 4 : c'est ce cadre, avec ses outils, qui crée le trou sur lequel porte la demande. La coupe jette le rang et les tours (section 1) ; la somme des nombres n'existe plus là où l'on cherche les zéros ([Lean], étape 30) ; la fonction y est fixée par l'outil, non par un compte ([Lean], étape 31) ; et le trou ainsi fait est pris pour une propriété des nombres. Une réponse donnée dans ce cadre, même certifiée, certifie le cadre (section 0.1). Elle ne dit pas d'où vient le trou.

Cette pièce sort de la même façon. Elle ne calcule pas dans leur prolongement. Elle regarde, sur les entiers et sur leur propre code, ce que chaque coupe retire avant que la fonction soit formée, et ce qu'on lit quand on ne coupe pas.

## 0.4 Trois marques d'un énoncé posé dans un cadre en cause

Les énoncés du prix du millénaire sont écrits dans une langue qui change l'objet en route sans changer son nom (Volume 5, chapitre 1). Trois marques le signalent, toujours les mêmes [Corpus] :

- **M1**, un seul nom pour deux objets de statut distinct ;
- **M2**, une file sans fin terminée par un signe égal ;
- **M3**, ce que l'instrument fabrique, déclaré propriété de l'objet.

**Pour ce problème.** Pour l'hypothèse de Riemann : le nom ζ couvre la somme des entiers et son prolongement (M1) ; la somme sans fin Σ n⁻ˢ est écrite égale à une fonction là où elle n'existe pas (M2) ; et les zéros, que l'outil fabrique, sont interrogés comme une propriété des nombres premiers (M3). *Ajout du 18 décembre 2026 :* « que l'outil fabrique » se lit maintenant au compte : l'outil fabrique les zéros sous zéro et ceux de sa clôture ; les zéros de la bande sont ses manqués, la correction de ce qu'il n'a pas compté juste. Dans les deux cas, ce que l'outil produit est interrogé comme une propriété des nombres (section 8).

## 0.5 Les précédents : un parallèle de forme

L'histoire des mathématiques compte, parmi ses grandes résolutions, des réponses qui ne disent ni oui ni non. Elles démontrent que le cadre où la question est posée ne peut pas la trancher, ou que la demande est impossible avec les outils posés. Chacune est tenue pour une résolution complète ([F]).

- **L'hypothèse du continu**, premier problème de Hilbert (1900). Gödel (1938, monographie de 1940) démontre qu'on ne peut pas la réfuter à partir des axiomes reçus de la théorie des ensembles ; Cohen (1963) démontre qu'on ne peut pas non plus la démontrer. La réponse est que la question, posée dans ce cadre, n'a pas de réponse dans ce cadre.
- **Le dixième problème de Hilbert.** On demandait un procédé qui décide si une équation diophantienne a des solutions entières. Matiyasevich (1970), achevant les travaux de Davis, Putnam et Robinson, démontre qu'un tel procédé ne peut pas exister.
- **Les équations de degré cinq.** On cherchait une formule par radicaux. Ruffini (1799) puis Abel (1824) démontrent qu'il n'en existe pas en général.
- **Les constructions à la règle et au compas.** La duplication du cube et la trisection de l'angle sont déclarées impossibles par Wantzel (1837) ; la quadrature du cercle par Lindemann (1882). *Ajout du 18 décembre 2026 :* ce dernier précédent illustre la section 0.1 mieux encore qu'on ne le croyait : l'impossibilité de Lindemann vaut sur la règle graduée en dixièmes, le cadre où π ne se ferme pas ; sur une règle graduée en π, le cercle déplié se mesure et le carré se construit (7 × 22 = 154, puis Euclide II.14 ; *π n'est pas irrationnel, la mesure oui*, v0.12, 10.1 ter et quater). Elle certifie son cadre.

Chacune de ces réponses est finale : personne ne cherche plus la formule du degré cinq, ni le compas qui triple l'angle.

Ces précédents ne sont pas le postulat ; ils en sont un parallèle de forme, déclaré tel. Ce qui leur est emprunté tient en deux choses, qui ne dépendent pas de leur mécanisme : qu'une preuve certifie une construction et non l'objet, et qu'une question se ferme aussi en démontrant ce que son cadre ne peut pas fixer.

**Pour ce problème.** Cette pièce n'affirme aucune indépendance à l'égard des axiomes. L'hypothèse de Riemann est un énoncé arithmétique (Davis, Matiyasevich et Robinson, 1976, [F]), et une preuve formelle en est certifiée. Gödel sert ici à dire ce qu'une preuve certifie, non à dire que la question est indécidable. Le mécanisme de cette pièce est propre à Riemann : il est donné aux sections 1 à 4.

# 1. La coupe qui porte les autres : la clôture écrite 0

Compte de 1 en 1, en partant de 1, et note où tu es dans un tour de six.

| Le nombre | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|:--|--|--|--|--|--|--|--|
| Avec le 6 | 1 | 2 | 3 | 4 | 5 | **6** | 1 |
| Dans leur écriture | 1 | 2 | 3 | 4 | 5 | **0** | 1 |

La seule case qui change est la sixième : l'axe. Le même calcul, fait sur le tour de 9, est la pièce *La marche* (v0.8) : avec le 9, les paires se ferment sur 9 ; dans l'écriture de 1801, elles font 0.

**[Lean] (`Riemann52.the_walk_of_six`, `zero_is_not_a_place`, `the_turns_differ_on_the_axis`).** Les deux lignes du tableau ; aucun nombre compté depuis 1 n'a la place 0 ; et 12 est un tour et la place 6, là où ils écrivent deux tours et 0.

**[Lean] (`LaMarche.zero_and_nine_are_two_numbers`, `LeurModulo.the_closure_is_moved`).** 0 et 9 sont deux nombres, écrits pareil ; à la clôture, le compte des tours n'est plus le même.

Les coupes de la section 2 sont datées, et certaines sont plus anciennes que celle-ci. Mais c'est par celle-ci que la somme cesse d'aller dans la bande : la section 3 le montre en rendant le tour. Le tour rendu, la somme y va.

# 2. Le cercle de l'outil n'est pas un cercle logique

La preuve d'Alpöge n'emploie jamais ce qu'elle démontre : son étape 3, « pas de cercle vicieux », l'établit, et Lean le certifie ([F]). Le cercle dont il est question ici est celui de l'outil : la question est posée par des coupes, et la réponse est écrite avec les mêmes coupes. L'auteur (4 décembre 2026) : « Aucun théorème n'est faux dans son monde, même illusoire. » Chaque coupe est exacte dans son cadre. C'est l'enchaînement des cadres qui pose l'énigme.

Les coupes, chacune avec sa date, rangées par ce qu'elles retirent :

| Coupe | Ce qu'elle retire | Statut |
|:------------------------|:--------------------------------|:-----------|
| Euclide sépare les premiers de leurs constructions | la delfine n'est plus lue comme membre de la chaîne | [F] |
| Ératosthène barre la delfine | elle disparaît du compte une première fois | [F] |
| Euler, 1737 : le produit sur les premiers | 35⁻ˢ n'existe plus que comme produit croisé 5⁻ˢ × 7⁻ˢ | [F] |
| Gauss, 1801 : la clôture écrite 0 | le compte des tours ; leur miroir gagne un point fixe que x ↦ 9 − x n'a pas sur 1…8 | [Lean], étapes 3 et 52, `LaMarche` |
| l'exclusion de 1 (installée peu à peu : Lehmer, 1914, liste encore 1) | le 1 n'est plus un générateur ; la factorisation unique devient la seule écriture | [F] |
| Legendre, 1808 ; Soldner, 1809 (li) ; Gauss, lettre à Encke, 1849 | une courbe lisse à la place du compte, une aire à la place des places | [F] |
| le poids de von Mangoldt Λ (1895) | Λ vaut 0 sur 35, 55, 77 ; la paire (μ, Λ) ne sépare plus 35ʳ⁺² de 55ʳ⁺² | [Lean], étapes 7 et 26 |
| l'escalier ψ (Tchebychev, 1850) | il est plat de 34 à 35 | [Lean], étape 7 ; [C] |
| la somme Σ n⁻ˢ (Euler ; Riemann, 1859) | elle n'existe que pour Re s > 1, où ζ ne s'annule pas : tout zéro est hors d'elle | [Lean], étape 30 |
| le prolongement (Riemann, 1859) | hors de la somme, ζ est fixée par l'exigence de dérivabilité, non par un compte | [Lean], étape 31 |

**L'énigme, à ce point.** On a une fonction que plus aucune somme d'entiers ne porte là où sont ses zéros, des poids qui ne disent pas de quelle place vient un zéro, et une courbe à la place du compte. La question « où sont les zéros ? » est posée sur cet objet-là.

# 3. Ce qu'on lit quand on ne coupe pas

Rendons au compte son tour de 6, chaque place à son adresse, le 6 gardé comme 6.

- Les places se rangent en quatre familles qui comptent 2T, 2T, T, T sur T tours, à toute échelle ([Lean], étapes 40 et 52).
- Rendre à l'axe le poids des cinq autres places referme chaque tour : 2T + 2T + T = 5T ([Lean], étape 47).
- La somme refermée converge dans toute la bande, sans somme de valeurs absolues ni prolongement ([Lean], étapes 41 et 42).
- Elle vaut (1 − 6^1−s^) ζ(s) ; la famille des rails seule vaut (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s) ; dans la bande, les trois s'annulent aux mêmes points ([Lean], étapes 43 à 47 ; l'identification de la limite passe par leur théorème d'identité).

L'objet qui portait l'énigme, « une fonction que plus aucune somme ne porte », n'existe plus : la somme y va. Elle s'annule aux mêmes points que leur fonction, et la somme des rails aussi ([Lean], étapes 47 et 49). Le travail fait sur les zéros portait sur un objet dont on avait retiré le tour.

# 4. Leur preuve, faite des mêmes coupes

Les pièces de leur preuve qui touchent les entiers sont toutes réglées sur le tour que les coupes avaient retiré ([F] : plan de Rubinstein, v1.5 ; [Lean] : compilé sur leur propre code, `lsernau/grh-lean`, Lean 4.35.0).

- **Le module.** Q = 18 480 = 1 680 × 11 ; la construction n'a besoin que de 1 680 = 2 × 24 × 35 ([Lean], étape 39). Les facteurs 5 et 7 sont là pour les racines de l'unité d'ordre 5 040 = 7! ([F]). Le 35 que le produit d'Euler avait réduit à un produit croisé est remis dans le module.
- **La classe.** Leur somme porte sur n ≡ 1 (mod Q), dans leur écriture ([F], proposition 9.2) ; toute place de cette classe est à la place 1 du tour de 6 et du tour de 24, là où tombent tous les carrés des rails ([Lean], `leur_classe_est_le_saut_de_24`).
- **Le poids.** Λ(n)(1 − χ_d(n)), pour le premier auxiliaire d = 9 239, est nul sur toute delfine croisée et sur les delfines de puissance du rail du 5 qui reviennent en carré dans la classe ([Lean], `delfines_sans_poids`, `revient_eteint`) : sous 3 × 10⁶, 881² = 776 161 en est le témoin. Les delfines croisées faites de 5, 7 ou 11 (35, 55, 77, 385 et leurs puissances) n'entrent jamais dans la classe ([Lean], `leurs/37`). **[C]** : de 1 exclu à 3 × 10⁶, sur les 162 places de la classe : 106 delfines croisées, 3 carrés de générateurs (769², 881², 1 231²), 33 premiers décomposés, et seuls 20 premiers inertes pèsent. Le compte dépend de d : pour d = 582 119, 27 inertes. Script joint : `verifier_trio_riemann.py`.
- **Le retour à la bande.** La borne est obtenue sur une somme d'entiers, puis rapportée à la bande par le lemme de Landau ([Lean], étape 35) et l'unicité du prolongement.

| La coupe qui pose la question | La même coupe dans la solution |
|:--------------------------------|:--------------------------------|
| Λ met à zéro les produits de premiers distincts | leur poids les remet à zéro, et les carrés revenus avec eux |
| le compte des tours est jeté | la somme est restreinte à une classe réglée sur le tour de 24 |
| la somme d'entiers ne va pas dans la bande | la borne est faite sur une somme d'entiers, puis rapportée par Landau et le prolongement |
| 35 n'existe plus que comme 5 × 7 | 5 et 7 sont remis dans le module |

**[Corpus].** Leur preuve emploie le tour sans le nommer, et barre une seconde fois ce que la première coupe avait barré. Elle répond à la question avec les outils qui l'avaient posée. C'est le cercle de l'outil. L'auteur (29 novembre 2026) : « La delfine que tu as pensé avoir effacée te revient dans la face jusqu'à son carré. »

# 5. Ce que cette pièce n'énonce pas

- Elle n'énonce pas que les zéros sont sur la droite ½, et elle n'énonce pas le contraire.
- Elle ne dit d'aucun théorème de leur preuve qu'il est faux. **[F]** : Lean FRO et Mathlib Initiative ont certifié le 21 novembre 2026 l'énoncé et sa preuve formelle. Ce qui est certifié est une construction : le prolongement, et un énoncé sur lui.
- L'égalité des points d'annulation dit quelles sommes s'annulent ensemble. Elle n'attribue pas encore un de ces points à une place. Ce trou est déclaré. *Ajout du 18 décembre 2026 :* un à un, les manqués n'ont pas de place dans le tour, ils ont une hauteur, que la règle sort ; ensemble, ils corrigent les premiers seuls et leurs puissances (section 8).

La charge revient à ceux qui posent la question : montrer que ce qu'elle mesure existe hors du prolongement, c'est-à-dire dire de quelle place vient un zéro. *Ajout du 18 décembre 2026 :* la section 8 dit d'où vient chacun.

# 6. Réponses données d'avance

**« Votre somme refermée est la série alternée d'Euler en plus grand : elle a les mêmes zéros, la difficulté est intacte. »** Elle a les mêmes points d'annulation : c'est l'énoncé compilé, et le tour de 2 est bien cette série (Euler, 1749, [F]). Cette pièce ne les place pas sur une droite, et elle le dit (section 5). Ce qui change est l'objet : « une fonction que plus aucune somme d'entiers ne porte dans la bande » n'existe plus, puisque la somme y va. Et la clôture n'est pas un artifice de sommation : toutes ne gardent pas ces points. Compter les rails et l'axe en retirant la famille du 2 et celle du 3 referme aussi chaque tour, et crée un point d'annulation de plus, en log 2 / log 3 ([C]). La clôture qui donne le même poids aux cinq places ouvertes, les cinq places face à l'axe, garde exactement les mêmes points. *Ajout du 18 décembre 2026 :* et la difficulté n'est pas intacte, parce que la question change de nature. Un outil met des zéros où il veut, jusque dans la bande et hors de ½ ; les manqués ne bougent jamais. Séparer les deux, c'est dire ce que sont les zéros, ce que leur preuve ne fait pas (section 8).

**« Robin et Lagarias : l'hypothèse est un énoncé sur les seuls entiers, sans prolongement ni nombres complexes. »** Il faut regarder la formule, puis la preuve, puis les nombres.

- *La formule.* L'inégalité de Robin (1984, [F]) s'écrit σ(n) < e^γ^ n ln ln n pour n > 5 040. Le membre de gauche est un entier. Le membre de droite porte une constante définie par une limite et deux logarithmes : trois décimales sans fin. La « forme arithmétique finie » publiée en 2026 garde la même constante et trois logarithmes emboîtés (Mishra et Sarkar, arXiv 2609.26787, [F]).
- *La preuve.* L'équivalence avec l'hypothèse passe par les zéros de ζ, donc par le prolongement (Robin, 1984, [F]). L'énoncé s'écrit sans lui ; son lien avec la question ne s'établit pas sans lui.
- *Les nombres.* **[C]** L'inégalité est fausse pour 27 entiers, dont le dernier est 5 040 : σ(5 040) = 19 344, contre une borne de 19 237,06. Dix-huit de ces 27 sont sur l'axe du tour de 6, et tous à partir de 24. Le dernier est 5 040 = 6 × 24 × 35.
- *Où elle peut tomber.* **[F]** Si l'inégalité tombe un jour, elle tombe d'abord sur un nombre surabondant (Akbary et Friggstad, 2009). **[C]** Les 26 nombres surabondants jusqu'à 200 000 sont tous sur l'axe à partir de 6 ; **[F]** c'est une règle : leurs exposants ne remontent jamais, donc 2 et 3 les divisent (Alaoglu et Erdős, 1944).

L'inégalité de Robin est donc un énoncé sur l'axe : sur la place 6, celle que leur écriture marque 0. L'auteur (4 décembre 2026) : « On le sait que ce sont des entiers, c'est ma théorie : que des entiers finis. Des deux côtés ça m'avantage. » Script joint : `verifier_robin.py`. Un trou est déclaré : une forme de cette inégalité écrite sans la constante et sans logarithme n'est pas encore donnée.

**« La preuve est certifiée par Lean, sur plusieurs noyaux indépendants. »** Elle l'est, et ce qui est certifié est dit en section 0.3 : l'énoncé découle des définitions de Mathlib, où ζ est le prolongement. Opposer ce certificat à l'examen de la construction, c'est juger l'instrument depuis l'instrument (section 0.1).

**« Le module 18 480 et le poids servent un mécanisme précis, pas un cercle. »** Les deux sont vrais. Le mécanisme est le leur : décomposer 2 et 3 dans un corps quadratique, disposer des racines de l'unité d'ordre 5 040, réduire des courbes aux premiers inertes (plan de Rubinstein, [F]). Le cercle dont parle cette pièce n'est pas un cercle logique (section 2). Ce qui est compté demeure : ce poids éteint les delfines croisées et le carré 881², et la classe est réglée sur le tour de 24 ([Lean], section 4). Et 5 040, l'ordre de leurs racines de l'unité, est aussi le seuil de Robin : 6 × 24 × 35.

# 7. Conclusion

**[Corpus].** Il n'y avait pas d'énigme. Il y avait un tour jeté (9 écrit 0), une construction barrée (la delfine), une somme qu'on a cessé d'écrire là où elle allait encore, et une courbe à la place du compte. Ce qu'on avait effacé, c'est la somme d'entiers qui va dans la bande. Rendu, le tour de 6 la redonne, et les rails seuls la redonnent aussi, refermés par 35 (étape 49).

L'auteur (4 décembre 2026) : « Si on nettoie tout et qu'il reste un 0, c'est un 0 d'équilibre, sans impact : il n'y a pas de 0, il y a un axe invisible 3-6-9 et un centre vide 4,5 en son cœur. » Et : « Je leur redonne leur tour. »

# 8. Ce que l'outil fabrique, et ce qu'il manque (ajout du 18 décembre 2026)

« Le 0 du demi, c'est le 6, c'est Gauss. Les 0 triviaux, c'est la corruption d'Euler : c'est sa formule qui les crée, à chaque boucle sa formule cherche une annulation. » « Je n'ai pas besoin de continuer le prolongement, car c'est une formule qui les crée : par l'outil, on peut en créer comme on veut. » « Ceux-là sont les manqués : modulo et Euler, les deux les voient. » (l'auteur, 18 décembre 2026)

Les comptes de cette section sont refaits dans *Voici tous les zéros de Riemann*, v0.2, et la démonstration est dans *Riemann par le tour de 6*, v0.7, section 4 ter.

- **Sous zéro, la méthode d'Euler.** **[F]** En 1749 (E352), Euler donne une valeur à 1 − 2^m^ + 3^m^ − … en posant un x, en sommant, en poussant x vers 1. **[Th]** À chaque puissance paire, la forme close porte le facteur (1 − x), et la méthode tue la somme : ce sont les zéros aux places 2, 4, 6… sous zéro, ceux du sinus de leur équation du miroir. Aucune somme d'entiers refermée ne va sous zéro : ces zéros n'existent que par ce geste.
- **Partout ailleurs, l'outil.** **[C]** Chaque clôture met ses zéros à elle : les tours à poids égaux sur la droite 1, au pas 2π/ln b ; les clôtures à poids inégaux dans la bande même, hors de ½ (0,157 + 7,048 i ; 0,559 + 10,424 i ; toute la droite 0,6309). C'est la coupe de la section 1, écrire la clôture comme on veut, qui les fabrique.
- **Les manqués.** **[C]** Quatre clôtures à poids égaux sortent les mêmes 1 000 zéros sur la droite ½ jusqu'à 1 420 ; deux clôtures à poids inégaux, les mêmes 13 jusqu'à 60. **[Th]** Par l'absurde : aucun n'est à l'outil, puisque ni la clôture du tour de 6 ni celle des rails par 35 n'a de facteur qui s'annule dans la bande, et que les deux les voient. **[C]** Ensemble, ils sonnent aux premiers seuls et à leurs puissances, et les premiers avec leurs puissances, posés d'avance, les redonnent.

**[Corpus]** L'énigme était faite de trois familles sous un seul nom (M1). Deux sont fabriquées par l'outil, la troisième est ce qu'il manque. Leur preuve dit où sont les zéros ; elle ne dit pas ce qu'ils sont, et ne le prétend pas. Cette section le dit.

# Annexe : l'alarme

*L'alarme de Riemann* (v0.2) lit la même grammaire dans le psychisme (*Crise de panique ou de honte ?*, v1.0 ; *Conscience, Automatisme, Inconscient*, v2.6) : une alarme exacte dont l'adresse a été effacée, une marque qui demeure, une seconde coupe sur la première, et l'alarme qui s'éteint quand l'adresse est rendue. Dans ce parallèle, c'est Gauss qui efface l'adresse. Il est lu sous les axiomes du corpus ; les deux documents sur le psychisme se tiennent seuls.

# Annexe : corrections et évolution

Rien n'est effacé ; les ajouts sont datés.

**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.9 du 18 décembre 2026 ; seuls le numéro et la date changent. Les renvois aux autres pièces gardent le numéro qu'elles portaient à cette date. La version 0.9 demeure en ligne.

**v0.9 (18 décembre 2026).** Section 8, neuve : les trois familles de zéros (sous zéro par la méthode d'Euler, à l'outil par la clôture, les manqués). Ajouts datés dans la thèse, en M3 (« que l'outil fabrique » lu au compte), en 0.5 (Lindemann certifie son cadre, la règle graduée ; *π n'est pas irrationnel, la mesure oui*, v0.12), en section 5 (le trou des places et la charge) et en section 6 (la difficulté n'est pas intacte). Rien n'est retiré.

**v0.8 (9 décembre 2026).** Part de la v0.6 ; la v0.7 n'a pas été publiée.

1. *Thèse et section 3.* « Le point où un tour refermé s'équilibre » est remplacé par ce qui est compilé et compté : les zéros de l'outil sur les delfines (étapes 7 et 15) et les points de la bande, sans place un à un, réglés ensemble sur les puissances (*Des zéros sous zéro*, 4.2). De même en section 5.
2. *Section 0.* Alinéa neuf en 0.3 : le prix Clay est nommé, et la pièce dit pourquoi elle sort du cadre. Le statut [A] est défini. « Dues » devient « demandées ». M3 : « que l'outil fabrique ».
3. *Section 1.* « En la défaisant seule » devient « en rendant le tour ».
4. *Section 2.* Le tableau est rangé par ce que chaque coupe retire ; chaque coupe garde sa date.
5. *Section 4.* Précision : le plus petit auxiliaire est d = 9 239 (20 inertes) ; d = 582 119 en est un autre (27 inertes). La note de la v0.3, plus bas, nommait le second.
6. *Section 6.* La phrase sur la clôture à poids égal est ramenée à son compte : il n'y en a qu'une.
7. *Annexe L'alarme.* Une note d'atelier est retirée.

**v0.6 (6 décembre 2026).** Après un audit extérieur du même jour. Section 6, neuve : quatre réponses données d'avance (la série alternée ; Robin et Lagarias, avec le compte des 27 exceptions et des nombres surabondants sur l'axe, script `verifier_robin.py` ; la certification ; le mécanisme du module). La conclusion devient la section 7.

**v0.5 (6 décembre 2026).** Section 0, neuve : « Avant la preuve », dans la forme commune aux preuves du corpus sur les problèmes du millénaire (l'axiome du 5 décembre 2026 ; Gödel, Gentzen et Tarski sur ce qu'une preuve certifie ; résoudre ou rendre non avenue ; le pas hors de la somme, compilé aux étapes 30 et 31 ; les trois marques ; les précédents comme parallèle de forme). Elle situe la certification de Lean : elle porte sur la construction.

**v0.4 (6 décembre 2026).**

1. *Thèse.* La v0.3 ouvrait sur « les zéros de leur zêta sont effectifs, pas un artefact » et concluait « les zéros sont exacts ». Énoncé corrigé : le prolongement est le gap ; leurs zéros sont la correction de leur outil ; le tour rendu, ce sont les points où une somme refermée s'équilibre.
2. *Section 1, neuve.* La clôture écrite 0 vient en premier, avec l'étape 52 et *La marche*. Dans la v0.3 elle était la quatrième ligne d'un tableau de dix.
3. *Section 5.* La v0.3 écrivait que les zéros et la preuve « tiennent ». La section dit maintenant ce que la pièce n'énonce pas, ce que la certification certifie, et renvoie la charge.
4. *Statuts.* Th devient [Lean] ; L devient [Corpus]. La v0.3 donnait la thèse entière pour une « lecture ».
5. *Annexe L'alarme.* Deux phrases de mise à distance retirées. Une version antérieure de la note disait le contraire sur le retour des carrés ; l'énoncé est celui de la note actuelle.

**v0.3 (5 décembre 2026).** Section des poids : la v0.2 écrivait le premier auxiliaire avec un signe ; il vaut d = 582 119 (le compte de 27 inertes est inchangé).

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*
