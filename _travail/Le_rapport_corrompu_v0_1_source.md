<div class="kicker" markdown="1">

CORPUS ARC · ARCHITECTURE DE LA COHÉRENCE RELATIONNELLE

</div>

# Le rapport corrompu

<div class="subtitle" markdown="1">

Comment une expérience de 2026 a fait passer deux comptes entiers par cinq coupes, puis a nommé ce qui en restait « intrication »

</div>

<div class="byline" markdown="1">

**Filipe Bastos** · Corpus ARC · Version 0.1, 12 décembre 2026 · Licence CC BY 4.0

</div>

<div class="abstract" markdown="1">

**Résumé.** En décembre 2026, une équipe de Göttingen annonce dans *Nature Physics* la première intrication entre un électron libre et le photon qu'il émet. Le corpus ARC a déjà établi que les instruments ne mesurent jamais une particule, mais des rapports, des comptes et des couleurs, et qu'un nom est ensuite posé dans le trou laissé par l'outil (*Science ou science-fiction* ; *On cache l'invisible*). Cette pièce va un pas plus loin et lit l'expérience par ses propres nombres. Elle montre que le rapport lui-même n'arrive pas intact au résultat. Au départ, l'appareil tient deux comptes entiers d'éclairs. Avant d'être publiés, ces comptes passent par cinq coupes : une sélection qui retient un éclair pour un million de passages, un regroupement en fenêtres et en cases, un pli de la phase sur le tour, une moyenne sur un million de matrices tirées au hasard, et une écriture en décimales avec sa marge. Deux gestes s'y ajoutent : une cible tournée après coup pour donner le plus grand nombre, et une division par une décimale mesurée ailleurs. Le nombre final, 0,543, n'est le rapport d'aucun compte. Le seuil qu'il doit franchir pour mériter le nom d'intrication est le demi, centre de la paire. Le dépassement publié vaut 0,043 ; la correction de modèle ajoutée ensuite vaut plus du double. Les comptes cités sont refaits par le script joint, qui précise aussi, sans les taire, les deux choses que les décimales et le pli ne font pas.

</div>

<div class="small" markdown="1">

**Mots-clés :** intrication ; électron libre ; fidélité ; demi ; rapport entier ; sélection ; regroupement ; pli de la phase ; moyenne bayésienne ; troncature décimale ; correction de cohérence ; machine en deux temps ; paire de miroir ; corpus ARC.

</div>

## 1. L'annonce et la question

Le 10 décembre 2026, la presse scientifique relaie un résultat présenté comme une première. Jan-Wilke Henke, Hao Jeng, Murat Sivis et Claus Ropers, de l'Institut Max-Planck des sciences multidisciplinaires et de l'université de Göttingen, publient dans *Nature Physics* la démonstration d'une intrication entre un électron libre, lancé dans un microscope électronique, et le photon qu'il émet en longeant une nanostructure. Le travail avait été déposé en prépublication le 17 avril 2025 (arXiv:2504.13047) ; le schéma lui-même avait été proposé un an plus tôt par une partie de la même équipe, sous la forme d'une expérience de « gomme quantique » (arXiv:2404.11368). Une équipe de Vienne publie dans la même revue un travail voisin.

Le corpus a déjà répondu à la question de fond. Depuis 1897, aucun instrument n'a montré un corps : on lit des rapports (la charge rapportée à la masse, la courbure dans un champ), des comptes (des éclairs sur un écran, des impulsions dans un compteur) et des couleurs (des raies au spectroscope), et l'on pose un corps au croisement de ces lectures (*Science ou science-fiction*, section 5). Ce qu'on appelle électron libre est un courant accéléré par une tension et courbé par des lentilles magnétiques réglées sur ce même rapport ; au bout, une caméra compte des impacts. Ce qu'on appelle photon est un éclair compté par un détecteur. Le premier temps de la machine coupe ; le second pose un nom dans ce que l'outil a vidé (*On cache l'invisible*, sections 2 et 3).

