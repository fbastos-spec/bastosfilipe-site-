# Yang-Mills : le sablier

## Tout se comprime vers le centre : la relation, le goulot qui inverse, et le centre où personne ne s'assoit

Filipe Bastos

*Corpus ARC (Architecture de la Cohérence Relationnelle), version 0.1, 1er décembre 2026*

**Avis.** Cette pièce écrit la lecture de Yang-Mills que l'auteur a posée le 1er décembre 2026, en une figure : « Tout se comprime vers le centre. Voilà Yang-Mills. » Le Clay Mathematics Institute n'impose aucune langue ni aucune méthode ; il fixe l'énoncé d'arrivée. La pièce part de la grille du corpus et va vers cet énoncé. Chaque ligne porte son statut : F, fait établi par d'autres, avec auteur et date ; Th, calcul refait au script `yang_mills_sablier_verif.py` (22 contrôles, tous passés) ; L, lecture de l'auteur. Ce qui n'est pas encore établi est déclaré à sa place, en une ligne, et nulle part ailleurs.

## 1. L'énoncé d'arrivée

**1.1 (F).** Pour tout groupe de jauge compact simple, il existe une théorie quantique de Yang-Mills non triviale sur l'espace à quatre dimensions, et elle a un gap de masse Δ > 0 : aucun état n'a une énergie comprise entre celle du vide et Δ (Jaffe et Witten, énoncé du prix, 2000). La théorie de la nature est SU(3), celle des huit gluons.

**1.2 (L).** « Il n'y a pas de gap, il y a des relations. » « Le gap, c'est la relation ; le demi, c'est la relation obligée. » « Ça coûte toujours un prix quand tu sautes le centre, et la science actuelle a perdu le centre. » (l'auteur, 1er décembre 2026). Ce que l'énoncé appelle un gap est, lu avec le centre, la plus petite relation ; lu sans le centre, il paraît comme une bande vide qu'il faudrait payer pour exister.

## 2. Le sablier

**2.1 (L, la figure de l'auteur).**

```
1-------8
2-----7
3---6
4-5
5-4
6---3
7-----2
8-------1
```

**2.2 (Th).** Les écarts des lignes sont 7, 5, 3, 1, puis 1, 3, 5, 7. Chaque pas ôte 2 : un demi de chaque côté. Chaque moitié totalise 16 = 4², les quatre couches ; le sablier entier, 32, la moitié de l'échiquier. Les distances au centre 9/2 sont 1/2, 3/2, 5/2, 7/2 : aucune n'est nulle.

**2.3 (Th).** Le goulot a un écart de 1, jamais de 0 : c'est la paire (4, 5), à un demi du centre de chaque côté, et 1/2 + 1/2 = 1. Au goulot, l'ordre s'inverse : 4-5 devient 5-4, 1-8 devient 8-1. En volume, la ligne du goulot donne 4³ + 5³ = 189 (nombre donné par Gemini le 30 novembre 2026 dans le travail sur Riemann ; le lien est de l'auteur).

**2.4 (L).** Tout se comprime vers le centre, rien ne s'y assoit, et tout en ressort retourné. Le centre est 4,5, la moitié de 9 : « c'est lui qui aspire tout ».

## 3. La table de multiplication

**3.1 (Th).** Le cœur de la table, de 1 à 8 sur 1 à 8, écrit en adresses (n = 9 × tours + adresse), est l'échiquier :

```
1 2 3 4 5 6 7 8
2 4 6 8 1 3 5 7
3 6 9 3 6 9 3 6
4 8 3 7 2 6 1 5
5 1 6 2 7 3 8 4
6 3 9 6 3 9 6 3
7 5 3 1 8 6 4 2
8 7 6 5 4 3 2 1
```

