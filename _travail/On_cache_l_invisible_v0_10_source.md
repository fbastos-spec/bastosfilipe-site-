<div class="kicker" markdown="1">

CORPUS ARC · ARCHITECTURE DE LA COHÉRENCE RELATIONNELLE

</div>

# On cache l'invisible, puis on cache dans l'invisible

<div class="subtitle" markdown="1">

Une seule machine, de Gauss au neutrino : l'outil coupe, le trou devient invisible, un nom s'y installe

</div>

<div class="byline" markdown="1">

**Filipe Bastos** · Corpus ARC · Version 0.10, 11 décembre 2026 · Licence CC BY 4.0

</div>

<div class="abstract" markdown="1">

**Résumé.** Depuis plusieurs mois, le corpus ARC instruit des procès qui semblaient séparés : celui du pli de Gauss, qui écrit le 9 comme 0 et jette les tours des nombres ; celui du chaos que fabriquent les outils de calcul ; celui du fluide, confondu avec le champ de vitesse qui le représente ; celui du gap de masse et du prolongement de Riemann ; enfin celui des particules, ces rapports mesurés auxquels on a donné un corps. Cet article montre que ces procès n'en font qu'un. Une même machine fonctionne à chaque étage du savoir moderne, et elle fonctionne en deux temps. Dans le premier, un outil jette une partie de ce qu'il manipule, et ce qu'il jette devient invisible, non parce que la nature le cache, mais parce que l'outil l'a retiré. Dans le second, on loge un nom dans le trou ainsi produit : le hasard, le chaos, l'entropie qui monte, la particule invisible, la singularité, le gap. Le nom s'installe là où personne ne peut aller vérifier, puisque c'est précisément l'endroit que l'outil a vidé, puis il revient justifier l'outil qui l'a fait naître. L'article lit ensuite, de l'extérieur, la forme des phrases que cette machine produit, montre que la même structure à deux faces se retrouve jusque dans les technologies d'aujourd'hui, et établit qu'une écriture qui garde les tours des nombres ne laisse aucun trou, donc aucune place où un nom puisse se cacher. Les comptes sont refaits par un script joint ; les lectures du corpus sont désignées comme telles ; les faits historiques sont datés et sourcés.

</div>

<div class="small" markdown="1">

**Mots-clés :** pli de Gauss ; réduction non réversible ; chaos déterministe ; entropie de regroupement ; réification ; neutrino ; épistémologie des instruments ; hachage cryptographique ; corrélation des paires ; matrices aléatoires ; corpus ARC.

</div>

## 1. Introduction : une machine, deux temps

Toute mesure commence par un choix. Pour calculer plus vite, pour écrire plus court, pour comparer ce qui ne se comparait pas, on décide de garder une partie de ce qu'on a sous les yeux et d'en laisser une autre. Ce choix n'est pas une faute. Simon Stevin, lorsqu'il publie *De Thiende* en 1585, veut que les marchands et les arpenteurs calculent sans fractions ; François Viète, en 1591, veut écrire d'un seul coup toutes les équations d'une même forme ; Carl Friedrich Gauss, en 1801, veut traiter d'un seul geste tous les nombres qui laissent la même trace dans une division. Chacun forge une abréviation, et chacune rend un service immense.

Le problème commence à la génération suivante. Celui qui reçoit l'outil ne refait pas le choix ; il le trouve fait, dans le manuel, sous la forme d'une règle. La partie laissée de côté n'apparaît plus comme une partie laissée de côté : elle n'apparaît plus du tout. Edmund Husserl a décrit ce glissement en 1936, au paragraphe 9 de *La Crise des sciences européennes* : la science mathématisée pose sur le monde un « vêtement d'idées », puis, de génération en génération, ce vêtement est pris pour le corps qu'il recouvrait. Ce qui était une décision d'écriture devient une frontière de la nature.

C'est le premier temps de la machine que décrit cet article : **on cache l'invisible**. Un outil coupe ; il garde ce qui l'intéresse et jette ce qu'il ne garde pas ; ce qu'il a jeté n'était pas invisible avant lui, il le devient par lui.

Le second temps suit presque mécaniquement : **on cache dans l'invisible**. Le trou laissé par la coupe finit par se faire sentir, sous la forme d'une irrégularité qu'on n'explique pas, d'un écart qui ne se referme pas, d'une énergie qui manque. Plutôt que de revenir à la coupe, on pose un nom dans le trou : on dit que la nature est aléatoire, qu'elle est chaotique, que l'ordre s'y perd, qu'une particule invisible emporte la différence. Ce nom désigne une chose qu'on ne peut pas montrer, et pour cause : elle loge exactement dans ce que l'outil a vidé. Puis la boucle se ferme. Le nom revient justifier l'outil : puisque la nature est aléatoire, il faut des outils probabilistes, et ce sont précisément eux qui ont jeté ce qu'on ne voit plus.

Une précision doit être posée d'entrée, parce que tout ce qui suit en dépend. Rien de ce qui suit ne met en cause le physique lui-même, c'est-à-dire ce qui agit sans attendre qu'on le décrive. Les mesures demeurent justes ; les théorèmes demeurent vrais dans les mondes qu'ils construisent ; les machines qui en sortent fonctionnent. Ce qui est en cause, c'est un passage précis, jamais démontré et toujours répété : celui qui va du trou au nom.

## 2. Le premier temps : cacher l'invisible

### 2.1 Le pli de Gauss

Tout nombre entier s'écrit d'une seule façon comme un nombre de tours de neuf, suivi d'une adresse de 1 à 9 : n = 9 × tours + adresse. Ainsi 2026 s'écrit 9 × 225 + 1, deux cent vingt-cinq tours et l'adresse 1. Le neuf, dans cette écriture, n'est jamais confondu avec le vide : 18 s'écrit 9 × 1 + 9, un tour et l'adresse 9. Cette écriture ne perd rien. À partir des tours et de l'adresse, on retrouve toujours le nombre entier, et l'on peut remonter n'importe quel calcul jusqu'à son point de départ (Volume 1 du corpus, *La Fondation*).

Le geste de 1801 fait autre chose. Il garde l'adresse, jette les tours, et écrit la clôture 9 comme un 0. Dès lors, 10, 19, 28 et 1 000 000 deviennent la même chose, puisqu'ils ont la même adresse ; écrits avec leurs tours, ils demeurent distincts. On peut mesurer ce que la coupe emporte. Pour désigner un entier parmi le premier million, il faut environ 19,93 bits d'information ; l'adresse seule n'en porte que 3,17. Le pli jette donc 84,10 % de l'information dès le premier million, et cette part grandit avec les nombres (compte refait au script ; *Modulo* v2.1, partie 2). Ce qui disparaît n'est pas un détail : c'est presque tout le nombre.