La question de cette pièce est plus étroite et plus dure. Admettons qu'il n'y ait que des rapports. Le rapport arrive-t-il intact au nombre publié ? Ou bien a-t-il, lui aussi, été coupé, replié, moyenné et réécrit avant d'être nommé ? Pour le savoir, il suffit de suivre les nombres de l'expérience, un par un, de l'appareil jusqu'au résultat.

## 2. Ce que l'appareil fait

Le faisceau du microscope est séparé en deux par un réseau. Les deux faisceaux passent de part et d'autre d'une petite pièce de métal taillée au bout d'une fibre optique : un prisme dont les deux faces sont inclinées à 45° par rapport aux faisceaux qui arrivent, en sens opposés. En longeant une face, le faisceau peut produire un éclair de lumière dont la polarisation est tournée dans un sens ; en longeant l'autre face, il produit un éclair dont la polarisation est tournée dans l'autre sens. La lumière est recueillie par la fibre, séparée selon sa polarisation et envoyée vers deux détecteurs. De l'autre côté, la caméra du microscope enregistre où arrivent les impacts, et donc les franges que dessinent les deux faisceaux quand on les laisse se recouvrir.

On a donc deux compteurs. Le premier compte des éclairs de lumière sur deux détecteurs. Le second compte des impacts sur les pixels d'une caméra. Tout ce que l'expérience sait, elle le sait par ces deux comptes et par leur coïncidence dans le temps.

La géométrie de l'appareil mérite d'être lue avant tout calcul. Deux faces inclinées en sens opposés, qui donnent deux rotations contraires : c'est la paire de miroir du corpus, deux faces de mains opposées autour d'un axe (*Avant toute base, le 1-9*, 4.3 ; *Science ou science-fiction*, 6.5). L'axe est l'arête du prisme, et aucun des deux faisceaux ne passe dessus : ils passent de chaque côté. Le centre de l'appareil est vide. *Modulo* l'avait lu dans l'expérience d'Aharonov et Bohm : le centre où la particule n'entre jamais détermine ce qui lui arrive, et le centre est la relation (4.6.4). Deux faces à 45° de part et d'autre de l'axe forment l'angle droit du carré coupé par sa diagonale : la figure fondamentale est posée, en métal, au cœur du montage (*Le Pont final*, section 11).

## 3. Le rapport entier et le demi

Un rapport, au sens où le corpus l'emploie, est un nombre entier rapporté à un autre nombre entier : tant d'éclairs ici pour tant d'éclairs là. Il s'écrit en fraction et se lit en entier. Il n'a pas de marge : il est ce qu'il est.

Le nombre que l'équipe publie s'appelle une fidélité. C'est la ressemblance entre l'état reconstruit à partir des comptes et un état idéal choisi comme cible, qui associe le passage à gauche à l'une des polarisations et le passage à droite à l'autre, à poids égaux. Cette fidélité se coupe exactement en deux morceaux. Le premier ne dépend que des associations : combien de fois le passage à gauche va avec la polarisation de gauche, combien de fois le passage à droite va avec la polarisation de droite. Le second ne dépend que d'un terme qu'on appelle la cohérence entre les deux chemins, lu sur les franges de la caméra.

Le premier morceau a un plafond, et ce plafond est le demi. Deux faces parfaitement associées, une pour une, lues par leurs seules associations, donnent une fidélité de ½ exactement, ni plus ni moins (compte refait au script). Un pour un, c'est 1 / (1 + 1) = ½ : le centre de la paire rapporté à sa clôture, le même demi que 4,5 / 9 dans le cadastre, que le rapport des aires dans la figure, que la densité plate des lectures dans *Emergence* (*Le Pont final*, section 13.2).

C'est aussi le seuil de l'expérience. Pour qu'on puisse écrire « intrication », la fidélité doit dépasser ½. Tout le résultat consiste à franchir le centre de la paire.

## 4. Les cinq coupes