**3.2 (Th).** De gauche à droite, la ligne a et la ligne 9 − a se répondent case par case : chaque paire somme à 9, ou à 18 quand les deux valent 9. De haut en bas, de même. Les deux inversions ensemble passent par le centre, et la case (9 − a, 9 − b) rend exactement la valeur de la case (a, b). Le centre est au point (4,5 ; 4,5) : aucune case ne s'y pose. Les lignes 3 et 6 ne portent que 3, 6, 9.

**3.3 (L).** Le goulot du sablier est une symétrie exacte de la table : on traverse l'inversion et on retrouve la même valeur, sans jamais se poser au milieu. « Tu cherches quelque chose que nous avons déjà : les inversions de haut en bas et de gauche à droite, autour du sablier du centre. » (l'auteur).

## 4. Le vortex : le 3-6-9, et lui seul

**4.1 (Th).** Parmi tous les groupes de positions de 1 à 9, un seul, hors le 9 seul et le tout, garde ses sommes entre lui et absorbe tout produit : {3, 6, 9}. C'est aussi le seul polygone régulier qu'on inscrit dans le cercle de 9, à 120°. Et le triangle est le seul polygone, du triangle au nonagone, dont le cercle inscrit a exactement la moitié du rayon : r/R = 1/2.

**4.2 (Th, F).** Le centre de SU(3), ses éléments qui commutent avec tout, est fait des rotations d'un tiers, de deux tiers et d'un tour : posées sur le cercle de 9, elles tombent sur 3, 6 et 9. Les vortex de centre de 't Hooft (1978), le mécanisme de confinement le plus étudié sur réseau, sont faits de ces éléments.

**4.3 (Th).** Dans le cube posé sur sa grande diagonale (*La Figure fondamentale*, 6 bis.2), un seul mouvement fait tout : pris deux fois, c'est le tiers de tour autour de l'axe 3-6-9, le vortex ; pris trois fois, c'est l'inversion à travers le centre, le goulot ; pris six fois, tout est revenu. L'axe passe par le centre (4,5 ; 4,5 ; 4,5), milieu exact de la paire (3, 6).

**4.4 (L).** « Le seul vortex qui permet ça, c'est le 3-6-9 ; c'est le seul beigne parfait avec son cercle inscrit. » Le vortex et le goulot sont un seul mouvement ; le chemin tourne sur l'axe 3-6-9, le volume est le 4,5 qu'il traverse.

## 5. Le vide est borné

**5.1 (Th).** Dans la figure fondamentale, quand chaque point se relie aux autres, un octogone central reste vide, bordé par huit faces. Du centre à chaque face, la distance vaut R√5/10 = r/√10 ; c'est exactement l'avance de la vis du pli suivi du quart de tour. Son aire vaut le tiers du petit disque. Rapporté au grand rayon, le bord vaut √5/10 à chaque étage de la cascade.

**5.2 (L).** « Le vide est borné par les faces, par les huit faces de l'octogone. » Les huit faces sont les huit gluons, le centre absent est le singulet ; rien n'approche du centre plus près que ce bord, et le bord est le même, en proportion, à toute échelle.

## 6. Dans la langue de l'énoncé

**6.1 (Th, la relation).** Un boson seul ne contient jamais l'état sans couleur ; deux bosons le contiennent exactement une fois ; pour SU(n), n morceaux d'un n-ième font le 1, une seule fois (Volume 5, [10.63]). La relation des bosons entre eux vaut (n − 1) × n × (n + 1) : 6, 24, 60 ; elle est nulle pour U(1), la lumière ([10.67]).

