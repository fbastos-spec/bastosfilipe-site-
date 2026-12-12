# La formule du chaos

## Stevin seul crée du chaos, le pli seul en crée, les deux ensemble font le chaos maximal ; la nature ne diverge pas

Filipe Bastos

*Corpus ARC (Architecture de la Cohérence Relationnelle), version 7, 11 décembre 2026 (version 6 précisée ; notes de révision en fin de pièce)*

« Projeter les équations pour en retrouver la relation géométrique réelle, c'est la voie de sortie du chaos que l'abstraction désincarnée a fabriqué. »

**Résumé.** Un même départ exact, soumis à la même loi, donne partout et toujours le même chemin : la nature ne diverge pas. Quand deux calculs d'un même départ finissent par diverger, c'est l'outil qui l'a fait, par deux gestes datés, chacun capable de le faire seul. Stevin (1585) coupe une décimale : une graine ε₀, que la loi grandit à chaque pas sans qu'aucun rang soit jeté (formule I). Gauss (1801) jette le tour : le pli qui garde la position et efface le nombre de tours, même en arithmétique exacte (formule II). Toute machine fait les deux à la fois (formule III), et c'est le chaos maximal. Deux départs exacts distincts, eux, peuvent s'éloigner sous la loi : cet éloignement est exact, il garde l'adresse de chacun, et il n'est pas du chaos. Le chaos est la confusion : deux départs que l'outil a rendus indistinguables. La pièce relie ensuite trois lectures au même mécanisme (Halo, P ≠ NP, la cascade des constantes) ; elles convergent, elles ne se prouvent pas l'une l'autre.

## 1. Le malentendu fondateur

En 1961, Edward Lorenz relance une simulation en retapant un nombre à trois décimales, 0,506, au lieu des six que la machine gardait, 0,506127 ; les deux calculs se séparent complètement (publication en 1963). La conclusion qui s'est figée pour soixante ans : la nature serait imprévisible par elle-même. Cette conclusion confond le système et l'écriture du système. Ce qui a divergé en 1961, ce n'est pas l'atmosphère : ce sont deux écritures d'un même départ, l'une coupée par l'imprimante. L'effet papillon n'est pas le battement d'une aile : c'est le sort d'une décimale coupée, puis d'un compteur de tours que le pli jette.

## 2. Le partage : trois formules, chacune suffit

**2.1 (Th) Formule I, Stevin seul.** La notation décimale n'a aucune écriture finie de 1/3. Écrire 1/3 comme 0,3333, c'est couper ε₀ = 1/3 − 0,3333 = 1/30 000. Ensuite, le calcul peut être parfaitement exact : multiplié par 3 à chaque pas, l'écart vaut ε₀ · 3ⁿ, soit environ 1,7 × 10⁴³ après cent pas. Aucun rang n'est jeté, aucun tour n'est perdu : la graine fait tout le chemin seule. L'écart n'est pas borné ; il atteint l'unité au pas n = 1 + p / log₁₀ 3 si l'on a gardé p chiffres, le 1 venant du tiers de la graine elle-même : aux pas 10, 18, 35 et 69 pour 4, 8, 16 et 32 chiffres. L'imprécision crée le chaos. Reçus : le missile Patriot de Dhahran (25 février 1991), l'indice boursier de Vancouver (1982 à 1983).

**2.2 (Th) Formule II, le pli seul.** Prends la carte du doublement, x → 2x, dont on garde seulement ce qui vient après la virgule, et deux départs exacts distincts, 1/5 et 1/5 + 1/256, écrits en fractions, sans aucune décimale coupée. Leur écart, ε₀ = 1/256, double à chaque pas. Au huitième pas, les deux ont la même position, 1/5 ; leurs tours jetés valent 51 pour l'un et 52 pour l'autre. Le doublement seul est propre et inversible : sans le pli, les deux départs s'éloignent (l'écart vaut exactement 1 au huitième pas) mais ne se confondent jamais, et l'on remonte toujours au départ. C'est le pli qui confond : il envoie deux points sur un (1/5 et 7/10 ont la même image, 2/5). Le pli de la carte est le 9 ≡ 0 de Gauss appliqué au cercle.

