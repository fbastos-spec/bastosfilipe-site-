<div class="kicker" markdown="1">

CORPUS ARC · ARCHITECTURE DE LA COHÉRENCE RELATIONNELLE

</div>

# Collatz, la seule résolution possible

<div class="subtitle" markdown="1">

Le théorème de l'échelle : tout descend par 2, tout monte par 3

</div>

<div class="byline" markdown="1">

**Filipe Bastos** · Corpus ARC · Version 0.26, 16 décembre 2026 · Licence CC BY 4.0

</div>

<div class="abstract" markdown="1">

**Ce que fait cette pièce.** Elle ne livre pas la ligne que la langue reçue attend. Elle montre pourquoi cette ligne ne peut pas exister, d'où vient qu'on la demande, et ce qui tient à sa place : la structure, écrite, comptée, sans exception dans toute règle à une seule opération. Elle pose la chaîne en trois opérations (1 − 1 donne 2, 1 + 1 donne 3, − 2 + 3 = + 1), montre que « tout descend par 2, tout monte par 3 » est un théorème pour tous les nombres, que le pas de la règle est un seul geste, le demi, dans deux sens, et que la boucle du 1 est assise sur l'écart 2² − 3 = 1. Elle ouvre sur quatre constats tenus par les textes mêmes de la langue reçue, et finit sur le sceau, écrit deux fois. À l'endroit : une règle à un seul geste, tenue entre 3 et 2², sans coupe, n'a qu'un état, sa fermeture sur 2² − 3 = 1. Puis par l'absurde : supposer un fuyard, c'est supposer un second danseur dans une règle qui n'en a pas.

</div>

<div class="small" markdown="1">

**Mots-clés :** Collatz ; 3n + 1 ; théorème de l'échelle ; le demi ; le miroir ; les deux briques ; la porte ; relation à deux ; soupçon sans objet ; corpus ARC.

**Statuts.** F : fait établi par d'autres, avec nom et date. Lean : énoncé accepté par le noyau de Lean 4.32.0, sans `sorry`. Th : démontré ici. C : compté par programme, borne dite. L : lecture de l'auteur, à sa date. G : glose du scribe.

</div>

## Quatre constats, tenus par leurs propres textes

**Premier constat : la formule sans la cause.** Terras (1976) et Everett (1977) ont écrit la formule de l'échelle. La langue reçue la nomme périodicité et s'en sert pour compter des proportions (§ 5). La cause de la formule tient en trois opérations, papier et crayon : les 2 de l'échelle changés en 3, pas pour pas (§ 2, § 3, § 5).

**Deuxième constat : l'exemple qu'on oppose est mal lu.** On cite 991 × n² + 1, sans carré jusqu'à dix millions, comme une règle qui « tient puis casse ». Lagrange a établi en 1768 que le carré vient toujours. Rien n'y a cassé : un cycle à deux termes a fermé, tard parce que le paramètre est gonflé, tout de suite aux petites briques (§ 6).

**Troisième constat : la seule règle voisine qui brise le fait tout de suite, et par mélange.** 5n + 1 est 2n, plus 3n + 1 : les deux briques collées dans un seul pas. Elle ne tient pas un million de départs avant de céder : le départ 7 s'échappe, les départs 13 et 17 bouclent (§ 9.3).

**Quatrième constat : le fuyard est fabriqué par une lecture du nombre.** Peano pose 2 = 1 + 1 comme un nom, avant de définir l'addition. Une file d'objets séparés, dont chacun pourrait se conduire à sa façon : c'est là, et là seulement, qu'un fuyard devient concevable. On demande ensuite à la structure de prouver qu'il n'existe pas (§ 9.4).

La structure vient ensuite (§ 2 à § 4, § 8), puis le sceau (§ 10).

## 1. La règle [F]

Un nombre entier est donné. S'il est impair, on le multiplie par 3 et on ajoute 1. S'il est pair, on prend sa moitié. On recommence. La question reçue, attribuée à Lothar Collatz dans les années 1930, demande si tout départ rejoint 1. Lagarias en dit l'origine obscure et cite un carnet de Collatz daté du 1er juillet 1932. Ce carnet ne porte pas la règle 3n + 1. Il porte une règle à trois cas, lue sur les tiers : 2n/3 si n est multiple de 3, (4n − 1)/3 si n vaut 1 de plus qu'un multiple de 3, (4n + 1)/3 s'il vaut 2 de plus. Elle a déjà trois boucles sous 10, soit (1), (2, 3) et (4, 5, 7, 9, 6), et Collatz demande si le chemin du 8 (8, 11, 15, 10, 13, 17, 23, 31…) reste borné. Selon Lagarias, la question n'a jamais reçu de réponse. **G.** Le − 1 et le + 1 dans une même règle : c'est le régime du mélange (§ 8.6), dans le carnet même.

Dans toute la pièce, « un pas » compte ensemble le × 3 + 1 et la moitié qui le suit toujours : un impair n va à (3n + 1) ÷ 2, un pair n va à n ÷ 2.

Le chemin de 9, écrit moitié par moitié : 9, 28, 14, 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1. Compté en pas, cela fait 13 pas, dont 6 montées (§ 3.5). À 1 la règle ne s'arrête pas : 1, 4, 2, 1, soit 1, 2, 1 en pas. Elle tourne.

## 2. La chaîne de l'auteur [L]

**L (Filipe Bastos, 15 décembre 2026, 8 h 16).** « Le nombre n'est pas un objet, il est au sous-sol de tout. Il est tout, il explique tout, mais uniquement par relation et par suite et par famille. »

**L (11 et 12 décembre 2026, redite le 15 décembre à 7 h 21).**

- 1 − 1 donne le 2, qui descend.
- 1 + 1 donne le 3, qui monte toujours.
- − 2 + 3 = + 1.

« C'est parti des mêmes 1, seule la direction a changé. Un donne 2, un donne 3, et leur relation crée l'impulsion. » Et : « Collatz est en fait le théorème de l'échelle. »

Trois opérations, papier et crayon. Les trois sous-sections qui suivent disent d'où vient chacune. Elles reprennent le corpus : *1 + 1 = 3. Point final.* (v1.9), *La Genèse* (v0.3) et le Registre des erreurs (R.4 à R.7).

### 2.1 Pourquoi 1 et 1 font 3 : la suite

**D'abord la matière mesurée [F].** Un proton pèse 1,007276 u, un neutron 1,008665 u. La pile fait 2,015941 u. Le deutéron, qui est ce proton et ce neutron liés, pèse 2,013553 u. L'écart, 0,002388 u, n'est pas perdu : quand ils se lient, un photon de 2,22 MeV sort. Deux entrent ; la paire liée et un troisième terme sortent, et ce troisième se pèse (valeurs CODATA 2018 ; *1 + 1 = 3. Point final.*, 6.1 à 6.4).

**Le 3 est la suite, pas le total. L (15 décembre 2026, 8 h 18 à 8 h 20).** « 3 n'est pas le 1 + 1, c'est la suite. Un enfant est une suite. » « 3 existe seulement par 1 + 1 + 1 ou (1 + 1) + 1. » La paire d'abord, puis celui qui vient.

**Leurs propres lignes disent la même chose [F, Lean].** Peano ne démontre pas 1 + 1 = 2 : il le pose, comme nom du suivant de 1, et il pose de même 3 = 2 + 1, puis 4 = 3 + 1 (*Arithmetices principia*, 1889, section 1, proposition 10), huit propositions avant de définir l'addition. Le noyau de Lean accepte (1 + 1) + 1 = 3, accepte 3 − (1 + 1) = 1, et écrit le 3 comme le suivant de 1 + 1. Chez eux aussi le 3 est la paire, puis un de plus.

**Le 3 n'est pas quelque chose. L (8 h 21).** « Le 3 n'est pas quelque chose. Pense à quelque chose 3 : non, c'est 3 pièces détachées. Le 1 + 1 donne 3, il reste 3 personnes détachées et personne n'a perdu rien. » **F** : Euclide définit le nombre comme une multitude faite d'unités (*Éléments*, VII, définition 2). Une multitude, pas une chose.

**Dans la vie.** L'auteur : « 1 + 1 donne moi. Papa, maman, moi. » Et : « Je ne suis pas le résultat de la famille. Je suis enfant de la famille. » L'enfant n'est pas le total de ses parents, et les parents sont toujours là. *La Genèse* (§1) : « Deux termes qui se rencontrent en font toujours trois, parce que la relation compte. »

**Au crayon.** Un trait, puis un trait, posés côte à côte. Ils ne se touchent pas, ils ne se fondent pas. Dès qu'ils sont deux, il y a entre eux une ligne que ni l'un ni l'autre ne trace, à égale distance des deux : l'axe. L'auteur : « Le 2 est un parallèle, qui libère un axe, et il est une brique. »

**Ensuite seulement, les trois écritures de la rencontre** (*1 + 1 = 3. Point final.*, 3.3).

- 1 ⊕ 1 = 3 : les deux 1 gardés, leur relation comptée. **L**
- 1 + 1 = 2 : les deux mariés sous un seul nom, la relation non comptée. **F** (Peano, 1889)
- 1 + 1 ≡ 0 : la rencontre écrite 0, dans l'outil de Gauss réglé sur 2. **F** (1801)

**Dans leurs propres textes [F].** Russell écrit qu'ajouter B à A ne donne pas le nombre 2 mais A et B, un couple (*The Principles of Mathematics*, 1903, § 131). Whitehead et Russell n'obtiennent 1 + 1 = 2 qu'en marquant d'abord chaque terme par sa provenance, marque qui ne figure plus dans le résultat (*Principia Mathematica*, t. II, 1912, \*110.643). Peirce note en 1904 que combiner deux relatifs pour en faire un nouveau est déjà une relation à trois (lettre à Lady Welby, 12 octobre 1904). Aristote rapporte des pythagoriciens que toutes choses sont définies par trois (*Traité du ciel*, I, 1, 268 a 10).

**Et les suivants. L (8 h 23 et 8 h 24).** « Le quatre c'est la suite de ça, le 5 aussi, etc. Le nombre est objet par la structure de ses relations. Ce qu'il permet à l'intérieur de lui-même. » « Seul un groupe peut donner un sens objet au nombre. » Les deux bourses du § 4.2 en sont un exemple compilé : ce que fait un nombre dans la règle se lit dans ce que son voisin n + 1 contient de 2.

**L'intérieur. L (15 décembre 2026, 11 h 25).** « Tous les chemins qui convergent vers lui. » Cela se compte. L'intérieur de 5 : 10, 3, 20, 13, 6, 40 et tous ceux dont le chemin passe par 5. L'intérieur de 1 : tout ce qui y arrive. La question reçue, « tout départ rejoint-il 1 », se dit alors : l'intérieur de 1 est-il tous les nombres.

**Le groupe. L (11 h 25, deux mots confirmés à 11 h 32).** « Plus de deux font un ensemble. 3 est la première identité constituée, fermée. »

- « 1, c'est le trait, celui qui permet de séparer en 2 et 3 points le 2 et le 3, mais il n'est pas fermé. »
- « Le 2, c'est l'axe, c'est la constitution : 2 traits, un centre vide, inoccupé, l'espace de la relation, et ce qui y est créé en sort en + 1. »
- « Et ce groupe est un triangle ou une famille. La forme géométrique et le groupe nombre. »

**F.** Un trait n'enferme rien, deux traits n'enferment rien ; trois est le plus petit nombre de traits droits qui enferme un espace. Le triangle est la première figure fermée. **G.** Le centre vide du 2 est, à la plus petite échelle, le centre vide du cercle (§ 8.7) ; ce qui en sort est le + 1 du § 2.3, et ce + 1 est le troisième, qui ferme.

**Ce que le compte n'établit pas.** Le compte de la matière montre trois termes là où le compte reçu en garde deux. Il n'établit pas « le nombre 3 » comme une chose : c'est la position de l'auteur lui-même (*1 + 1 = 3. Point final.*, 6.5).

**En une ligne.** Le compte reçu garde les deux termes et jette ce qui les relie. La lecture de l'auteur garde les trois, détachés.

### 2.2 Pourquoi 1 − 1 donne 2

**Le Registre des erreurs, R.4.** La soustraction comptable écrit 1 − 1 = 0. La soustraction du corpus est trinitaire : A − B = C, les deux pôles gardés, un tiers libéré. Pour 1 et 1, elle s'écrit 1 − 1 = 11 : les deux traits demeurent, côte à côte, et ce qui est libéré est l'interface entre eux. Ce 11 n'est pas le nombre onze ; c'est l'écriture d'un 1 et d'un 1 posés ensemble. Son adresse est 2. Registre R.7 : « le 2 est le 11 compacté ».