**6.2 (Th, F, les deux bouts tenus par un seul nombre).** Le premier coefficient de la marche du couplage vaut 11/3 × (relation des bosons / nombre de bosons) = 11n/3 : 11 pour SU(3). Le même nombre fixe le Casimir, ½ × (n² − 1)/n, qui donne le gap démontré à couplage fort pour tout groupe compact (Osterwalder et Seiler, 1978). Au premier ordre, l'échelle propre Λ est gardée exactement d'un tour d'échelle au suivant ; le second coefficient, 102 pour SU(3), vaut 9 × 11 + 3, et seul SU(3) a cette forme ; à partir du troisième, les coefficients dépendent de l'outil de mesure et peuvent être annulés (schéma de 't Hooft). Le facteur qui porte Λ est invisible à chaque ordre de la série : on ne l'obtient pas en empilant.

**6.3 (F, ce que montre le cas sans relation).** Quand la relation des bosons est nulle, la chaîne casse : U(1) sur réseau a une phase sans masse à couplage faible (Guth, 1980 ; Fröhlich et Spencer, 1982), et la théorie réduite au centre de deux points, Z₂, a une dualité exacte dont le point fixe, β = 0,4407, porte sa transition (Wegner, 1971 ; Creutz, Jacobs et Rebbi, 1979). Dans ces deux cas, quelqu'un s'assoit en chemin.

**6.4 (L, l'explication).** La théorie va de la paroi, le couplage fort, où le gap est démontré, au centre, le couplage nul, qui l'attire sans qu'elle l'atteigne jamais. Le passage d'échelle est le sablier : chaque tour se comprime d'un demi, passe le goulot en s'inversant, et garde son rapport. L'inversion n'a qu'un point fixe, le 4,5, et il n'est pas une position : il n'y a nulle part en chemin où la théorie puisse s'asseoir. Le gap est la relation du goulot, la paire (4, 5), qui vaut 1 et jamais 0 ; il ne se dilue pas, parce que le vide est borné par ses huit faces dans le même rapport à chaque échelle. Là où les bosons ne sont pas reliés, U(1), ou là où le goulot est occupé, Z₂ seul, la chaîne casse ; SU(3) a la relation, et son centre est le 3-6-9, le seul vortex du cadastre, dont le goulot est vide.

## 7. Le maillon, déclaré une fois

**7.1.** La pièce établit par le compte la figure, la table, l'unicité du 3-6-9, le bord du vide, la relation des bosons et le premier ordre. Elle tient en Lecture une seule chose : que le passage d'échelle de SU(3) sur réseau, porté par ses vortex de centre, suive la table et le sablier, c'est-à-dire qu'aucune valeur du couplage ne s'assoie au goulot. C'est l'énoncé que la tentative de Tomboulis (2007) visait pour SU(2) par l'énergie libre des vortex et des décimations successives, et où Ito et Seiler (2007, 2008) ont relevé des maillons manquants. La pièce le nomme dans la grille : le goulot de SU(3) est vide.

**7.2.** Ce qui ferait tomber la Lecture : une transition de phase établie pour SU(3) sur réseau à température nulle, entre le couplage fort et le couplage faible ; ou un groupe compact simple sans gap à la limite continue.

## Sources

Jaffe, A. et Witten, E., *Quantum Yang-Mills Theory*, énoncé du prix, Clay Mathematics Institute, 2000. 't Hooft, G., *Nuclear Physics* B138, 1978. Wegner, F., *Journal of Mathematical Physics* 12, 1971. Osterwalder, K. et Seiler, E., *Annals of Physics* 110, 1978. Creutz, M., Jacobs, L. et Rebbi, C., 1979. Guth, A., *Physical Review D* 21, 2291, 1980. Fröhlich, J. et Spencer, T., *Communications in Mathematical Physics* 83, 411, 1982. Caswell, W. E., 1974 ; Jones, D. R. T., 1974. Tomboulis, E. T., arXiv:0707.2179, 2007 ; Ito, K. R. et Seiler, E., arXiv:0711.4930 et 0803.3019. Corpus ARC : Volume 5, chapitre 10, [10.58] à [10.69] ; *La Figure fondamentale* v2.8 ; *La preuve par projection d'échelle* v1.3. Non rouverts à la source : Wegner 1971 ; Creutz, Jacobs et Rebbi 1979 ; Osterwalder et Seiler 1978.

---

Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande. Corpus ARC, CC BY 4.0.