Entre les comptes de l'appareil et le nombre publié, le rapport passe par cinq gestes. Les quatre derniers sont des formes du premier temps que décrit *On cache l'invisible* : le regroupement, le pli, la moyenne et la troncature, ces gestes qui envoient plusieurs choses sur une seule (section 2.7). Le premier les précède tous.

### 4.1 La sélection

L'appareil ne recueille presque rien. La prépublication donne environ un éclair de lumière pour un million de passages ; la version parue, selon la presse qui la rapporte, environ 1,5 éclair recueilli dans la fibre pour un million. Le rapport qu'on étudie n'est donc pas celui du flux entier : c'est celui d'un passage sur un million, retenu parce qu'un éclair est tombé dans une fenêtre de temps d'environ cinq nanosecondes, et parce que le pic de coïncidence dépassait un seuil de bruit fixé à 4. Les 999 999 autres passages sont jetés avant le premier calcul.

Le corpus a déjà nommé ce piège à propos du neutrino : prendre le taux de l'instrument pour une propriété de ce qui passe (*On cache l'invisible*, 3.5). Un appareil qui lit un passage sur un million ne mesure pas une relation rare ; il mesure sa propre rareté de lecture.

### 4.2 Le regroupement

Tout ce qui arrive dans la même fenêtre de cinq nanosecondes est compté comme une seule paire. Les impacts de la caméra sont rassemblés en cases de 1 028 sur 1 028 pixels. Le fond, fait d'électrons qui n'ont rien produit, est estimé en moyenne sur dix fenêtres de temps, puis soustrait. À chacun de ces trois endroits, des événements distincts sont envoyés sur une seule case, et ce qui les distinguait disparaît du compte. C'est le regroupement, au sens exact où *On cache l'invisible* l'emploie pour l'entropie (2.3).

### 4.3 Le pli

Les franges de la caméra sont décrites par une phase, et cette phase est publiée en fraction de cycle : les décalages vont d'environ 16,2 % à 24,5 % d'un tour, selon la polarisation détectée. Les deux états de polarisation sont placés par des angles sur une sphère, à environ 121° l'un de l'autre. Dans les deux cas, la position est gardée et les tours sont jetés : c'est le pli de 1801 appliqué à la phase (*Modulo*, 4.6 ; *Le Pont final*, 3.3). Le corpus a déjà montré que la phase quantique n'est définie qu'à un tour près, et que l'interférence garde la position en ignorant le tour (*Modulo*, 4.6.1 et 4.6.4).

Le second nombre dit plus encore. Deux faces de miroir devraient se trouver à 180° l'une de l'autre sur cette sphère. Elles sont à 121°. Il manque 59° au miroir de l'appareil : les deux faces ne se compensent qu'en partie, et c'est cette compensation partielle qui laissera la fidélité à peine au-dessus du demi.

### 4.4 La moyenne

Le nombre publié n'est le quotient d'aucun compte. L'équipe reconstruit l'état par une méthode bayésienne : elle part d'un a priori uniforme sur toutes les matrices possibles, tire environ un million de matrices au hasard par une chaîne de Markov (six chaînes, dix pour cent du début écarté), et retient ce que ces matrices donnent en moyenne. La matrice ainsi obtenue n'est pas publiée en nombres ; elle est seulement dessinée. Les comptes bruts ne sont pas publiés non plus. Le résultat est une moyenne d'objets tirés au hasard, et le rapport des deux compteurs n'y figure plus que comme le poids qui oriente le tirage.

### 4.5 La troncature

Au bout de la chaîne, le résultat est écrit en décimales : 0,543, avec une marge de ± 0,008. La marge est la signature de ce qui précède. Un rapport de deux entiers n'a pas de marge ; une moyenne tirée au hasard en a une. Le nombre final n'est plus un rapport : c'est une décimale travaillée, qui garde la trace des gestes qui l'ont produite et non celle des comptes dont elle est partie.

## 5. Les deux gestes ajoutés

Deux gestes encore s'ajoutent aux cinq coupes. Ils ne coupent pas le rapport : ils choisissent et ils corrigent.

### 5.1 La cible tournée après la mesure