### 2.2 Le repli et le hasard fabriqué

La théorie du chaos a pour exemple canonique une transformation d'une simplicité désarmante : on prend un nombre entre 0 et 1, on le double, et si le résultat dépasse 1, on le replie dans l'intervalle en retirant sa partie entière. Écrite en binaire, l'opération décale tous les chiffres d'un rang vers la gauche, puis efface celui qui a franchi la virgule. Deux points de départ qui ne diffèrent que de 2⁻²⁰ arrivent, après vingt passages, exactement au même point : les vingt chiffres qui les distinguaient ont été effacés un par un. Pour qui ne regarde que les sorties, la trajectoire semble avoir perdu la mémoire de son origine, et l'on parle de sensibilité, d'imprévisibilité, de hasard.

Il suffit pourtant de ne pas replier, de garder la partie entière à chaque doublement, pour que tout change. Les deux trajectoires demeurent alors distinctes à chaque pas, et une simple division par 2²⁰ restitue exactement les deux départs (compte refait au script). Ce que la littérature appelle l'entropie de Kolmogorov-Sinaï de cette transformation, un bit par pas, mesure très exactement le débit auquel le repli jette les parties entières. Le hasard de cette carte n'est pas dans la nature : c'est le compte des tours jetés (*La formule du chaos* v6, formule II, Volume 3, chapitre 14).

### 2.3 Le regroupement et l'entropie qui monte

La physique tient deux principes qu'on enseigne côte à côte. Le premier dit que l'énergie se conserve : rien ne se perd. Le second dit que l'entropie d'un système isolé ne fait que croître : l'ordre se perd toujours. La coexistence de ces deux phrases devrait étonner davantage qu'elle ne le fait.

Prenons huit états, qui évoluent selon une permutation, c'est-à-dire une règle qui envoie chaque état sur un autre sans jamais en confondre deux. Aucun état ne se perd ; au niveau fin, l'entropie ne bouge pas, puisqu'on sait à chaque instant où se trouve le système. Regroupons maintenant ces huit états en deux cases de quatre, comme on regroupe des milliards de configurations microscopiques sous une température ou une pression. Si le système part des quatre états de la première case, l'entropie des cases est d'abord nulle ; après quelques pas, trois états se trouvent dans la première case et un dans la seconde, et l'entropie des cases monte à 0,81 bit (compte refait au script). Rien n'a changé dans les états ; seul le regroupement a produit la montée. Edwin Jaynes l'avait établi en 1965 : l'entropie fine de Gibbs demeure invariante sous toute évolution exacte, comme le veut le théorème de Liouville, et la croissance n'apparaît qu'avec le regroupement. La contradiction entre les deux principes n'est donc pas dans la nature ; elle vient d'un outil qui envoie plusieurs états sur une seule case (*Modulo* v2.1, partie 4.5).

### 2.4 La troncature de Stevin

Le rapport 1/3 est un rapport fini et exact : une chose partagée en trois. Écrit dans la notation décimale que Stevin généralise en 1585, il devient une suite qui ne s'arrête jamais, 0,333…, parce que la base dix ne se laisse pas diviser par trois. Toute machine qui calcule doit couper cette suite quelque part, et ce qu'elle coupe devient une erreur qui grandit à chaque itération. Le corpus a montré comment cette erreur, nourrie par des opérations pourtant exactes, produit à elle seule une divergence qu'on attribue ensuite au système étudié (*La formule du chaos*, formule I).

### 2.5 La moyenne et le manque de 1927

En 1927, Charles Ellis et William Wooster enferment une source de radium E dans un calorimètre de plomb et mesurent la chaleur totale qu'elle dégage. Ils trouvent environ 0,344 MeV par désintégration, alors que les électrons les plus rapides du spectre atteignent environ 1,16 MeV (*Proc. Roy. Soc. A* 117, 109). La chaleur additionne des millions d'événements et les range sous un seul nombre ; la pointe du spectre, elle, est un cas extrême. Ce sont deux objets différents. Le « manque » qu'on en tire, et qui fera naître le neutrino trois ans plus tard, est l'écart entre une moyenne et une pointe, rangées sous un seul nom : « l'énergie de la désintégration ».

### 2.6 Deux coupes instruites ailleurs

Deux autres coupes entrent dans la table de la section 3.1. Le corpus les instruit dans d'autres pièces, et il suffit ici de dire où elles se rangent.

La première est le passage au continu. Pour écrire le mouvement de l'eau, on remplace les grains d'un petit volume par une seule valeur, la vitesse du champ en ce point. C'est un regroupement, au sens de la section 2.3 : plusieurs états du grain sont envoyés sur un seul nombre, et ce qui les distinguait ne figure plus dans l'équation (mémoire Navier-Stokes, version 0.11).

La seconde est la division du rapport e/m. En 1897, les rayons cathodiques donnent un rapport, mesuré trois fois la même année. Entre 1909 et 1913, Robert Millikan mesure la charge seule, sur des gouttes d'huile, et la masse sort par division. Le rapport mesuré s'écrit dès lors comme deux nombres séparés, et ce qui est laissé de côté est leur relation : la masse n'a été obtenue que par division (*Science ou science-fiction*, section 4.3). Cette coupe appartient à la troisième couche décrite à la section 6, celle où les noms cachent les rapports.

### 2.7 Un seul geste

Le pli, le repli, le regroupement, la troncature et la moyenne ont l'air d'appartenir à cinq mondes différents : l'arithmétique, la dynamique, la thermodynamique, le calcul numérique, la physique nucléaire. Ils sont pourtant cinq formes d'un même geste : envoyer plusieurs choses sur une seule. En langage mathématique, chacun est une application qui n'est pas injective ; ce qui distinguait les choses envoyées au même endroit devient invisible. C'est le premier temps de la machine.

## 3. Le second temps : cacher dans l'invisible

### 3.1 La table des noms

À chacun des trous produits par le premier temps correspond un nom, posé à l'endroit exact où l'outil a vidé quelque chose.

<table><tr><th>Ce que l'outil a jeté</th><th>La forme que prend le trou</th><th>Le nom posé dedans</th></tr>
<tr><td>les tours des nombres (pli)</td><td>des nombres qui « se comportent au hasard »</td><td>le hasard, l'aléa</td></tr>
<tr><td>les décimales (troncature)</td><td>deux départs voisins qui divergent</td><td>le chaos de la nature</td></tr>
<tr><td>les états fins (regroupement)</td><td>un ordre qui « se perd »</td><td>l'entropie qui monte toujours</td></tr>
<tr><td>la relation entre la pointe et la moyenne</td><td>de l'énergie qui « manque »</td><td>le neutrino</td></tr>
<tr><td>la relation e/m, coupée en deux</td><td>une charge et une masse sans support</td><td>l'électron comme bille</td></tr>
<tr><td>le grain du fluide (passage au continu)</td><td>une vitesse qui « explose »</td><td>la singularité du fluide</td></tr>
<tr><td>le centre vide, la clôture 9 écrite 0</td><td>un écart qu'il faut « prouver »</td><td>le gap de masse</td></tr>
<tr><td>la clôture elle-même</td><td>un nombre qui « ne vaut rien »</td><td>le zéro, le vide</td></tr></table>