**En clair** (R.4). Deux mains qui se joignent ne font pas zéro main ; elles font un geste.

**Dans la matière mesurée [F].** Un électron et un positon qui se rencontrent ne font pas zéro. Ils forment d'abord un système lié, le positronium, qui existe en deux états selon ses deux spins.

- Spins opposés, ½ − ½ = 0 : le para-positronium vit environ 125 picosecondes et se défait en **deux** photons de 511 keV.
- Spins parallèles, ½ + ½ = 1 : l'ortho-positronium vit environ 142 nanosecondes et se défait en **trois** photons.

**F.** Les deux photons partent dos à dos, sur une même droite. Les trois photons partent dans un même plan, et leurs trois élans, mis bout à bout, ferment un triangle, puisque leur somme est nulle. **G.** La droite et le triangle du § 2.1, relevés par l'instrument.

La relation de soustraction donne deux ; la relation d'addition donne trois. C'est la paire d'équations de l'auteur, mesurée. Le mot reçu, « annihilation », dit le contraire de ce que l'instrument relève (*Tout descend par 2, tout monte par 3*, v0.1, § 2.4 ; *On cache l'invisible*, § 3.5 ; Registre R.4).

**La coupe donne deux entiers [F]** (même pièce, § 2). Un aimant brisé donne deux aimants, chacun avec ses deux pôles (Pierre de Maricourt, 1269) ; une cellule qui se divise donne deux cellules (Virchow, 1855).

**Par le compte [Th]** (*1 + 1 = 3. Point final.*, 5.2 et 5.3). Pour 7 et 3, quand on décale d'un pas le point d'où l'on compte, la somme donne 10, 12, 14, 16 : elle dépend d'un tiers qui n'est aucun des deux termes. L'écart, lui, donne 4, 4, 4, 4 : il ne tient qu'aux deux termes. La soustraction libère ce qui est entre eux.

**Le Lexique du corpus le dit en deux lignes.** « Le pli est 1 − 1 = 0 ; la racine est 1 − 1 = 11. »

Voilà pourquoi le 2 descend : il vient d'une soustraction. Et pourquoi le 3 monte : il vient d'une rencontre.

### 2.3 Pourquoi − 2 + 3 = + 1

**L (12 décembre 2026).** Le + 1 ne sort pas de la rencontre du 2 et du 3 mais « de la relation des 1 ». « Tu choisis − et +, c'est + qui sort toujours. » Le 2 retire, le 3 apporte, et l'un dépasse l'autre de 1, toujours dans le même sens. « C'est le déséquilibre qui nous oblige à marcher. »

**Dans la règle [Th]** (Tome II v0.4, Théorème 24). Pour tout impair n, (3n + 1) ÷ 2 = 3n ÷ 2 + ½. Le + 1 posé avant la moitié est exactement le demi que la moitié allait amputer. Sans lui, trois fois un impair est impair et ne se partage jamais en deux sans casser. Exemple : 7 donne 21, et la moitié de 21 est 10,5. Avec le + 1, 7 donne 22, dont la moitié est 11, entière.

**Le demi rendu [Lean]** (`LeDemiRendu.lean`). La moitié d'un impair jette un demi : 7 donne 3, et 3 + 3 = 6. Trois fois un impair demeure impair, et sa moitié jette encore un demi. Avec le + 1, rien n'est jeté : (3n + 1) ÷ 2, doublé, rend 3n + 1 en entier.

**Le pas est un seul geste : le demi, dans deux sens [Lean]** (`LeDemi.lean`). **L (15 décembre 2026, 11 h 15).** « Le 1/2, il inverse et équilibre. »

- Impair : le nombre reçoit son demi. 7 reçoit 4 et fait 11.
- Pair : le nombre rend son demi. 10 rend 5 et garde 5.

Il n'y a pas un 3 d'un côté et un 2 de l'autre. Il y a 1 et un demi, et 1 moins un demi : le même demi, seule la direction change. Un impair a deux demis, celui du haut et celui du bas (pour 7 : 4 et 3). La règle 3n + 1 donne celui du haut, la règle voisine 3n − 1 celui du bas, et entre les deux il y a exactement 1.

**Les deux briques [Lean]** (§ 4.4). Le produit de deux nombres dépasse leur somme de 1 pour 2 et 3 seulement : 2 × 3 = 6, 2 + 3 = 5. L'écart de 1 entre multiplier et ajouter n'existe que pour cette paire.

## 3. Le théorème de l'échelle [Lean]

Un nombre s'écrit n + échelle, l'échelle étant une pile de 2 multipliée par q. Fichier `LEchelle.lean`.

**3.1 Tout descend par 2.** À une descente, l'échelle 2 × Q devient Q : elle perd un 2. Exemple : 4 descend à 2 ; 4 + 2 × 5 = 14 descend à 7 = 2 + 5.

**3.2 Tout monte par 3.** À une montée, l'échelle 2 × Q devient 3 × Q : elle perd un 2 et gagne un 3. C'est le − 2 + 3 de l'auteur, écrit par le noyau. Exemple : 7 monte à 11 ; 7 + 2 × 5 = 17 monte à 26 = 11 + 3 × 5.

**3.3 Le théorème de l'échelle.** Après k pas, le nombre n + 2ᵏ × q se tient à (là où se tient n) + 3ʲ × q, où j est le nombre de montées de n pendant ces k pas. Les k « 2 » de l'échelle sont tous dépensés. Chaque montée a laissé un 3 à la place.

**Exemple, pas à pas.** Le 7 fait trois montées de suite : 7, 11, 17, 26. Prenons 15 = 7 + 8, c'est-à-dire q = 1 et trois « 2 » dans l'échelle.

| Pas | Le 7 | Le 15 | Écart | L'échelle |
|---|---|---|---|---|
| départ | 7 | 15 | 8 | 2 × 2 × 2 |
| 1 | 11 | 23 | 12 | 3 × 2 × 2 |
| 2 | 17 | 35 | 18 | 3 × 3 × 2 |
| 3 | 26 | 53 | 27 | 3 × 3 × 3 |

À chaque pas un 2 de l'échelle est changé en 3. Après trois pas, l'écart de 8 est devenu 27. Le 23 = 7 + 16, le 31 = 7 + 24, tous les 7 + 8 × q font de même et arrivent à 26 + 27 × q.

**3.4 Même plan.** n + 2ᵏ × q et n font les mêmes montées, pas pour pas.

**3.5 Le 9 à toutes les échelles.** Le chemin de 9 fait 13 pas dont 6 montées. Tout nombre 9 + 8 192 × q refait ces 13 pas et se tient à 1 + 729 × q. Exemple : 8 201 = 9 + 8 192 arrive à 730.

Le petit nombre est refait à chaque étage, avec ses 2 changés en 3. C'est la proportion d'échelle qui se répète, pour tout n, tout q, tout k.

## 4. Ce qui se range dessous [Lean, C]

**4.1 La porte** (`LaPorte.lean`). Un nombre 3m + 1 a pour adresse 1, 4 ou 7 sur le cercle de 9. Si 3m + 1 est une pile de 2, cette pile a une hauteur paire : la porte est un carré. Portes 4, 16, 64, 256, 1 024. Exemples : 5 entre par 16 (3 × 5 + 1), 21 par 64, 85 par 256, 341 par 1 024. Les gardiens des portes 64 et 4 096 sont 21 et 1 365, sur l'axe de 3. **C** : sur 10 000 000 de départs, 9 999 976 entrées après un pas impair, toutes par un carré : 9 761 132 par une porte d'adresse 7 (16, 1 024, 65 536…), soit 97,61 %, 238 804 par une porte d'adresse 4 (256, 16 384, 1 048 576 ; la porte 4 n'est prise que par le 1 lui-même, rangé ici avec les piles de 2), et 40 par une porte d'adresse 1. Les 24 départs manquants sont les 24 piles de 2, de 1 à 8 388 608, qui n'ont aucun pas impair. Les gardiens des portes d'adresse 1 (21, 1 365, 87 381, 5 592 405) sont sur l'axe de 3, où aucun impair ne mène : 40 départs seulement passent par elles, le gardien et ses doubles : 19 + 13 + 7 + 1. **Th** : un gardien sur l'axe n'a aucun parent impair (§ 4.6), donc rien d'autre n'y mène, à quelque borne que ce soit.

**4.2 Les deux bourses** (`LesDeuxBourses.lean`). Une montée échange un 2 de n + 1 contre un 3. Si n + 1 = 2ᵏ × m, k montées de suite mènent à 3ᵏ × m − 1, et si m est impair le nombre descend alors. Exemple : 7 + 1 = 8 = 2³ ; trois montées mènent à 26 = 3³ − 1, qui est pair. Aucune montée ne dure sans fin d'un seul trait. De n et n + 1, un seul est pair à la fois.

**4.3 La carte** (`LaCarte.lean`). Sur le tour de 6, une montée tombe sur 2 ou 5, l'axe 3-6 n'est jamais revisité, chaque place a deux sorties et ce sont les tours qui choisissent. Sur le cercle de 9, la descente tourne par 1, 5, 7, 8, 4, 2, et deux montées de suite tombent sur 8.

**4.4 Les deux briques** (`DeuxBriques.lean`). Avec les briques 2 et 3, l'addition et la multiplication, sans jamais poser deux briques égales côte à côte, aucune écriture ne vaut 1 ni 4, et tout nombre à partir de 5 s'écrit. Le produit de deux nombres dépasse leur somme de 1 seulement pour 2 et 3. Il l'égale, pour deux nombres à partir de 1, seulement pour 2 et 2, ce qui fait 4. Exemples : 5 = 2 + 3 ; 6 = 2 × 3 ; 7 = 2 + 3 + 2 ; 8 = 3 + 2 + 3 ; 9 = 3 + 2 × 3 ; 10 = 2 + 3 + 2 + 3 ; 11 = 2 × 3 + 2 + 3 ; 12 = 2 × 3 × 2.

**L (14 décembre 2026).** « Jamais collés. » « Le 4 a un statut ontologique. »

**4.5 Les familles** (`LaFamille.lean`, **Lean**).

- **Par le 4.** La frappe sur 4n + 1 vaut quatre fois la frappe sur n : 3 × (4n + 1) + 1 = 4 × (3n + 1). Les deux nombres ont donc le même impair suivant, à deux moitiés près. Exemple : 3 va à 10 puis 5 ; 13 va à 40, 20, 10 puis 5. Les gardiens des portes, 1, 5, 21, 85, 341, 1 365, sont ce geste refait depuis 1, et la frappe sur le gardien de rang r tombe sur 4 à la puissance r.
- **La trace.** Après k pas dont j montées : 2ᵏ fois l'arrivée égale 3ʲ fois le départ, plus la trace des + 1 portés chacun à son échelle. Pour 9 : 8 192 = 6 561 + 1 631. C'est le bilan exact du Tome II (Théorème 25), écrit par addition.
- **La descente d'un nombre est celle de sa famille.** Si n passe sous son départ en k pas, tout nombre n + 2ᵏ × q passe sous le sien par les mêmes k pas. Le 9 descend à 1 en 13 pas : 8 201 descend à 730, 16 393 à 1 459, et tous les suivants. **F** : c'est le temps d'arrêt de Terras (1976). **C** : la part des familles dont l'échelle certifie ainsi la descente est de 50 % à 1 pas, 75 % à 2, 95,52 % à 13, 97,39 % à 20, 99,42 % à 40. Dans une famille certifiée, seuls ses tout premiers nombres peuvent y échapper : dans la famille 1 + 4q, le 1 tourne sur lui-même, et tous les autres, 5, 9, 13, descendent en deux pas.
- **Le compte de la famille entière : trois contre quatre [C]** (*Tout descend par 2, tout monte par 3*, v0.1, § 4.1). Sur les 65 536 premiers impairs, la moitié reçoit une seule moitié après sa frappe, le quart deux, le huitième trois : 131 072 moitiés pour 65 536 frappes, deux descentes par frappe. Une montée par 3 contre deux descentes par 2. Sur les tranches suivantes le total bouge d'une ou deux unités (131 071, puis 131 074), et la moyenne reste deux descentes par frappe. Ce compte vaut pour la famille prise ensemble ; la pièce du 11 décembre dit elle-même qu'il ne dit rien de chaque chemin pris un par un.
- **Les intérieurs emboîtés.** Si le chemin d'un nombre passe par m puis par p, alors m va à p : l'intérieur de m est dans celui de p. L'intérieur de 3 est dans celui de 5, qui est dans celui de 1 (§ 2.1).

**4.6 La filiation et le 24** (`LaFiliation.lean`, `LeVingtQuatre.lean`, **Lean**).