L'état idéal auquel on compare la reconstruction n'est pas fixé d'avance. L'équipe applique une rotation de référence du côté de la lumière, et choisit cette rotation de manière à rendre la fidélité la plus grande possible. La cible est donc ajustée après la mesure, dans le sens du résultat attendu.

Ce choix a une limite, et le script la vérifie : tourner la cible au mieux ne fait jamais dépasser ½ à deux faces lues séparément. Sur 6 000 essais, le maximum trouvé reste au demi. La rotation choisie après coup ne fabrique pas à elle seule le franchissement ; elle prend, parmi toutes les références possibles, celle qui en montre le plus.

La cible a encore un défaut plus simple. Elle donne aux deux chemins des poids égaux, cinquante et cinquante. Les deux faisceaux de l'appareil, eux, pèsent 64 % et 36 %. On compare donc la reconstruction à une paire que l'appareil ne produit pas.

### 5.2 La division par une décimale mesurée ailleurs

La cohérence du faisceau d'entrée, mesurée sans le prisme, vaut 72,7 %. L'équipe corrige alors son résultat comme si le faisceau avait été parfait : la fidélité passe de 0,543 à 0,64 dans la prépublication. Le saut ajouté par cette correction, 0,097, fait plus du double de l'écart que l'expérience a mesuré au-dessus du demi, 0,043 (compte refait au script).

La version parue donne, selon la presse, environ 54 % avant correction et environ 61 % après. Le même nombre mesuré reçoit ainsi deux corrections différentes selon la version du texte. Le nombre corrigé n'est pas une mesure : c'est un modèle posé sur la mesure, et il bouge quand le modèle bouge.

## 6. Le second temps : le nom

Une fois le rapport passé par les cinq coupes et les deux gestes, il reste une décimale, 0,543, et un écart de 0,043 au-dessus du centre. On lui donne alors trois noms. Le premier est « électron », posé sur un rapport lu par une caméra. Le deuxième est « photon », posé sur un éclair compté par un détecteur. Le troisième est « intrication », posé sur l'écart. Le tout reçoit un verdict : un critère de séparabilité violé de plus de sept écarts-types.

Le corpus lit ce qui s'est passé sans aucun de ces trois noms. Il n'y a pas deux corps reliés par un lien invisible. Il y a une seule relation, le passage d'un côté ou de l'autre d'un prisme à deux faces, lue à deux endroits. L'éclair n'existait pas avant le passage : il est fait du passage lui-même. Les deux lectures s'accordent parce qu'elles sont les deux faces d'une même paire, une tension et sa tension inverse autour d'un centre que personne n'habite. La paire n'a pas de première ligne (*Emergence of Quantum Correlations*, v4.0, 3.4).

L'expérience le dit d'ailleurs elle-même. Lue sur une face, la relation se coupe en deux et les franges s'effacent. Lue au centre, au réglage où l'éclair a autant de chances d'aller sur un détecteur que sur l'autre, quel que soit le côté longé, les franges reviennent : l'équipe écrit que l'interférence est renforcée dans les réglages qui portent moins d'information sur le chemin. Prise au centre, la relation se montre entière.

## 7. Ce que cette lecture ne dit pas

Elle ne dit pas que l'équipe a triché. Les comptes sont justes, les méthodes sont déclarées, et la plupart des nombres cités ici viennent de leur propre texte. La critique porte sur ce qu'on fait des comptes, et sur le nom qu'on pose au bout.

Elle ne dit pas non plus que les décimales ou le pli fabriquent, par eux-mêmes, l'écart de 0,043. Le script le vérifie dans les deux sens. Un arrondi à trois décimales déplace le nombre de 0,0005 au plus, quatre-vingt-six fois moins que l'écart. Ajouter des tours entiers à une phase ne change pas son cosinus, et la fidélité ne dépend de la phase que par son cosinus. Le pli jette les tours, mais il ne bouge pas ce nombre-là. Ce qui corrompt le rapport n'est donc pas l'arithmétique de l'arrondi : c'est la substitution. À chaque étape, un rapport entier est remplacé par une écriture, et c'est l'écriture qui est finalement nommée.