**2.3 (Th) Formule III, les deux ensemble.** Toute machine coupe et plie à la fois : ε(n) = ε₀ · fⁿ avec troncature à chaque pas. C'est le régime de tout ordinateur, et le chaos maximal. Le seuil est n_chaos = log_f(1/ε₀) (section 3). Quand la graine est coupée au p-ième chiffre, il vaut p / log₁₀ f, plus un décalage fixe que donne la graine elle-même, log_f(1/(ε₀ · 10ᵖ)) ; si p compte des bits, la même formule s'écrit avec log₂ f.

**2.4 (L) Éloignement et confusion.** Les trois formules mesurent un écart qui grandit. Ce qui en fait du chaos n'est pas sa taille : c'est que deux départs deviennent indistinguables. Sous la loi seule, deux départs exacts distincts s'éloignent, parfois très vite, et chacun garde son adresse : c'est une information conservée. L'outil fabrique la confusion, en coupant la décimale qui les distinguait (I) ou en jetant le tour qui les distinguait (II). Un même départ exact, lui, ne s'éloigne jamais de lui-même : même départ, même chemin, partout.

## 3. La forme générale

ε(n) = ε₀ · fⁿ, avec f > 1 quelconque. Deux symboles : ε₀ est la graine (ce que l'écriture a coupé, ou l'écart exact entre deux départs distincts) ; fⁿ est ce que la loi en fait, pas à pas. Que f vaille 2, 3, 10 ou 1,01, seul le rythme change. Le seuil est n_chaos = log_f(1/ε₀).

**3.1 (Th, L) Loi mémoire contre chaos.** La carte du doublement exige un bit de mémoire de plus à chaque tour ; la mémoire d'un nombre flottant en double précision est fixe (52 bits de mantisse). Le chaos survient quand la mémoire requise dépasse la mémoire disponible, vers le tour 53. Le rationnel exact paie sa fidélité en mémoire, un bit par tour : 1/3 doublé quinze fois sans pli devient 32 768/3, et le tour est gardé dans le numérateur. Il ne se confond jamais. « On paie soit en mémoire, soit en chaos. Le chaos est le prix de l'oubli. »

## 4. Note de rigueur

Le mécanisme du pli (perte du nombre de tours, plusieurs départs sur une image, un bit perdu par tour) est de la dynamique connue : décalage de Bernoulli, entropie de Kolmogorov et Sinaï, théorème de Pesin qui relie cette perte au taux de Lyapunov. La contribution du corpus n'est pas de découvrir ce mécanisme ; c'est la lecture : le pli comme effacement du tour, la distinction du zéro-sceau et du zéro d'épuisement, la séparation de l'éloignement et de la confusion, et l'usage de ce critère pour juger une architecture (section 5). Critère de chute public : produire un système où deux départs différents deviennent impossibles à distinguer alors que l'opération garde toutes les décimales et le compte des tours.

## 5. Première lecture convergente : Halo

L'architecture Halo (arXiv 2601.18702, 2026) remplace l'arithmétique flottante par l'arithmétique rationnelle exacte dans les réseaux de neurones, et lit la dérive sémantique comme une accumulation de coupes et de plis. Lue avec la section 2, sa topologie à deux anneaux se révèle être deux opérateurs d'oubli. Le petit anneau projette sur la meilleure approximation rationnelle (Farey, fractions continues) : une projection n'est pas inversible, c'est le geste du pli sous le nom de « sélection du convergent ». Le grand anneau effondre sur un réseau de rationnels simples (argmin, plusieurs vers un) : un second pli. Le Théorème 1 de Ren (B_max ≤ B_ring + (K − 1)α) impose un retour périodique à zéro, parce que tout garder ferait exploser la mémoire (section 3.1). Halo ne ferme pas la boucle ; il choisit où oublier. Le médiateur manque : la structure cadastrale a trois termes (cercle inscrit, polygone, cercle circonscrit), Halo n'en a que deux ; le polygone garde le compte de ses côtés, et entre les deux anneaux de Halo rien ne l'inscrit.

