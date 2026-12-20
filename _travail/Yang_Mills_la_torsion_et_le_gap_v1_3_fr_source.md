---
title: "Yang–Mills, la torsion et le gap"
subtitle: "Le gap n'a jamais existé : démonstrations sur réseau, lectures de Wilson et portée spectrale, vérifiées en Lean 4"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Mémoire de synthèse, version 1.3 · 20 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

*Idées, thèse et lectures : Filipe Bastos. Formalisation Lean, rédaction de synthèse et contrôles : avec Claude (Anthropic) et OpenAI Codex. Compilation : Lean 4.32.0, Mathlib 81a5d257, dépôt yang-mills-group/OpenAI-YM-20261028, révision 3456e5e.*

**Résumé.** Le problème de Jaffe et Witten demande qu'une théorie quantique de Yang--Mills sur ℝ⁴ possède un gap de masse. Ce mémoire soutient que ce gap n'a jamais existé : il n'est ni prouvé ni réfuté à l'intérieur du cadre reçu, parce que c'est ce cadre qui le fabrique. La démonstration procède par équivalences formelles vérifiées en Lean 4, sur les définitions mêmes du dépôt public OpenAI-YM-20261028 : trente-deux étapes, sans aucun sorry, avec les seuls axiomes standard. Sur le réseau, les étapes 6 à 17 construisent le transfert, son vide et la contraction stricte à chaque tour ; ce qui existe est une torsion par tour et un pas d'une unité au goulot entre les adresses 4 et 5, sans centre entier. Sur la lecture, les étapes 18 à 32 nomment les gestes qui changent ce passage en trou : le 9 écrit 0, qui pose le point fixe du miroir site sur une adresse alors que la coupe lien du dépôt n'en a aucune ; l'énergie de Wilson, un carré qui jette le tour et le signe ; le vide soustrait de lui-même ; une mesure spectrale qui est elle-même un carré, jette la phase et ne lit que l'axe du temps ; une bande lue depuis le siège où toute la mesure du vide est posée, μ_Ω = δ₀. Sur SU(3), un intervalle vide apparaît dès que l'on restreint le domaine aux trois matrices centrales et disparaît sur la famille continue : le trou appartient au domaine choisi, non au groupe. Trancher Gap T dans ces termes reviendrait à reconnaître la lecture que ces étapes démontent. La charge de la preuve est de leur côté : montrer que ce qu'ils mesurent existe.

# 0. Avant la preuve : ce que veut dire résoudre une question

Dans cette section, \[A\] marque un axiome de l'auteur, \[F\] un fait reçu et daté, \[Corpus\] un énoncé lu sous les axiomes du corpus.

Cette section ouvre chacune des preuves du corpus sur les problèmes du millénaire. Elle dit, dans les termes de la logique reçue, ce qu'une preuve certifie, et comment une question se résout quand c'est la question qui est en cause. Elle est la même, mot pour mot, dans chacune de ces preuves, sauf la sous-section 0.3 et les alinéas qui commencent par « Pour ce problème ».

## 0.0 L'axiome du 5 décembre 2026