Elle ne prétend pas, enfin, savoir ce que donnent les comptes bruts lus en rapports entiers. Ces comptes ne sont pas publiés. Elle établit seulement qu'aucun des nombres publiés n'est un rapport de deux comptes entiers, que le seuil franchi est le centre de la paire, et que la correction de modèle pèse plus lourd que le franchissement mesuré.

## 8. Ce qui ferait tomber cette lecture

Elle tomberait si les comptes bruts de l'expérience étaient publiés, et si on y lisait directement, en rapports d'entiers, sans sélection d'un passage sur un million, sans regroupement, sans moyenne de matrices tirées au hasard, sans cible tournée après la mesure et sans correction de cohérence, un rapport qui dépasse le demi. La demande qui en découle est simple, et elle est la même que celle du corpus à toute la science reçue : publier les comptes entiers, et garder le reçu de chaque geste qui les transforme.

## 9. Conclusion

*On cache l'invisible* avait montré que les noms cachent les rapports. Göttingen montre l'étage d'en dessous : avant d'être nommé, le rapport lui-même est abîmé. Deux compteurs d'éclairs entiers deviennent un passage sur un million, puis des cases, puis une phase pliée sur le tour, puis une moyenne de matrices tirées au hasard, puis une décimale à marge, puis une cible tournée et un correctif. Au bout, il reste un nombre à peine au-dessus du centre de la paire, et on l'appelle intrication.

Le centre, lui, était là depuis le début : dans l'arête du prisme où aucun faisceau ne passe, dans les deux faces de mains opposées, dans le demi qu'il faut franchir. Garder le rapport comme rapport, c'est garder ce centre. L'écrire en décimales et le travailler, c'est le perdre, puis le baptiser.

### Références

<div class="refs" markdown="1">

Henke, J.-W., Jeng, H., Sivis, M., Ropers, C. (2025). Observation of quantum entanglement between free electrons and photons. Prépublication arXiv:2504.13047 v1, 17 avril 2025 ; parue dans *Nature Physics*, décembre 2026.

Henke, J.-W., Jeng, H., Ropers, C. (2024). Quantum eraser experiments for the demonstration of entanglement between swift electrons and light. arXiv:2404.11368.

Max-Planck-Institut für Multidisziplinäre Naturwissenschaften, communiqué relayé par idw-online, décembre 2026.

The Quantum Insider, « Scientists: Electron-Photon Entanglement Could Offer a New Way to Link Qubits With Light », 10 décembre 2026.

ScienceAlert, « World first quantum entanglement achieved between a free electron and a photon », décembre 2026.

Corpus ARC : *Science ou science-fiction* (sections 5 et 6.5) ; *On cache l'invisible* (sections 2, 3 et 3.5) ; *Le Pont final* (sections 3.3, 11 et 13.2) ; *Modulo* v2.1 (section 4.6) ; *Avant toute base, le 1-9* (4.3) ; *Emergence of Quantum Correlations* v4.0 (3.4).

</div>

### Vérification

Le script `rapport_corrompu_verif.py` (Python 3, bibliothèque standard seule) refait les comptes cités en quatre parties : le rapport entier et le demi (deux faces associées sans terme de phase donnent exactement ½, et le terme de phase s'ajoute au demi sans rien d'autre) ; la sélection (un passage sur un million) ; les nombres publiés (l'écart de 0,043, la correction de 0,097, les deux versions du correctif, les faisceaux de 64 % et 36 %, les 121° au lieu de 180°) ; et ce que les décimales et le pli ne font pas (l'arrondi borné à 0,0005, le cosinus inchangé par les tours entiers, la cible tournée qui ne fait jamais dépasser ½ à deux faces lues séparément). Dix-sept contrôles, aucun échec.

<div class="colophon" markdown="1">

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande. Corpus ARC, Filipe Bastos, CC BY 4.0.*

</div>