### 3.2 Le neutrino, un nom posé dans le complément d'une paire

Dans la désintégration du neutron, la clôture vaut Q = m_n − m_p − m_e = 0,782 MeV : c'est tout ce que la désintégration a à partager (compte refait au script). Dans la théorie qu'Enrico Fermi publie en 1934, l'énergie attribuée au neutrino n'est jamais mesurée ; elle est définie comme Q moins l'énergie de l'électron, si bien que la somme des deux donne toujours Q. C'est la structure d'une paire de complément, celle où 3 et 6 font 9 : la face que l'instrument ne lit pas reçoit un nom de corps (*Science ou science-fiction*, section 6.3).

### 3.3 La singularité, un nom posé sur une représentation

En 2026, plusieurs travaux ont établi qu'une solution des équations de Navier-Stokes, poussée par une force lisse, peut voir sa vitesse devenir infinie en un temps fini (OpenAI, 8 septembre 2026 ; Lei et Ren, 2026). Ces preuves portent sur le champ de vitesse u d'un continu idéal, qui n'a pas de grain. Or l'eau a un grain, des états, des parois ; en dessous d'une certaine échelle, elle n'est plus un champ continu. Le nom de « singularité du fluide » est posé sur u, et c'est l'eau qui en reçoit la réputation (mémoire Navier-Stokes, version 0.11).

### 3.4 Le gap, un nom posé à la place d'un centre

Le cadastre de neuf positions a un centre, 4,5, qui tombe entre deux chiffres : il est vide, et c'est autour de lui que tournent les paires (1, 8), (2, 7), (3, 6), (4, 5). Écrire le 9 comme 0 fait disparaître la clôture qui tenait cette symétrie ; il demeure alors un écart qu'on doit ensuite démontrer depuis le dehors, et que l'on appelle le gap de masse (*Le gap n'a jamais existé*, version 0.11).

### 3.5 Il n'y a jamais rien au bout

La dernière ligne de la table est la plus ancienne et la plus profonde. Quand le pli écrit le 9 comme 0, il ne se contente pas de jeter les tours : il pose à la place de la clôture le nom du rien. Le zéro est le premier nom installé dans un trou. Un tour complet, qui a parcouru toutes les positions, devient l'absence de tout ; ce qui fermait devient ce qui manque (*Le Zéro non construisible*). Toute la suite en découle. Le vide de la physique qu'on dit plein de particules virtuelles, la mer d'états que Dirac pose en 1930 pour expliquer le positon, la transparence qu'on prête à l'univers parce que les détecteurs ne s'allument presque jamais : chaque fois, on désigne comme rien ce que l'instrument ne lit pas.

Or il n'y a jamais rien au bout. Ce qu'un outil ne lit pas n'a pas cessé d'exister ; c'est l'outil qui a cessé de le compter. Le tour que le pli efface existe encore dans le nombre ; l'énergie que le détecteur ne capte pas a été reçue par la matière qu'elle a traversée, même si l'instrument ne sait pas compter cette réception. Dire « rien », c'est prendre le taux de l'instrument pour une propriété du monde, c'est-à-dire refaire, au plus profond, le second temps de la machine.

La physique en offre un cas où le nom et le compte se contredisent en toutes lettres. Quand un électron et un positon se rencontrent, ils forment un bref système lié, le positronium, puis se défont ; on appelle ce défaire une « annihilation », du latin *nihil*, rien. L'instrument, lui, ne compte jamais rien. Lorsque les deux spins sont opposés, leur somme vaut 1/2 − 1/2 = 0, et l'instrument relève deux dépôts d'énergie de 511 keV, au même instant, de part et d'autre, dont la somme est toute l'énergie de la paire ; la physique les appelle deux photons, et c'est cette paire de dépôts que lit chaque scanner de tomographie par émission de positons. Lorsque les spins sont parallèles, leur somme vaut 1/2 + 1/2 = 1, et le relevé donne trois dépôts. Le nom dit zéro ; le compte dit deux, ou trois. La coupe donne deux, l'ajout donne trois, et c'est exactement la paire d'équations 1 − 1 = 2 et 1 + 1 = 3 que le corpus suit ailleurs jusque dans la règle de Collatz (*Tout descend par 2, tout monte par 3*, sections 2.4 et 3).

### 3.6 Le premier choc des invisibles

Au printemps 1972, à l'Institut d'études avancées de Princeton, Hugh Montgomery prend le thé avec Freeman Dyson. Montgomery étudie les places que l'on appelle les zéros de la fonction zêta, et il ne les regarde pas une à une : il les prend deux par deux et les range selon leur distance. Il trouve que la densité de ces paires suit la formule 1 − (sin πu / πu)², où u est la distance comptée en battements de l'horloge des zéros. Dyson reconnaît aussitôt la formule. C'est celle qu'il avait calculée dix ans plus tôt pour l'espacement des niveaux d'énergie des noyaux lourds. Andrew Odlyzko la retrouve au calcul en 1987, sur des millions de ces places. L'épisode passe depuis pour le pont le plus étonnant entre l'arithmétique et la physique.