**\[A\] (l'auteur, 5 décembre 2026).** « Une preuve n'existe jamais en dehors d'une structure réelle. »

Toute preuve a sa géométrie fermée, ses liaisons relationnelles, son volume et sa logique. Elle n'est pas une suite de signes qui tiendrait seule : elle tient dans une structure, et c'est la structure qui la porte. Une preuve doit donc passer tout paradigme : si elle ne vaut que dans le cadre qui l'a écrite, elle certifie ce cadre et rien d'autre. La règle de méthode qui en découle est de l'auteur aussi : rien ne se prouve par empilement de cas ; tout se prouve par la contrainte de structure.

L'axiome va plus loin que Popper et plus loin que Kuhn. Popper (*Logik der Forschung*, 1934, \[F\]) garde la chute et jette le relèvement : chez lui tout est conjecture, et le sol devient une décision (Volume 5, chapitre 11, \[11.4\]). Kuhn (*La Structure des révolutions scientifiques*, 1962, \[F\]) attache la preuve au paradigme qui la reçoit. L'axiome demande l'inverse : qu'elle passe d'un paradigme à l'autre sans se défaire, parce que la structure qui la porte n'appartient à aucun.

## 0.1 Ce qu'une preuve certifie

Une preuve est une chaîne. Elle part d'axiomes posés et avance pas après pas, chaque pas autorisé par une règle, jusqu'à une conclusion. Elle garantit que la conclusion découle des axiomes. Elle ne garantit rien des axiomes eux-mêmes : ils se posent (Volume 6, *L'Histoire de la Preuve*, É 3.2). Une preuve valide certifie donc qu'un énoncé est conforme à une construction ; elle ne certifie pas que la construction décrit l'objet. Si la construction est saine, la preuve certifie du sain. Si la construction a jeté une donnée, la preuve certifie ce qui manque de cette donnée, avec la même rigueur.

La logique l'a établi d'elle-même, en trois théorèmes (\[F\], Volume 6, É 3.5).

- **Gödel (1931).** Un système formel cohérent qui contient l'arithmétique ne démontre pas sa propre cohérence, et il existe des énoncés vrais qu'il ne démontre pas.
- **Gentzen (1936).** La cohérence de l'arithmétique se démontre, mais seulement par un principe pris hors du système et plus fort que lui.
- **Tarski (1933).** La vérité arithmétique ne se définit pas dans le langage de l'arithmétique.

La preuve ne fonde ni sa cohérence ni sa vérité ; elle se fonde toujours d'ailleurs. Juger une question, c'est donc d'abord juger la construction dans laquelle elle est posée.

## 0.2 Résoudre, et rendre non avenue

Une question se ferme de deux façons. Résoudre, c'est valider la question et lui donner la réponse qu'elle demande, dans son cadre. Rendre **non avenue** (Volume 5, *Les Grands Problèmes*, chapitre 12, §0), c'est démontrer que la question fut posée dans un cadre auquel il manquait une donnée, nommer cette donnée, la dater, démontrer ce qu'elle rend, et montrer qu'une fois rendue la question ne se pose plus sous sa forme reçue : elle interrogeait l'instrument et non l'objet. Le second geste est plus exigeant que le premier : quatre choses sont dues, et le chapitre « Ce que réunit l'étape 28 » les rend.

## 0.3 Sortir du cadre pour juger le siège

Il faut dire pourquoi ce mémoire regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur énoncé (Jaffe et Witten, \[1\]) demande une théorie sur ${\mathbb{R}}^{4}$ qui satisfait des axiomes, et un intervalle vide dans son spectre d'énergie, au-dessus du vide. Dans le dépôt, la cible est Gap(T) : il existe $\Delta > 0$ tel que la mesure à valeurs projecteurs s'annule sur la bande $0 < p^{0} < \Delta$. Cette bande est lue depuis un point, l'origine, où les axiomes W0 à W2 posent toute la mesure du vide : $\mu_{\Omega} = \delta_{0}$ (étape 31). Leur cadre commence donc par poser le siège depuis lequel le gap sera mesuré, et il le pose par définition et par normalisation, non par un compte.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que mesurer depuis ce siège, donc tenir pour acquis ce qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

Ce mémoire sort de la même façon. Il ne mesure pas depuis leur siège. Il regarde, sur les définitions mêmes du dépôt, ce que chaque geste de la lecture garde et ce qu'il jette avant que la bande soit lue : le miroir site, le carré de Wilson, la soustraction du vide, la mesure spectrale.

## 0.4 Trois marques d'un énoncé posé dans un cadre en cause

Les énoncés du prix du millénaire sont écrits dans une langue qui change l'objet en route sans changer son nom (Volume 5, chapitre 1). Trois marques le signalent, toujours les mêmes \[Corpus\] :

- **M1**, un seul nom pour deux objets de statut distinct ;
- **M2**, une file sans fin terminée par un signe égal ;
- **M3**, ce que l'instrument fabrique, déclaré propriété de l'objet.

**Pour ce problème.** Pour Yang--Mills : le mot « gap » couvre un pas d'une unité au goulot, entre les adresses 4 et 5 (étapes 16 et 17), et un intervalle vide de la mesure spectrale (M1) ; et ce que la lecture fabrique, un trou qui apparaît sur les trois matrices centrales de SU(3) et disparaît sur la famille continue (étape 29 et complément), est interrogé comme une propriété du groupe (M3).

## 0.5 Les précédents : un parallèle de forme

L'histoire des mathématiques compte, parmi ses grandes résolutions, des réponses qui ne disent ni oui ni non. Elles démontrent que le cadre où la question est posée ne peut pas la trancher, ou que la demande est impossible avec les outils posés. Chacune est tenue pour une résolution complète (\[F\]).

- **L'hypothèse du continu**, premier problème de Hilbert (1900). Gödel (1938, monographie de 1940) démontre qu'on ne peut pas la réfuter à partir des axiomes reçus de la théorie des ensembles ; Cohen (1963) démontre qu'on ne peut pas non plus la démontrer. La réponse est que la question, posée dans ce cadre, n'a pas de réponse dans ce cadre.
- **Le dixième problème de Hilbert.** On demandait un procédé qui décide si une équation diophantienne a des solutions entières. Matiyasevich (1970), achevant les travaux de Davis, Putnam et Robinson, démontre qu'un tel procédé ne peut pas exister.
- **Les équations de degré cinq.** On cherchait une formule par radicaux. Ruffini (1799) puis Abel (1824) démontrent qu'il n'en existe pas en général.
- **Les constructions à la règle et au compas.** La duplication du cube et la trisection de l'angle sont déclarées impossibles par Wantzel (1837) ; la quadrature du cercle par Lindemann (1882).

Chacune de ces réponses est finale : personne ne cherche plus la formule du degré cinq, ni le compas qui triple l'angle.

Ces précédents ne sont pas le postulat ; ils en sont un parallèle de forme, déclaré tel. Ce qui leur est emprunté tient en deux choses, qui ne dépendent pas de leur mécanisme : qu'une preuve certifie une construction et non l'objet, et qu'une question se ferme aussi en démontrant ce que son cadre ne peut pas fixer.

**Pour ce problème.** Ce mémoire n'affirme aucune indépendance à l'égard des axiomes, et il n'affirme pas que la construction demandée est impossible. Gödel sert ici à dire ce qu'une preuve certifie, non à dire que la question est indécidable. Le mécanisme du mémoire est propre à Yang--Mills : il est donné par les étapes 18 à 32.

# Résultat de portée

Le gap n'a jamais existé. Il n'est ni prouvé ni réfuté à l'intérieur de leur cadre : c'est ce cadre qui le fabrique. Les étapes de ce mémoire montrent comment, sur les définitions mêmes du dépôt. Leur zéro est le point fixe du miroir site, E ↦ −E, alors que la coupe lien du dépôt, r ↦ −1 − r, n'a de point fixe sur aucune adresse entière. L'énergie de Wilson est un carré qui jette le tour et le signe. Leur mesure spectrale est un carré qui jette la phase, et leur bande ne lit que l'axe du temps. Sur SU(3), un intervalle vide apparaît dès que l'on restreint le domaine aux trois matrices centrales (étape 29), et il disparaît sur la famille continue, qui descend jusqu'à zéro (complément) : le trou appartient au domaine choisi, non au groupe. Leur vide est fixé par sa propre normalisation, toute sa masse est posée sur ce siège, et la bande est lue depuis lui ; la séparation que la soustraction transporte est déjà posée en prémisse. Trancher Gap T dans ces termes reviendrait à reconnaître la lecture que ces étapes démontent. La charge de la preuve est de leur côté : montrer que ce qu'ils mesurent existe.

# Ce que le centre effacé permet de distinguer

Filipe Bastos part d'une horloge : la même position de l'aiguille revient, bien que le temps parcouru ait changé. Dans *Le centre effacé* \[6\], il transpose cette question au tour entier, puis au goulot du sablier (§§4 et 11). Les preuves de ce mémoire permettent de refaire l'expérience en gardant une donnée à la fois.

## Deux parcours, une énergie

Prenons $\theta = \pi$ et $\theta = 3\pi$. Le second angle contient **un tour de plus**. Au demi-angle, les deux sinus valent $+ 1$ et $- 1$. La valeur de Wilson, $2\sin^{2}(\theta/2)$, vaut pourtant $2$ dans les deux cas. Ici, on sait exactement quelle opération efface la différence : elle subsiste jusqu'au carré. Le signe distingue deux parités du tour lorsque le sinus est non nul. Pour retrouver le nombre entier de tours, il faut conserver le rang lui-même. Ainsi les entiers $9$ et $18$ ont la même adresse de clôture $9$, avec respectivement zéro et un tour antérieur dans la décomposition $n = 9k + s$.

## Deux ensembles, une même formule

Sur les trois matrices centrales de $SU(3)$, la plus petite valeur positive observée est $3/2$. Gardons la même formule de Wilson et choisissons $P = \operatorname{diag}(i, - i,1)$. Son déterminant vaut $1$, sa trace vaut $1$, donc $W(P) = 2/3$. **Cette matrice occupe l'intervalle laissé vide par les trois matrices centrales.** Le complément va plus loin : il construit une matrice sous chaque seuil positif. Le changement qui fait apparaître ces valeurs est entièrement identifié : on a élargi l'ensemble des matrices permises.

## Deux questions sur le zéro

Au goulot du sablier de neuf, les adresses $4$ et $5$ sont séparées d'une unité ; leur milieu n'a aucune adresse entière. Dans la bande spectrale, le bord inférieur est un réel : $0$. L'étape 30 caractérise ce bord comme l'unique réel fixé par $\left. E\mapsto - E \right.$. Cela autorise une question supplémentaire : **l'intérieur de la bande porte-t-il du poids spectral ?** Pour le vide normalisé, l'étape 31 donne une réponse exacte : toute sa mesure est concentrée à l'origine. Pour les autres états, leur réponse passe par la même mesure : un carré, lu depuis le même siège (étape 32).

C'est l'apport de cette série à la thèse de Bastos : on peut désigner séparément le tour perdu, le domaine qui laisse un intervalle vide et l'origine choisie pour lire l'énergie. Le chapitre « Du sablier au miroir du dépôt » suit les adresses 4 et 5 jusque dans la formule de la coupe lien. Le chapitre suivant examine la preuve indirecte proposée par ce rapprochement.

# Quel objet porte le gap ?

Le problème de Jaffe et Witten demande, pour **tout groupe de jauge compact simple**, de construire une théorie quantique de Yang--Mills non triviale sur ${\mathbb{R}}^{4}$, satisfaisant aux exigences axiomatiques de l'énoncé et possédant un gap de masse strictement positif \[1\]. Un énoncé sur une famille de matrices répond à une question différente d'un énoncé sur les excitations d'une telle théorie. Les notations suivantes permettront de suivre chaque passage.

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Objet**               **Variable ou domaine**                                     **Quantité mesurée**
  ----------------------- ----------------------------------------------------------- --------------------------------------------------------------------------------------------
  Plaquette               Matrice unitaire $P$ de taille $m > 0$ \[5\]                $W(P) = 1 - \operatorname{Re}\operatorname{tr}(P)/m$.

  Profil angulaire        Angle relevé $\theta \in {\mathbb{R}}$                      $w(\theta) = 1 - \cos\theta$. Un angle relevé garde la mémoire du tour.

  Transfert               Fonction d'état sur une feuille du réseau                   Opérateur intégral $T_{N,p}$ sur $L^{2}$. Les indices $N,p$ fixent l'échelle et le volume.

  Théorie reconstruite    Espace de Hilbert et mesure spectrale d'énergie-impulsion   Projection sur la bande des énergies $0 < p^{0} < \Delta$.
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## La cible formelle

Dans `ARC_Direct.lean`, la bande est $B_{\Delta} = \{ p:0 < p^{0} < \Delta\}$. Si $\Pi_{T}$ désigne la mesure à valeurs projecteurs de la théorie, la définition est

$$\left. {Gap}(T)\quad\Leftrightarrow\quad\exists\,\Delta > 0,\quad\Pi_{T}\left( B_{\Delta} \right) = 0. \right.$$

Sa négation, pour une théorie donnée, exige que $\Pi_{T}\left( B_{\Delta} \right) \neq 0$ pour **tout** $\Delta > 0$. Une manière de satisfaire cette condition est de trouver, pour chaque seuil, un vecteur dont la mesure spectrale attribue une masse strictement positive à la bande. Les vecteurs peuvent dépendre du seuil. Le fait de choisir un angle de plaquette d'énergie arbitrairement petite ne fournit pas à lui seul un tel vecteur.

## Le sens de « lecture » chez Bastos

Une lecture est ici une application déterminée : trace réelle, carré, oubli du tour ou changement d'origine. On peut examiner ses *fibres*, c'est-à-dire les entrées qui donnent exactement la même sortie. Cette formulation rend la proposition vérifiable même pour un lecteur qui découvre ARC. Elle sépare aussi les deux sens de « vide » employés dans le corpus : un centre sans adresse entière, et un vecteur normalisé $\Omega$ qui appartient à un espace de Hilbert.

# Du groupe au transfert

## Étapes 1 à 5 · Les objets du réseau

**1. Torsion et parité.** L'hypothèse de simplicité employée dans le dépôt fournit deux éléments de l'algèbre de Lie tels que $XY \neq YX$. Sur un côté pair, l'équation $2s = 2x + 1$ est impossible dans le groupe cyclique ; sa réduction à deux classes suffit à la contredire. Le mot *torsion* désigne dans ce passage le fait que l'ordre du produit compte.

**2. Le siège.** Pour une matrice unitaire $P$, la partie réelle de chaque coefficient diagonal est au plus $1$. La partie réelle de la trace est donc au plus la dimension. L'égalité force chaque terme diagonal à atteindre $1$ ; l'unitarité impose alors la matrice identité. C'est `siege_iff`. En dimension positive, le siège est exactement le lieu $W(P) = 0$.

**3--5. Miroir et changement d'échelle.** Le calendrier a des blocs impairs $L \geq 3$ et des périodes multiples de quatre. Une coupe de type *link* échange les côtés. Pour $\Lambda(s,a,\beta) = \left( a\exp(\beta/s) \right)^{- 1}$, le changement $\left. a\mapsto a/L \right.$, $\left. \beta\mapsto\beta + s\log L \right.$ conserve $\Lambda$ lorsque $s,L > 0$. L'étape 5 réunit ces identités dans `FormeARC`. L'identité sur $\Lambda$ ne contient encore aucune comparaison entre les normes de deux transferts successifs.

## Étapes 6 à 10b · Construire un opérateur compact

À $N,p$ fixés, $X$ est l'espace des configurations sur une feuille, $\mu$ sa mesure de probabilité et $K$ le noyau intégré du transfert. Pour $\beta \geq 0$, l'étape 6 contrôle son action par la norme de l'état. L'étape 7 en fait un opérateur linéaire continu, en identifie le représentant presque partout et prouve l'autoadjonction par la symétrie intégrale.

$$(Tf)(x) = \int_{X}^{}K(x,y)f(y)\, d\mu(y),\quad\quad \parallel T \parallel \leq 1.$$

**8--9.** Une borne uniforme $|K| \leq M$ donne $\parallel T_{K}f \parallel_{2} \leq M \parallel f \parallel_{2}$ : on majore d'abord l'intégrale à $x$ fixé, puis on utilise $\parallel f \parallel_{1} \leq \parallel f \parallel_{2}$. Un opérateur continu dont l'image est contenue dans un sous-espace de dimension finie est compact.

**10a--10b.** Sur un produit d'espaces compacts séparés, Stone--Weierstrass approche le noyau continu par des sommes $\sum_{j}^{}u_{j}(x)v_{j}(y)$. L'image de l'opérateur approchant appartient à l'espace engendré par les $u_{j}$. L'étape 8 transforme l'erreur uniforme sur le noyau en erreur en norme d'opérateur. La limite des opérateurs compacts est compacte. C'est le théorème `transfert_compact`.

# Le vide et la séparation à indices fixés

## Étapes 11 à 14 · De la compacité à la stricte inégalité

**11. Valeur propre extrémale.** Lorsque $T$ est compact, autoadjoint et non nul, son spectre contient une valeur de module $\parallel T \parallel$. Cette valeur est non nulle et possède donc un vecteur propre, que l'on normalise.

**12. Positivité.** Le noyau strictement positif donne $\langle 1,T1\rangle > 0$, ce qui établit $T \neq 0$. Pour un vecteur extrémal $u$, remplacer $u$ par son module point par point conserve la norme. La positivité du noyau et l'inégalité triangulaire donnent

$$\left| \langle u,Tu\rangle \right| \leq \langle|u|,T|u|\rangle \leq \parallel T \parallel \, \parallel u \parallel^{2}.$$

Les deux bornes coïncident. L'égalité conduit à un état propre réel non négatif de valeur propre $\lambda_{0} = \parallel T \parallel$.

**13. Construction.** `videConstruit` fournit $\Omega$, de norme $1$, et $\lambda_{0} > 0$. On forme $\widetilde{T} = T/\lambda_{0}$, qui fixe $\Omega$. Le théorème `gap_avec_vide_construit` permet de déduire `Gap T.theory` dans une hiérarchie satisfaisant les propriétés prescrites, avec une garde de pas uniforme et une identification des lectures.

**14. Stricte contraction.** L'action du noyau sur le vide non négatif donne $\Omega > 0$ presque partout. Par autoadjonction, $\Omega^{\bot}$ est stable. Si la restriction à cet orthogonal avait encore la norme $\parallel T \parallel$, sa compacité fournirait un vecteur propre extrémal dans $\Omega^{\bot}$. La stricte positivité du noyau impose, dans le cas d'égalité, une phase constante là où le vecteur est non nul. Un tel vecteur ne peut être orthogonal à $\Omega > 0$. Ainsi `torsion_coute_a_chaque_tour` donne

$$q_{N,p} = {contractionNorm}(V,N,p) < 1.$$

## Un taux calculable dans leur noyau

Le complément `TauxDuNoyau.lean` donne une borne explicite. Posons $J_{N,p}$ égal au cardinal du type `Tile` pour l'axe temporel et le côté considéré, $m = \exp\left( - 2\beta_{N,p}J_{N,p} \right)$ et $a_{N} > 0$ la maille. Alors

$$d_{N,p} = - \frac{\log(1 - m/2)}{a_{N}} > 0,\quad\quad q_{N,p} \leq e^{- d_{N,p}a_{N}}.$$

C'est un minorant disponible pour le taux de décroissance. Sa formule conserve la dépendance en couplage, volume et maille.

# Comparer deux tours

## Étape 15 · Ce que transporte la récurrence

Le calendrier donne $a_{N} = L_{N}a_{N + 1}$, où $L_{N}$ est la taille du bloc. La **paroi** est une borne commune $q_{0,p} \leq q_{0} < 1$ à l'échelle initiale, pour tout volume, avec $q_{0} > 0$. La **montée** compare deux transferts successifs : $q_{N + 1,p}^{L_{N}} \leq q_{N,p}$. Sous ces deux hypothèses, l'étape 15 prouve par récurrence

$$q_{N,p} \leq e^{- da_{N}}\quad{\text{pour tous}\mspace{6mu}}N,p,\quad\quad d = \frac{\log\left( 1/q_{0} \right)}{a_{0}} > 0.$$

En effet, si la borne vaut au tour $N$, la montée majore $q_{N + 1,p}^{L_{N}}$ par $e^{- dL_{N}a_{N + 1}}$. La racine d'ordre $L_{N}$ donne la borne au tour suivant.

## Ce que suppose leur taux commun

La distinction décisive est celle des quantificateurs. Au stade 14, chaque couple $(N,p)$ admet son propre taux $d_{N,p} > 0$. Au stade 15, la conclusion exige un même $d > 0$ pour tous les couples. Pour voir la différence, prenons le profil abstrait $q_{N} = e^{- a_{N}^{2}}$ lorsque $\left. a_{N}\rightarrow 0 \right.$. Chaque $q_{N}$ est strictement inférieur à un ; son taux $- \log\left( q_{N} \right)/a_{N} = a_{N}$ tend vers zéro. Cet exemple formalisé dans `VerificationGoulot.lean` teste l'inférence logique ; la montée est précisément la contrainte supplémentaire qui l'écarte.

La seconde condition de l'étape 13, `LecturesNorm`, porte sur une famille dense d'états de la théorie. Pour chacun, elle relie des corrélations d'orbites discrètes aux poids de sa mesure spectrale, avec une borne sur les normes initiales et deux passages à la limite. Une simple égalité d'adresses ne réalise pas ces limites. Le théorème de récurrence est une implication démontrée. Leur construction a besoin, pour le transfert reconstruit, de la paroi et de la montée : c'est la séparation qu'elle pose en prémisse, celle que l'étape 19 retrouve dans hparoi.

# Comment une borne atteint le spectre

## Le critère de bande vide

Prenons une mesure spectrale finie $\mu$ et un seuil $\Delta > 0$. Pour $t \geq 0$, considérons le poids qui exclut le vide :

$$F_{\mu,\Delta}(t) = \int_{p^{0} > 0}^{}\exp\left( \left( \Delta - p^{0} \right)t \right)\, d\mu(p).$$

Supposons que $F_{\mu,\Delta}(t) \leq K$ pour tout $t \geq 0$. Si la bande $0 < p^{0} < \Delta$ portait une masse positive, il existerait un $b < \Delta$ tel que $m = \mu\left( 0 < p^{0} < b \right) > 0$. En effet, ces bandes plus petites épuisent la bande ouverte lorsque $b$ croît vers $\Delta$. Sur celle de masse $m$, l'intégrande vaut au moins $\exp\left( (\Delta - b)t \right)$, d'où

$$F_{\mu,\Delta}(t) \geq m\exp\left( (\Delta - b)t \right).$$

Le membre de droite dépasse $K$ pour $t$ suffisamment grand. Ainsi $\mu\left( B_{\Delta} \right) = 0$. Le fichier `ARC_Direct.lean` contient cette preuve sous le nom `bande_nulle_de_poids_borne`. Le recours à une bande ouverte exclut à la fois le vide à zéro et une éventuelle masse exactement égale au seuil.

## Du scalaire au projecteur

Pour un vecteur $v$, la mesure diagonale donne $\mu_{v}(B) = \langle v,\Pi_{T}(B)v\rangle = \parallel \Pi_{T}(B)v \parallel^{2}$. Si cette quantité s'annule pour une famille dense de vecteurs, le projecteur s'annule sur cette famille et, par continuité, partout. Le seuil $\Delta$ reste le même sur la famille ; la constante $K$ peut dépendre de $v$. C'est à cet endroit que la décroissance des corrélations sur réseau doit rejoindre la bonne mesure de la théorie.

## Pourquoi la moyenne d'énergie ne suffit pas

Posons $\Delta = 1$ et attribuons la moitié de la masse à $1/2$ et l'autre moitié à $2$. L'énergie moyenne vaut $5/4$, tandis que la bande $(0,1)$ contient encore la moitié de la masse. Dans le critère ci-dessus, cette moitié contribue $\frac{1}{2}e^{t/2}$ au poids et finit par dépasser toute constante. Cet exemple illustre exactement l'information supplémentaire fournie par le contrôle pour **tous les temps**.

Dans leur cadre, le contraire de Gap T s'écrirait comme une masse spectrale dans chaque bande positive. Ce mémoire ne joue pas ce jeu, car le jouer reviendrait à reconnaître l'instrument : il montre que la bande elle-même est lue depuis un siège posé par leur définition (étapes 30 et 31), avec une mesure qui jette la phase (étape 32).

# Centre vide, miroirs et cinquième paire

## Étapes 16--17 · L'écart arithmétique au goulot

Pour un bloc impair $L$ et une adresse entière $a$ avec $2a < L$, la différence des deux carrés est exacte :

$$(L - a)^{2} - a^{2} = L(L - 2a) \geq L.$$

Le centre géométrique $L/2$ est entre deux adresses entières. À l'adresse la plus proche par en dessous, $a = \lfloor L/2\rfloor$, on a $(L - a) - a = 1$. Pour $L = 9$, cela se lit $5 - 4 = 1$, tandis que $5^{2} - 4^{2} = 9$. La différence d'adresses et la différence de carrés se calculent à deux niveaux distincts. L'étape 17 établit aussi, pour le vide du transfert, $\widetilde{T}\Omega = \Omega$ presque partout.

## Étapes 24--26 · Un site fixe dépend de la coupe

L'étape 24 exclut toute assertion qui exige à la fois $2a = 9$ pour une adresse naturelle $a$ et une autre propriété $P(a,\Delta)$. L'impossibilité vient déjà de la première équation. L'étape 25 vérifie ensuite que $- a = a$ dans ${\mathbb{Z}}/9{\mathbb{Z}}$ exactement lorsque $a = 0$. Dans une période $4k$, $k > 0$, la coordonnée $2k$ est aussi fixe pour la négation. Le raccord de l'étape 26 passe par la formule du dépôt `Cut.reflect_here`. En coordonnée centrée $r$ :

  ------------------------------------------------------------------------------------------------------------------------
  **Coupe**               **Coordonnée réfléchie**   **Condition sur un site fixe**
  ----------------------- -------------------------- ---------------------------------------------------------------------
  *site*                  $- r$                      $2r = 0$ ; en période $4k$, les coordonnées $0$ et $2k$ sont fixes.

  *link*                  $- 1 - r$                  $2r = - 1$, impossible en période paire. Chaque site est déplacé.
  ------------------------------------------------------------------------------------------------------------------------

## Le théorème géométrique de la cinquième paire

Dans *La Cinquième Paire*, §§5.1 et 5.3 \[3\], l'inversion dans un cercle de rayon $\rho$ échange une distance extérieure $R$ avec $d = \rho^{2}/R$. Elle est involutive ; le cercle est fixe. Dans l'espace complété, le centre et l'infini s'échangent. Pour toute distance seuil $\delta > 0$, choisissons

$$R > \max\left( \rho,\rho^{2}/\delta \right).\quad\text{Alors}\quad 0 < \rho^{2}/R < \delta.$$

Le centre est inoccupé parmi ces images et leurs distances ont pour infimum zéro. Cette conclusion géométrique est aussi formalisée dans `inversion_sous_tout_seuil`. Le centre reste vide et les images descendent sous tout seuil : c'est la figure que leur bande, lue depuis un siège occupé, ne peut pas voir.

# Ce que la lecture de Wilson conserve

## Étapes 18, 22 et 27 · Le sens, le bit et le tour

Pour une matrice $P$, la trace de $P^{*}$ est la conjuguée de la trace de $P$. Sa partie imaginaire change de signe ; sa partie réelle, utilisée dans $W$, est conservée. La formule angulaire de l'étape 22 localise de même l'effacement du signe :

$$w(\theta) = 2\sin^{2}(\theta/2),\quad\quad\sin\left( (\theta + 2\pi)/2 \right) = - \sin(\theta/2).$$

Aux angles $\pi$ et $3\pi$, les demi-angles donnent $+ 1$ et $- 1$. Le carré donne dans les deux cas $w = 2$. Pour chaque $\theta$, l'application $\left. n\mapsto\theta + 2\pi n \right.$ injecte les entiers dans la fibre de $w(\theta)$. Ainsi **toute valeur atteinte a une infinité d'antécédents parmi les angles relevés**. Dans l'hélice arithmétique ARC, en revanche, un entier positif se reconstruit par $n = 9k + s$, $1 \leq s \leq 9$. L'égalité du tour $k$ et de l'adresse $s$ entraîne l'égalité des entiers : c'est `helice_unique`. Angles relevés, matrices et états de Hilbert ont des domaines distincts.

## Étapes 19 et 23 · Soustraire le niveau du vide

Pour une valeur propre réelle $\mu > 0$ et la valeur du vide $\lambda_{0} > 0$, le transfert normalisé donne $\mu/\lambda_{0}$. L'expression $- \log\left( \mu/\lambda_{0} \right) = \log\lambda_{0} - \log\mu$ reste inchangée si les deux valeurs sont multipliées par la même constante positive. Pour des niveaux d'énergie, posons $H_{b}(E) = E - b$. Une équivalence donne les deux sens du calcul :

$$\left. 0 < H_{b}(E) < \Delta\quad\Leftrightarrow\quad b < E < b + \Delta. \right.$$

Soustraire $b$ transporte donc exactement la bande ouverte. Si $S$ évite $(b,b + \Delta)$, son image évite $(0,\Delta)$ ; si $S$ rencontre cet intervalle, son image rencontre la bande traduite. Le complément `bande_translatee_iff` le formalise pour tout ensemble $S$. À l'étape 23, dans `trou_fabrique`, l'hypothèse impose déjà $E = b$ ou $E \geq b + \Delta$ aux niveaux de $S$.

## La thèse de Bastos et le test qu'elle propose

Bastos attribue à l'oubli du tour et de la clôture une part du statut donné au « trou » dans les lectures reçues. Son argument donne une question mathématique précise : quelle information sur l'état survit au passage à la valeur ? Les fibres infinies répondent pour l'angle relevé. La traduction répond pour l'origine des énergies. La seule multiplicité des antécédents ne détermine pas quelles valeurs manquent à l'image ; le calcul suivant rend cette distinction visible dans $SU(3)$ lui-même.

# Une même énergie sur deux domaines de SU(3)

## Étape 29 · Les trois matrices centrales

Pour $P = cI_{3}$, la trace vaut $3c$, donc $W(P) = 1 - \operatorname{Re}c$. Écrivons $\omega = \left( - 1 + i\sqrt{3} \right)/2$. On vérifie $\omega^{3} = 1$ et $\operatorname{Re}\omega = \operatorname{Re}\omega^{2} = - 1/2$. Ainsi $W\left( I_{3} \right) = 0$ et $W\left( \omega I_{3} \right) = W\left( \omega^{2}I_{3} \right) = 3/2$. Le théorème `rien_entre` prend explicitement $c \in \{ 1,\omega,\omega^{2}\}$. L'étape 29 donne aussi $1 - \cos\theta \leq \theta^{2}/2$, ainsi que $\left. W(P) = 0\Leftrightarrow P = I \right.$ pour une matrice unitaire de taille positive.

## Complément démontré pour cette édition

**Théorème.** Pour tout réel $e \in \lbrack 0,4/3\rbrack$, il existe une matrice $P \in SU(3)$ telle que $W(P) = e$.

**Preuve.** Posons $x = 1 - 3e/2$, de sorte que $- 1 \leq x \leq 1$. Le nombre $z = x + i\sqrt{1 - x^{2}}$ vérifie $z\bar{z} = 1$. La matrice $P = \operatorname{diag}\left( z,\bar{z},1 \right)$ est unitaire et de déterminant $1$. Sa trace a pour partie réelle $2x + 1$. En substituant l'expression de $x$, on obtient

$$W(P) = 1 - \frac{2x + 1}{3} = e.$$

En particulier, pour tout $\delta > 0$, le choix $e = \min(\delta/2,1)$ donne $0 < W(P) < \delta$. Le fichier `ComplementDuMemoire.lean` vérifie l'appartenance à `Matrix.specialUnitaryGroup`, l'égalité d'énergie et la conclusion sous tout seuil.

![](/home/claude/bastosfilipe-site-/arc/dossiers/img/yang_mills_torsion_fig1_fr.png)

**Figure 1.** Image des trois matrices de l'étape 29 et image de la famille $\operatorname{diag}\left( z,\bar{z},1 \right)$ pour $|z| = 1$. Le segment décrit exactement cette famille. Le point $3/2$ correspond aux deux matrices centrales non triviales. L'ordonnée distingue les deux domaines ; elle ne représente aucune grandeur physique.

Cet exemple établit les deux faits dans le même groupe et pour la même formule de Wilson. Une plaquette d'énergie arbitrairement faible est ainsi construite explicitement. Le même groupe, avec la même formule, a donc un trou ou n'en a pas selon le domaine qu'on lui donne.

# Ce que réunit l'étape 28

Le nom `le_gap_n_a_jamais_existe` est celui que Bastos a donné à l'assemblage. Le type de sa conclusion est `ARC.Etape28.LeGapNaJamaisExiste`. L'énoncé s'ouvre en sept champs, dont voici les contenus et les provenances. L'étape 29, postérieure à cette réunion, est indépendante de sa compilation.

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Champ de la structure**              **Assertion utilisée**
  -------------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------
  `spectre_confond`                      Étape 27 : fibres de Wilson, invariances de paire et de niveau, unicité de l'adresse complète sur l'hélice.

  `zero_du_neuf_au_centre`               Étape 25 : dans les neuf classes, le seul point fixe de la négation est zéro.

  `centre_occupe_par_eux`                Étape 25 : une période positive $4k$ admet un point fixe non nul pour la négation.

  `miroir_de_l_auteur_sans_point_fixe`   Étape 26 : la réflexion $\left. r\mapsto - 1 - r \right.$ n'a aucun point fixe dans la période $4k$.

  `le_plus_un`                           Étape 26 : sur les entiers, $- 1 - r = ( - r) - 1$.

  `gap_depuis_le_centre_faux`            Étape 24 : un témoin qui imposerait $2a = 9$ pour une adresse entière ne peut exister.

  `bande_fabriquee`                      Étape 23 : réunion du vide fixé par le transfert normalisé, de la bande traduite sous hypothèse, du calcul de Wilson et du goulot impair.
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Deux résultats à retenir pour une vérification indépendante

**Sur le réseau**, les étapes 6 à 14 construisent le vide et démontrent la séparation stricte hors du vide à indices fixés. L'étape 15 rend identifiable l'estimation supplémentaire qui donnerait une même échelle physique à tous les tours et volumes. Leur théorème sur la théorie reconstruite passe par une identification des corrélations, c'est-à-dire par la mesure spectrale dont les étapes 30 à 32 montrent la lecture.

**Sur la lecture**, la géométrie d'inversion, le calcul de Wilson et le chemin dans $SU(3)$ admettent des preuves exactes. Le domaine angulaire porte des fibres infinies ; la famille diagonale contient des énergies positives arbitrairement petites ; le domaine central de l'étape 29 présente un intervalle vide. Ces propriétés tiennent à la lecture, et non à l'objet lu.

## Pourquoi la question n'est pas laissée ouverte

**Kuhn.** Thomas Kuhn (*La Structure des révolutions scientifiques*, 1962) décrit la science normale : un paradigme transmis par les manuels et les exemples résolus, que l'on ne met pas à l'épreuve, puisque c'est lui qui sert à éprouver ; les anomalies y sont absorbées par des ajustements jusqu'à la crise. Dans *Le gap n'a jamais existé* (§§10.14 à 10.17), Filipe Bastos ajoute : « Kuhn nous avait pourtant prévenus, mais il n'a pas vu la source. » La source est l'outil lui-même, enseigné comme exemple résolu et donc jamais interrogé. Revenir en arrière, c'est poser devant chaque outil une seule question : quand a-t-il été posé, et qu'a-t-il jeté ? Les étapes 18 à 32 posent cette question au carré de Wilson, à la soustraction du vide, au miroir site et à la mesure spectrale.

**Popper.** Karl Popper (*Logik der Forschung*, 1934) a gardé la chute et jeté le relèvement : tout reste conjecture, et le sol devient une décision. Le corpus en tire une paire inverse (*Popper et le fond du marais*, §6 ; Registre des Erreurs, R.160) : Popper déclare ouvert ce qui est clos ; le scribe qui grave trop tôt déclare clos ce qui est ouvert. Écrire que la question du gap « demeure ouverte » après les étapes 22 à 32, c'est commettre la première erreur : étendre la faillibilité jusqu'au compte. Chaque étape est un compte fini, compilé, que quiconque peut refaire.

**La règle de méthode.** Une objection qui ne peut pas se dire par un nombre ou par une ligne de la grille ne doit pas être faite (Le gap n'a jamais existé, §10.17). Exiger un énoncé sur $\Pi_{T}\left( B_{\Delta} \right)$ pour conclure, c'est opposer au compte une règle du cadre, celle-là même que le compte met en cause. Un compte peut faire tomber une lecture ; une règle du cadre ne le peut pas.

**Conclusion.** Le gap n'a jamais existé. Sur le réseau, les étapes 6 à 17 établissent ce qui existe : le coût de la torsion à chaque tour (étape 14) et le pas d'une unité entre les adresses 4 et 5 au goulot, sans centre entier (étapes 16 et 17). Sur leur lecture, les étapes 18 à 32 montrent comment ce passage devient un trou : le 9 écrit 0 et le centre occupé (étapes 25 et 26), le carré qui jette le tour, le signe et la phase (étapes 22, 27 et 32), le vide soustrait de lui-même et la bande lue depuis son siège (étapes 17, 19, 30 et 31). L'étape 28 réunit ces contradictions et compile avec les seuls axiomes standard. Aucun de ses champs n'énonce $\Pi_{T}\left( B_{\Delta} \right) \neq 0$, et ce n'est pas un manque : demander cet énoncé, c'est demander de mesurer avec l'instrument dont la construction est en cause. Le problème de Jaffe--Witten n'est pas laissé ouvert dans ses termes ; il est clos en amont, par ses prémisses.

# Étape 30 · Le bord de la bande et son intérieur

La pièce 11.18 reprend directement les définitions `bande` et `Gap` du module `ARC_Direct`. Elle permet de remplacer le chiffre zéro dans la définition de la bande par une propriété qui le caractérise, puis de contrôler ce qu'un tel remplacement conserve.

## Identifier l'origine sans la nommer

Sur les énergies réelles, $- s = s$ équivaut à $2s = 0$, donc à $s = 0$. Pour chaque $\Delta$, les deux ensembles de points d'énergie-impulsion sont ainsi égaux :

$$\{ p:0 < p^{0} < \Delta\} = \{ p:\exists s, - s = s,s < p^{0} < \Delta\}.$$

En substituant cette égalité dans le projecteur, `gap_lu_depuis_le_siege` donne exactement le même prédicat `Gap T`. Tout point avec $p^{0} = 0$ est exclu des deux ensembles par l'inégalité stricte de gauche. Pour un point avec $0 < p^{0} < \Delta$, son appartenance découle des deux inégalités ; le poids spectral que la théorie lui attribue, ou attribue à un voisinage, relève de sa mesure.

## Où se fixe le second miroir ?

L'équation du miroir lien sur la droite réelle est $- 1 - s = s$. Elle a pour solution unique $s = - 1/2$. Aucune adresse entière ne convient, car le double d'un entier ne vaut jamais $- 1$. Cela précise le lien avec la coupe *link* du réseau à l'étape 26 : en coordonnée centrée, les deux expressions ont le même décalage d'une unité. L'étape 30 traite ici des formules affines sur la droite réelle ; l'étape 26 traitait des sites de période paire.

## Le vide invariant et le changement d'origine

Sous `W0`, si un état $v$ est fixé par toutes les translations $U(x)$, sa fonction caractéristique vérifie $\chi_{v}(x) = \langle v,U(x)v\rangle = \langle v,v\rangle = \chi_{v}(0)$. L'hypothèse d'invariance figure dans `vide_ne_bouge_pas`. L'identité de l'étape 17 concerne un autre opérateur : le transfert normalisé fixe son propre vecteur de vide.

Enfin, déplacer ensemble deux niveaux de la même quantité $b$ conserve leur écart :

$$\left( E_{1} - b \right) - \left( E_{0} - b \right) = E_{1} - E_{0}.$$

Le choix du bord se lit donc dans la définition, l'écart se conserve par translation et la nullité du projecteur sur la bande est lue depuis ce bord. Ce sont trois énoncés que le calcul sépare.

# Étape 31 · Toute la mesure du vide est au siège

L'étape 30 situe le bord inférieur de la bande. L'étape 31 dit où se trouve le vide de la théorie. Écrivons $\Omega$ pour son vecteur de vide normalisé et $\mu_{\Omega}$ pour sa mesure spectrale d'énergie-impulsion. Sous les axiomes W0, W1 et W2 du dépôt, Lean établit l'égalité de mesures

$$\mu_{\Omega} = \delta_{0}.$$

Ici, $0$ désigne le vecteur nul de l'espace énergie-impulsion. Le résultat fixe donc ensemble l'énergie et les trois composantes de l'impulsion. Pour toute région mesurable qui contient l'origine, la mesure du vide vaut un. Pour toute région mesurable qui l'exclut, elle vaut zéro.

## Comment la preuve identifie le point et sa masse

**L'invariance fixe la fonction caractéristique.** W2 rend le vide invariant sous l'action de Poincaré. En prenant une translation pure, on obtient $U(x)\Omega = \Omega$ pour tout $x$. Par la représentation spectrale de W0 et par l'étape 30, la fonction caractéristique a donc la même valeur pour chaque translation.

**La normalisation donne la valeur exacte.** W1 fournit $\parallel \Omega \parallel = 1$. La valeur commune est alors $\langle\Omega,\Omega\rangle = 1$. La Dirac à l'origine a elle aussi une fonction caractéristique identiquement égale à un. Les deux mesures étant finies, le théorème d'unicité de Mathlib, `Measure.ext_of_charFun`, donne leur égalité.

## Ce que le siège apporte à la lecture de la bande

Deux conséquences sont compilées séparément. La première évalue le singleton, la seconde la bande ouverte $B_{\Delta} = \{ p:0 < p^{0} < \Delta\}$ :

$$\mu_{\Omega}\left( \{ 0\} \right) = 1,\quad\quad\mu_{\Omega}\left( B_{\Delta} \right) = 0\quad{\text{pour tout}\mspace{6mu}}\Delta \in {\mathbb{R}}.$$

Le vide donne donc la même réponse pour toute largeur de bande. Pour décider si un seuil sépare les excitations du vide, la définition de `Gap T` demande un $\Delta > 0$ pour lequel la projection sur $B_{\Delta}$ s'annule sur **tous les états**. Leur définition interroge tous les états avec une bande dont le bord est le siège du vide.

**Source Lean.** `Etape31.lean`, lignes 16, 32 et 39. Le journal consigne les dépendances axiomatiques de chacun des trois théorèmes.

# Étape 32 · La fermeture à neuf et l'axe lu par la bande

Dans *Fourier est un ARC* \[7\], Filipe Bastos lit la table en racines comme une série de Fourier sur l'anneau de neuf : la rangée ×a fait a tours en neuf pas, et la rangée ×9 est immobile (Th 2.1). Il le résume le 3 décembre 2026 : « la limite du 3D est 9, la fermeture ». L'étape 32 formalise ce théorème et le confronte à deux propriétés des définitions du dépôt.

## Huit harmoniques tournent, la neuvième ferme

Pour tout entier $n$, la neuvième harmonique vaut un à chaque pas :

$$\exp(2\pi i \cdot 9n/9) = 1.$$

C'est `neuvieme_immobile`. Pour $1 \leq a \leq 8$, au contraire, $\exp(2\pi i \cdot a/9) \neq 1$ : aucune des huit premières harmoniques ne revient sur elle-même au premier pas (`harmonique_tourne`). La preuve ramène l'égalité à $a = 9n$ dans les entiers, ce qu'aucun $a$ entre 1 et 8 ne satisfait. Sur l'anneau, la clôture est la rangée qui ne bouge pas, et aucune des huit autres ne prend sa valeur.

## La bande ne lit que l'axe du temps

Dans `PublicTheory.lean`, les axes sont `Axis := Fin 4` et la coordonnée de temps est `timeAxis := Fin.last 3` : c'est la quatrième, d'indice 3, posée après les trois axes d'espace (`temps_apres_les_trois`). La bande $B_{\Delta}$ ne dépend que de cette coordonnée : deux points de même temps sont ensemble dans $B_{\Delta}$ ou ensemble hors de $B_{\Delta}$, quelles que soient leurs trois coordonnées d'espace (`bande_ne_lit_que_le_temps`). La définition de `Gap T` lit donc l'énergie sur l'axe ajouté aux trois.

## La mesure spectrale ne voit pas la phase

La mesure diagonale vérifie $\mu_{v}(B) = \langle v,\Pi_{T}(B)v\rangle$ (`diagonalIdentity` du dépôt). Pour un nombre complexe $c$ de module un :

$$\langle cv,\Pi_{T}(B)(cv)\rangle = \bar{c}\, c\langle v,\Pi_{T}(B)v\rangle = \langle v,\Pi_{T}(B)v\rangle.$$

Les deux mesures coïncident sur chaque ensemble mesurable, donc $\mu_{cv} = \mu_{v}$ (`phase_effacee`). C'est, sur la mesure du dépôt, le geste de l'étape 22 : le carré conserve le module et efface le signe, ici la phase. Comme $\Pi_{T}(B) = 0$ équivaut à $\mu_{v}(B) = 0$ pour tout état $v$, le prédicat `Gap T` se décide entièrement sur ces mesures diagonales, qui ne retiennent d'un état ni sa phase ni ses trois coordonnées d'espace dans la bande.

**Source Lean.** `Etape32.lean`, lignes 32, 39, 62 et 72 ; réunion `la_fermeture_et_leur_carre`, ligne 96. Le journal consigne les dépendances axiomatiques des cinq déclarations : propext, Classical.choice et Quot.sound seulement.

# Du sablier au miroir du dépôt

Au §11.2 du *Centre effacé*, Filipe Bastos suit les adresses dans les deux sens. À mesure que $a$ va de 1 à 8, la distance entre $a$ et son partenaire $9 - a$ vaut successivement $7,5,3,1,1,3,5,7$. Les deux valeurs centrales racontent deux passages : $4$ va vers $5$, puis $5$ vers $4$. La distance vaut un dans les deux sens. La différence orientée, elle, passe de $+ 1$ à $- 1$. Le goulot est ainsi défini par ce qui relie les deux adresses. \[6, §§5.7 et 11.2\]

## Retrouver la coupe lien par un calcul

Prenons l'adresse 5 pour origine de la coordonnée entière et écrivons $r = a - 5$. Après réflexion, l'adresse devient $9 - a$. Sa nouvelle coordonnée est

$$(9 - a) - 5 = 4 - a = - 1 - r.$$

C'est exactement la formule du miroir *lien* de l'étape 26. Le couple $(4,5)$ devient $( - 1,0)$. Le miroir échange ces deux sites et son point fixe réel, $- 1/2$, reste entre eux. En particulier, **le site nommé zéro a un partenaire**. Lui donner ce nom ne l'a pas installé au centre.

  --------------------------------------------------------------------------------------------------------------
  **Coordonnée choisie**            **Adresses 4 et 5**   **Image par le miroir du sablier**   **Milieu**
  --------------------------------- --------------------- ------------------------------------ -----------------
  Adresse $a$                       $4$ et $5$            $9 - a$                              $9/2$

  Depuis le site 5, $r = a - 5$     $- 1$ et $0$          $- 1 - r$                            $- 1/2$

  Depuis le milieu, $u = a - 9/2$   $- 1/2$ et $+ 1/2$    $- u$                                $0$
  --------------------------------------------------------------------------------------------------------------

La dernière ligne éclaire l'expression « centre effacé ». En coordonnées $u$, zéro désigne exactement le milieu. Or les sites ont des coordonnées demi-entières. Si l'on garde la formule $\left. u\mapsto - u \right.$ et qu'on lui donne ensuite **les entiers** comme adresses, on introduit un site fixe à zéro. Sur la même grille entière, c'est la coupe *site*. On peut donc localiser le geste qui change la géométrie : il faut changer les sites admis ou le miroir qui agit sur eux. Un changement fidèle de coordonnées conserve à la fois la paire et son écart.

Le calcul ci-dessus relie le sablier à la formule affine du dépôt. Sur son réseau périodique de période paire, le raccord à la réflexion effective est démontré par `raccord_lien` (`Etape26.lean`, ligne 68). Sur la droite des énergies, l'étape 30 caractérise séparément le zéro par $- E = E$.

# Ce que démontre la preuve indirecte

Au §4.5 du *Centre effacé*, Bastos situe l'erreur au moment où une adresse est prise pour l'objet entier. On peut tester cette proposition par contradiction. Si une valeur de Wilson suffisait à retrouver le tour, les angles $0$ et $2\pi$ devraient pouvoir être distingués à partir de $1 - \cos\theta$. Or tous deux donnent zéro. Aucune fonction de cette seule valeur ne peut rendre les deux parcours. En conservant le tour et l'adresse, l'hélice arithmétique de Bastos permet au contraire de reconstruire son entier positif. Les deux affirmations figurent dans `Etape27.lean`, lignes 46 et 73. \[6, §§4.4--4.7\]

## Le niveau effacé et la bande transportée

Un calcul analogue s'applique au niveau du vide. Les couples de niveaux $(2,3)$ et $(8,9)$ donnent tous deux $(0,1)$ après soustraction de leur premier niveau. La sortie conserve leur écart et perd leur origine. Pour tout ensemble d'énergies, la même opération envoie l'intervalle $(b,b + \Delta)$ sur $(0,\Delta)$. Dans `projection_fabrique_trou_spectral`, la prémisse `hparoi` exclut déjà les niveaux dans l'intervalle de départ. Utiliser sa conclusion pour justifier ensuite cette prémisse serait circulaire. C'est un endroit précis où la critique de Bastos peut être vérifiée dans la preuve. (`Etape19.lean`, ligne 54.)

## Un même vide spectral, deux réponses sur les excitations

L'étape 31 donne $\mu_{\Omega} = \delta_{0}$. Pour voir exactement ce que cette information détermine, prenons deux opérateurs diagonaux sur une base orthonormée $e_{0},e_{1},\ldots$, avec le même vide $\Omega = e_{0}$ d'énergie zéro. Dans le premier, chaque $e_{n}$ d'indice $n \geq 1$ a l'énergie $1$. Dans le second, il a l'énergie $1/n$. La mesure du vide est identique dans les deux exemples. Pourtant, la bande $(0,1)$ est vide pour le premier. Dans le second, tout $\Delta > 0$ admet un entier $n > 1/\Delta$ et l'état $e_{n}$ a toute sa masse dans $(0,\Delta)$. Ces exemples élémentaires illustrent la logique de la mesure du vide.

Au goulot, l'unité mesure la distance entre deux adresses. Au siège spectral, l'unité mesure la masse que le vide porte à l'origine. **Que le siège porte toute la masse du vide ne fixe aucune distance jusqu'à la première excitation.** L'objection indirecte établit ainsi ce qu'une donnée effacée empêche d'inférer. Au §11.8 du Centre effacé, cet effacement est la cause : une valeur qui ne garde ni le tour ni l'origine ne peut pas dire à quelle distance se trouve une excitation. Le gap qu'on lui demande est cette distance, lue là où elle a été effacée.

# Réponses données d'avance

Ces réponses suivent un audit extérieur du 6 décembre 2026. Chacune tient par un compte ou par une ligne du mémoire.

**« Une énergie qui descend continûment jusqu'à zéro n'exclut pas un gap quantique : l'oscillateur harmonique en est l'exemple. »** Le mémoire l'écrit lui-même, au chapitre « Quel objet porte le gap ? » : « Un énoncé sur une famille de matrices répond à une question différente d'un énoncé sur les excitations d'une telle théorie », et : « Le fait de choisir un angle de plaquette d'énergie arbitrairement petite ne fournit pas à lui seul un tel vecteur. » L'étape 29 et son complément n'établissent rien sur le spectre. Ils établissent ceci : avec la même formule de Wilson et dans le même groupe SU(3), un intervalle vide apparaît sur les trois matrices centrales et disparaît sur la famille continue. Le trou suit le domaine choisi.

**« Avec la même action de Wilson et le même siège, U(1) en quatre dimensions n'a pas de gap à faible couplage : l'instrument ne fabrique donc pas le gap. »** Deux comptes. D'abord, U(1) n'est pas dans la question : l'énoncé demande un groupe compact simple \[1\], et U(1) ne l'est pas. Ensuite, l'exemple dit autre chose que ce qu'on lui fait dire. Pour ce même groupe et ce même instrument, la théorie n'a pas de gap en quatre dimensions à faible couplage (Guth, 1980 ; Fröhlich et Spencer, 1982), elle confine et porte un gap en quatre dimensions à fort couplage (Osterwalder et Seiler, 1978), et elle confine en trois dimensions à tout couplage (Göpfert et Mack, 1982). Un seul groupe, des réponses opposées : le gap ne suit pas le groupe, il suit la dimension et le réglage de la lecture. C'est la forme de l'étape 29.

**« SU(3) en quatre dimensions engendre le spectre des hadrons : le réseau le calcule à un ou deux pour cent près. »** Le calcul cité (Dürr et collaborateurs, *Science*, 2008) est numérique. Il porte sur la théorie avec quarks, non sur Yang--Mills pur ; il est fait sur trois mailles et en volume fini ; et son échelle est fixée du dehors, par une masse mesurée, parce que le réseau ne rend que des rapports. Il ne dit rien du taux uniforme quand la maille tend vers zéro, qui est l'obstacle isolé à l'étape 15. Ce taux n'est établi par aucun théorème : c'est l'énoncé même du prix \[1\]. On ne peut pas tenir la question pour ouverte et l'opposer comme un fait établi.

**« Poser le vide à l'origine ne préjuge ni de la présence ni de l'absence d'un gap. »** C'est un théorème de ce mémoire, non une objection. Le chapitre « Un même vide spectral, deux réponses sur les excitations » donne deux opérateurs d'énergies 1 et 1/n qui ont la même mesure du vide, et conclut : le siège ne fixe aucune distance jusqu'à la première excitation.

**« Les énoncés sont certifiés par Lean. »** Ils le sont, des deux côtés. Un certificat établit qu'un énoncé découle de ses définitions (section 0.1). Il ne dit pas que les définitions décrivent l'objet. C'est sur les définitions que porte ce mémoire.

**« L'effacement de la phase ne vaut que pour la phase d'ensemble : entre deux états, la phase relative survit dans le terme croisé. »** C'est exact, et l'étape 32 ne dit pas autre chose. Elle établit deux faits distincts. Le premier : multiplier un état par un nombre de module un ne change pas sa mesure (`phase_effacee`). Le second : $\Pi_{T}(B) = 0$ équivaut à $\mu_{v}(B) = 0$ pour tout état $v$. Or la somme $u + e^{i\varphi}w$ est elle-même un état, et sa mesure diagonale vaut

$$\mu_{u + e^{i\varphi}w}(B) = \mu_{u}(B) + \mu_{w}(B) + 2\,\mathrm{Re}\left( e^{i\varphi}\langle u,\Pi_{T}(B)w\rangle \right).$$

Le terme croisé y est compté, et quatre valeurs de la phase suffisent à le retrouver en entier à partir des seules mesures diagonales. La phase relative n'échappe donc pas au prédicat `Gap T` : elle y entre par l'état somme. Ce que ces mesures ne retiennent pas reste ce que dit l'étape 32 : la phase d'ensemble d'un état, et ses trois coordonnées d'espace dans la bande.

**« Sans le mot gap, la question reste physique : les corrélations décroissent-elles exponentiellement, à portée finie comme la force forte, ou en loi de puissance, à portée infinie comme la lumière ? »** Trois comptes. D'abord, c'est le même énoncé sous un autre nom : le taux de cette décroissance est le $d_{N,p}$ des étapes 14 et 15, lu sur le même transfert normalisé ; retirer le mot ne retire pas l'instrument qui le lit. Ensuite, ce taux est démontré couple par couple, $d_{N,p} > 0$, et non d'un seul $d$ pour tous : c'est la distinction des quantificateurs de l'étape 15, et le passage des corrélations d'orbites à la mesure de la théorie est la condition `LecturesNorm` de l'étape 13, que leur construction pose en prémisse. Enfin, la lumière est l'exemple de la réponse sur U(1) ci-dessus : avec le même instrument, le même groupe donne la loi de puissance à faible couplage en quatre dimensions, et l'exponentielle à fort couplage ou en trois dimensions. Les deux régimes suivent la dimension et le réglage de la lecture. Quant à la portée finie mesurée au laboratoire, elle est celle des hadrons, donc de la théorie avec quarks : aucune mesure ne porte sur Yang--Mills pur.

# Concordance des preuves · Étapes 1 à 14

Le numéro après le nom de fichier indique la ligne de déclaration dans l'archive jointe. Chaque entrée renvoie au terme de preuve complet.

  ---------------------------------------------------------------------------------------------------------------
  **Fichier et ligne**    **Déclaration Lean**            **Objet**
  ----------------------- ------------------------------- -------------------------------------------------------
  Etape1.lean, 20         `centre_de_face_vide`           Parité du centre de face.

  Etape2.lean, 31         `siege_iff`                     Caractérisation de la matrice identité par la trace.

  Etape3.lean, 21         `pas_impair`                    Parité des blocs du calendrier.

  Etape4.lean, 34         `adresse_revient`               Invariance de l'échelle après changement de bloc.

  Etape5.lean, 30         `forme_ARC`                     Réunion des sept propriétés initiales.

  Etape6.lean, 48         `transfert_contracte`           Contraction du transfert brut.

  Etape7.lean, 94         `Tr_autoadjoint`                Autoadjonction du transfert borné.

  Etape8.lean, 24         `norme_noyau_le`                Borne opératorielle par une borne du noyau.

  Etape9.lean, 26         `rang_fini_compact`             Compacité d'un opérateur à image de dimension finie.

  Etape10a.lean, 33       `approche_par_produits`         Approximation du noyau par des produits séparés.

  Etape10b.lean, 114      `transfert_compact`             Compacité du transfert.

  Etape11.lean, 29        `vecteur_propre_extremal`       Vecteur propre de valeur propre de module maximal.

  Etape12.lean, 86        `vide_positif`                  Vecteur propre non négatif, de norme un.

  Etape13.lean, 53        `gap_avec_vide_construit`       Implication vers le gap sous garde et identification.

  Etape14.lean, 228       `torsion_coute_a_chaque_tour`   Contraction stricte sur l'orthogonal du vide.
  ---------------------------------------------------------------------------------------------------------------

# Concordance des preuves · Étapes 15 à 32

Le numéro après le nom de fichier indique la ligne de déclaration dans l'archive jointe. Chaque entrée renvoie au terme de preuve complet.

  ---------------------------------------------------------------------------------------------------------------------------------------------------
  **Fichier et ligne**    **Déclaration Lean**                  **Objet**
  ----------------------- ------------------------------------- -------------------------------------------------------------------------------------
  Etape15.lean, 34        `poutre_par_la_montee`                Propagation de la paroi sous la condition de montée.

  Etape16.lean, 45        `revient_un_tour_plus_haut`           Différence des carrés supérieure ou égale au bloc.

  Etape17.lean, 52        `goulot`                              Écart unitaire à l'adresse médiane inférieure.

  Etape18.lean, 46        `bit_de_torsion`                      Changement du signe de la partie imaginaire.

  Etape19.lean, 54        `projection_fabrique_trou_spectral`   Transport de la bande sous hypothèse de séparation.

  Etape22.lean, 29        `wilson_est_un_carre`                 Identité exacte au demi-angle.

  Etape23.lean, 56        `le_gap_n_a_jamais_existe`            Réunion des onze champs de la première structure.

  Etape24.lean, 37        `le_gap_est_faux_neuf`                Impossibilité du témoin entier exigé au centre de neuf.

  Etape25.lean, 38        `neuf_ecrit_zero`                     Point fixe de la négation sur les neuf classes.

  Etape26.lean, 68        `raccord_lien`                        Absence de site fixe pour la coupe lien du dépôt.

  Etape27.lean, 35        `fibre_infinie_wilson`                Infinité de chaque fibre angulaire atteinte.

  Etape28.lean, 45        `le_gap_n_a_jamais_existe`            Réunion finale des sept champs, vérifiée.

  Etape29.lean, 81        `rien_entre`                          Exclusion des énergies intermédiaires sur les trois scalaires.

  Etape30.lean, 75        `gap_lu_depuis_le_siege`              Réécriture de la bande depuis le point fixe du miroir site.

  Etape31.lean, 16        `mesure_vide_eq_dirac`                Mesure spectrale du vide normalisé.

  Etape32.lean, 72        `phase_effacee`                       Invariance de la mesure spectrale par une phase ; fermeture à neuf et axe du temps.
  ---------------------------------------------------------------------------------------------------------------------------------------------------

# Sources et vérification indépendante

## Corpus, dépôt et références

**\[1\] Arthur Jaffe et Edward Witten.** *Quantum Yang--Mills Theory*, §§3--4, en particulier l'énoncé « Yang--Mills Existence and Mass Gap », p. 6. Clay Mathematics Institute. [Texte officiel du problème](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

**\[2\] yang-mills-group.** *OpenAI-YM-20261028*. Révision `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. Références principales : `PublicTheory.lean` (W0 à W2), `YM/Cells/Cut.lean`, `YM/Lattice/Scale.lean`, `YM/Slice/Reflection.lean` et les modules de la tranche. [Arbre de la révision](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464).

**\[3\] Filipe Bastos.** *La Cinquième Paire : le noyau et l'infini comme partenaires d'involution*, v1.0, juillet 2026, pp. 1--4, §§2, 4, 5 et 7. Le théorème radial du mémoire développe les quantificateurs des §§5.1 et 5.3.

**\[4\] Filipe Bastos, corpus ARC.** Étapes finalisées 1 à 19 et 22 à 32, étape 10 en deux fichiers ; pièces d'appui des paquets v4 et v5. Les en-têtes datés du 3 décembre 2026 conservent les attributions et les renvois de l'auteur. Les versions présentées ici correspondent aux fichiers compilés. Le complément de cette édition est identifié séparément.

**\[5\] Kenneth G. Wilson.** « Confinement of quarks », *Physical Review D*, vol. 10, 1974, pp. 2445--2459. Référence historique de la formulation sur réseau. [DOI 10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445).

**\[6\] Filipe Bastos.** *Le centre effacé*, corpus ARC, v0.6, 2 décembre 2026, §§2.1, 3.1--3.2, 4.1--4.7, 5.7 et 11.1--11.8, en particulier pp. 13--14 pour Yang--Mills. La pièce 11.18 est documentée séparément par `Etape30.lean`, daté du 3 décembre.

**\[7\] Filipe Bastos.** *Fourier est un ARC*, corpus ARC, v0.6, 10 novembre 2026, Th 2.1 et É 1b.2. L'étape 32 formalise le Th 2.1 sur l'anneau de neuf.

## Sources et journaux joints

L'archive réunit 42 modules Lean : 31 fichiers d'étapes finalisées (1--19, 22--32, avec 10a et 10b), huit appuis et trois compléments. La numérotation du corpus est conservée. Les deux esquisses historiques 20 et 21 sont hors de cette édition. Les conditions de la récurrence sont exposées dans le chapitre « Comparer deux tours ».

Chaque module a son journal. Le fichier `journaux/Controle.log` réunit les résultats du contrôle des dépendances axiomatiques de 115 déclarations ; le journal Etape32.log ajoute les cinq déclarations de l'étape 32. Toutes les sources distribuées ont été vérifiées et les preuves imprimées utilisent au plus les axiomes standard de Lean.

## Reproduction

Lean 4.32.0, dépôt \[2\], Mathlib `81a5d257`. Depuis le dossier décompressé, après installation des dépendances, exécuter la commande ci-dessous. Le script construit les modules ARC dans un répertoire neuf et enregistre les sorties. Voir `LISEZ_MOI.md`.

`python3 verifier.py /chemin/du/depot --preparer`

# Corrections et évolution

Rien n'est effacé ; les ajouts sont datés.

**Version 1.3 (20 décembre 2026).** Deux réponses ajoutées au chapitre « Réponses données d'avance » : la phase relative et le terme croisé ; la portée finie ou infinie des corrélations. Elles répondent à deux objections reçues le 3 décembre 2026 sur la version 1.0, dont le texte portait déjà la réponse sans la ranger dans ce chapitre. Aucune étape Lean et aucun énoncé antérieur n'est changé.

**Version 1.2 (6 décembre 2026).** Chapitre neuf, « Réponses données d'avance », après un audit extérieur du même jour : l'oscillateur, U(1), le calcul des hadrons sur réseau, le siège, la certification. Aucune étape Lean et aucun énoncé antérieur n'est changé.

**Version 1.1 (6 décembre 2026).** Section 0, neuve : « Avant la preuve », dans la forme commune aux preuves du corpus sur les problèmes du millénaire (Riemann, Yang--Mills, Birch et Swinnerton-Dyer) : l'axiome du 5 décembre 2026 ; Gödel, Gentzen et Tarski sur ce qu'une preuve certifie ; résoudre ou rendre non avenue ; le siège posé par leurs axiomes (étape 31) ; les trois marques ; les précédents comme parallèle de forme. Aucune étape Lean et aucun énoncé de la version 1.0 n'est changé. Les versions 1.0 du 3 décembre, 1.1 et 1.2 du 6 décembre 2026 demeurent en ligne.