Statut : convergence diagnostique, non validante. Deux constructions non vérifiées qui s'accordent deviennent cohérentes, non prouvées.

## 6. Deuxième lecture convergente : P ≠ NP

La pièce P ≠ NP (Bastos, v3, 2026) lit le même geste dans l'espace des décisions. Le 2 ne fait que dédoubler (chiralité, réversible) ; le 3 ne se dédouble pas. Forcé dans le 8 = 2³ (l'octogone qui ne pave pas et laisse un trou), le 3 n'est approché que par une cascade de dédoublements qui laisse le reste k_arc = ½, la seule opération non bijective, l'analogue du pli. Vérifier, c'est suivre un pas déjà tracé ; trouver, c'est tracer le pas soi-même, et tracer délimite sans retour, comme le pli jette le tour. Le 6 (2 × 3 sans reste, l'hexagone qui pave) libère le 3. Le branchement de 3-SAT et le pli du doublement sont le même geste, plusieurs vers un : le pli jette le tour d'une orbite, le branchement jette le chemin d'une décision.

## 7. Troisième lecture convergente : la cascade des constantes

Toute constante physique écrite comme décimale sans fin est, dans le cadre cadastral, l'empreinte d'une cascade de rapports fermés. La décimale sans fin n'est pas une propriété du réel : c'est la signature d'une cascade de rapports écrite sur la droite décimale. Stevin pose l'écriture ; le 9 ≡ 0 efface les tours qui permettraient de remonter aux rapports. Restaurer le cadastre, c'est défaire le pli sans nier la mesure.

## 8. Le fil des lectures

```
Lecture                  Espace                          Ce qui est jeté
Carte du doublement      orbite sur le cercle            le tour (le « mod 1 »)
Halo                     état d'un réseau de neurones    les deux anneaux (projection, argmin)
P ≠ NP                   arbre de décision               le chemin du 3 qui ne se dédouble pas
Cascade des constantes   registre des mesures            les rapports fermés, sous le 9 ≡ 0
```

Quatre espaces, un geste : effacer ce qui permettrait de remonter. Partout la sortie est la même : rendre le terme qui garde, le polygone qui compte ses côtés, le 6 qui ferme sans reste, le cadastre qui garde les rapports.

## 9. Le zéro : sceau ou imposteur

Deux zéros à séparer. Le zéro-sceau : le cycle accompli, le tour compté, la clôture. Le zéro d'épuisement : la mantisse vidée, qui affiche zéro parce qu'il ne reste rien. Le pli fabrique l'imposteur : il présente l'épuisement sous le masque de la clôture. Toute architecture saine produit des zéros-sceaux, jamais des zéros d'épuisement.

## 10. Prédiction P1

Chaque chiffre gardé recule le seuil d'exactement 1 / log₁₀ f pas : la pente ne dépend que de la loi, sans ajustement. Le seuil vaut cette pente fois p, plus un décalage fixe, log_f(1/(ε₀ · 10ᵖ)), qui est le reçu de ce que l'écriture a coupé au départ. Pour 1/3 et f = 3, la pente est 1 / log₁₀ 3, soit environ 2,096 pas par chiffre, et le décalage vaut 1 : l'unité est atteinte aux pas 10, 18, 35 et 69 pour 4, 8, 16 et 32 chiffres. Doubler la précision double la part du seuil qui vient des chiffres gardés ; le décalage demeure. Testable en quelques lignes : faire varier p, relever le pas où l'écart dépasse l'unité, vérifier la pente sans ajustement. Un résultat qui aurait pu être faux.

## 11. Ce que la pièce établit, ce qu'elle ne prétend pas

Établi : toute divergence entre deux calculs d'un même départ est fabriquée par l'outil, la coupe (I), le pli (II) ou les deux (III) ; garder les décimales et les tours l'annule. La mesure reste nécessaire et légitime : c'est son reste qu'on surveille, non son existence.

Hors revendication : que l'équation d'une loi non linéaire n'écarte pas deux départs exacts distincts ; elle les écarte, exactement, et cet éloignement n'est pas du chaos. Que le continu n'existe pas (non requis). Que les trois lectures se prouvent l'une l'autre (elles convergent).

## 12. La proposition de méthode, posée comme réfutable

Les trois lectures partagent une méthode : projeter l'abstrait en relation géométrique réelle pour en lire la structure. P ≠ NP devient hexagone et octogone ; le chaos devient le pli d'un cercle ; Halo devient deux anneaux et un médiateur. Cette projection ne supprime pas le coût de la résolution, tracer coûte ce qu'il coûte ; elle supprime le coût du tâtonnement. Énoncé réfutable : la projection d'une formule en relation géométrique réelle réduit le coût de sa résolution au tracé seul. Réfutation : une formule projetée dont la résolution ne réduit pas ce coût, ou une résolution sans aucun tracé payé (ce serait une vérification, non une découverte).

« La mesure est nécessaire. Le pli est le carnage. Le chaos vient d'une écriture qui coupe ou d'une boucle qui oublie ses tours ; la nature, elle, n'oublie rien, et ne diverge pas : même départ, même chemin. »

## Notes de révision

v7, 11 décembre 2026. Le seuil de la formule I et la prédiction P1 sont précisés. La v6 écrivait n = p / log₁₀ f, ce qui suppose une graine de 10⁻ᵖ ; pour 1/3 coupé à p chiffres, la graine vaut 1/(3 × 10ᵖ) et le seuil 1 + p / log₁₀ 3, d'où 35 pas, et non 34, pour seize chiffres. La forme générale de la section 3, n = log_f(1/ε₀), était déjà exacte. P1 porte sur la pente, exactement 1 / log₁₀ f pas par chiffre gardé ; le décalage fixe est donné par la graine. Aucun autre énoncé ne change.

v6, 3 décembre 2026. La v5 portait le partage antérieur, retiré par le Registre (G.70, 26 octobre 2026) : « Stevin crée l'imprécision, il ne crée pas le chaos », « nécessaire, non coupable », « Gauss seul produit la divergence », « seul ce repliement produit le chaos ». Remplacé par la règle de l'auteur, Volume 0, 2.1, §0 : Stevin seul crée du chaos, le pli seul en crée, les deux ensemble le chaos maximal (section 2). Également retirés de la v5 : en 2.1, « deux conditions initiales exactes, sans aucune troncature (ε₀ = 0) », car si ε₀ = 0 les deux départs sont le même et rien ne diverge ; ε₀ est maintenant l'écart exact entre deux départs distincts (2.2) ; « 78 572 chiffres au tour 15 », que le recompte ne retrouve pas (1/3 doublé quinze fois sans pli donne 32 768/3) ; « en rationnel exact sans repliement, ne diverge jamais », remplacé par « s'éloigne sans se confondre » (2.2, 3.1) ; en section 4, la phrase « sur ℚ, les applications rationnelles sont périodiques ou prépériodiques » et la « borne de Poonen », fausses telles qu'écrites (un départ rationnel peut avoir une orbite infinie ; la borne de Poonen est une conjecture, non un théorème) ; en section 11, « toute divergence observable est médiée par un repliement », remplacé par l'énoncé exact. Les tirets d'incise sont retirés. Adresses : Registre G.29 et G.70 ; Volume 3, É14.3, É14.6, É14.7, É14.8 ; Le Chaos Fabriqué, Partie I, v0.6.

---

Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande. Corpus ARC, CC BY 4.0.