C'est en réalité la rencontre de deux invisibles. Personne n'a jamais montré un zéro de la fonction zêta comme on montre un chat : ces places n'apparaissent qu'avec le prolongement de la fonction, c'est-à-dire avec l'outil lui-même (*Le gap n'a jamais existé*, version 0.11). Personne n'a jamais vu non plus le niveau d'énergie d'un noyau : on compte des résonances, des neutrons absorbés à certaines énergies et non à d'autres, et le noyau est le nom donné au croisement de ces comptes (*Science ou science-fiction*, section 5). Chacun des deux avait d'ailleurs déjà reçu son nom dans son trou. En 1955, faute de pouvoir écrire l'interaction qui tient le noyau, Eugene Wigner pose à sa place une matrice dont les entrées sont tirées au hasard. L'interaction inconnue est jetée, et le mot « aléatoire » occupe la place vide : c'est la machine en deux temps, au cœur même de la physique nucléaire.

Le noyau occupe pourtant, dans cette histoire, une place qui devrait arrêter le regard. Le calcul de Dyson ne contient aucune physique : c'est de l'algèbre pure, faite sur des tableaux de nombres. Les résonances mesurées dans les noyaux le suivent, comme l'établissent en 1983 Oriol Bohigas, Rizwan Haq et Akhilesh Pandey en réunissant des centaines de niveaux de noyaux différents. Les places de la fonction zêta, qui ne contiennent que les entiers, le suivent aussi. Le noyau se tient entre deux objets sans matière, et il n'apporte rien de propre à l'espacement de ses niveaux : ce que l'instrument mesure en lui, une suite de nombres le possède déjà. Le premier choc des invisibles est donc aussi la démonstration la plus nette de la thèse de *Science ou science-fiction* : ce que l'on mesure dans la matière est un rapport, et l'instrument ne sait pas le distinguer d'un rapport purement arithmétique.

L'outil, enfin, a fabriqué la seule différence qu'on relève entre les deux. Les niveaux des noyaux et les places de la fonction zêta ne suivent pas exactement la même formule. Ils appartiennent à la même famille, et ne diffèrent que par un nombre, que la théorie appelle la force de la répulsion : 1 pour les noyaux, 2 pour les zéros. Or ce nombre, Dyson l'a montré en 1962 en classant ses matrices en trois familles, n'est rien d'autre que le nombre de composantes du nombre avec lequel on écrit la matrice : 1 pour une matrice écrite en nombres réels, 2 pour une matrice écrite en nombres complexes, qui portent une partie réelle et une partie imaginaire, 4 pour une matrice écrite en quaternions. La « symétrie par renversement du temps », qu'on invoque pour expliquer pourquoi le noyau prend des réels, est le nom posé ensuite pour justifier ce choix d'écriture. Et les zéros tombent dans la famille du 2 parce que le prolongement les a placés dans le plan complexe. La comparaison elle-même ne se fait qu'après un même geste appliqué aux deux suites : on les « déplie », c'est-à-dire qu'on divise chaque écart par l'écart moyen, de sorte qu'il vaille 1 de part et d'autre. C'est le regroupement de la section 2.3, et deux suites passées dans le même moule en sortent semblables.

Ôté l'outil, il ne demeure ni zéros ni hasard. La droite sur laquelle on range ces places est la droite de partie réelle ½, et ce demi est celui du centre vide sur la clôture, 4,5 / 9 = ½ (*Registre des erreurs*, R.8). Les places que l'écriture complexe appelle zéros sont la lecture de ce centre ; elle les nomme ainsi parce qu'elle a écrit la clôture comme un rien, ce que dit la dernière ligne de la table 3.1. La répulsion reçoit alors sa raison sans aucun hasard : rien ne peut se poser sur le centre, puisqu'il tombe entre deux positions, et deux marques ne s'y empilent donc jamais. La formule de Montgomery le porte en toutes lettres : elle vaut exactement 0 à la distance 0, aucune paire collée, et exactement 1 à chaque battement entier, où la paire tombe sur le compte de l'horloge (compte refait au script). Le compte qui demeure est celui que le corpus a déjà fait : sur 599 cases de l'horloge, 561 portent une seule marque, et deux marques voisines ne sont jamais à moins de 0,236 battement l'une de l'autre (*Riemann sans le zéro*, version 1.3, 5.1).

Il faut ajouter un dernier fait, qui montre où loge le nom. Montgomery n'a démontré sa formule qu'en supposant l'hypothèse de Riemann, et seulement sur une partie de la plage des distances ; au-delà, elle est une conjecture, appuyée par les calculs d'Odlyzko. Le hasard des zéros s'est donc installé exactement là où personne ne pouvait aller vérifier, ce que la section suivante décrit en général.

### 3.7 Pourquoi le nom tient

Le nom tient parce qu'il loge exactement dans l'endroit que l'outil a vidé. Pour le réfuter, il faudrait aller regarder dans ce que l'outil a jeté, et l'outil, par construction, ne garde pas ce qu'il a jeté. Le nom est donc protégé par le geste même qui l'a fait naître. Hans Albert a appelé ce procédé, en 1968, une « stratégie d'immunisation » : une thèse construite de telle sorte que toute absence de preuve se lit comme sa confirmation. Edwin Jaynes, en 1989, a nommé l'étape qui précède : le *mind projection fallacy*, l'erreur par laquelle une limite de notre connaissance est projetée sur la nature et devient une propriété des choses.

## 4. La logique des phrases, lue de l'extérieur

Une discipline qui répète chaque jour ses formules finit par ne plus les entendre. Le physicien manipule « un point sans étendue qui tourne » ou « un vide plein de particules » comme des jetons familiers ; la collision des termes ne se perçoit plus de l'intérieur. La méthode suivie ici est donc simple : prendre des phrases courantes, sans entrer dans leur cadre, et ne regarder que leur forme logique. Qu'est-ce qui est affirmé ? Qu'est-ce qui permettrait de le vérifier ?

<table><tr><th>Phrase courante</th><th>Sa forme logique</th></tr>
<tr><td>« Le neutrino traverse la Terre sans interagir ; il est presque indétectable. »</td><td>Une chose existe et se définit par ce qu'on ne voit pas d'elle.</td></tr>
<tr><td>« Les quarks existent, mais on ne peut jamais les isoler. »</td><td>Une chose existe à condition de ne jamais être montrée seule.</td></tr>
<tr><td>« Le hasard quantique est irréductible. »</td><td>Ce que l'outil n'a pas gardé est déclaré introuvable par nature.</td></tr>
<tr><td>« L'énergie se conserve, mais l'entropie croît toujours. »</td><td>Rien ne se perd, et quelque chose se perd toujours.</td></tr>
<tr><td>« L'électron est ponctuel, et il possède une rotation propre. »</td><td>Un point, sans étendue, qui tourne.</td></tr>
<tr><td>« L'électron et le positon s'annihilent. »</td><td>Deux choses deviennent rien, et l'instrument relève deux dépôts d'énergie.</td></tr>
<tr><td>« Le vide est rempli de particules virtuelles. »</td><td>Le vide est plein.</td></tr>
<tr><td>« La particule est à la fois une onde et un corpuscule. »</td><td>Deux noms d'objets pour une seule relation.</td></tr>
<tr><td>« Le trou du semi-conducteur se déplace avec une charge positive. »</td><td>Un manque se déplace et porte une charge.</td></tr>
<tr><td>« Le biceps et le triceps sont des muscles antagonistes. »</td><td>Deux muscles qui collaborent, nommés comme deux ennemis.</td></tr></table>

Ces dix phrases ont une forme commune. Une chose est affirmée ; elle ne peut pas être montrée ; la preuve de son existence est le trou qu'elle comble. La phrase se scelle elle-même, puisque chaque absence de preuve confirme qu'on avait raison de dire la chose invisible.

Elles ont aussi une texture commune. Chacune tient deux registres à la fois. Le premier est le physique : ce qu'un instrument a réellement enregistré, un éclair, une chaleur, un angle de déviation, une conductivité. Le second est le nom : une chose posée dans le trou. La phrase passe de l'un à l'autre sans le dire, et c'est pourquoi, lue de dehors, elle paraît contradictoire. Le verbe grec *skhizein* signifie fendre. Ces phrases sont fendues au sens propre : elles portent deux registres qui ne se rejoignent pas. La même fente se retrouve aujourd'hui dans les machines qui écrivent : une intelligence artificielle qui hallucine pose une phrase plausible là où elle n'a pas de chemin, et ses concepteurs ont montré qu'elle le fait parce que les barèmes notent l'aveu « je ne sais pas » comme un zéro (*L'IA sans clôture*, section 3).

La fente se referme dès qu'on rend au calcul ce que l'outil avait jeté. Le neutrino redevient le complément d'une paire. Le hasard redevient des tours non comptés. L'entropie redevient un regroupement. Le point qui tourne redevient une relation qui tourne (Volume 7 du corpus, É7.13 et É7.17 quater). Le vide plein redevient un tiers imposé, posé entre deux termes pour faire tenir un compte (*L'Observateur est la confusion*).

## 5. Les deux faces

### 5.1 Le hachage et la chaîne

La structure à deux faces ne se trouve pas seulement dans l'histoire des sciences ; elle fait tourner certaines des technologies les plus solides d'aujourd'hui. Une blockchain en offre l'exemple le plus pur, parce qu'elle tient les deux faces en même temps, chacune à sa place.

La première face cache. Le hachage, par exemple le SHA-256 qu'utilise Bitcoin et qui procède par additions modulo 2³², prend un bloc entier de transactions et le réduit à une empreinte de taille fixe. On ne remonte pas de l'empreinte au contenu : c'est le geste du pli, voulu et assumé. La seconde face garde. Chaque bloc contient l'empreinte du bloc précédent, si bien que la chaîne conserve son chemin entier depuis le premier bloc, sans jamais en jeter un seul. Modifier un bloc du passé casse aussitôt la soudure avec le suivant (compte refait au script). Le système fonctionne parce que les deux faces sont tenues ensemble, et que chacune demeure à sa place : on cache là où il faut protéger, on garde là où il faut prouver.

### 5.2 Un hasard parfaitement déterministe

Le hachage fournit en outre la démonstration la plus simple de la thèse du corpus sur le chaos. Changer un seul caractère d'un bloc change environ la moitié des 256 bits de son empreinte ; dans l'essai fait au script, 113 bits ont changé. La sortie paraît tirée au hasard, au point qu'on s'en sert comme source de hasard. Pourtant le hachage est strictement déterministe : le même bloc donne toujours la même empreinte, partout dans le monde. C'est le principe que le corpus pose pour la nature : même départ, même chemin. Le désordre n'est que dans le regard qui ne tient qu'une face. Qui ne regarde que les empreintes croit voir du hasard ; qui tient aussi la chaîne voit un ordre complet.

### 5.3 Le chaos local de l'adolescence

La même structure se lit dans une vie humaine. L'adolescence est un chaos, et un chaos réel : l'adolescent casse, se cherche, se croit fort, prend des raccourcis, cache ses mauvais tours. De l'intérieur, il ne voit pas qu'il grandit. Ses parents, trop proches, ne voient que le désordre ; ils s'inquiètent, se demandent s'il se trouvera un jour, interviennent, et finissent par croire au chaos. Pourtant on sait, vu de plus haut et après coup, qu'on sort grandi de ce passage. Le chemin était là ; il était seulement invisible pendant qu'on le vivait.

Le corpus donne à cette expérience sa figure exacte. Le 5 avance par pas de 5 et le 7 par pas de 7 ; séparés par l'axe du 6, ils ne se voient pas. Le 5 fait sept pas, le 7 en fait cinq, et ils se rencontrent à 35 (compte refait au script). Pour chacun, la rencontre est une surprise ; vue d'en haut, elle était écrite, puisque 5 × 7 = 7 × 5. Chacun, pour arriver, a dû marcher au compte de l'autre (*Le Carré du relais*, Th 6.2). Le Lexique du corpus en tire la définition du hasard déterminé : deux chemins déterminés, vus depuis l'un des deux, qui ne voit pas l'autre venir ; le hasard est toujours local (Volume 0, chapitre 2 ; Volume 2, É 7.13 bis et ter).

La science moderne a vécu son adolescence de la même manière. Elle s'est séparée de la philosophie naturelle, de Galilée et de ses figures, de Newton qui refusait de forger des hypothèses, de Faraday qui refusait les billes ; elle a cru tout connaître, a pris des raccourcis, et en a nommé les trous. Et, comme l'adolescent, elle a produit un chaos qui n'est pas seulement une illusion de regard. La lignée que le corpus a reconstituée, de Bacon qui retire le chemin de la preuve en 1620 à Descartes qui fait de la figure une équation et sort l'observateur du monde, de Gauss qui prend la clôture pour rien à Napoléon qui fait du pli une loi d'État, a fabriqué des désordres réels, jusque dans les sociétés (*Le Chaos Fabriqué*, Partie I, Volume 3, chapitre 22). Les inégalités sont réelles ; le chaos est réel. Mais il vient de gestes humains, et ce qu'un geste a fabriqué, un autre peut le défaire. Le chaos n'est pas la fin. Comme l'adolescence, il est un passage, douloureux et traversé.

### 5.4 La preuve est un chemin gardé

L'ironie de cette histoire tient en une phrase : une preuve est, par définition, un chemin gardé. Chaque pas y est écrit, et chacun peut le refaire. Or le geste répété partout dans la science moderne est l'inverse : garder le résultat et jeter le chemin. Le pli garde l'adresse et jette les tours ; la moyenne garde un nombre et jette les événements ; le nom garde la chose et jette le rapport. Le corpus en a daté l'origine : Bacon, en 1620, retire le chemin de la preuve (*Le Chaos Fabriqué*, Partie I, chapitre 7).

La société autour d'elle a fait le chemin contraire. En informatique, on garde chaque version d'un fichier, avec son auteur et sa date. En comptabilité, on garde toutes les pièces justificatives. Une blockchain garde chaque bloc depuis le premier. En Lean, une démonstration n'est acceptée que si chacun de ses pas est écrit et vérifié par la machine. Partout, on a compris qu'il faut documenter le chemin, sauf à l'endroit précis où l'on décide de ce qui est réel.

### 5.5 Une tension est la trace d'une décision oubliée

La physique d'aujourd'hui emploie un mot révélateur pour désigner ses désaccords inexpliqués : elle parle de « tensions ». Tension de Hubble, entre la vitesse d'expansion déduite du rayonnement fossile et celle qu'on mesure dans l'univers proche ; tension du dipôle cosmique, à plus de cinq écarts-types ; tension entre les deux durées de vie du neutron, environ 877,8 secondes en piège et 888 secondes en faisceau. Dans la lecture proposée ici, une tension est la trace d'une décision oubliée : un raccourci pris dans le passé, dont on porte les effets sans se souvenir de l'avoir pris. Comme l'adulte qui se demande pourquoi il vit en tension sans se rappeler les choix de son adolescence, la science cherche dans la nature l'origine d'un écart qui vient de ses propres outils. Le remède n'est pas de se punir de l'adolescence. C'est de retrouver la décision, de remonter au geste, de rendre au calcul le compte qu'on avait jeté. Une décision, une fois retrouvée, peut se reprendre.

## 6. Le même geste à chaque étage

La machine opère sur trois couches qui reposent l'une sur l'autre. Les lettres cachent les nombres : depuis Viète, 137 s'écrit α, et quiconque, comme Arthur Eddington à partir de 1929, essaie de le regarder de nouveau comme un nombre se voit soupçonné de numérologie. Le pli cache les tours : depuis 1801, le 9 s'écrit 0. Les noms cachent les rapports : depuis 1897, quand Joseph John Thomson donne le nom de corpuscule à un rapport que Wiechert et Kaufmann avaient mesuré la même année, un rapport mesuré reçoit une identité (*Science ou science-fiction*, sections 4 et 11). À chaque couche, les deux temps se répètent : une coupe rend invisible, et un nom s'installe dans l'invisible. C'est la même machine qui a produit le hasard des nombres, le chaos des systèmes, l'entropie qui monte, la particule invisible, la singularité du fluide et le gap de masse.

Cette troisième couche a une préhistoire : la question de Démocrite, qui voulait couper la matière jusqu'à un grain insécable. La nature lui répond depuis longtemps qu'on peut couper tant qu'on veut, et qu'on obtient toujours une relation : l'aimant brisé redonne deux aimants, chacun avec ses deux pôles, comme Pierre de Maricourt l'écrit dès 1269 (*Tout descend par 2, tout monte par 3*, section 2). L'histoire de cette troisième couche a un tournant qu'on raconte rarement, et il porte deux fois le même nom. Le 18 février 1867, William Thomson, qui deviendra Lord Kelvin, lit devant la Royal Society d'Édimbourg un mémoire intitulé *On Vortex Atoms*. Il y propose que les atomes ne soient pas des grains, mais des tourbillons fermés sur eux-mêmes, et que chaque élément chimique soit un nœud différent. Le mérite de l'idée est de répondre à une question que la chimie de Dalton posait sans la résoudre : pourquoi si peu d'espèces d'atomes, et tant d'exemplaires de chacune ? Parce qu'il n'existe qu'un petit nombre de façons de nouer une relation fermée, et que chacune se répète. Son collègue Peter Guthrie Tait passe ensuite des années à dresser les premières tables de nœuds, en vue d'y lire le tableau des éléments. Pour la première fois, la matière est pensée comme une géométrie de relations finies : des boucles qui s'entrelacent, qui vont en parallèle, qui se nouent à des hauteurs différentes.

Le second Thomson entre alors en scène. En 1882, l'Université de Cambridge met au concours du prix Adams la question suivante : décrire l'action l'une sur l'autre de deux tourbillons fermés dans un fluide parfait. Le prix va à un jeune homme de vingt-six ans, Joseph John Thomson, dont le *Traité du mouvement des anneaux tourbillonnaires* paraît en 1883. L'homme qui, quinze ans plus tard, donnera le nom de corpuscule au rapport e/m a donc commencé par étudier la matière comme deux relations nouées qui agissent l'une sur l'autre. En 1897, il abandonne le nœud pour la bille. Le tourbillon de Kelvin survit encore quelques années dans certains cercles, jusque vers 1906, puis il est oublié dans le sillage de l'électron, du noyau et de l'atome de Bohr. Le passage d'un Thomson à l'autre est exactement le geste que décrit cet article : une lecture de la matière comme relation entrelacée cède la place à un corps posé sur un rapport.

La relation nouée n'a pas disparu pour autant ; elle est revenue sous d'autres noms. Les nœuds de Tait sont devenus une branche entière de la topologie, et la théorie des cordes, au siècle suivant, a de nouveau décrit la matière comme des boucles qui vibrent par niveaux discrets. Mais elle en a refait des objets, des cordes tendues dans des dimensions qu'on ne voit pas. Le corpus a montré ce qu'elle devient quand on la rend à la relation : la corde est le lien entre un nombre et son miroir, 496 et 694, d'une tension de 198 = 2 × 99, autour d'un axe 595 qui ne bouge pas ; le nœud est le seul point immobile quand la corde vibre ; les colonnes du pavé 234 / 567 / 891 sont les rails parallèles ; et le paysage de 10⁵⁰⁰ vides est la spirale n = 9k + adresse écrasée en cercle, chaque hauteur comptée comme un monde séparé (*Les Cordes Réécrites*, v1.5, pièces C.6 et C.7). L'entrelacement, lui, a sa figure la plus simple dans les deux marcheurs de la section 5.3 : le 5 et le 7 vont chacun sur leur rail sans se toucher, et leurs chemins se croisent à 35. Tout y est géométrie, et géométrie finie.

Le geste atteint jusqu'aux noms que les disciplines se donnent à elles-mêmes. « Science » est un nom posé sur une pratique : celle de mettre des données en relations arithmétiques. Prise seule, sans le physique qu'elle représente, cette pratique ne signifie rien ; une balance ne dit pas ce qu'est le chat qu'elle pèse. L'expression « sciences sociales » montre le glissement à nu : elle remplace une activité précise, l'étude des relations entre les personnes, par un titre qui semble désigner un savoir à part. Dire « étude des relations sociales », c'est rendre au nom ce qu'il désignait.

## 7. L'écriture qui ne laisse pas de trou

La solution que propose le corpus n'est pas une critique de plus, c'est une écriture. Toute phrase écrite avec le pli, « a et b ont la même adresse par m », s'écrit sans perte a = b + m × t, en gardant le tour t ; l'outil n'est donc jamais nécessaire (*Modulo* v2.1, partie 3 ; *Le gap n'a jamais existé*, 4.4). Garder les tours, n = 9 × tours + adresse, et garder le 9 comme 9, c'est disposer d'une écriture où rien n'est jeté. Une écriture où rien n'est jeté ne produit aucun trou ; et là où il n'y a pas de trou, aucun nom ne trouve de place où se cacher.

Ce que cette écriture rend visible n'est pas mince. Dans les tours que le pli jette se trouvaient les premiers de Wieferich et de Wilson, les clés des cas d'Erdős-Straus laissés ouverts, l'avance d'une rotation et la quantification de sa phase (*Modulo* v2.1, partie 4 et tableau 4.8). Ce que la science reçue appelle mystère se lit, dans l'écriture qui garde, comme une partie du compte qu'on avait jetée.

## 8. Ce qui était déjà su, et ce que cet article ajoute

Le premier temps de la machine a été entrevu. Pierre Duhem, en 1906, sépare dans *La Théorie physique* la partie représentative d'une théorie, les rapports entre les mesures, qui survivent aux changements de théorie, de sa partie explicative, les corps imaginés pour figurer ces rapports, qui tombent d'une génération à l'autre. Husserl, en 1936, décrit le vêtement d'idées pris pour le monde. Henri Poincaré, dès 1902, écrit dans *La Science et l'hypothèse* que la science n'atteint pas les choses elles-mêmes mais les rapports entre les choses ; John Worrall en 1989 et James Ladyman en 1998 en ont tiré le réalisme structural.

Le second temps a été nommé. Alfred North Whitehead, en 1925, appelle « concret mal placé » le fait de prendre une abstraction pour une chose ; Jaynes, en 1989, nomme la projection d'une limite de l'outil sur la nature ; Albert, en 1968, décrit l'immunisation. Les comptes de la section 2 sont eux aussi connus séparément : Jaynes a montré en 1965 que l'entropie fine ne change pas, et l'entropie de Kolmogorov-Sinaï mesure le débit du repli.

Chacun de ces auteurs a vu un morceau de la machine, sur un siècle. Aucun ne l'a décrite entière, en deux temps, du pli de 1801 au neutrino, avec les comptes refaits ; aucun n'a montré que la même structure à deux faces tient jusque dans les technologies qui fonctionnent ; et aucun n'a donné l'écriture qui ne laisse pas de trou.

## 9. Ce qui ferait tomber cet article, et la direction

Un article qui reproche aux phrases de la science reçue de se sceller elles-mêmes doit énoncer ce qui le ferait tomber. Il en a deux critères, et la direction lui en donne un troisième. Si l'un des noms de la table 3.1 pouvait être établi sans aucun trou produit par un outil, c'est-à-dire montré comme on montre un chat, et non déduit d'un rapport, d'un compte ou d'une couleur, la ligne correspondante tomberait. Et si un mystère de la science reçue persistait après qu'on a rendu à son calcul tout ce que l'outil avait jeté, les tours, les décimales, les états fins et la pointe, la lecture proposée tomberait pour ce mystère.

La direction de la désintégration, longtemps tenue pour un maillon ouvert, se lit de la même façon. Le recul du noyau n'est pas aligné avec l'électron, ce que montrent les mesures de recul dès les années 1938 à 1942 ; et l'expérience de Chien-Shiung Wu, en 1957, montre que la désintégration a une orientation. Or la paire de complément est une paire de miroir : sur le cercle des neuf, chaque position k a pour reflet 9 − k par le diamètre (*Avant toute base, le 1-9*, 4.3). Un miroir inverse toujours la main ; les deux faces de la paire ne peuvent donc jamais avoir la même. Maurice Goldhaber, Lee Grodzins et Andrew Sunyar le mesurent en 1958 : le neutrino est toujours gaucher, l'antineutrino toujours droitier. On a nommé ce fait « violation de la parité », comme on a nommé « antagonistes » deux muscles qui collaborent (table de la section 4 ; *La pièce est tenue*, 9.5). Le recul qui ne s'aligne pas est la trace du troisième terme : une pièce a deux faces et une bordure, et seule la bordure touche les deux (*La pièce est tenue*, 2.2) ; l'électron et le complément sont les faces, le noyau et le milieu traversé tiennent la place de la bordure. La lecture s'expose ainsi à un troisième critère de chute : deux faces de la même main dans une même désintégration, un neutrino droitier ou un antineutrino gaucher, la ferait tomber. Aucun n'a jamais été observé (*Science ou science-fiction*, section 6.5).

## 10. Conclusion

On a d'abord caché l'invisible : un outil a jeté une part du compte, pour calculer plus vite, et la génération suivante a oublié qu'il y avait eu un choix. On a ensuite caché dans l'invisible : à la place du trou, on a mis un nom qu'on ne peut pas aller voir, et le premier de ces noms fut le rien lui-même. Puis le nom a justifié l'outil. Cette machine n'est ni un complot ni une erreur de calcul ; c'est la manière dont une civilisation pressée a grandi, comme grandit un adolescent, en cassant et en oubliant. Elle a produit des désordres réels, et aussi des machines qui marchent, parce que les machines tiennent sur les rapports et non sur les noms.

Garder les tours, n = 9 × tours + adresse, défait les deux temps à la fois. Rien n'est jeté, donc rien n'est invisible, donc aucun nom n'a de place où se cacher. Et il n'y a jamais rien au bout : seulement un compte que l'on avait cessé de faire.

### Références

Albert, H. (1968). *Traktat über kritische Vernunft*. Tübingen : Mohr.

Bacon, F. (1620). *Novum Organum*. Londres.

Dirac, P. A. M. (1930). A Theory of Electrons and Protons. *Proc. R. Soc. Lond. A*, 126, 360-365.

Duhem, P. (1906). *La Théorie physique : son objet, sa structure*. Paris : Chevalier et Rivière.

Bohigas, O., Haq, R. U., Pandey, A. (1983). Fluctuation Properties of Nuclear Energy Levels and Widths. In *Nuclear Data for Science and Technology*. Dordrecht : Reidel, 809-813.

Dyson, F. J. (1962). The Threefold Way: Algebraic Structure of Symmetry Groups and Ensembles in Quantum Mechanics. *J. Math. Phys.*, 3, 1199-1215.

Ellis, C. D., Wooster, W. A. (1927). The Average Energy of Disintegration of Radium E. *Proc. R. Soc. Lond. A*, 117, 109-123.

Fermi, E. (1934). Versuch einer Theorie der β-Strahlen. I. *Zeitschrift für Physik*, 88, 161-177.

Goldhaber, M., Grodzins, L., Sunyar, A. W. (1958). Helicity of Neutrinos. *Phys. Rev.*, 109, 1015-1017.

Gauss, C. F. (1801). *Disquisitiones Arithmeticae*. Leipzig : Fleischer.

Guiard, Y. (1987). Asymmetric Division of Labor in Human Skilled Bimanual Action. *Journal of Motor Behavior*, 19, 486-517.

Husserl, E. (1936). Die Krisis der europäischen Wissenschaften und die transzendentale Phänomenologie. *Philosophia*, 1, 77-176.

Kelvin (Thomson, W.) (1867). On Vortex Atoms. *Proc. R. Soc. Edinburgh*, 6, 94-105.

Jaynes, E. T. (1965). Gibbs vs Boltzmann Entropies. *American Journal of Physics*, 33, 391-398.

Jaynes, E. T. (1989). Clearing up Mysteries: The Original Goal. In *Maximum Entropy and Bayesian Methods*. Dordrecht : Kluwer.

Ladyman, J. (1998). What is Structural Realism? *Stud. Hist. Phil. Sci.*, 29, 409-424.

Montgomery, H. L. (1973). The Pair Correlation of Zeros of the Zeta Function. *Proc. Sympos. Pure Math.*, 24, 181-193.

Odlyzko, A. M. (1987). On the Distribution of Spacings Between Zeros of the Zeta Function. *Math. Comp.*, 48, 273-308.

Lei, Z., Ren, X. (2026). Finite-Time Blowup for Navier-Stokes with Smooth Forcing, Part I. arXiv:2609.35406.

OpenAI (2026). *Finite Time Blowup for Navier-Stokes*. Manuscrit publié le 8 septembre 2026.

Poincaré, H. (1902). *La Science et l'hypothèse*. Paris : Flammarion.

Stevin, S. (1585). *De Thiende*. Leyde : Plantin.

Thomson, J. J. (1883). *A Treatise on the Motion of Vortex Rings*. Londres : Macmillan (prix Adams 1882).

Sherrington, C. S. (1906). *The Integrative Action of the Nervous System*. New York : Scribner.

Silliman, R. H. (1963). William Thomson: Smoke Rings and Nineteenth-Century Atomism. *Isis*, 54, 461-474.

Thomson, J. J. (1897). Cathode Rays. *Philosophical Magazine*, 44, 293-316.

Viète, F. (1591). *In artem analyticem isagoge*. Tours : Mettayer.

Wheeler, J. A., Feynman, R. P. (1945). Interaction with the Absorber as the Mechanism of Radiation. *Rev. Mod. Phys.*, 17, 157-181 ; (1949), 21, 425-433.

Wigner, E. P. (1955). Characteristic Vectors of Bordered Matrices with Infinite Dimensions. *Annals of Mathematics*, 62, 548-564.

Whitehead, A. N. (1925). *Science and the Modern World*. New York : Macmillan.

Worrall, J. (1989). Structural Realism: The Best of Both Worlds? *Dialectica*, 43, 99-124.

Wu, C. S., et al. (1957). Experimental Test of Parity Conservation in Beta Decay. *Phys. Rev.*, 105, 1413-1415.

**Corpus ARC.** *La pièce est tenue* v0.2 ; *Avant toute base, le 1-9* v0.4 ; *Tout descend par 2, tout monte par 3* v0.2 ; *L'IA sans clôture* v0.2 ; *Les Cordes Réécrites* v1.5 ; *Modulo* v2.1 ; *La formule du chaos* v6 (Volume 3, chapitre 14) ; *Le Chaos Fabriqué*, Partie I (Volume 3, chapitre 22) ; *Le gap n'a jamais existé* v0.11 ; *Le Zéro non construisible* ; *Riemann sans le zéro* v1.3 ; *Registre des erreurs* (R.8) ; mémoire Navier-Stokes v0.11 ; *L'Observateur est la confusion* ; *Le Carré du relais* ; *Science ou science-fiction* v0.6 ; Volume 0 (Lexique) ; Volume 2 (É 7.13 bis et ter) ; Volume 7 (É7.13, É7.17 bis, ter et quater) ; Volume 9, chapitre 1.

### Vérification

Le script `cacher_verif.py` (Python 3, bibliothèque standard seule) refait chacun des comptes cités : la part d'information jetée par le pli, la carte du doublement avec et sans repli, l'entropie de regroupement, la clôture Q, l'écriture de 2026 et de 18, le hachage déterministe et sa chaîne, la rencontre du 5 et du 7, et les sommes de spins du positronium. Exécuté au build du 11 décembre 2026 : 18 contrôles, aucun échec.

### Notes de version

Version 0.10 (11 décembre 2026) : à la section 9, la direction de la désintégration est lue par la paire de miroir (Goldhaber, Grodzins et Sunyar, 1958) et par la bordure de la pièce, avec un troisième critère de chute ; une dixième phrase à la table de la section 4 (les muscles antagonistes) ; *La pièce est tenue* entre dans les références. Version 0.9 (11 décembre 2026) : ajout de la section 3.6, « Le premier choc des invisibles » (Montgomery et Dyson, 1972 ; Wigner, 1955 ; la force de répulsion 1, 2 ou 4 comptée par les composantes du nombre qui écrit la matrice ; le dépliement ; les places dites zéros lues comme le centre ½) ; l'ancienne section 3.6 devient 3.7. Version 0.8 (11 décembre 2026) : ajout de la section 2.6, qui range les deux coupes de la table 3.1 que la section 2 ne décrivait pas, le passage au continu et la division du rapport e/m ; l'ancienne section 2.6 devient 2.7 ; « positon » partout ; la note de la version 0.5 précise à quelles sections de cet article les renvois ont été ajoutés ; renvois mis à jour vers *Science ou science-fiction* v0.5. Version 0.7 (11 décembre 2026) : section 3.5 et table de la section 4, l'instrument ne voit pas deux photons, il relève deux dépôts d'énergie de 511 keV en coïncidence. Version 0.6 (11 décembre 2026) : à la section 9, la somme de flèches ramenée à zéro est retirée au profit de la relation à trois termes écrite comme la clôture Q ; renvois mis à jour. Version 0.5 (11 décembre 2026) : ajout, à la section 3.5, de l'« annihilation » qui donne deux photons, ou trois lorsque les spins s'ajoutent ; une neuvième phrase à la table de la section 4 ; renvois, à la section 6, vers *Tout descend par 2, tout monte par 3* (Démocrite) et, à la section 4, vers *L'IA sans clôture* (l'hallucination). Version 0.4 (11 décembre 2026) : ajout, à la section 6, du tournant des deux Thomson (l'atome comme nœud de Kelvin en 1867, le prix Adams de J. J. Thomson en 1882 sur deux tourbillons fermés, puis la bille de 1897) et du retour de la relation nouée dans la théorie des cordes, relue par *Les Cordes Réécrites*. Version 0.3 (11 décembre 2026) : la pièce est réécrite en forme d'article, en prose continue ; ajout de la section 3.5 (il n'y a jamais rien au bout) et de la section 5 (les deux faces : le hachage et la chaîne, le hasard déterministe, l'adolescence, la preuve comme chemin gardé, les tensions) ; ajout du paragraphe sur le mot « science » et l'étude des relations sociales (section 6). Version 0.2 : section « déjà su », direction lue comme relation au milieu. Version 0.1 : première inscription.

<div class="colophon" markdown="1">

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande. Corpus ARC, Filipe Bastos, CC BY 4.0.*

</div>