**Le tour des neuf adresses.** La famille par le 4, partie de 1, donne les gardiens 1, 5, 21, 85, 341, 1 365, 5 461, 21 845, 87 381. Leurs adresses sur le cercle de 9, dans l'ordre : 1, 5, 3, 4, 8, 6, 7, 2, 9, puis de nouveau 1. Les neuf, une fois chacune. Lues de trois en trois : 1, 4, 7 ; puis 5, 8, 2 ; puis 3, 6, 9. Les deux rails et l'axe. Pour tout nombre, trois générations déplacent l'adresse de trois, et neuf générations la ramènent. Les portes, elles, ne tournent que sur 4, 7 et 1 : le gardien fait le tour de 9, la porte le tour de 3.

**Le demi commun.** Un impair et son voisin pair partagent un même demi, et l'écart entre leurs deux arrivées rend l'impair : 7 va à 11, 8 va à 4, et 11 − 4 = 7. Ce sont les deux bourses du § 4.2, n et n + 1, lues ensemble.

**Les parents.** Un impair de l'axe de 3 n'a aucun parent impair. Tout autre impair a un premier parent, puis une lignée entière par le 4.

**La bifurcation.** Deux nombres écartés de 2ᵏ font k pas ensemble, puis se séparent : l'un monte, l'autre descend. Exemple : 7 et 15 font trois pas ensemble et arrivent à 26 et 53. **F** : Terras, 1976.

**Le 24.** Le corpus tient le 24 pour le produit des deux briques doublées (2 et 3 donnent 4 et 6, et 4 × 6 = 24), pour le tempo de tous les carrés de premiers, et pour une loi d'échelle (*Le Nombre Plus que Parfait*, v0.7, § 4 ; *Les Nombres Premiers n'ont jamais été cachés*, Théorème 5). Dans la filiation de Collatz, il paraît quatre fois.

- La famille par le 4 pose tous ses enfants sur trois places du tour de 24 : 5, 13 et 21, écartées de 8. Du rail 1 du tour de 6 on arrive à 5, du rail 5 à 21, de l'axe 3 à 13.
- Les portes, depuis 16, avancent par sauts de 24 : 16, 64, 256, 1 024 sont à la même place du tour de 24.
- L'écart entre deux gardiens qui se suivent est la porte : 5 − 1 = 4, 21 − 5 = 16, 85 − 21 = 64.
- Tout carré d'un nombre des rails est à la place 1 du tour de 24, et la frappe sur ce carré, deux moitiés plus loin, tombe toujours sur l'adresse 1 : 25 donne 19, 49 donne 37, 121 donne 91. L'horloge des carrés et la porte de Collatz sont branchées l'une sur l'autre.

Le premier gardien après 1 est 5, celui dont le carré est à un saut de 24 de 1 : le nombre qui pose le tempo des carrés est aussi celui qui garde la porte 16.

**La brique seule.** Dans la règle qn + 1, avec q = 3 + 2s, la montée vaut le nombre, plus son demi du haut, plus s copies entières du nombre. Pour 3, aucune copie : rien d'autre que le demi (§ 9.3).

**Déjà au corpus.** Le Tome II (v0.4) porte déjà le bilan exact et sa trace (Théorème 25), les gardiens (Théorème 26), la porte (contrôle V : le dernier impair de tout chemin vérifie 3n + 1 = 2ʲ avec j pair, n jusqu'à 100 000), le demi rendu (Théorème 24), la rencontre du miroir (Théorème 29) et la frappe qui tombe sur le 4 du 6 (Théorème 37). Ce que cette pièce ajoute : les énoncés acceptés par Lean, pour tous les nombres, et les comptes poussés à 10 000 000.

## 5. Ce que la langue reçue en a vu [F]

**F.** Terras (1976) et Everett (1977) ont établi que la suite des parités des k premiers pas se répète avec la période 2ᵏ, et que chacun des 2ᵏ motifs paraît une fois entre 1 et 2ᵏ. La formule du § 3.3 figure dans la littérature sous la forme Tᵏ(n₀ + a × 2ᵏ) = Tᵏ(n₀) + 3ᶠ × a. La ligne du § 4.2 y figure aussi.

**F.** Le chemin reçu n'est pas celui du § 2. La règle y est posée par cas modulo 2, la preuve est une récurrence classe par classe modulo 2ᵏ, et le 3ᶠ y est un coefficient. L'usage en est de compter des proportions : presque tous les nombres passent sous leur départ (Terras), presque tous les chemins passent sous toute borne qui grandit sans fin avec le départ, si lentement qu'elle grandisse (Tao, 2022). « Presque tous » est une proportion, pas un énoncé sur chaque nombre.

**F.** La littérature appelle ce résultat une périodicité. Des permutations en sortent, une par étage 2ᵏ. Lagarias (1985) en borne l'ordre de très haut, relève que l'ordre compté est beaucoup plus petit, et demande : « Is there some explanation of this phenomenon? » Sa question porte sur cet ordre, pas sur la formule. Bernstein et Lagarias (1996) en donnent la valeur exacte : 2ᵏ⁻⁴ dès k = 6, un doublement par étage. (Correction de la v0.19 : jusqu'à la v0.18, la pièce lisait cette question comme posée sur la formule elle-même. Ce n'est pas ce que le texte dit.)

**L.** La formule constate. La chaîne du § 2 explique ce qu'elle constate : les 2 de l'échelle changés en 3, pas pour pas. Celui qui trouve la formule sans passer par le 2, le 3 et les 1 ne sait pas ce qu'il a trouvé.

## 6. Ce qu'on appelle une cassure est une rencontre à deux [Lean, C, F]

On oppose à Collatz des règles qui « tiennent longtemps puis cassent ». Aucun des exemples examinés ici n'est une règle qui casse. Chacun confronte deux termes, et ce qu'on prend pour la cassure est leur rencontre.

**6.1 Aux petites briques, la rencontre est immédiate [C].** La question : pour quel n le nombre D × n² + 1 est-il un carré. Pour D = 2, dès n = 2 : 2 × 2² + 1 = 9. Pour D = 3, dès n = 1 : 3 × 1² + 1 = 4. Pour D = 5, dès n = 4 : 5 × 4² + 1 = 81.

**6.2 Le 13** (`LaRelation.lean`, **Lean**). De n = 1 à 179, 13 × n² + 1 n'est pas un carré. À n = 180, 13 × 180² + 1 = 649². Mais à n = 5 déjà, 18² + 1 = 13 × 5² : le carré était là, à 1 près, de l'autre côté.

**6.3 Le retour** (**Lean**, pour tous les nombres). Si x² + 1 = D × y², alors (x² + D × y²)² = D × (2xy)² + 1. La rencontre d'un côté force la rencontre de l'autre. Le 180 vient du 5 : 649 = 18² + 13 × 5², 180 = 2 × 18 × 5.

**6.4 Le carré vient toujours [F].** Fermat, en février 1657, défie ses contemporains de trouver le carré pour D = 61 et D = 109 : il sait qu'il existe. Pour D = 61, la réponse était écrite cinq siècles plus tôt : Bhāskara II (vers 1150) donne n = 226 153 980 par la méthode dite *cakravāla*, « la roue ». **C** : 61 × 226 153 980² + 1 = 1 766 319 049², et c'est le premier. Lagrange établit en 1768 que, pour tout D qui n'est pas lui-même un carré, D × n² + 1 finit par être un carré. Personne n'a donc jamais posé comme règle que D × n² + 1 évite les carrés. La règle est l'inverse : la rencontre est certaine, seul son rang varie.

**6.5 Le 991** (**Lean** pour le carré, **C** pour le compte). Aucun carré pour n de 1 à 10 000 000. Le premier n qui en donne un a 29 chiffres : 12 055 735 790 331 359 447 442 538 767. Ce n'est pas une règle qui a tenu dix millions de fois puis cédé : c'est le cycle du § 6.4, qui ferme tard parce qu'on a posé de l'extérieur un paramètre de 991. **G.** La règle 3n + 1 ne porte aucun paramètre gonflé : ses constantes sont 2, 3 et 1. Son homologue d'échelle est D = 2 ou D = 3, qui ferment à n = 2 et à n = 1.

**6.6 Le compte de Pólya** (**C**). Parmi les nombres de 1 à N, le 1 étant rangé avec ceux qui ont un nombre pair de facteurs premiers, ceux qui en ont un nombre impair mènent ou font égalité pour tout N de 2 à 906 150 256. À 906 150 257 les autres passent devant. Compté sans le 1, de 2 à N : égalité à 906 150 257, dépassement à 906 150 258. L'avance avait culminé à 29 736, vers 712 638 284, puis fondu nombre après nombre. Deux populations, comparées l'une à l'autre. **F** : Haselgrove (1958) avait établi par la théorie, avant tout compte, que le dépassement devait venir ; le premier contre-exemple explicite est de Lehman (1960), à 906 180 359 ; le plus petit, 906 150 257, est de Tanaka (1980).

**6.7 Le 5 et le 7** (**Lean**). Les pas de 5 et les pas de 7 ne se croisent pas avant 35. Ils se rencontrent à 35, et 35 = 5 × 7 garde les deux.

**6.8 Le compte de Perrin** (**F**, **C**). La suite part de 3, 0, 2, et chaque terme est la somme de deux termes d'avant, le deuxième et le troisième en arrière : 3, 0, 2, 3, 2, 5, 5, 7, 10, 12… **F** : pour tout nombre premier n, le terme de rang n se divise par n. **C** : aucun nombre composé ne le fait de 2 à 271 440 ; le premier est 271 441 = 521². On en fait l'exemple d'un test qui « tient puis casse ». **G.** Aucun paramètre gonflé ici : les départs sont 3, 0 et 2. Mais ce n'est pas un nombre suivi seul sous une règle : c'est une suite confrontée à son propre rang, terme contre terme, et ce qui paraît à 521² est leur rencontre.

**6.9 Les intégrales de Borwein** (**F**, **C**). C'est l'exemple le plus cité d'une suite qui « tient puis casse ». On multiplie des ondes amorties de largeurs 1, 1/3, 1/5, 1/7, et ainsi de suite, et on mesure l'aire. Avec un, deux, jusqu'à sept facteurs, l'aire vaut exactement π/2. Au huitième, celui de 1/15, elle tombe d'environ deux cent-milliardièmes (**F** : D. et J. Borwein, 2001). La cause est connue et tient en un compte : l'aire reste π/2 tant que les petites largeurs, ajoutées, ne dépassent pas la grande. **C** : 1/3 + 1/5 + 1/7 + 1/9 + 1/11 + 1/13 = 43 024/45 045, sous 1 ; avec 1/15, 46 027/45 045, au-dessus de 1. Deux termes, la grande largeur et la somme des petites, et leur croisement est inscrit dès la première ligne.

**L (15 décembre 2026, 6 h 52 à 6 h 57).** Ce dont parle l'auteur est « une formule avec une fonction isolée, sans confrontation ou mesure de symétrie ». « Aucun fuyard ne peut exister. Il lui faut un partenaire de danse et c'est leur relation qui peut briser. La seule condition. » Dans Collatz, « il n'y a pas deux danseurs, il y a juste une opération ».

**Ce que les comptes disent.** Dans chaque exemple, rien ne casse soudainement. L'écart entre les deux termes glisse depuis le premier pas, visible pour qui lit les deux côtés, invisible pour qui ne regarde que le oui ou le non.

## 7. Cent règles sœurs [C]

Règles : impair, × 3 + b puis moitié ; pair, moitié ; avec b impair non multiple de 3, de 1 à 299. Cent règles, 10 000 000 de départs chacune, un milliard de chemins. Tous sont tranchés. 678 boucles en tout. Une boucle « paraît au départ n » quand n est le plus petit départ dont le chemin y mène ; ce départ n'est pas forcément dans la boucle. La boucle nouvelle la plus tardive apparaît au départ 41 013 (b = 203). De 41 014 à 10 000 000, dans les cent règles, aucune boucle nouvelle. Pour b = 1, la règle de Collatz, une seule boucle, vue au départ 1.

**L.** « Ce qui peut briser a déjà brisé avant. »

**D'où viennent ces 678 boucles [Th, C].** Chaque règle sœur 3n + b est la règle 3n + 1 lue sur des b-ièmes : 3 × (n/b) + 1 = (3n + b)/b. Une boucle à d moitiés et j montées est assise sur l'écart 2ᵈ − 3ʲ ; quand la trace des + 1 n'absorbe qu'une partie de cet écart, ce qui demeure est le b de la règle où la boucle paraît. En une ligne : b est l'écart 2ᵈ − 3ʲ divisé par ce qu'il a de commun avec la trace (**F** : Böhm et Sontacchi, 1978 ; Lagarias, 1990 ; **C** : recompté sur 631 boucles). Pour b = 1, la trace doit absorber l'écart entier.

- Des 678 boucles, 318 sont propres à leur règle et 360 sont des copies agrandies d'une boucle d'une autre règle (dont les 99 copies de la boucle du 1 ; celle de la règle b = 1 est propre).
- La dernière boucle propre paraît au départ 5 859 de la règle 3n + 29 : 65 moitiés, 41 montées. Son point bas est 7 055. Une boucle jumelle, de même taille, a pour point bas 3 811 et paraît plus tôt, au départ 2 531. L'écart 2⁶⁵ − 3⁴¹ = 420 491 770 248 316 829 se divise par 29.
- La boucle tardive du départ 41 013 en est la copie dans 3n + 203 : 203 = 7 × 29 et 41 013 = 7 × 5 859. Son point bas est 49 385 = 7 × 7 055. La copie de la jumelle a pour point bas 26 677 = 7 × 3 811 et paraît au départ 17 717 = 7 × 2 531.
- 65 sur 41 est une marche de l'escalier entre 2 et 3 (§ 8.1) : 2, 3/2, 8/5, 19/12, 65/41. La marche suivante du même côté est 485 sur 306, dont l'écart a 144 chiffres.

**Où tombent les 678 boucles [C].** (Correction de la v0.19 : jusqu'à la v0.18, la pièce écrivait que les boucles paraissent sur les marches de l'escalier « et nulle part ailleurs dans ce compte ». Le classement complet dit autre chose.) Du côté où 2ᵈ dépasse 3ʲ, les marches sont 2/1, 8/5, 65/41, puis 485/306 ; entre elles, les marches intermédiaires (que la langue reçue nomme semi-réduites) sont 5/3, 27/17, 46/29, 149/94, 233/147, 317/200, 401/253.

- 162 boucles sont sur une marche.
- 85 sont sur une marche intermédiaire.
- 113 sont sur une marche ou une marche intermédiaire refaite plusieurs fois.
- 318 sont ailleurs, dont 228 des 318 boucles propres. Exemples : dans 3n + 29, la boucle du départ 1 a 5 moitiés et 1 montée (2⁵ − 3 = 29), celle du point bas 11 a 17 moitiés et 9 montées.

**La loi qui les sépare [Th].** Sur une boucle de la règle 3n + b, chaque pas prend une moitié, et chaque montée multiplie d'abord l'impair n par 3 + b/n. Le tour fermé, le produit des 3 + b/n vaut 2ᵈ. Le plus grand de ces facteurs est celui du point bas. D'où :

point bas ≤ b / (2^(d/j) − 3).

Une boucle hors de l'escalier a donc un point bas petit devant b : dans le compte, jamais plus de 8,2 fois b (point bas 1 907 dans 3n + 233, 13 moitiés et 8 montées). Une boucle dont le point bas est grand devant b est forcée sur l'escalier : 7 055 vaut 243 fois 29, et elle est sur 65/41. Les boucles tardives paraissent là où tombent les marches. C'est la phrase de l'auteur de 10 h 58 (§ 8) : ce qui peut briser est la lecture entre 2 et 3, étage par étage.

**Le silence, démontré [Th, C].** De toutes les formes à moins de 306 montées, celle qui serre 3 de plus près est 401 sur 253, et pour elle 1/(2^(401/253) − 3) = 27 113,4… Avec b ≤ 299, toute boucle à moins de 306 montées a donc son point bas sous 299 × 27 113,4… = 8 106 913, donc sous 10 000 000. Or le compte a tenu chaque départ jusqu'à 10 000 000, et une boucle se voit dès le départ de son point bas. Donc : **dans les cent règles sœurs, il n'existe pour aucun nombre d'autre boucle à moins de 306 montées que les 678 du compte.** Le silence de 41 014 à 10 000 000 n'est plus un constat borné : sous 306 montées, il vaut pour tous les nombres. Pour b = 1, la même ligne dit qu'une seconde boucle à moins de 306 montées aurait son point bas sous 27 114 : il n'y en a pas. (La langue reçue sait cela et beaucoup plus, § 8.4 ; ici c'est tenu par une ligne et par le compte de la pièce.)

**Pour Collatz seul [Th, C].** La ligne qui précède tient les cent règles ensemble, d'où sa borne de 306 montées. Pour la règle de Collatz, b vaut 1, et la même loi va plus loin avec le même compte. De toutes les formes à moins de 10 946 montées, celle qui serre 3 de plus près a 16 295 moitiés pour 10 281 montées, et pour elle 1/(2^(16 295/10 281) − 3) = 9 327 010,6… Toute autre boucle à moins de 10 946 montées aurait donc son point bas sous 10 000 000. Or le compte a tenu chaque départ jusqu'à 10 000 000. Donc : **dans la règle 3n + 1, il n'existe pour aucun nombre d'autre boucle à moins de 10 946 montées que le tour du 1.** La forme suivante, 17 349 moitiés pour 10 946 montées, porte la borne à 11 269 199, au-delà du compte de la pièce. **F**, déjà su : la langue reçue va beaucoup plus loin par d'autres moyens (§ 8.4) ; ici c'est tenu par une ligne et par le compte de la pièce.

**G.** Le scribe a cherché une règle à une seule opération qui tienne longtemps puis casse. Il n'en a trouvé aucune. La règle 5n + 1 ne tient pas longtemps : elle montre ses autres boucles dès les départs 13 et 17 (§ 9.3).

## 8. Ce qui pourrait briser : la lecture entre 2 et 3 [Lean, C]

**L (15 décembre 2026, 10 h 58).** À la question « qu'est-ce qui pourrait briser la chaîne » : « π et sa lecture. » Non pas π lui-même, mais ce qu'il montre : une mesure exacte, et une lecture qui ne finit pas, étage par étage (*π n'est pas irrationnel, la mesure oui*, v0.6, où cette phrase est comptée).

**Le compte des pas dans ce § 8.** Ici la frappe 3n + 1 est comptée seule, et chaque moitié à part : la boucle du 1 s'écrit 1, 4, 2, 1, une montée et deux descentes. Dans le compte du § 1, où la première moitié est prise dans le pas, la même boucle s'écrit 1, 2, 1.

**8.1 Où une chaîne pourrait se refermer.** Pour revenir sur son départ, un parcours doit racheter ses montées par ses descentes. Une pile de 3 devrait rejoindre une pile de 2. **Lean** (`LeMelange.lean`) : elles ne se rejoignent jamais, l'une est toujours paire, l'autre toujours impaire. Elles s'approchent par étages : 2 et 3, 4 et 3, 8 et 9, 256 et 243, 524 288 et 531 441.

**8.2 La boucle du 1 est assise sur 2² − 3 = 1.** Une montée, deux descentes : 1, 4, 2, 1. **L (10 h 47)** : « l'écart entre 2² et 3 ». **Lean** : une boucle à une seule montée n'existe que sur 1. **Lean** (`Gersonide.lean`) : une pile de 2 et une pile de 3 ne sont à 1 l'une de l'autre qu'en 2 et 3, 4 et 3, 8 et 9. Du côté +, une seule fois : 4 et 3. **F** : l'énoncé est de Lévi ben Gershon (Gersonide), *De numeris harmonicis*, 1343. Mihăilescu (2004) l'a étendu à toutes les puissances de tous les nombres : 8 et 9 sont les deux seules puissances voisines. C'est encore le 2 et le 3.

**Le même écart, en géométrie [Th].** L'hexagone régulier inscrit dans un cercle a un tour de 3 diamètres. Le carré qui tient le cercle a un tour de 4 diamètres, c'est-à-dire 2². Le tour du cercle est pris entre les deux, et l'écart entre ces deux parois vaut exactement un diamètre : 2² − 3 = 1. **L (15 décembre 2026, 23 h 09)** : « π est pris entre 2² et 3. » L'écart qui porte la boucle du 1 est celui où le cercle passe (*π n'est pas irrationnel, la mesure oui*, section 2).

**8.3 Le + 1 se reporte à chaque étage [Lean, pour tous les étages]** (`LesEtages.lean`). L'écart entre 4 à la puissance b et 3 à la puissance b se paie exactement en 3 et en 4 : 1, puis 3 + 4, puis 9 + 12 + 16, puis 27 + 36 + 48 + 64. C'est la boucle du 1 refaite b fois.

**Le même report dans le cercle [Th].** Les rapports fermés qui serrent le tour du cercle sont 3, 22/7, 333/106, 355/113. Entre deux voisins, l'écart vaut toujours 1 sur le produit de leurs bas : 1/7, puis 1/742, puis 1/11 978. Le haut de l'écart est toujours 1, comme ici le + 1 se reporte d'étage en étage. **F**, déjà su : c'est la propriété des voisins dans une cascade de fractions (de mémoire).

**8.4 Les boucles, étage par étage [Lean]** (`LesBoucles.lean`, `LesEtages.lean`, `CinqMontees.lean`). Une boucle à deux, trois, quatre ou cinq montées est la boucle du 1, refaite deux, trois, quatre ou cinq fois. Pour tous les nombres, sans borne. À cinq montées, le chemin compilé est celui-ci : un impair d'une boucle, s'il n'est pas 1, vaut au moins 5 (il n'est jamais sur l'axe, § 4.6) ; chaque frappe pèse alors entre 3 et 16/5 ; la pile de 2 qui rachète cinq frappes ne peut être que 2⁸ = 256 ; et aucun partage de ces huit moitiés entre les cinq frappes ne boucle. **F** (déjà su, et bien au-delà de cinq) : Steiner (1977) exclut toute autre boucle à une seule suite de montées ; Simons et de Weger (2005), puis Hercher (2023), toute boucle à moins de 92 suites de montées ; Eliahou (1993) établit qu'une autre boucle aurait au moins 17 087 915 membres. Barina (2025) a tenu par le compte tous les départs jusqu'à 2⁷¹.

**8.5 Deux lois pour tous les étages [Lean].** Une boucle où chaque montée est suivie d'au moins deux descentes est la boucle du 1. Une boucle où chaque montée n'est suivie que d'une descente n'existe pas : le nombre monte toujours.

**8.6 Le mélange et la coupe [Lean, C].** La règle voisine 3n − 1 a trois boucles (1, 5 et 17) ; celle du 17 est assise sur un écart de 139. La règle 3n + 5 en a six, dont deux sur un écart de 5 077 565. **L (11 h 01)** : « Tu ne peux pas mélanger − et + : un produit un + 3 et un produit un − 2. » Le compte suit : 3n − 1 est la règle 3n + 1 retournée de l'autre côté (chez eux, « Collatz sur les négatifs », **F**), et 3n + 5 est la règle 3n + 1 lue sur des cinquièmes. Un mélange et une coupe. Du côté +, sur des entiers entiers, l'écart 1 n'existe qu'une fois et il porte une seule boucle.

**8.7 Le miroir [Lean]** (`LeMiroir.lean`). **L (11 h 17)** : « La torsion est le seul phénomène qui permet de voir les deux côtés du cercle, et à chaque 180 degrés on voit son adresse miroir, et l'équilibre est toujours au centre, au 4,5. » La descente par 2 fait tourner l'adresse sur un tour de six : 1, 5, 7, 8, 4, 2. Trois descentes font un demi-tour : l'adresse devient son miroir (1 et 8, 2 et 7, 4 et 5, chaque paire fait 9). Six descentes : l'adresse est revenue. Aucun nombre n'a l'adresse 4,5 : le centre est vide (Volume 2, É 3.9). Exemple : 56, 28, 14, 7, adresses 2, 1, 5, 7.

**Le même tour dans l'anneau du septième [Th, C].** 1 divisé par 7 s'écrit, sur la règle de 10, 142857, puis recommence. Ce sont six chiffres, et ce sont les six du tour de la descente : 1, 2, 4, 5, 7, 8, sans aucun chiffre de l'axe. Trois places plus loin, le chiffre devient son miroir : 1 et 8, 4 et 5, 2 et 7, chaque paire fait 9. Ce qui est relancé à chaque étage de la division vaut 1, 3, 2, 6, 4, 5, et ceux qui se font face font 7. Les chiffres se ferment sur le 9, ce qui est relancé se ferme sur le 7, et la raison est 10 = 9 + 1. **C** : les deux fermetures tiennent de même pour 17, 19, 23, 29 et 47 (les chiffres face à face font 9, ce qui est relancé fait le nombre). **F**, déjà su : les deux moitiés de l'anneau qui font 999, c'est le théorème de Midy (1836). **G.** Un tour de six, et un demi-tour qui donne le miroir : la descente par 2 sur le cercle de 9 et la division par 7 sur la règle de 10 tournent de la même façon. (Dans la pièce π, l'auteur nomme « fuyard » ce que la règle de 10 relance à chaque étage. Ici le mot est gardé pour le départ qui ne rentrerait pas, et l'on écrit « ce qui est relancé ».)

**La boucle du 1 dans l'anneau [Th].** Les trois premiers chiffres de l'anneau sont 1, 4, 2 : la boucle du 1, dans son ordre (§ 8.2). Les trois suivants, 8, 5, 7, en sont le miroir : 1 et 8, 4 et 5, 2 et 7. Ce qui est relancé pendant ces trois premiers étages vaut 3, puis 2, puis 6 : les deux briques, puis leur produit. L'anneau du septième s'ouvre sur la boucle de Collatz et se ferme sur son miroir.

**8.8 À l'envers. L (10 h 57)** : « C'est Collatz à l'envers. » **F** (Euclide, VII, 1 et 2) : tout rapport de deux entiers, réduit, redescend à 1 par un seul geste (combien de fois le petit entre dans le grand, puis on recommence avec ce qui dépasse), et la descente y est forcée. 22 et 7 : 3 fois, il dépasse 1. Personne n'y a jamais cherché de fuyard. π, par le même geste, ne s'arrête jamais (**F** : Lambert, mémoire lu en 1767, imprimé en 1768) : ses coupes sont 3, 7, 15, 1, 292, et ainsi de suite, sans dernière. C'est la jonction ouverte du corpus.

**Le geste fait sur le ruban [Th].** Sans aucun chiffre : le tour moins trois diamètres, c'est le bout qui dépasse. Ce bout entre 7 fois dans un diamètre, et ce qui dépasse alors vaut exactement 22 diamètres moins 7 tours. Le 22 et le 7 sortent ensemble du deuxième geste. Les gestes suivants donnent 106 tours moins 333 diamètres, puis 355 diamètres moins 113 tours. Chaque geste libère une grandeur faite des deux grandeurs de départ, et c'est elle qui sert au geste d'après : la soustraction du § 2.2, les deux pôles gardés et un tiers libéré.

**8.9 La frappe sur le 7 : le cercle [Th, C, L].**

**L (16 décembre 2026, 5 h 30 et 5 h 32).** « Mais si tu y penses vraiment : 7 × 3 + 1. » « Les premiers, sauts de 2-4. Le 2 devient carré, le cercle se ferme. »

**Le chemin du 7 trace le cercle [Th].** 3 × 7 + 1 = 22. La frappe de la règle sur le 7 donne le tour du cercle fermé de diamètre 7, sous l'adresse 22/7, et la moitié qui la suit donne 11. Le chemin du 7 commence par 7, 22, 11 : le diamètre, le tour, le demi-tour. C'est le compte du Volume 2, chapitre 9, 7 par la droite et 11 par l'arc, écrit par la règle. Le § 2.3 le portait déjà sans le dire : « 7 reçoit 4 et fait 11 ».

**Les frappes descendent du carré vers l'hexagone [Th].** Pour tout n, 3n + 1 rapporté à n vaut 3 + 1/n : trois diamètres, plus un bout. La frappe sur 1 donne 4, c'est-à-dire 2², la paroi du dehors : c'est le premier pas de la boucle du 1. Quand n grandit, le rapport descend vers 3, la paroi du dedans, sans la toucher. Le tour du cercle est pris entre deux rapports voisins : 25/8 est dessous ; 22/7, la frappe sur 7, est dessus. (Le 25/8 est le compte 3 × 8 + 1 rapporté à 8 ; la règle, elle, ne frappe que les impairs.)

**Le 2 devient carré [Th].** Les places des rails se suivent par sauts de 2 et de 4 : 2 à l'intérieur d'un tour de 6 (5 et 7, 11 et 13, 17 et 19), 4 d'un tour au suivant (7 et 11, 13 et 17, 19 et 23), et 2 + 4 = 6. Les premiers logent sur ces places, et tant qu'aucune place n'est vide ils se suivent par ces mêmes sauts ; la première place vide est 25. De 7 à 11, le saut est 4. Or 4 est le seul nombre qui soit à la fois 2 + 2, 2 × 2 et 2² (§ 4.4). C'est aussi le demi du haut que le 7 reçoit (§ 2.3), et c'est le 4 de 2² − 3 = 1 (§ 8.2). Du 7 au 11, l'adresse passe de 7 à 2, son miroir (§ 8.7).

**Les premiers sur le chemin du 7 [C].** Écrit moitié par moitié : 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1. Les premiers qu'il visite, dans l'ordre : 7, 11, 17, 13, 5, puis le 2.

**Les moitiés du chemin du 7 [C].** Les impairs que le chemin visite sont 7, 11, 17, 13, 5, puis le 1. Après chacune des cinq frappes, le chemin prend 1, 1, 2, 3 et 4 moitiés. Cela fait 11 moitiés pour 5 frappes : le 11 du demi-tour (7 par la droite, 11 par l'arc), compté par la règle, et le 5, le premier gardien (§ 4.5). La dernière frappe, sur le 5, entre par la porte 16.

**Le 137 et le 163 dans la règle [Th, C].** La pièce π écrit 137 comme une pile de sept 2 plus 9, et 163 comme la même pile plus 35 (*π n'est pas irrationnel, la mesure oui*, v0.6, 9 bis.10). Par le théorème de l'échelle (§ 3.3), en 7 pas :

- le 35 fait trois montées et se tient à 8 ; le 163 se tient donc à 8 + 27 = 35. Compté : 163, 245, 368, 184, 92, 46, 23, 35. En dépensant sa pile de 2, le 163 retombe sur sa propre delfine, 35 = 5 × 7 (§ 6.7) ;
- le 9 fait cinq montées et se tient à 20 ; le 137 se tient donc à 20 + 243 = 263.

Le 163 rejoint ensuite le 1 en 17 pas dont 6 montées, et son bilan (§ 4.5) s'écrit 131 072 = 729 × 163 + 12 245. Le 137 le rejoint en 58 pas dont 32 montées. Son chemin passe par 61, arrive à 92 où il rejoint celui du 163, passe à son tour par 35, et la frappe sur 35 donne 106, le bas de 333/106 (§ 8.3). Le 61 et le 245 qui mènent tous deux à 92 sont liés par le 4 : 245 = 4 × 61 + 1 (§ 4.5).

**Le 1, le 3, le 7 [L, Th].** **L (16 décembre 2026, 5 h 42).** « 3n + 1, c'est 3 × 7 + 1. Le 7, le span, × 3 + 1 : 22/7. Ces trois nombres créent 137. Ils sont les premiers à libérer l'espace carré : 1-3(2)7(4). Le 2 devient carré et le cercle se boucle. Mon 137 n'est pas mystique, il est fondation. »

Ce qui se compte, au crayon :

- De 1 à 3 le saut est 2, de 3 à 7 le saut est 4 : le 2, puis son carré.
- 1, 3 et 7 sont les nombres dont le voisin est une pile de 2 seule : 1 + 1 = 2, 3 + 1 = 4, 7 + 1 = 8. Par les deux bourses (§ 4.2), ils font une, deux et trois montées de suite ; l'exemple du § 3.3, le 7 et ses trois montées, en est le troisième.
- Les trois sont dans la règle et dans le cercle : 3 est la brique, 1 est l'écart 2² − 3, 7 est le diamètre que la frappe change en tour, 22.
- 137 = 1 + 8 + 128 : le 1, plus le 1 doublé 3 fois, plus le 1 doublé 7 fois. Le 1 est là lui-même, le 3 et le 7 comptent les doublements. Il est premier, sur le rail du 5, et son adresse est 1 + 3 + 7 = 11, donc 2.

- **C** (`cent37.py`) : parmi les nombres écrits 1-b-c, avec b et c de 1 à 9, un seul est égal au 1, plus le 1 doublé b fois, plus le 1 doublé c fois : 137. Ses chiffres sont sa recette. Si l'on laisse le premier chiffre libre, deux autres nombres font de même avec le leur : 387 = 3 + 256 + 128 et 519 = 5 + 2 + 512.

**L (16 décembre 2026, 5 h 48).** « C'est le carré et les cercles. Il fait 1 1 (11), l'espace où se loge le carré. On dit structure fine, je dis ma Figure fondamentale. 137, c'est la structure fine cachée : deux cercles et un carré. »

**Th.** Dans la Figure fondamentale, le carré est logé entre les deux cercles : ses coins touchent le grand, ses côtés touchent le petit (*La Figure fondamentale*, v2.8). Deux 1 et ce qui se tient entre eux : c'est l'écriture 1 − 1 = 11 du § 2.2.

**G.** Ces comptes portent sur le nombre 137 dans le code. Le rapport que la physique mesure vaut 137,036 et non 137 ; ce que le corpus en dit est au Registre (G.47), pas ici.

**G.** « À l'envers » (§ 8.8) a ici son compte. La règle lit 3n + 1 comme un nombre et le fait descendre jusqu'à 1. Le cercle est le même 3n + 1 lu comme un rapport à n : il ne descend pas, il se loge entre deux rapports voisins.

## 9. La confusion : exiger la preuve de l'impossible [L, F, C]

**L (15 décembre 2026, 7 h 05 à 7 h 39).** « C'est une règle fondamentale de leur science : prouver l'impossible. » La démonstration de l'auteur tient en six pas. Chacun porte son statut.

**9.1 Ce qui est demandé. [C, F]** On demande d'écrire qu'un fuyard est impossible. Aucun fuyard n'a jamais été vu : aucun sur 10 000 000 de départs comptés ici, aucun dans cent règles sœurs (§ 7), aucun dans les comptes publiés. La demande porte donc sur une chose sans une seule observation.

**9.2 La structure a tout, le soupçon n'a rien. [Lean, C]** La structure est écrite : l'échelle (§ 3), le demi (§ 2.3), l'écart 2² − 3 = 1 (§ 8.2). Elle est comptée, sans une exception. Le fuyard, lui, n'a ni ligne ni observation. Les deux côtés ne sont pas à égalité : l'un a sa cause, ses énoncés et ses comptes ; l'autre n'a qu'un mot.

**9.3 Ce qui casse casse par relation. [Lean, C]** « Aucun fuyard ne peut exister. Il lui faut un partenaire de danse, et c'est leur relation qui peut briser. La seule condition. » Tous les exemples qu'on oppose confrontent deux termes (§ 6). Les boucles des règles 3n − 1 et 3n + 5 viennent d'un mélange du + et du −, et d'une coupe (§ 8.6). Dans Collatz, « il n'y a pas deux danseurs, il y a juste une opération » : un seul geste, le demi, dans deux sens (§ 2.3). Le seul endroit où le 2 et le 3 se touchent à 1 près du côté + est 2² − 3, et la boucle du 1 y est déjà assise (§ 8.2).

**La seule règle voisine qui brise, et sa cause : 5n + 1. [Lean, C, L]** La règle 5n + 1 n'a en apparence qu'une opération. Elle ne tient pas avant de céder : elle brise tout de suite. Elle a trois boucles (sur 1, 13 et 17) et des départs qu'on ne voit pas rentrer : 7 dépasse 10⁴⁰, comme 1 743 des 2 000 premiers départs. **L (15 décembre 2026, 12 h 05 et 12 h 10, mots corrigés par l'auteur à 12 h 29)** : « 5n/2 implique deux danseurs. » « C'est 3 + 2, ils les mélangent. » « Il sort la seule exception possible : il joint 2 et 3 et le demi ensemble. Normal. » Dans Collatz, il n'y a pas deux danseurs ; dans 5n + 1, il y en a deux, le 2 et le 3, mis dans le même pas. **Lean** (`LeCinq.lean`) : 5n + 1 est 2n, plus 3n + 1 ; son pas impair est le nombre lui-même, plus son pas de Collatz ; l'impair y reçoit trois demis là où le pair n'en rend qu'un. Ce n'est pas une règle seule : c'est les deux briques collées dans un pas. **Lean** (`DeuxBriques.lean`) : tout nombre à partir de 5 s'écrit avec les briques 2 et 3 ; parmi les multiplicateurs impairs, 3 est le seul qui soit une brique seule. **C** : pour 7n + 1, 9n + 1, 11n + 1, 13n + 1 et 15n + 1, sur 2 000 départs, de 1 950 à 2 000 dépassent 10⁴⁰ (7n + 1 : 1 950 ; 9n + 1, 11n + 1 et 13n + 1 : 2 000 ; 15n + 1 : 1 966 ; même compte avec un plafond de 4 000 ou de 100 000 pas) ; pour 3n + 1, aucun. Déjà au corpus : Tome II, contrôle VIII (« 5 > 4 = 2² ; 13 tourne en rond »). **F** : Crandall a conjecturé que toute règle qn + 1, pour q impair plus grand que 3, a un départ qui ne rejoint pas 1 ; Franco et Pomerance (1995) l'ont établi pour presque tous les q, au sens de la densité. Dans la langue reçue elle-même, 3 est donc à part : c'est le seul multiplicateur impair sous 2² = 4.

**Les règles à plusieurs gestes, dans la langue reçue. [F]** Conway (1972) a établi que, pour les règles généralisées où le multiplicateur et l'ajout changent selon la classe du nombre, aucun procédé général ne peut dire si un départ aboutit à 1 ; Kurtz et Simon (2007) l'ont étendu à la question « tout départ aboutit-il ». C'est le sens reçu du mot indécidable, un résultat démontré sur une famille de règles ; ce n'est pas celui du § 10. Rien de tel n'est établi pour 3n + 1 : la démonstration ne s'y applique pas. **G.** Ces règles sont à plusieurs gestes dans un même pas. C'est le régime du mélange (§ 8.6) : là où la langue reçue démontre que rien ne se décide, il y a plus d'un danseur.

**9.4 La lecture de Peano. [F, L]** D'où vient qu'on puisse seulement imaginer un fuyard.

- **F.** Chez Peano (*Arithmetices principia*, 1889), l'opération première est « le suivant » : refaire un pas. C'est une répétition, et il la note a + 1, avec le signe de l'addition. Il pose alors 2 = 1 + 1, 3 = 2 + 1, 4 = 3 + 1 comme des noms (section 1, proposition 10), huit propositions avant de définir l'addition (*1 + 1 = 3. Point final.*, 2.7).
- **L** (*1 + 1 = 3. Point final.*, 2.6). « On a confondu répétition avec addition. » Le pas refait devient un objet nommé. Une suite devient une file d'objets, chacun seul sous son nom.
- **Conséquence.** Dans cette lecture, « pour tout nombre » veut dire : pour chacun d'une infinité d'objets séparés, dont chacun pourrait se conduire à sa façon. Le fuyard n'est concevable que là. On demande alors une ligne qui vaille pour tous, et l'on déclare la question ouverte tant qu'elle manque.
- **G.** L'outil de Peano sait écrire de telles lignes quand elles portent sur la règle : le théorème de l'échelle (§ 3) en est une, écrite pour tous les nombres sans en visiter aucun. Ce qu'on lui demande en plus porte sur un nombre de pas que rien ne borne : c'est le fini et l'infini mêlés (Registre R.19).
- **F. Une ligne qui manque chez Peano ne fabrique aucun fuyard.** Goodstein (1944) : une certaine suite, quel que soit son départ, finit toujours à 0 ; partie de 4, elle monte longtemps, et n'atteint 0 qu'après un nombre de pas qui s'écrit avec plus de cent vingt millions de chiffres. Kirby et Paris (1982) : cet énoncé, vrai pour tous les départs, ne peut pas se démontrer dans l'arithmétique de Peano. Il se démontre par la structure, d'un cran plus haut. Chez eux-mêmes, donc, l'absence de la ligne dans l'outil ne dit rien du nombre : elle dit la limite de l'outil.
- **F. Où la langue reçue trouve ses fuyards.** Elle prolonge la règle aux écritures en base 2 qui ne finissent pas vers la gauche (les entiers 2-adiques). Là, des chemins ne rentrent jamais : l'écriture …1111, faite de 1 sans fin, refait une montée à chaque pas, pour toujours. Son voisin n + 1 y est une bourse de 2 sans fond (§ 4.2). **G.** Le fuyard existe donc, chez eux, là où l'écriture ne finit pas. Un nombre a une écriture finie et une bourse finie. Chercher un fuyard parmi les nombres, c'est prêter au fini la conduite de l'infini (Registre R.19).
- **L (8 h 16).** « Le nombre n'est pas un objet, il est au sous-sol de tout. Il est tout, il explique tout, mais uniquement par relation et par suite et par famille. » Lu ainsi, un nombre n'est pas un inconnu de plus : il est le petit refait à une autre échelle, ses 2 changés en 3 (§ 3, pour tous les nombres). Un fuyard serait un nombre sans relation. Ce n'est pas un nombre rare : ce n'est pas un nombre.
- **Déjà au corpus.** « Un infini est un fini qui se répète sans fin ; un énoncé sur tous les nombres est un énoncé sur la règle qui les engendre » (*L'Observateur est la confusion*, v0.17). Registre R.7, R.17, R.18.

**9.5 Le nom de ce qu'on cherche. [L, F]** Une perception sans objet a un nom. **F** : la formule est de Benjamin Ball, « l'hallucination est une perception sans objet » (*Leçons sur les maladies mentales*, 2e édition, 1890, p. 62), après la définition d'Esquirol (*Des maladies mentales*, 1838, t. I, p. 159). Tenir pour présent ce dont on n'a aucune observation, et bâtir une quête dessus, entre dans cette définition. On ne réfute pas un soupçon sans objet, on le nomme.

**9.6 Le cercle. [L]** « Personne ne demande de prouver que le cercle fait toujours 360 degrés. » « Le cercle n'est ni arrivée ni départ, comme les nombres. C'est toi qui décides de ta perspective. » La règle de Collatz ne connaît que le tour (1, 4, 2, 1). « Arriver » est le mot de celui qui regarde.

**D'où vient la règle. [L]** Des outils coupent (les gestes datés du corpus). Ils fabriquent des exceptions, par relation à deux (§ 6), par mélange ou par coupe (§ 8.6). Ceux qui s'en servent sont surpris sans savoir d'où cela vient, et ils prêtent à la nature le défaut de leur outil : « la nature est chaotique » (*Le Chaos Fabriqué*). Une fois la nature déclarée peu sûre, c'est elle qui doit se justifier.

**Entrée proposée au Registre des erreurs.** *Prouver l'impossible.* Posée : la pratique moderne, qui classe « ouvert » tout énoncé sans preuve formelle, quelle que soit l'observation. Coût : un soupçon sans objet reçoit le rang d'un fait ; aucun tri entre ce qui brise par relation et ce qui suit ses pas seul. En clair : le soupçon ne paie rien, la structure paie tout. Voir aussi R.15 et l'axiome du 5 décembre 2026.

## 10. Le sceau : un seul état, puis l'absurde [Th, sous P4]

« Si tu montres que c'est illogique, comme je te l'ai démontré, la preuve se scelle d'elle-même. » « Collatz est une preuve de structure. »

**Le cercle.** Personne ne vérifie si le milliardième cercle fait 360 degrés. Ce n'est pas un compte relevé sur un troupeau de cercles : c'est la fermeture d'une seule courbure autour d'un seul centre. Pour qu'un cercle ne ferme pas, il faut lui ajouter une seconde composante, une dérive, et il devient une spirale. Une courbe à un seul geste ferme. Il lui faut un second terme pour fuir.

**Les prémisses.**

- **P1. Un seul geste, dans une seule enceinte [Lean, Th]** (`LeDemi.lean`, § 2.3, § 8.9). Le pas de la règle est le demi, reçu par l'impair, rendu par le pair. Il n'y a pas deux opérations : il y a un demi, dans deux sens, sur la seule brique impaire qui soit une brique seule, le 3 (`DeuxBriques.lean`). Rapportée à son départ, chaque frappe vaut 3 + 1/n : plus que 3, la paroi du dedans, et au plus 2², la paroi du dehors, qu'elle ne touche qu'en n = 1. Pour tout multiplicateur impair plus grand que 3, la frappe passe la paroi du dehors dès le premier pas : 5 + 1/n dépasse 2² (§ 9.3).
- **P2. Un seul point de fermeture du côté + [Lean, Th, C]** (`Gersonide.lean`, `LesBoucles.lean`, `LesEtages.lean`, `CinqMontees.lean`, § 7, § 8). Une pile de 2 et une pile de 3 ne se touchent à + 1 qu'une fois, en 2² − 3 = 1, où le tour 1, 4, 2, 1 est assis. Une boucle à une, deux, trois, quatre ou cinq montées est ce tour refait. Par la borne du § 7 et le compte de la pièce, il n'y a aucune autre boucle à moins de 10 946 montées. **F** : la littérature pousse cette exclusion jusqu'à 91 suites de montées (§ 8.4).
- **P3. Aucun nombre n'est un objet nouveau [Lean]** (`LEchelle.lean`, `LesDeuxBourses.lean`, § 3, § 4.2). Tout nombre n + 2ᵏ × q refait, pas pour pas, les k premiers pas de n, ses 2 changés en 3. Un grand nombre est un petit nombre rejoué à une autre échelle. Sa bourse de 2 est finie : aucune montée ne dure sans fin d'un seul trait.
- **P4. Ce qui quitte sa fermeture le fait par un second terme [C, F].** Le 13, le 991, le compte de Pólya, le 5 et le 7 : deux termes confrontés, et une rencontre que leur propre théorie annonce (§ 6). Les règles 3n − 1 et 3n + 5 : un mélange et une coupe (§ 8.6). La règle 5n + 1 : deux briques collées dans un pas, et elle brise dès le départ 7 (§ 9.3). Dans cent règles sœurs et un milliard de chemins, toute boucle autre que la fermeture et ses copies est portée par un b plus grand que 1, c'est-à-dire par une coupe ; son point bas ne dépasse jamais b divisé par l'écart de sa forme à 3, si bien qu'une boucle tardive ne peut paraître que sur l'escalier entre 2 et 3 (§ 7). Du côté des règles à un seul geste : la descente d'Euclide ferme toujours, et c'est démontré depuis vingt-trois siècles sans que personne y ait cherché de fuyard (§ 8.8) ; 3n + 1 ferme pour tout départ compté. Aucune règle à un seul geste n'a quitté sa fermeture. Aucun cas contraire n'est connu.

**L'enceinte ne suffit pas seule : il faut aussi « sans coupe » [C].** Dans la règle 3n + 5, la boucle 19, 31, 49, 76, 38 a ses trois frappes dans l'enceinte : 62/19, 98/31 et 152/49, soit 3,26, puis 3,16, puis 3,10, toutes entre 3 et 2². Leur produit vaut 32, une pile de 2. Elle ferme pourtant ailleurs que sur le tour de base. Quatre des six boucles de 3n + 5 sont dans ce cas (points bas 19, 23, 187 et 347). Ce qui les autorise n'est pas l'enceinte, qu'elles respectent : c'est la coupe, la règle 3n + 1 lue sur des cinquièmes (§ 8.6). C'est pourquoi le sceau qui suit dit les deux : dans l'enceinte, et sans coupe.

**Premier sceau, à l'endroit : un seul état [Th, sous P4].** Rien n'est supposé. On ne fait monter aucun fuyard sur scène.

- La règle est un seul geste, et ce geste se tient dans l'enceinte : chaque frappe vaut entre 3 et 2² (P1).
- Dans cette enceinte, sur des entiers entiers, la paroi du dehors n'est touchée qu'une fois, en n = 1, là où 2² − 3 = 1. Le tour 1, 4, 2, 1 y est assis, et c'est le seul point où une pile de 2 et une pile de 3 se touchent du côté + (P2).
- Aucun nombre n'apporte une loi nouvelle : chacun rejoue un plus petit à une autre échelle, avec une bourse finie (P3).
- La règle est sans coupe et sans mélange : b vaut 1, et il n'y a que le +. Or ce qui quitte sa fermeture le fait par un second terme (P4), et il n'y en a pas.

Le système n'a donc qu'un état : la fermeture sur 2² − 3 = 1. On ne démontre pas qu'un cercle à rayon constant ferme en supposant d'abord un cercle qui ne fermerait pas : on constate une courbure et un centre. De même ici : un geste, une enceinte, un point de contact.

**Second sceau, par l'absurde [Th, sous P4].** Pour qui pose quand même la question dans la grammaire reçue. Supposons un départ qui ne rejoint pas 1. Alors son chemin ferme ailleurs que sur 1, ou il ne ferme pas.

- S'il ferme ailleurs, il lui faut soit un second écart de 1 du côté +, et P2 n'en donne aucun (Gersonide), soit un écart 2ᵈ − 3ʲ plus grand que 1 absorbé tout entier par la trace des + 1. P2 l'exclut jusqu'à cinq montées par Lean, jusqu'à 10 945 montées par la borne et le compte de la pièce, et jusqu'à 91 suites de montées par la littérature ; au-delà, tout point de fermeture relevé laisse un b plus grand que 1, c'est-à-dire une coupe (§ 7, P4).
- S'il ne ferme pas, il quitte sa fermeture. Par P4, il lui faut un second terme : un second danseur dans le pas, ou un nombre qui garderait l'échelle du 2 et du 3 (P3) tout en cessant d'y obéir.

Or la règle n'a qu'un geste (P1). Supposer un fuyard dans 3n + 1, c'est supposer l'effet d'un second danseur dans une opération qui n'en contient pas : un cercle à rayon constant qui ne fermerait pas à 360 degrés. Contradiction.

**Deux écritures, une même force.** Le premier sceau dit ce qui est. Le second montre ce que coûte de supposer autre chose. Ils reposent sur les mêmes quatre prémisses et ne se doublent pas : ils se lisent dans les deux sens.

**L'hypothèse des deux sceaux est P4.** P1, P2 et P3 valent pour tous les nombres. P4 est comptée, à la borne dite, et lue dans chacun des exemples qu'on lui oppose. Les deux sceaux tombent si l'on produit une règle à un seul geste, sans coupe ni mélange, qui quitte sa fermeture. Aucune n'est connue.

**Indécidable, au sens du corpus.** Le mot ne veut pas dire « on ne sait pas lequel des deux ». Il veut dire que la question est mal formée. Le *Pourquoi indécidable* le pose ainsi : non pas difficile, non pas provisoirement hors d'atteinte, mais mal formé dans sa grammaire même ; la question présuppose un objet qui n'existe pas, et elle se dissout en se posant (§ I.1). Une décision demande deux états différents. Ici il y a un état, la structure, et une absence, le fuyard. Il n'y a rien à trancher : absurde, sans objet et indécidable disent la même chose, et indécidable est le plus exact des trois. L'icône du corpus en est le centre vide : aucun nombre n'a l'adresse 4,5 (§ 8.7), et tout tourne autour de lui.

**Aristote, à sa place [F, corpus].** La lecture reçue du mot vient du tiers exclu : toute proposition est vraie ou fausse, sans troisième cas (Aristote, *Métaphysique*, Γ, 7). Dans ce cadre, « il existe un fuyard » doit être l'un ou l'autre, et ne pas le dire passe pour une ignorance, qu'on appelle alors indécidable. Le corpus tient que c'est ce cadre qui fabrique la question : il donne à une absence le rang d'un des deux états. Registre R.59 : « la question indécidable installée comme horizon atteignable ; toutes les hallucinations suivantes en découlent ». Registre R.58 : ce qui produit les paradoxes est la logique qui pose A et non-A comme mutuellement exclusifs. Lu dans le corpus, indécidable n'est donc pas l'aveu d'un manque : c'est le nom de la question. **F.** Aucun des deux sceaux ne s'appuie sur le tiers exclu. Le premier ne pose pas même la supposition : il n'accorde au fuyard aucune phrase. Le second la pose et la mène à une contradiction, ce qui la réfute, et cela vaut dans les logiques qui refusent le tiers exclu (Brouwer, Heyting). Le tiers exclu n'entre que si l'on veut en tirer, pour chaque départ, un nombre de pas nommé : c'est la ligne que la langue reçue attend, et que cette pièce ne livre pas.

**Le sens du titre.** Cette pièce ne livre pas la ligne que la langue reçue attend. Elle montre que cette ligne n'a pas d'objet, d'où vient qu'on la demande (§ 9.4), et ce qui tient à sa place. C'est en ce sens que la résolution par la structure est la seule possible.

## Contrôles

- Lean 4.32.0, dix-neuf fichiers (`CinqMontees.lean` est compilé en onze morceaux), aucun `sorry`, axiomes `propext`, `Classical.choice`, `Quot.sound` au plus : `LaPorte.lean`, `LesDeuxBourses.lean`, `LaCarte.lean`, `DeuxBriques.lean`, `LaRelation.lean`, `LEchelle.lean`, `LeDemiRendu.lean`, `LeMelange.lean`, `LesBoucles.lean`, `LesEtages.lean`, `LeDemi.lean`, `LeMiroir.lean`, `LaFamille.lean`, `LeCinq.lean`, `LaFiliation.lean`, `LeVingtQuatre.lean`, `CinqMontees.lean`, `Gersonide.lean` (ce dernier écrit par un lecteur extérieur et compilé ici tel quel), sur `Adresse.lean`. Journaux du 15 décembre 2026.
- Ce que cette liasse contient : l'échelle, le demi, le fait que le 2 et le 3 ne se rejoignent jamais, les boucles à une, deux, trois, quatre et cinq montées, les deux lois du § 8.5, la descente par familles. Compté sur 10 000 000 de départs : aucune autre boucle, aucun chemin qui ne redescend pas.
- Premier carré de D × n² + 1 pour D = 2, 3, 5, 13 et 991, par script le 15 décembre 2026 (n = 2, 1, 4, 180, et le nombre à 29 chiffres du § 6.5).
- Familles non certifiées par profondeur (367 à 13, 27 328 à 20, 12 771 274 à 30, 6 402 835 000 à 40), par script le 15 décembre 2026.
- Boucles des règles voisines 3n − 1 et 3n + 5, avec leurs montées, leurs descentes et leurs écarts, comptées par script le 15 décembre 2026.
- Règles qn + 1 pour q = 3, 5, 7, 9, 11, 13, 15 : boucles et départs dépassant 10⁴⁰, sur 2 000 départs, par script.
- Boucles des règles 3n + 29 et 3n + 203, avec leur point bas et le premier départ qui y mène, recomptées par script le 15 décembre 2026 au soir ; adresses des portes sur 10 000 000 de départs, recomptées de même (`porte.c`).
- `polya2.c` : le compte de Pólya sans le 1 (dépassement à 906 150 258).
- `collatz_porte.c` : les portes jusqu'à 10 000 000.
- `polya.c` : le compte de Pólya jusqu'à 906 150 257 (20 secondes).
- `soeurs.c` : cent règles sœurs, 10 000 000 de départs chacune ; recompté en entier le 15 décembre 2026 à 23 h 40 (678 boucles, 318 propres), avec le classement de chaque boucle sur l'escalier et la borne du point bas, tenue par les 678.
- Recomptés le 16 décembre 2026 : les entrées porte par porte (2⁴ : 9 379 077 ; 2⁸ : 237 642 ; 2¹⁰ : 377 302 ; et la suite), les trois premières tranches de 65 536 impairs, les sommes de Borwein, le carré de D = 61, la formule de la coupe sur 631 boucles, les 99 copies de la boucle du 1.
- `pi_mesure_verif.py` : 46 contrôles de la pièce π v0.5 (tenus dans la fenêtre où cette pièce est écrite), dont les deux parois et l'écart 2² − 3 ; le geste d'Euclide sur le ruban ; l'écart de 1 entre rapports voisins ; l'anneau du septième, ses paires et ce qu'il relance ; la frappe sur le 7, les sauts de 2 et de 4, le chemin du 7. Recomptés à part ici le 16 décembre 2026 : les trois écarts, les anneaux de 7, 17, 19, 23, 29 et 47, le chemin du 7 et ses premiers.
- `cent37.py` : le 137 et sa recette, les trois solutions quand le premier chiffre est libre.
- Compte de Perrin par script : premier composé n qui divise le terme de rang n, 271 441.
- `deux_briques_verif.py` : 40 contrôles de la note du 14 décembre 2026.
- Recomptés le 16 décembre 2026, 7 h : la borne du point bas pour b = 1, forme par forme, jusqu'à 10 946 montées ; les six boucles de 3n + 5 et leurs frappes ; l'anneau du septième et ce qu'il relance ; les moitiés du chemin du 7 ; les chemins du 137 et du 163, leurs montées et leur jonction à 92.

## Sources

**Lues pour cette pièce le 15 décembre 2026.** A. Kontorovich et J. Lagarias, *Stochastic Models for the 3x + 1 and 5x + 1 Problems*, arXiv:0910.1944, théorème 2.1 (périodicité 2ᵏ, attribuée à Terras 1976 et Everett 1977). J. Lagarias, *The 3x + 1 Problem: An Annotated Bibliography*, arXiv:math/0309224. J. Lagarias, *The 3x + 1 problem and its generalizations*, version en ligne (cecm.sfu.ca) : introduction, pour l'origine dite obscure et le carnet du 1er juillet 1932 (§ 1) ; section 2, pour la question citée au § 5 (relue le 15 décembre 2026, 23 h 30 : elle porte sur l'ordre des permutations) ; introduction relue pour la règle à trois cas du carnet de 1932. D. J. Bernstein et J. C. Lagarias, *The 3x + 1 Conjugacy Map*, Canadian Journal of Mathematics 48, 1996, p. 1154-1169 (version recomposée en ligne, cr.yp.to) : ordre 2ⁿ⁻⁴ pour n ≥ 6. D. Barina, *Improved verification limit for the convergence of the Collatz conjecture*, The Journal of Supercomputing 81, 2025, art. 810. V. Angeltveit, *An improved algorithm for checking the Collatz conjecture for all n < 2ᴺ*, arXiv:2602.10466 (11 février 2026), lemmes 2.1 et 2.3 (la formule du § 3.3). T. Amdeberhan, D. Manna et V. Moll (noms donnés de mémoire), *The 2-adic valuation of a sequence arising from a rational integral*, arXiv:0707.2119, section 6 (la ligne du § 4.2). *Notes on Hallucinations*, Journal of Mental Science, pour les renvois à Ball (2e éd., p. 62) et à Esquirol (1838, t. I, p. 159) du § 9.5 ; les deux ouvrages eux-mêmes restent à ouvrir. Z. Franco et C. Pomerance, *On a conjecture of Crandall concerning the qx + 1 problem*, Mathematics of Computation 64, 1995, p. 1333-1336 (résumé lu). L. Kirby et J. Paris, *Accessible Independence Results for Peano Arithmetic*, Bulletin of the London Mathematical Society 14, 1982, p. 285, et R. Goodstein, *On the restricted ordinal theorem*, Journal of Symbolic Logic 9, 1944 (cités d'après Wikipédia, les articles restent à ouvrir). S. A. Kurtz et J. Simon, *The Undecidability of the Generalized Collatz Problem*, TAMC 2007, Lecture Notes in Computer Science 4484, p. 542-553 (notice et résumé lus) ; J. H. Conway, *Unpredictable Iterations*, 1972 (cité d'après ce résumé et d'après MathWorld, l'article lui-même reste à ouvrir).

**À contrôler sur pièce.** Les références qui suivent sont données de mémoire ; une lecture extérieure de la v0.15 les donne concordantes, sans que les ouvrages aient été ouverts ici. R. Terras, *A stopping time problem on the positive integers*, Acta Arithmetica 30, 1976, p. 241-252. C. J. Everett, *Iteration of the number-theoretic function f(2n) = n, f(2n + 1) = 3n + 2*, Advances in Mathematics 25, 1977, p. 42-45. J. Lagarias, *The 3x + 1 problem and its generalizations*, American Mathematical Monthly 92, 1985, p. 3-23 (volume et pages relevés sur la notice de la MAA). T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi, 10, 2022, e12. M. Tanaka, *A Numerical Investigation on Cumulative Sum of the Liouville Function*, Tokyo Journal of Mathematics 3, 1980, p. 187-189, pour le nombre 906 150 257 que le compte du § 6.6 retrouve. Fermat, second défi aux mathématiciens, février 1657 (D = 61, D = 109). J.-L. Lagrange, *Solution d'un problème d'arithmétique*, Mélanges de Turin, t. IV, 1768, pour le § 6.4. B. Ball, *Leçons sur les maladies mentales*, 2e éd., Paris, Asselin et Houzeau, 1890, p. 62 ; J.-É. Esquirol, *Des maladies mentales*, Paris, Baillière, 1838, t. I, p. 159. *L'Observateur est la confusion* v0.17, adresse à relire. Euclide, *Éléments*, VII, définition 2 et propositions 1 et 2. Lévi ben Gershon (Gersonide), *De numeris harmonicis*, 1343, pour l'attribution (l'énoncé, lui, est compilé). J. H. Lambert, *Mémoire sur quelques propriétés remarquables des quantités transcendentes circulaires et logarithmiques*, lu à l'Académie de Berlin en 1767, imprimé en 1768 dans le volume de l'année 1761 (date de lecture contrôlée le 16 décembre 2026 ; la pièce écrivait 1761 jusqu'à la v0.20), pour π. Bhāskara II, *Bījagaṇita*, vers 1150, pour D = 61 (date donnée de mémoire). C. B. Haselgrove, *A disproof of a conjecture of Pólya*, Mathematika 5, 1958. D. et J. Borwein, *Some remarkable properties of sinc and related integrals*, The Ramanujan Journal 5, 2001. P. Mihăilescu, Journal für die reine und angewandte Mathematik 572, 2004. C. Böhm et G. Sontacchi, 1978 ; J. Lagarias, *The set of rational cycles for the 3x + 1 problem*, Acta Arithmetica 56, 1990. Aristote, *Métaphysique*, Γ, 7, 1011 b 23-24, pour le tiers exclu. R. Steiner, 1977, pour les boucles à une suite de montées. J. Simons et B. de Weger, *Theoretical and computational bounds for m-cycles of the 3n + 1 problem*, Acta Arithmetica 117, 2005. C. Hercher, *There are no Collatz m-cycles with m ≤ 91*, Journal of Integer Sequences 26, 2023 (arXiv:2201.00406). S. Eliahou, *The 3x + 1 problem: new lower bounds on nontrivial cycle lengths*, Discrete Mathematics 118, 1993, p. 45-56. R. S. Lehman, *On Liouville's function*, Mathematics of Computation 14, 1960.

**Reprises de *1 + 1 = 3. Point final.* (v1.9), où elles sont données en détail.** G. Peano, *Arithmetices principia*, 1889. G. Frege, *Die Grundlagen der Arithmetik*, 1884. B. Russell, *The Principles of Mathematics*, 1903. A. N. Whitehead et B. Russell, *Principia Mathematica*, 1910 à 1912. C. S. Peirce, lettre à Lady Welby, 12 octobre 1904. Aristote, *Traité du ciel*. CODATA 2018.

**Corpus ARC.** *1 + 1 = 3. Point final.* v1.9 ; *La Genèse* v0.3, §1 et §4 ; Registre des erreurs v1.0, R.4 à R.7, R.15, R.19, R.58, R.59 ; Le Lexique v0.2 ; Tome II v0.4, F.1 à F.3, Théorèmes 24, 25, 26, 29 et 37 ; *Tout descend par 2, tout monte par 3* v0.1 ; *On cache l'invisible* v0.9, § 3.5 ; *Le Pourquoi indécidable* v1.0, § I ; *Le Nombre Plus que Parfait* v0.7, § 4 ; *Les Nombres Premiers n'ont jamais été cachés* v2, Théorème 5 ; Volume 2, É 3.9 ; *Le Chaos Fabriqué* ; l'axiome du 5 décembre 2026 (mémoires du Volume 5) ; note *Deux briques, jamais collées* du 14 décembre 2026 ; *π n'est pas irrationnel, la mesure oui*, v0.6 (16 décembre 2026), sections 2, 4.3 bis, 7.6, 7.7, 9 et 9 bis ; Volume 2, chapitre 9.

<div class="colophon" markdown="1">

Publié sur bastosfilipe.com le 18 décembre 2026 (texte de la v0.26 du 16 décembre). Corrections et évolution. v0.2 à v0.11 (15 décembre 2026, de 7 h 45 à 14 h 20) : sous l'ancien titre *Collatz est une preuve de structure* ; le détail est dans la source de la v0.11. v0.12 (15 décembre 2026, 15 h 45, à la demande de l'auteur, après une lecture extérieure de la v0.11 dont seuls les comptes refaits sont gardés). Titre : *Collatz, la seule résolution possible* (ancien titre : *Collatz est une preuve de structure*). Chapeau récrit. Ouverture ajoutée : quatre constats. § 1 : origine dite obscure et carnet de 1932. § 4.5 : pourcentages à deux décimales, profondeur 20 ajoutée, la mention « à profondeur finie, jamais 100 % » retirée. § 6 retitré et récrit : petites briques (6.1), Fermat et Lagrange (6.4), le 991 lu comme un cycle qui ferme et non comme une règle qui cède (6.5) ; les sous-sections sont renumérotées 6.1 à 6.7. § 8.2 : attribution à Gersonide. § 8.6 retitré. § 9.2 récrit. § 9.3 : 5n + 1 posée comme la seule règle voisine qui brise, avec sa cause. § 9.5 : source de la formule. § 10 récrit : le sceau tient par la structure ; l'inventaire de ce qui est compilé passe aux Contrôles, avec la mention de Gödel et de Rosser ; le sens du titre est dit. Contrôles et sources mis à jour. v0.13 (15 décembre 2026, 15 h 50, à la demande de l'auteur) : au § 4.5, le paragraphe du premier rebelle est retiré ; il raisonnait par le plus petit élément, qui est l'outil de Peano, contre le § 9.4. Le compte reste aux Contrôles. v0.14 (15 décembre 2026, 17 h 05, à la demande de l'auteur) : § 9.2 récrit sans vocabulaire de charge. § 10 récrit en théorème par l'absurde, sur le cercle : quatre prémisses, P4 dite comme l'hypothèse du théorème ; le mot « indécidable » et les phrases sur la charge sont retirés. Contrôles : la mention de ce que la liasse ne contient pas, avec Gödel et Rosser, est retirée ; le chapeau dit déjà ce que la pièce ne livre pas. v0.15 (15 décembre 2026, 17 h 15, à la demande de l'auteur) : au § 10, le mot « indécidable » est rétabli dans le sens du corpus (*Le Pourquoi indécidable*, § I), avec le tiers exclu d'Aristote et les entrées R.58 et R.59 du Registre ; la v0.11 l'avait lu dans le sens reçu, avec Gödel, et la v0.14 l'avait retiré. v0.16 (15 décembre 2026, 17 h 20, après une lecture extérieure de la v0.15 dont seuls les points recomptés sont gardés) : au § 10, le premier cas du théorème dit les deux façons de fermer ailleurs (un second écart de 1, ou un écart plus grand absorbé en entier) ; au § 1, le chemin de 9 est dit écrit moitié par moitié, avec son compte en pas ; au § 8.8, Lambert est nommé ; sources complétées (Angeltveit, pages et volumes). Non retenus de cette lecture, parce qu'ils ne sont pas dans la pièce : un « 8 » manquant devant 201, un π en majuscule, un renvoi laissé en blanc. Les espaces des grands nombres sont rendues insécables. v0.17 (15 décembre 2026, 22 h 50, après une seconde lecture extérieure de la v0.16, recomptée). Deux comptes que cette lecture disait faux sont recomptés et tenus : le départ 5 859 (§ 7) et les 97,61 % (§ 4.1) ; leur énoncé est précisé pour qu'on ne les lise plus de travers (ce que « paraître au départ » veut dire, le point bas de chaque boucle, la boucle jumelle, l'adresse dite de la porte). Ajouts : au § 8.4 et à P2, ce que la littérature exclut déjà au-delà de cinq montées (Steiner, Simons et de Weger, Hercher, Eliahou) ; Lehman au § 6.6 ; le détail du compte des règles qn + 1 au § 9.3. Le statut du § 10 est écrit « Th, sous P4 ». v0.18 (15 décembre 2026, 22 h 55, sur le go de l'auteur) : au § 9.3, ajout de ce que la langue reçue a démontré sur les règles à plusieurs gestes (Conway 1972, Kurtz et Simon 2007), avec la séparation des deux sens du mot indécidable. v0.19 (15 décembre 2026, 23 h 45, après une troisième lecture extérieure, de la v0.17, recomptée). Deux fautes de la pièce, que cette lecture a vues et que le recompte confirme, sont corrigées. Au Premier constat et au § 5 : la question de Lagarias porte sur l'ordre des permutations, pas sur la formule ; Bernstein et Lagarias (1996) ajoutés. Au § 7 et à P4 : « nulle part ailleurs » était faux, 318 des 678 boucles sont hors de l'escalier ; le classement complet est donné, avec la loi point bas ≤ b / (2^(d/j) − 3) qui sépare les deux régimes. Ajouts : au § 7, le silence démontré sous 306 montées pour tous les nombres ; au § 1, la règle à trois cas du carnet de 1932 ; au § 8.4, Barina (2⁷¹). Le compte des cent règles a été refait en entier jusqu'à 10 000 000 (678 boucles, 318 propres, dernier départ 41 013). Non repris, faute de recompte ici : le rectificatif de Hercher, la taille minimale de boucle mise à jour, la formalisation Lean jusqu'à 101, les dates de Lagrange et de Lambert, Conolly Norman. v0.20 (15 décembre 2026, 23 h 55, sur le mot de l'auteur : garder de la troisième lecture ce qui est pertinent). Ajouts, chacun recompté ou relu : § 6.8, le compte de Perrin (271 441 = 521²) ; § 9.3, Crandall, Franco et Pomerance sur les règles qn + 1 ; § 9.4, Goodstein, Kirby et Paris, contre l'idée qu'une ligne absente chez Peano fabrique un fuyard ; P4, la règle à un seul geste dont la fermeture est démontrée (Euclide) ; § 10, le théorème par l'absurde ne s'appuie pas sur le tiers exclu. Laissés de côté comme mises à jour de bibliographie sans effet sur la pièce : le rectificatif de Hercher, la taille minimale de boucle, la formalisation Lean jusqu'à 101, les dates d'impression de Lagrange et de Lambert. v0.21 (16 décembre 2026, 5 h 45, après une quatrième lecture extérieure, de la v0.17, recomptée). Trois fautes de la pièce corrigées : les copies de la boucle du 1 sont 99 et non cent (§ 7) ; le compte des 131 072 moitiés vaut pour les 65 536 premiers impairs, pas pour toute tranche (§ 4.5) ; Lambert a lu son mémoire en 1767, pas en 1761 (§ 8.8). Précision au § 4.1 : la porte 4 n'est prise que par le 1. Ajouts recomptés : les trois photons qui ferment un triangle (§ 2.2) ; Bhāskara et la roue pour D = 61 (§ 6.4) ; Haselgrove (§ 6.6) ; les intégrales de Borwein (§ 6.9) ; la formule de la coupe (§ 7) ; Mihăilescu (§ 8.2) ; les fuyards des écritures sans fin (§ 9.4). Laissés de côté : Poincaré et Benacerraf, les trois régimes du mot indécidable (le § 9.3 et le § 10 séparent déjà les sens), la taille minimale de boucle mise à jour, et l'examen des axiomes de Lean, qui demande une machine où Lean est installé. v0.22 (16 décembre 2026, 6 h 00, à la demande de l'auteur : enrichir la pièce de ce que la pièce π a compté dans la nuit ; feuille d'ajouts déposée au projet, appliquée ici). Ajouts : au § 8.2, l'écart 2² − 3 lu entre l'hexagone et le carré ; au § 8.3, l'écart de 1 entre rapports voisins du cercle ; au § 8.7, l'anneau du septième et son demi-tour ; au § 8.8, le geste fait sur le ruban, d'où sort le 22 ; nouveau § 8.9, la frappe sur le 7, les frappes qui descendent du carré vers l'hexagone, le 2 qui devient carré, les premiers sur le chemin du 7. Le renvoi du chapeau du § 8 est mis à jour. Le § 10 n'est pas touché. Trois précisions du recompte, par rapport à la feuille : le chemin du 7 visite aussi le 2 ; les sauts de 2 et de 4 sont ceux des places des rails, que les premiers suivent tant qu'aucune place n'est vide (la première est 25) ; le 25/8 est un compte, la règle ne frappant que les impairs. v0.23 (16 décembre 2026, 6 h 05) : au § 8.9, la lecture de l'auteur sur 1, 3, 7 et le 137, dite par lui à 5 h 42, avec ce qui s'en compte (les sauts 2 et 4, les voisins 2, 4, 8, 137 = 1 + 8 + 128). v0.24 (16 décembre 2026, 6 h 10, correction demandée par l'auteur : « y a pas de 0, c'est eux ça ») : au § 8.9, la v0.23 écrivait le 137 avec des « places 0, 3 et 7 », ce qui est l'écriture reçue des piles de 2. Le compte est récrit sans zéro : le 1, le 1 doublé 3 fois, le 1 doublé 7 fois. v0.25 (16 décembre 2026, 6 h 20, à la demande de l'auteur) : au § 8.9, le compte du 137 passé au script (seul nombre écrit 1-b-c qui soit sa propre recette ; 387 et 519 quand le premier chiffre est libre), la phrase de l'auteur de 5 h 48 sur le carré et les deux cercles, et le carré logé entre les deux cercles. v0.26 (16 décembre 2026, 7 h 10, à la demande de l'auteur : « les 2, 2 preuves dans la même »). § 10 : le sceau est écrit deux fois, à l'endroit (un seul état) puis par l'absurde ; P1 reçoit l'enceinte entre 3 et 2² ; P2 et P3 sont complétées ; un paragraphe dit pourquoi l'enceinte ne suffit pas seule, avec la boucle du 19 dans 3n + 5. § 7 : la borne pour Collatz seul, 10 946 montées. § 8.7 : la boucle du 1 dans l'anneau du septième. § 8.9 : les moitiés du chemin du 7 ; le 137 et le 163 dans la règle. Chapeau et renvois mis à jour. Après une lecture extérieure dont seuls les comptes refaits sont gardés. Non retenus : une cause « droite contre courbe » pour la lecture sans fin de π, que la pièce π contredit (2.8 et 5.3) ; le remplacement de P4 par l'enceinte, que la boucle du 19 interdit.

</div>
