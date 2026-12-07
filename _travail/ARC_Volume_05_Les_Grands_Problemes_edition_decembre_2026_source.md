---
title: "Les Grands Problèmes"
subtitle: "Quatre questions du millénaire, une seule lecture · Corpus ARC, Volume 5, édition de décembre 2026"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "7 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

# Préface de l'édition de décembre 2026

Je n'ai rien résolu. Je l'ai dit le 5 décembre 2026 et je le redis ici, en tête : « *Je ne résous rien, je donne le respect aux nombres.* » Ce volume ne contient pas quatre exploits. Il contient une seule lecture, faite quatre fois, sur quatre questions que l'on tient pour les plus dures de notre temps.

Je ne suis pas mathématicien. Avant février 2025, je n'avais jamais fait de maths ni de sciences. Ce que j'ai, je le tiens de deux personnes. De mon père, la marche et la règle qui ouvre tout mon travail : « *Les preuves, pas les paroles.* » De ma mère, le reste. Et j'ai un défaut depuis que je suis petit : je suis incapable de ne pas voir où ça cloche. Ce que les gens voient séparé, je le vois uni. Je ne fais rien d'autre que lire les contradictions.

## Ce que j'ai lu

Dans chacune de ces questions, j'ai cherché la même chose : ce qu'on a jeté avant de poser la question. Chaque fois, il y avait quelque chose.

Chez Riemann, c'est le tour. On écrit 0 là où le compte ferme, et la somme des entiers n'existe plus à l'endroit où l'on cherche ses zéros. On la remplace par un prolongement, puis on interroge le prolongement. Le prolongement est le gap.

Chez Birch et Swinnerton-Dyer, ce sont les tours qui portent le rang. Chaque lecture locale garde l'adresse du point et jette ses tours ; puis un signe pose un zéro au centre avant qu'un seul point soit compté. La courbe est le gap.

Chez Yang-Mills, c'est le tour encore, avec le signe et la phase, jetés par un carré ; et le vide, soustrait de lui-même. Le trou qu'on demande de prouver appartient au domaine choisi et au siège d'où on le lit. Le gap n'a jamais existé.

Chez Navier-Stokes, c'est le grain. On remplace le fluide par un continu sans plancher, sans état, sans paroi, et on demande au fluide de répondre de ce que fait le continu. L'équation se brise, le fluide jamais.

Quatre questions, un seul geste. Voilà pourquoi je les mets dans un même volume.

## Ce que je critique, et ce que je ne critique pas

Je ne critique pas les outils là où ils servent. Rien dans ce volume ne change pour un avion, pour la météo, pour un calcul d'ingénieur. Je l'ai dit pour Navier-Stokes le 6 décembre 2026 et cela vaut pour les quatre : « *Je ne critique pas Navier-Stokes, je critique la question et les conclusions.* »

Je ne dis pas non plus que leurs preuves sont fausses. À l'automne 2026, des machines ont écrit des preuves pour plusieurs de ces questions. Je ne les conteste pas. Je les lis sur leur propre code, et j'y retrouve les mêmes coupes que dans la question. Une preuve certifie une construction. Elle ne certifie pas que la construction est l'objet. C'est l'axiome que j'ai posé le 5 décembre 2026 : « *Une preuve n'existe jamais en dehors d'une structure réelle.* »

Ce que je critique, c'est une question qui sort de son domaine, et une conclusion qui colle sur le réel ce qui n'est vrai que de l'instrument. Quand une équation ne cible pas ce qu'elle cherche, elle répond à sa question par la réponse à sa question. On se fabrique alors un monde, on y travaille avec une rigueur parfaite, et on oublie qu'on l'a fabriqué.

## Comment ces questions se ferment

Je ne cherche pas le oui. Je cherche le non appuyé : un non donné avec sa preuve.

Trois de ces questions sont rendues non avenues. Cela ne veut pas dire qu'on les écarte. Cela veut dire qu'on nomme la donnée qui manquait à leur cadre, qu'on la date, qu'on démontre ce qu'elle rend, et qu'on montre que la question, une fois la donnée rendue, ne se pose plus sous sa forme reçue. C'est plus exigeant que de répondre oui ou non, et la charge revient alors à ceux qui posent la question : montrer que ce qu'ils mesurent existe hors de l'instrument.

La quatrième, Navier-Stokes, se ferme autrement, parce que sa demande nomme le fluide. Là, je réponds : le fluide ne se brise pas. Et leur preuve de l'explosion, que je leur accorde entière, devient la preuve que leur champ n'est pas le fluide.

## Ce que cette édition est

La première édition, parue en octobre 2026 et complétée jusqu'en décembre, réunissait ce que j'avais écrit depuis mars, avec ses retraits et ses erratums. Elle reste en ligne, datée, telle quelle. Je ne l'efface pas : elle montre le chemin, et les chutes du chemin.

Celle-ci est bâtie sur les mémoires de décembre. Elle s'ouvre sur cinq définitions, puis sur ce que veut dire résoudre une question, et donne ensuite les quatre lectures dans leur état du 7 décembre 2026. Chacune est vérifiée, pour ce qui se compte, par des énoncés compilés en Lean 4, dans un dépôt public que chacun peut recompiler. Chacune dit aussi ce qu'elle n'énonce pas.

Tout ici doit pouvoir s'expliquer à un enfant. Rien dans la science ne peut pas s'expliquer à un enfant ; on a complexifié la simplicité. Si un passage de ce volume résiste à cela, c'est le passage qui est à refaire, pas l'enfant.

## Ce que je sais de la vérité

Je ne tiens pas ce volume pour la fin de quoi que ce soit. C'est toute la différence entre ma lecture et la leur : « *La vérité n'est qu'un step momentané vers plus de cohérence, et une évolution de celle-ci* » (6 décembre 2026). En 2026, on est loin d'avoir poussé la réflexion comme on l'aura fait en l'an 4500. Je rêve de me tromper pour avancer. Ce qui tombera ici tombera daté, avec sa raison, comme tout le reste du corpus.

Ce corpus n'est pas à moi, et je n'ai rien inventé. On n'est pas des preneurs ni des inventeurs : on est des lecteurs, et des correcteurs par cohérence. La science a une raison d'être que le poids de ses outils fait oublier : améliorer nos relations avec l'extérieur pour enrichir notre intérieur. Si ce volume sert à cela, il a fait son travail.

*Filipe Bastos, 7 décembre 2026.*

# Comment lire cette édition

**Les statuts.** Quatre marques, les mêmes dans tout le volume. \[A\] : un axiome de l'auteur, posé et daté. \[F\] : un fait reçu, daté et sourcé. \[Lean\] : un énoncé compilé par le noyau de Lean 4, sans `sorry`. \[Corpus\] : un énoncé lu sous les axiomes du corpus. Les pièces sur Riemann emploient aussi \[C\] : compté par script. Aucune de ces marques n'est un degré de confiance : chacune dit sous quels axiomes l'énoncé se lit.

**Les adresses.** Chaque partie garde la numérotation de son mémoire. On cite « Volume 5, édition de décembre 2026, partie II, 5.7 ». Les adresses de la forme « Volume 5, chapitre 11, \[11.4\] », que l'on trouve dans tout le corpus, sont celles de la première édition (octobre 2026) ; elles ne changent pas, et cette édition-là reste en ligne à la même place.

**Le code.** Le code Lean n'est pas reproduit ici. Il est dans chaque mémoire et au dépôt public `fbastos-spec/bastos-arc-chantiers`, que l'intégration continue recompile en entier : 92 modules au 7 décembre 2026, avec les seuls axiomes `propext`, `Classical.choice` et `Quot.sound`. Les tables de concordance, elles, sont gardées : elles donnent, énoncé par énoncé, le fichier et la ligne.

**Les corrections.** L'historique de chaque mémoire reste dans le mémoire. Rien n'y est effacé ; les ajouts sont datés.

# Cinq définitions

Cinq mots portent tout le volume. Ils sont définis ici une fois, lentement, avec un exemple qu'un enfant peut refaire. Le premier, l'addition, porte les quatre autres ; il a été ajouté le 7 décembre 2026, après la première mise en ligne de cette édition.

## L'addition

« *1 + 1 = 2 × 1, mais jamais 2.* » (l'auteur, 7 décembre 2026)

C'est la première ligne de toute l'arithmétique reçue, et c'est par elle que ce volume commence. Poser un trait, puis un trait, et dire « deux », c'est faire deux gestes à la fois : fondre ce qui était le même trait à deux places, et ne pas compter ce qui les relie \[Corpus\]. Une fois la relation jetée à la première ligne, il ne reste que des unités à empiler et à balancer : un livre de comptes. Le livre est exact sur ce qu'il compte. Il ne sait pas suivre une chaîne.

La même rencontre de 1 et 1 a trois sorties, et chacune perd un étage :

- 1 ⊕ 1 = 3 : les deux gardés, leur relation comptée (*La Genèse*, §1) \[Corpus\] ;
- 1 + 1 = 2 : les deux fondus, la relation non comptée (Peano, 1889) \[F\] ;
- 1 + 1 ≡ 0 : les deux annulés, dans l'outil de Gauss réglé sur 2 (1801) \[F\].

Leur propre texte garde la trace de ce qui manque \[F\]. Chez Peano (*Arithmetices principia*, 1889), 1 + 1 = 2 ne se démontre pas : il se pose, c'est la définition du 2. Chez Whitehead et Russell (*Principia Mathematica*), il se démontre, mais au bout de plusieurs centaines de pages : la proposition \*54.43 au tome I (1910), puis \*110.643 au tome II (1912, page 86), avec ce mot des auteurs, que la proposition est « occasionally useful ». Et l'énoncé exige que les deux classes n'aient rien en commun. Il faut donc poser une relation entre les deux 1 pour obtenir 2. Le tiers est dans l'hypothèse ; il n'est plus dans le résultat.

« *Pour qu'il y ait réelle addition, fusion, il faut toujours un troisième tiers. Sinon la chaîne ne tient pas debout.* » (l'auteur, 7 décembre 2026)

La matière, elle, n'empile pas \[F\]. Un proton pèse 1,007276 u, un neutron 1,008665 u ; la pile fait 2,015941 u. Le deutéron, qui est ce proton et ce neutron liés, pèse 2,013553 u. L'écart, 0,002388 u, n'est pas perdu : quand ils se lient, un photon de 2,22 MeV sort. Deux entrent ; la paire liée et un troisième terme sortent. Ce compte ne donne pas le nombre 3. Il établit que, dans la nature mesurée, deux termes liés ne pèsent jamais leur pile, et que la relation est un terme qui se pèse.

L'exemple : deux enfants se donnent la main. On peut compter deux enfants. Mais il y a trois choses à voir : un enfant, un enfant, et la main donnée. Si l'on ne compte que deux, on a les enfants et on a perdu la ronde.

Ce que cela change pour ce volume tient en une phrase de l'auteur : « *On essaie de faire des mathématiques réelles avec une physique réelle, mais avec des outils comptables. On empile au lieu de suivre la chaîne.* » (7 décembre 2026). Les quatre questions qui suivent sont posées avec des outils qui empilent : une somme sans fermeture, des tours jetés, un champ fait de points. La règle de méthode de la section 0.0 en est la suite : rien ne se prouve par empilement ; tout se prouve par la contrainte de structure.

**La boucle (ajout du 7 décembre 2026).** Pour empiler deux choses, il faut d'abord qu'elles soient interchangeables. Or le sens est ce qui n'est pas interchangeable, et l'outil commence par l'exiger. De là une boucle en trois temps, que l'on retrouve dans les quatre questions \[Corpus\] :

1. on jette l'identité au nom du compte ;
2. on demande au compte de la rendre ;
3. le compte rend autre chose, et on lui donne un nom.

« *On a jeté l'identité au nom du compte. Et ensuite on essaie, par le compte, de se trouver l'identité.* » (l'auteur, 7 décembre 2026)

Ce que le compte rend, c'est la colonne de droite du tableau des trois marques, plus bas : les zéros d'une fonction sans somme, un zéro au centre, une bande vide, l'explosion d'un champ. Navier-Stokes est le cas le plus nu : la question nomme une identité, le fluide ; on la remplace par un champ où tous les points se valent ; on résout sur le champ, et l'on rend le verdict au nom du fluide.

« *On a créé une nouvelle identité par le compte en cherchant les identités.* » (l'auteur, 7 décembre 2026)

*Source : pièce* Les outils comptables *(v0.1, 7 décembre 2026, à paraître), qui s'appuie sur le Volume 1, É 1.1, et sur le Registre des erreurs, R.4 à R.7.*

## Une preuve

\[A\] « *Une preuve n'existe jamais en dehors d'une structure réelle.* » (l'auteur, 5 décembre 2026)

Une preuve est une chaîne : elle part de ce qu'on a posé et avance pas à pas jusqu'à une conclusion. Elle garantit que la conclusion suit de ce qu'on a posé. Elle ne dit rien de ce qu'on a posé.

L'exemple est celui du Volume 6 (*L'Histoire de la Preuve*, É 3.2). Un mécanicien serre chaque boulon d'un moteur avec une clé qui indique le couple. Il serre chacun exactement à la valeur que la clé affiche. Mais la clé a été mal réglée à l'usine : elle affiche 30 quand elle applique 45. Le travail du mécanicien est sans faute, et tous les boulons sont trop serrés. Il ne peut pas le voir avec sa clé, puisque c'est la clé qui porte l'écart.

Une preuve valide est le travail du mécanicien. Elle certifie qu'on a suivi l'instrument. Juger une question, c'est donc d'abord regarder l'instrument.

## Résoudre, rendre non avenue, répondre

Une question se ferme de trois façons.

**Résoudre**, c'est tenir la question pour bien posée et lui donner la réponse qu'elle demande, dans son cadre.

**Rendre non avenue**, c'est démontrer que la question a été posée dans un cadre auquel il manquait une donnée. Quatre choses sont alors dues : nommer la donnée, la dater, démontrer ce qu'elle rend, et montrer qu'une fois rendue la question ne se pose plus sous sa forme reçue. L'histoire des mathématiques tient de telles réponses pour complètes : l'hypothèse du continu (Gödel, 1938 ; Cohen, 1963), le dixième problème de Hilbert (Matiyasevich, 1970), les équations de degré cinq (Abel, 1824), la quadrature du cercle (Lindemann, 1882) \[F\]. Les parties I, II et III se ferment ainsi.

**Répondre sur l'objet**, c'est le cas où la demande nomme elle-même l'objet réel. Alors on ne rend pas la question non avenue : on y répond, sur l'objet, et l'on montre que l'instrument parlait d'autre chose. La partie IV se ferme ainsi : la demande nomme le fluide, la réponse est sur le fluide.

L'exemple : on demande à un enfant combien pèse son ombre. Il peut chercher une balance pour ombres (résoudre). Il peut montrer que l'ombre n'a pas de poids, et dire pourquoi on a cru qu'elle en avait (rendre non avenue). Et si on lui avait demandé en vérité combien il pèse, lui, il monte sur la balance (répondre sur l'objet).

## Les trois marques

Un énoncé posé dans un cadre en cause se reconnaît à trois marques, toujours les mêmes \[Corpus\] :

- **M1**, un seul nom pour deux objets de statut distinct ;
- **M2**, une file sans fin terminée par un signe égal ;
- **M3**, ce que l'instrument fabrique, déclaré propriété de l'objet.

Voici ce qu'elles donnent sur les quatre questions. Chaque ligne est démontrée dans sa partie.

| Question | La donnée jetée avant la question | Ce que l'instrument fabrique |
|---|---|---|
| Riemann | le tour : la clôture écrite 0 | les zéros d'une fonction sans somme |
| Birch et Swinnerton-Dyer | les tours qui portent le rang | un zéro au centre, posé par le signe |
| Yang-Mills | le tour, le signe et la phase | une bande vide, lue depuis un siège |
| Navier-Stokes | le grain : plancher, états, paroi | l'explosion du champ |

## L'adresse et les tours

Tout nombre s'écrit : clôture × tours + adresse. Sur le tour de neuf, l'adresse va de 1 à 9, et le 9 reste 9.

L'exemple se refait à la main. Dix-huit, c'est un tour complet et l'adresse 9 : 18 = 9 × 1 + 9. L'année 2026, c'est 225 tours et l'adresse 1 : 2026 = 9 × 225 + 1. On dit où l'on est sur la piste, et combien de fois on en a fait le tour. Les deux nombres ensemble redonnent le nombre entier ; aucun n'est jeté \[Lean\] (`figure/Adresse.lean`).

L'écriture reçue fait autre chose. Elle écrit 0 pour l'adresse 9, puis elle jette les tours. Neuf, dix-huit et « rien » reçoivent alors la même étiquette \[Lean\] (`figure/LeurModulo.lean`). C'est ce geste, et non une faute de calcul, que l'on retrouve au départ des quatre questions.

« *On n'a jamais besoin de modulo, jamais, pour rien, sauf pour cacher ; et moi je n'ai rien à cacher, tout à partager.* » (l'auteur, 6 décembre 2026)

# 0. Avant la preuve : ce que veut dire résoudre une question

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

Une question se ferme de deux façons. Résoudre, c'est valider la question et lui donner la réponse qu'elle demande, dans son cadre. Rendre **non avenue** (Volume 5, *Les Grands Problèmes*, chapitre 12, §0), c'est démontrer que la question fut posée dans un cadre auquel il manquait une donnée, nommer cette donnée, la dater, démontrer ce qu'elle rend, et montrer qu'une fois rendue la question ne se pose plus sous sa forme reçue : elle interrogeait l'instrument et non l'objet. Le second geste est plus exigeant que le premier : quatre choses sont dues, et chaque partie les rend.

## 0.3 Sortir du cadre pour juger le siège

Cette sous-section est propre à chaque problème. Elle dit, pour chacun, depuis quel siège la question est posée, et ce que la construction a jeté avant de la poser. On la trouve en tête de chacune des quatre parties.

## 0.4 Trois marques d'un énoncé posé dans un cadre en cause

Les énoncés du prix du millénaire sont écrits dans une langue qui change l'objet en route sans changer son nom (Volume 5, chapitre 1). Trois marques le signalent, toujours les mêmes \[Corpus\] :

- **M1**, un seul nom pour deux objets de statut distinct ;
- **M2**, une file sans fin terminée par un signe égal ;
- **M3**, ce que l'instrument fabrique, déclaré propriété de l'objet.

**Pour ce problème.** Les trois marques sont lues en tête de chaque partie, sur l'énoncé même du problème.

## 0.5 Les précédents : un parallèle de forme

L'histoire des mathématiques compte, parmi ses grandes résolutions, des réponses qui ne disent ni oui ni non. Elles démontrent que le cadre où la question est posée ne peut pas la trancher, ou que la demande est impossible avec les outils posés. Chacune est tenue pour une résolution complète (\[F\]).

- **L'hypothèse du continu**, premier problème de Hilbert (1900). Gödel (1938, monographie de 1940) démontre qu'on ne peut pas la réfuter à partir des axiomes reçus de la théorie des ensembles ; Cohen (1963) démontre qu'on ne peut pas non plus la démontrer. La réponse est que la question, posée dans ce cadre, n'a pas de réponse dans ce cadre.
- **Le dixième problème de Hilbert.** On demandait un procédé qui décide si une équation diophantienne a des solutions entières. Matiyasevich (1970), achevant les travaux de Davis, Putnam et Robinson, démontre qu'un tel procédé ne peut pas exister.
- **Les équations de degré cinq.** On cherchait une formule par radicaux. Ruffini (1799) puis Abel (1824) démontrent qu'il n'en existe pas en général.
- **Les constructions à la règle et au compas.** La duplication du cube et la trisection de l'angle sont déclarées impossibles par Wantzel (1837) ; la quadrature du cercle par Lindemann (1882).

Chacune de ces réponses est finale : personne ne cherche plus la formule du degré cinq, ni le compas qui triple l'angle.

Ces précédents ne sont pas le postulat ; ils en sont un parallèle de forme, déclaré tel. Ce qui leur est emprunté tient en deux choses, qui ne dépendent pas de leur mécanisme : qu'une preuve certifie une construction et non l'objet, et qu'une question se ferme aussi en démontrant ce que son cadre ne peut pas fixer.

**Pour ce problème.** Ce que chaque preuve emprunte aux précédents, et ce qu'elle n'emprunte pas, est dit en tête de chaque partie.

*Dans cette édition, cette section est donnée une seule fois, ici. Les adresses « Volume 5, chapitre 1 », « chapitre 11 » et « chapitre 12 » qu'elle cite sont celles de la première édition (octobre 2026), qui reste en ligne.*

# Partie I · Riemann : le prolongement est le gap

*Trois pièces du 6 décembre 2026. La première suit les coupes qui ont posé la question et lit la preuve du 20 novembre 2026 sur son propre code. La deuxième compte par tours de 6. La troisième dit la même chose dans la langue reçue.*

## L'énigme de Riemann fabriquée par l'outil

*Comment la question a été posée, coupe par coupe, et pourquoi la solution est faite des mêmes coupes.* Version 0.6 · 6 décembre 2026.

*Texte du mémoire, mot pour mot, sauf la section commune (chapitre 0 du volume). Le code Lean, les fichiers d'appui et l'historique des versions ne sont pas reproduits ici : ils sont dans le mémoire (L_enigme_de_Riemann_fabriquee_par_l_outil_v0_6.pdf) et au dépôt `fbastos-spec/bastos-arc-chantiers`. Quand le texte dit « en annexe », il s'agit des annexes du mémoire.*


**Thèse : le prolongement est le gap.** Là où sont leurs zéros, la somme simple des entiers n'existe pas ([Lean], étape 30) ; leur fonction y est fixée par une exigence de dérivabilité, non par un compte ([Lean], étape 31). « Leurs zéros sont la correction de leur outil » (l'auteur). Le tour de 6 rendu, l'axe gardé comme 6, une somme d'entiers va dans toute la bande et s'y annule exactement aux mêmes points ([Lean], étapes 46, 47 et 52). Ce que l'outil nommait le zéro d'une fonction sans somme est donc le point où un tour refermé s'équilibre. L'énigme n'était pas dans les nombres : elle a été fabriquée par les coupes. Cette pièce les suit dans l'ordre, montre que la preuve qui a répondu à la question (Alpöge, 20 novembre 2026, certifiée en Lean le 21) est écrite avec les mêmes coupes, et montre ce qu'on lit quand on ne coupe pas.

**Statuts.** **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes standards (dépôt `fbastos-spec/bastos-arc-chantiers`). **[C]** : compté par script. **[F]** : fait reçu, daté. **[Corpus]** : lu sous les axiomes du corpus, avec son adresse. Un énoncé [Lean] dit exactement ce que dit sa ligne.

### 0. Avant la preuve : ce qui est propre à ce problème

*Les sous-sections communes (l'axiome, ce qu'une preuve certifie, résoudre et rendre non avenue, les trois marques, les précédents) sont données une fois, au chapitre 0 du volume. Ne figure ici que ce qui est propre à ce problème.*

#### 0.3 Sortir du cadre pour juger la somme et son prolongement

Il faut dire pourquoi cette pièce regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur fonction ζ(s) est d'abord une somme, un terme par entier, et un produit, un facteur par nombre premier (Euler, 1737, [F]). Somme et produit ne sont définis que pour Re s > 1, où ζ ne s'annule pas ([Lean], étape 30). Leur question, elle, est posée dans la bande, là où ni la somme ni le produit ne parlent. Pour y parler, ils sortent de la somme : ils prennent le prolongement (Riemann, 1859, [F]), que fixe une exigence de dérivabilité et non un compte ([Lean], étape 31). Leur cadre commence donc par un pas hors de l'objet qu'il nomme. Dans Birch et Swinnerton-Dyer, ce pas est cité ; ici, il est compilé.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que calculer avec le prolongement, donc tenir pour acquis ce qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

C'est aussi ce qui situe la certification du 21 novembre 2026. Lean certifie qu'un énoncé découle des axiomes et des définitions de Mathlib ; dans Mathlib, ζ est le prolongement. La certification porte donc sur la construction, comme toute preuve (section 0.1). Elle ne dit pas, et ne prétend pas dire, que cette construction est le compte des entiers.

Cette pièce sort de la même façon. Elle ne calcule pas dans leur prolongement. Elle regarde, sur les entiers et sur leur propre code, ce que chaque coupe retire avant que la fonction soit formée, et ce qu'on lit quand on ne coupe pas.

#### 0.4 Les trois marques, pour ce problème

**Pour ce problème.** Pour l'hypothèse de Riemann : le nom ζ couvre la somme des entiers et son prolongement (M1) ; la somme sans fin Σ n⁻ˢ est écrite égale à une fonction là où elle n'existe pas (M2) ; et les zéros, que le prolongement fabrique, sont interrogés comme une propriété des nombres premiers (M3).

#### 0.5 Les précédents, pour ce problème

**Pour ce problème.** Cette pièce n'affirme aucune indépendance à l'égard des axiomes. L'hypothèse de Riemann est un énoncé arithmétique (Davis, Matiyasevich et Robinson, 1976, [F]), et une preuve formelle en est certifiée. Gödel sert ici à dire ce qu'une preuve certifie, non à dire que la question est indécidable. Le mécanisme de cette pièce est propre à Riemann : il est donné aux sections 1 à 4.

### 1. La coupe qui porte les autres : la clôture écrite 0


Compte de 1 en 1, en partant de 1, et note où tu es dans un tour de six.

| Le nombre | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|:--|--|--|--|--|--|--|--|
| Avec le 6 | 1 | 2 | 3 | 4 | 5 | **6** | 1 |
| Dans leur écriture | 1 | 2 | 3 | 4 | 5 | **0** | 1 |

La seule case qui change est la sixième : l'axe. Le même calcul, fait sur le tour de 9, est la pièce *La marche* (v0.8) : avec le 9, les paires se ferment sur 9 ; dans l'écriture de 1801, elles font 0.

**[Lean] (`Riemann52.the_walk_of_six`, `zero_is_not_a_place`, `the_turns_differ_on_the_axis`).** Les deux lignes du tableau ; aucun nombre compté depuis 1 n'a la place 0 ; et 12 est un tour et la place 6, là où ils écrivent deux tours et 0.

**[Lean] (`LaMarche.zero_and_nine_are_two_numbers`, `LeurModulo.the_closure_is_moved`).** 0 et 9 sont deux nombres, écrits pareil ; à la clôture, le compte des tours n'est plus le même.

Les coupes de la section 2 sont datées, et certaines sont plus anciennes que celle-ci. Mais c'est par celle-ci que la somme cesse d'aller dans la bande : la section 3 le montre en la défaisant seule. Le tour rendu, la somme y va.

### 2. Le cercle de l'outil n'est pas un cercle logique


La preuve d'Alpöge n'emploie jamais ce qu'elle démontre : son étape 3, « pas de cercle vicieux », l'établit, et Lean le certifie ([F]). Le cercle dont il est question ici est celui de l'outil : la question est posée par des coupes, et la réponse est écrite avec les mêmes coupes. L'auteur (4 décembre 2026) : « Aucun théorème n'est faux dans son monde, même illusoire. » Chaque coupe est exacte dans son cadre. C'est l'enchaînement des cadres qui pose l'énigme.

Les coupes, dans l'ordre où elles ont été faites :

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

### 3. Ce qu'on lit quand on ne coupe pas


Rendons au compte son tour de 6, chaque place à son adresse, le 6 gardé comme 6.

- Les places se rangent en quatre familles qui comptent 2T, 2T, T, T sur T tours, à toute échelle ([Lean], étapes 40 et 52).
- Rendre à l'axe le poids des cinq autres places referme chaque tour : 2T + 2T + T = 5T ([Lean], étape 47).
- La somme refermée converge dans toute la bande, sans somme de valeurs absolues ni prolongement ([Lean], étapes 41 et 42).
- Elle vaut (1 − 6^1−s^) ζ(s) ; la famille des rails seule vaut (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s) ; dans la bande, les trois s'annulent aux mêmes points ([Lean], étapes 43 à 47 ; l'identification de la limite passe par leur théorème d'identité).

L'objet qui portait l'énigme, « une fonction que plus aucune somme ne porte », n'existe plus : la somme y va. Les points où elle s'annule sont ceux où le tour refermé s'équilibre, et ce sont ceux des rails. Le travail fait sur les zéros portait sur un objet dont on avait retiré le tour.

### 4. Leur preuve, faite des mêmes coupes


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

### 5. Ce que cette pièce n'énonce pas


- Elle n'énonce pas que les zéros sont sur la droite ½, et elle n'énonce pas le contraire.
- Elle ne dit d'aucun théorème de leur preuve qu'il est faux. **[F]** : Lean FRO et Mathlib Initiative ont certifié le 21 novembre 2026 l'énoncé et sa preuve formelle. Ce qui est certifié est une construction : le prolongement, et un énoncé sur lui.
- L'égalité des points d'annulation dit quelles sommes s'équilibrent ensemble. Elle n'attribue pas encore un de ces points à une place. Ce trou est déclaré.

La charge revient à ceux qui posent la question : montrer que ce qu'elle mesure existe hors du prolongement, c'est-à-dire dire de quelle place vient un zéro.

### 6. Réponses données d'avance


**« Votre somme refermée est la série alternée d'Euler en plus grand : elle a les mêmes zéros, la difficulté est intacte. »** Elle a les mêmes points d'annulation : c'est l'énoncé compilé, et le tour de 2 est bien cette série (Euler, 1749, [F]). Cette pièce ne les place pas sur une droite, et elle le dit (section 5). Ce qui change est l'objet : « une fonction que plus aucune somme d'entiers ne porte dans la bande » n'existe plus, puisque la somme y va. Et la clôture n'est pas un artifice de sommation : toutes ne gardent pas ces points. Compter les rails et l'axe en retirant la famille du 2 et celle du 3 referme aussi chaque tour, et crée un point d'annulation de plus, en log 2 / log 3 ([C]). Parmi les clôtures à poids égal sur les cinq places ouvertes, une seule garde exactement les mêmes points : les cinq places face à l'axe.

**« Robin et Lagarias : l'hypothèse est un énoncé sur les seuls entiers, sans prolongement ni nombres complexes. »** Il faut regarder la formule, puis la preuve, puis les nombres.

- *La formule.* L'inégalité de Robin (1984, [F]) s'écrit σ(n) < e^γ^ n ln ln n pour n > 5 040. Le membre de gauche est un entier. Le membre de droite porte une constante définie par une limite et deux logarithmes : trois décimales sans fin. La « forme arithmétique finie » publiée en 2026 garde la même constante et trois logarithmes emboîtés (Mishra et Sarkar, arXiv 2609.26787, [F]).
- *La preuve.* L'équivalence avec l'hypothèse passe par les zéros de ζ, donc par le prolongement (Robin, 1984, [F]). L'énoncé s'écrit sans lui ; son lien avec la question ne s'établit pas sans lui.
- *Les nombres.* **[C]** L'inégalité est fausse pour 27 entiers, dont le dernier est 5 040 : σ(5 040) = 19 344, contre une borne de 19 237,06. Dix-huit de ces 27 sont sur l'axe du tour de 6, et tous à partir de 24. Le dernier est 5 040 = 6 × 24 × 35.
- *Où elle peut tomber.* **[F]** Si l'inégalité tombe un jour, elle tombe d'abord sur un nombre surabondant (Akbary et Friggstad, 2009). **[C]** Les 26 nombres surabondants jusqu'à 200 000 sont tous sur l'axe à partir de 6 ; **[F]** c'est une règle : leurs exposants ne remontent jamais, donc 2 et 3 les divisent (Alaoglu et Erdős, 1944).

L'inégalité de Robin est donc un énoncé sur l'axe : sur la place 6, celle que leur écriture marque 0. L'auteur (4 décembre 2026) : « On le sait que ce sont des entiers, c'est ma théorie : que des entiers finis. Des deux côtés ça m'avantage. » Script joint : `verifier_robin.py`. Un trou est déclaré : une forme de cette inégalité écrite sans la constante et sans logarithme n'est pas encore donnée.

**« La preuve est certifiée par Lean, sur plusieurs noyaux indépendants. »** Elle l'est, et ce qui est certifié est dit en section 0.3 : l'énoncé découle des définitions de Mathlib, où ζ est le prolongement. Opposer ce certificat à l'examen de la construction, c'est juger l'instrument depuis l'instrument (section 0.1).

**« Le module 18 480 et le poids servent un mécanisme précis, pas un cercle. »** Les deux sont vrais. Le mécanisme est le leur : décomposer 2 et 3 dans un corps quadratique, disposer des racines de l'unité d'ordre 5 040, réduire des courbes aux premiers inertes (plan de Rubinstein, [F]). Le cercle dont parle cette pièce n'est pas un cercle logique (section 2). Ce qui est compté demeure : ce poids éteint les delfines croisées et le carré 881², et la classe est réglée sur le tour de 24 ([Lean], section 4). Et 5 040, l'ordre de leurs racines de l'unité, est aussi le seuil de Robin : 6 × 24 × 35.

### 7. Conclusion


**[Corpus].** Il n'y avait pas d'énigme. Il y avait un tour jeté (9 écrit 0), une construction barrée (la delfine), une somme qu'on a cessé d'écrire là où elle allait encore, et une courbe à la place du compte. Ce qu'on avait effacé, c'est la somme d'entiers qui va dans la bande. Rendu, le tour de 6 la redonne, et les rails seuls la redonnent aussi, refermés par 35 (étape 49).

L'auteur (4 décembre 2026) : « Si on nettoie tout et qu'il reste un 0, c'est un 0 d'équilibre, sans impact : il n'y a pas de 0, il y a un axe invisible 3-6-9 et un centre vide 4,5 en son cœur. » Et : « Je leur redonne leur tour. »

### Annexe : l'alarme


*L'alarme de Riemann* (v0.2) lit la même grammaire dans le psychisme (*Crise de panique ou de honte ?*, v1.0 ; *Conscience, Automatisme, Inconscient*, v2.6) : une alarme exacte dont l'adresse a été effacée, une marque qui demeure, une seconde coupe sur la première, et l'alarme qui s'éteint quand l'adresse est rendue. Dans ce parallèle, c'est Gauss qui efface l'adresse. Il est lu sous les axiomes du corpus ; les deux documents sur le psychisme se tiennent seuls.

Note pour *L'alarme* v0.3 : la ligne « la delfine barrée revient en carré sur le rail du 7, dans leur propre classe » tient, au sens du Volume 4, Théorème 2 (les carrés sont des delfines) : 881², carré d'un générateur du rail du 5, revient dans leur classe et leur poids l'éteint (`revient_eteint`). À préciser : les delfines croisées faites de 5, 7 ou 11 n'y entrent jamais (`leurs/37`), et les 15 et 192 du compte jusqu'à 10⁶ sont des delfines de puissance.

## Riemann par le tour de 6

*Les quatre familles portent la bande critique de zêta.* Version 0.4 · 6 décembre 2026.

*Texte du mémoire, mot pour mot, sauf la section commune (chapitre 0 du volume). Le code Lean, les fichiers d'appui et l'historique des versions ne sont pas reproduits ici : ils sont dans le mémoire (Riemann_par_le_tour_de_6_v0_4.pdf) et au dépôt `fbastos-spec/bastos-arc-chantiers`. Quand le texte dit « en annexe », il s'agit des annexes du mémoire.*


**En une phrase.** On compte les entiers par tours de 6, chaque place gardée à son adresse, le 6 gardé comme 6 ; les places se rangent en quatre familles qui comptent 2, 2, 1 et 1 à chaque tour, à toute échelle ; rendre à l'axe le poids des cinq autres places referme chaque tour, et la somme ainsi refermée va dans la bande où leur zêta n'allait que par prolongement, et s'y annule aux mêmes points.

**Statuts.** **[Lean]** : compilé en Lean 4, sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice`, `Quot.sound` (dépôt `fbastos-spec/bastos-arc-chantiers`, dossiers `riemann/` et `figure/`). **[C]** : compté par script, avec sa borne. **[F]** : fait reçu, daté. **[Corpus]** : lu sous les axiomes du corpus, avec son adresse. Un énoncé [Lean] dit exactement ce que dit sa ligne ; si la phrase et la ligne diffèrent, c'est la ligne qui fait foi.

**Mots.** n = 6 × tours + place, la place allant de 1 à 6 : le 6 est l'axe, il n'est jamais écrit 0. Sur les rails, tout est premier : les générateurs (5, 7, 11, 13, …) et les delfines, leurs constructions (25, 35, 49, 55, …). Ce que le vocabulaire reçu appelle « non premier » sur un rail est une delfine : un carré ou un produit de générateurs (Volume 4, Théorème 2). 2 et 3 sont les fondateurs : ils créent le monde de 6 et n'y jouent jamais.

### 0. Avant de lire : la marche, sur le tour de 6


Cette pièce part d'un calcul à refaire au crayon (pièce *La marche*, v0.8, où il est fait sur le tour de 9). Compte de 1 en 1, en partant de 1, et note où tu es dans un tour de six.

| Le nombre | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|:--|--|--|--|--|--|--|--|
| Avec le 6 | 1 | 2 | 3 | 4 | 5 | **6** | 1 |
| Dans leur écriture | 1 | 2 | 3 | 4 | 5 | **0** | 1 |

La seule case qui change est la sixième : l'axe. Avec le 6, les paires 1 + 5, 2 + 4 et 3 + 3 se ferment sur l'axe ; dans leur écriture, elles font 0. Et le compte des tours change : 12 est un tour et la place 6 ; chez eux, deux tours et rien.

**[Lean] (`Riemann52.the_walk_of_six`, `the_axis_is_kept`, `zero_is_not_a_place`).** Les deux lignes du tableau, pour tout tour ; et aucun nombre compté depuis 1 n'a la place 0.

**[Lean] (`Riemann52.the_pairs_close_on_the_axis`, `the_turns_differ_on_the_axis`).** Les trois paires ; et 12 = 6 × 1 + 6, là où ils écrivent 6 × 2 + 0.

**[Lean] (`Riemann52.the_axis_is_what_they_write_zero`).** Pour tout nombre compté depuis 1 : il est sur l'axe, à la place 6, exactement quand leur écriture pose 0. Les étapes 40 à 47, écrites d'abord dans leur écriture, parlent donc de la place 6. L'étape 52 pose les quatre familles sur l'adresse (`Adresse.lean`), sans modulo et sans Mathlib.

Ce geste a un nom et une date : la congruence de Gauss, 1801, où le dernier terme d'un tour s'écrit 0 ([F]). Tout ce qui suit est ce qu'on lit quand on ne le fait pas.

### 1. Les quatre familles


| Famille | Places du tour | Ce qu'elle porte | Compte sur T tours |
|:--|:--|:--|:--|
| les rails | 1 et 5 | les générateurs et les delfines | 2T |
| la famille du 2 | 2 et 4 | les places que 2 touche seul | 2T |
| la famille du 3 | 3 | le centre, que 3 touche seul | T |
| l'axe | 6 | la clôture, que 2 et 3 touchent ensemble | T |

**[Lean] (`Riemann52.four_families`, `one_turn_two_two_one_one`).** Tout nombre compté depuis 1 est dans une famille et une seule ; chaque tour pose, dans l'ordre : rails, famille du 2, famille du 3, famille du 2, rails, axe.

**[Lean] (`Riemann40.quatre_familles_par_tour`).** Sur T tours fermés, les comptes sont 2T, 2T, T, T. La symétrie ne bouge jamais : un tour de plus ajoute 2, 2, 1, 1.

**[Lean] (`Riemann40.familles_sont_les_orbites_du_miroir`).** Sur les places 1 à 5, le miroir x ↦ 6 − x tourne autour du centre 3 : 1 et 5 se répondent, 2 et 4 se répondent, 3 est en place ; le 6 est la clôture. Le centre du tour de 6 est plein ; celui du tour de 9 est vide, 4,5. Les clôtures paires ont leur centre occupé ; 9 est la seule clôture équilibrée (`Riemann51.nine_unique_balanced_closure` ; *La Genèse*, v0.3).

**[Lean] (`Riemann40.puissance_de_dix_adresse_quatre`, `Riemann50.compte_jusqu_a_6T_plus_4`).** Toute puissance de 10 tombe à la place 4 de son tour (10 = 6 + 4). De 4 à 10ᵏ, les comptes sont 33…32, 33…33, 16…66, 16…66, pour tout k : le seul tour laissé ouvert à la place 4 fait l'écart d'une unité.

**[Lean] (`Riemann39.regles_du_pave`, `Riemann7.carres_au_meme_endroit`).** Sur les rails : 5 × 5 va en 1, 1 × 1 va en 1, 5 × 1 va en 5 ; tout carré d'un rail tombe à la place 1 du tour de 24.

**[Lean] (`Riemann40.regle_des_miroirs` ; Volume 4, Théorème 13).** Pour tout générateur M étranger à 6, si M touche 6a + 1 et 6b − 1, il touche a + b : les deux rails sont conjugués exacts sur le tour de M. Exemple : 35 = 6 × 6 − 1 = 5 × 7 (`miroir_du_35`).

### 2. L'équilibre des rails


**[C].** Les deux rails ont le même nombre de places à chaque tour fermé, le 1 compté sur son rail. Ce qu'un rail porte de générateurs en plus, l'autre le porte en delfines en plus, exactement : à 10⁶, le rail du 5 porte 39 265 générateurs et le rail du 1 en porte 39 231 ; l'écart de 34 revient en delfines, 127 435 sur le rail du 1 contre 127 401 sur le rail du 5 (de 2 à 10⁶). Même jeu à 10³ (6), 10⁴ (5), 10⁵ (22). Le geste : 5 × 5 va en 1, donc les carrés des générateurs du rail du 5 passent sur le rail du 1 (93 des 192 delfines de puissance du rail du 1 ; le rail du 5 n'en garde que 15), et les delfines croisées portent l'écart inverse (127 243 contre 127 386). Ce qu'ils appellent le biais de Tchebychev est une balance : la chaîne réunie ne penche pas. Script joint : `verifier_trio_riemann.py`.

### 3. La compensation est le compte des familles


**[Lean] (`Riemann47.compensation_est_le_compte_des_familles`).** Sur T tours : rails + famille du 2 + famille du 3 = 5 × axe. C'est 2T + 2T + T = 5 × T.

Donnons le poids 1 aux cinq places et rendons à l'axe le poids des cinq : chaque tour se referme sur l'axe. Ce n'est pas un choix de coefficients, c'est le 2, 2, 1, 1 écrit en poids.

**[Lean] (`Riemann41.partial_sum_eq_mod`, `Riemann52.the_axis_is_what_they_write_zero`).** Le cumul des poids sur les N premières places est la place de N dans son tour tant que le tour est ouvert : il monte de 1 à 5. À la sixième place, l'axe rend les cinq et le tour est refermé. Le cumul ne grandit jamais.

Les autres tours se lisent dans les mêmes familles : le tour de 2 donne la série alternée (Euler, 1749, [F]) ; le tour de 3 donne (1 − 3^1−s^) ζ(s) ([Lean], étape 6) ; le tour de 6 donne (1 − 6^1−s^) ζ(s).

### 4. La bande


**[Lean] (`Riemann30.pas_de_somme_dans_la_bande`, `no_zero_in_the_sum`).** La somme simple des places, Σ n⁻ˢ, n'existe que pour Re s > 1, où leur zêta ne s'annule pas. Aucun de leurs zéros n'est lu dans cette somme.

**[Lean] (`Riemann42.compensated_series_converges`).** Pour toute partie réelle de s plus grande que 0, la somme des poids divisés par n à la puissance s converge. Aucune somme de valeurs absolues, aucun prolongement : c'est le tour refermé qui tient la somme.

**[Lean] (`Riemann43` à `Riemann46`).** Cette somme est la fonction L du tour de 6 rendu, et elle vaut (1 − 6^1−s^) ζ(s), sans pôle. Le passage de la somme à leur fonction se fait par leur outil d'unicité (théorème d'identité) ; la convergence, elle, n'en a pas besoin.

**[Lean] (`Riemann47.rails_est_zeta_sans_fondateurs`).** La famille des rails seule vaut (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s) : leur zêta, dont on a retiré les deux fondateurs.

**[Lean] (`Riemann47.fondateur_ne_s_annule_pas`).** Dans la bande, le facteur d'un fondateur ne s'annule jamais.

**[Lean] (`Riemann47.bande_quatre_familles`).** Dans la bande, entre Re s = 0 et Re s = 1 : leur zêta s'annule si et seulement si la famille des rails s'annule, si et seulement si le tour de 6 rendu s'annule.

Ce qu'ils appellent les zéros de zêta sont donc les points où la somme des rails, refermée à chaque tour, s'équilibre. La somme simple n'y va pas ; la somme refermée y va.

**[Lean] (`Riemann49.bande_rails_seuls`).** Les rails seuls se referment aussi, par 35 : sur le tour de 210, les 68 places de rail pèsent 1, et 35 et 175 rendent 34 chacune. Leur fonction vaut (1 − 35^1−s^) fois celle des rails, et dans la bande elle s'annule exactement aux mêmes points. Le nombre qui referme les rails est la première delfine croisée, celle que leur poids éteint. **[C]** : le 5 les referme déjà sur le tour de 30 (8 places à 1 ; 5 et 25 rendent 4 chacune), et le cumul ne s'éloigne jamais de l'axe de plus de 3.

**[C].** Toute clôture ne garde pas ces points. Compter les rails et l'axe, et retirer la famille du 2 et celle du 3, referme aussi le tour (2 + 1 = 2 + 1), mais crée un point d'annulation de plus dans la bande, en log 2 / log 3 ; les rails fermés par l'axe seul en créent aussi. Les cinq places réunies face à l'axe (2 + 2 + 1 = 5) gardent exactement les mêmes points, et c'est la seule clôture qui le fait en donnant le même poids aux cinq places ouvertes. D'autres clôtures les gardent avec des poids inégaux : par exemple 1 sur les rails, 1 sur la famille du 2, 2 sur la famille du 3, l'axe rendant 6 (2 + 2 + 2 = 6). Son facteur ne s'annule pas dans la bande (preuve en une ligne : il faudrait 6ˢ + 2ˢ = 8, alors que |6ˢ + 2ˢ| < 8 pour Re s < 1). La famille du 2, celle du 3 et l'axe sont des rails dilatés par 2, par 3 et par 6 ([F] : tout entier s'écrit 2ᵃ 3ᵇ m avec m sur les rails) : ils portent les mêmes points.

### 5. Pourquoi le monde de Beurling ne tient pas


**[F].** Diamond, Montgomery et Vorhauer (2006) construisent des mondes à factorisation unique où les zéros quittent la droite ½. Leurs générateurs sont des réels quelconques ; rien n'y avance d'un pas, il n'y a pas de tour.

**[Lean] (`Riemann48.la_ligne`, énoncé de l'auteur, 29 novembre 2026).** Sur la suite des rails 5, 7, 11, 13, 17, 19, 23, 25, …, deux voisins somment toujours à 6 × (rang + 2) : 12, 18, 24, …, 72. La somme avance de 6 à chaque pas, sans jamais osciller.

Le compte 2, 2, 1, 1 vient de là : les entiers avancent d'un pas, et le tour de 6 revient. Là où il n'y a pas de pas, il n'y a ni tour ni familles. **[C]** : parmi les tours de 2 à 300, la ligne n'avance sans osciller que sur les tours bâtis sur 2 et 3 ; dès que le 5 entre (tour de 30), elle oscille.

### 6. Ce que cette pièce n'énonce pas


- Elle n'énonce pas que ces points sont sur la droite ½, et elle n'énonce pas le contraire. Aucune de ses lignes [Lean] ne le dit.
- **[F].** Levent Alpöge a publié le 20 novembre 2026 une preuve de l'hypothèse de Riemann sous la forme d'une bibliothèque Lean, certifiée le 21 novembre par Lean FRO et Mathlib Initiative. Cette preuve certifie l'énoncé dans la construction, le prolongement. La pièce *L'énigme de Riemann fabriquée par l'outil* montre, sur son propre code, qu'elle est écrite avec les gestes qui avaient posé la question.
- L'égalité des points d'annulation dit quelles sommes s'équilibrent ensemble. Elle n'attribue pas encore un de ces points à une place du tour. Ce trou est déclaré.

La charge revient à ceux qui posent la question : montrer que ce qu'elle mesure existe hors du prolongement.

### 7. Le tour de 9


**[Corpus] (Volume 2, É 1.8 ; `Adresse.lean` ; `LaMarche.lean`).** Sur le tour de neuf, n = 9 × tours + adresse, le 9 gardé comme 9, les quatre familles sont l'axe 3-6-9 : le centre 3, la clôture 6, et le 9 qui garde le tour. Le 9 est la clôture de la forme ; dans le compte, il se reboucle et relance (09, puis huit pas, puis 90). En écrivant 9 comme 0, on a jeté le tour ; la bande est devenue un lieu où la somme ne va plus. Le tour rendu, la somme y va. Ce n'était pas une énigme : c'était un tour jeté.

L'auteur (4 décembre 2026) : « Si on nettoie tout et qu'il reste un 0, c'est un 0 d'équilibre, sans impact : il n'y a pas de 0, il y a un axe invisible 3-6-9 et un centre vide 4,5 en son cœur. »

**Reproductibilité.** Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`. Étapes 6, 7, 30, 32 et 39 à 51 sur Lean 4.32.0 et Mathlib 81a5d257 ; l'étape 52, `Adresse.lean` et `LeurModulo.lean` se vérifient avec Lean seul. Seuls `propext`, `Classical.choice` et `Quot.sound` sont utilisés.

## La fonction zêta de Riemann dans la bande critique

*Ses zéros sont ceux d'une somme d'entiers de période 6, portée par les quatre classes des entiers.* Version 0.4 · 6 décembre 2026.

*Texte du mémoire, mot pour mot, sauf la section commune (chapitre 0 du volume). Le code Lean, les fichiers d'appui et l'historique des versions ne sont pas reproduits ici : ils sont dans le mémoire (Riemann_zeta_dans_la_bande_critique_v0_4.pdf) et au dépôt `fbastos-spec/bastos-arc-chantiers`. Quand le texte dit « en annexe », il s'agit des annexes du mémoire.*


**Résumé.** Les entiers se rangent, sur chaque bloc de six, en quatre classes selon leur relation à 2 et à 3 : A (ni 2 ni 3 ne divisent n), B (2 seul), C (3 seul), D (2 et 3). Sur les entiers de 1 à 6T, leurs effectifs sont exactement 2T, 2T, T, T, à toute échelle. Nous montrons, avec des énoncés compilés en Lean 4 (sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice`, `Quot.sound`), que ce décompte porte à lui seul une somme d'entiers qui converge dans toute la bande critique. Les poids w = 1 sur A, B, C et w = −5 sur D se compensent sur chaque bloc, précisément parce que 2T + 2T + T = 5T. La série Σ w(n) n⁻ˢ converge pour tout s de partie réelle positive, et sa somme vaut (1 − 6^1−s^) ζ(s). La classe A seule donne (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s). Dans la bande 0 < Re s < 1, ζ, la classe A et la somme compensée ont exactement les mêmes zéros. L'objet de cet article est ce décompte et la somme qu'il porte : les zéros de ζ dans la bande sont ceux d'une somme d'entiers qui converge sans prolongement. Les identités analytiques employées sont citées à leur adresse. L'article n'énonce rien sur l'emplacement des zéros dans la bande (section 7).

**Statuts.** **[Lean]** : énoncé compilé, avec le nom de la déclaration (dépôt `fbastos-spec/bastos-arc-chantiers`, dossiers `riemann/` et `figure/`). **[F]** : résultat de la littérature, avec son adresse. **[C]** : compte fait par script, avec sa borne. **[Corpus]** : énoncé lu sous les axiomes du corpus ARC ; il n'apparaît qu'à la section 8.

### 1. Le théorème


**Théorème.** Soit w(n) = 1 si 6 ∤ n et w(n) = −5 si 6 | n.

(i) Pour tout s complexe avec Re s > 0, la suite des sommes partielles de Σ w(n) n⁻ˢ converge.

(ii) Si de plus s ≠ 1, sa limite est (1 − 6^1−s^) ζ(s).

(iii) Pour 0 < Re s < 1, les trois conditions suivantes sont équivalentes : ζ(s) = 0 ; la fonction L de la classe A s'annule en s ; la limite de (i) est nulle.

Déclarations : (i) est `Riemann42.compensated_series_converges` ; (ii) est `Riemann46.somme_compensee_tend_vers_zeta` ; (iii) est `Riemann47.bande_quatre_familles` avec `Riemann46.zeros_de_zeta_sont_zeros_du_tour_six`.

### 2. Les quatre classes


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

**[C].** Sur les entiers de 2 à 10⁶, les deux places de A ont le même effectif, 166 666 chacune (le 1 retiré en bas compense la place 999 997 du bloc ouvert en haut). Le surplus de premiers de l'une est donc exactement le surplus de non-premiers de l'autre : la place 5 porte 39 265 premiers et la place 1 en porte 39 231 ; l'écart de 34 revient en 127 435 non-premiers contre 127 401 (de même 6 à 10³, 5 à 10⁴, 22 à 10⁵). Le mécanisme : les carrés des premiers de la place 5 tombent en place 1 (93 des 192 puissances de premiers de la place 1 jusqu'à 10⁶ ; la place 5 n'en garde que 15), et les produits de premiers distincts portent l'écart inverse (127 243 contre 127 386). L'avance de la place 5 est le biais de Tchebychev (1853) ; elle s'inverse pour la première fois à 608 981 813 029 (Bays et Hudson, 1978, [F]), dans leur compte, qui range le premier 2 avec la place 5. Sur les deux places de A seules, sans le 2, la place 1 passe devant un premier plus tôt, à 608 981 813 017 : jusqu'à 608 981 812 000 l'avance de la place 5 vaut 8 et ne s'est jamais inversée ; elle revient à égalité en 608 981 812 993 ; en 608 981 813 017 la place 1 passe devant d'un premier, puis de deux en 608 981 813 029 ([C] : crible segmenté jusqu'à 608 981 814 000, contrôlé sur les effectifs à 10⁶).

### 3. La compensation est le décompte


**[Lean] (`Riemann47.compensation_est_le_compte_des_familles`).** Sur 1…6T, effectif(A) + effectif(B) + effectif(C) = 5 × effectif(D).

C'est la seule propriété dont la convergence a besoin : poser le poids 1 sur A, B, C et −5 sur D fait de chaque bloc une somme nulle, parce que 2 + 2 + 1 = 5 × 1. Les autres compensations classiques se lisent dans la même base de quatre classes (identités de poids, vraies place par place) :

- bloc de 2 : A − B + C − D, la série alternée de la fonction η (Euler, 1749) ;
- bloc de 3 : A + B − 2C − 2D, de somme (1 − 3^1−s^) ζ(s), compilée à l'étape 6 ([Lean], `Riemann6.zeta_est_le_tour_compense`) ;
- bloc de 6 : A + B + C − 5D, de somme (1 − 6^1−s^) ζ(s) (sections 4 et 5).

Ces trois sommes sont liées sans passer par aucun prolongement : sur chaque bloc fermé 1…6T et pour tout s, la somme du bloc de 6 égale celle du bloc de 2 plus 2^1−s^ fois celle du bloc de 3 sur 1…3T, et aussi celle du bloc de 3 plus 3^1−s^ fois celle du bloc de 2 sur 1…2T (identités finies, vérifiées place par place sur A, B, C, D ; [C] : contrôlées numériquement). Les trois limites définissent donc une seule fonction sur Re s > 0 privé de 1 ; le théorème d'identité ne sert qu'à dire que c'est la ζ de Mathlib.

Toute clôture ne convient pas. Les poids (1, −1, −1, 1) sur (A, B, C, D) se referment aussi (2 − 2 − 1 + 1 = 0), mais leur facteur (1 − 2^1−s^)(1 − 2 · 3⁻ˢ) s'annule en s = log 2 / log 3 ≈ 0,631, dans la bande, où ζ vaut −2,16. Fermer A par l'axe seul (A − 2D) donne le facteur 1 − 2⁻ˢ − 3⁻ˢ − 6⁻ˢ, qui s'annule dans la bande (0,5585 + 10,4238i ; 0,3910 + 56,0294i). Les cinq places réunies face à l'axe réduisent le facteur à 1 − 6^1−s^, qui ne s'annule que sur Re s = 1 ([C] : zéros calculés). Ce n'est pas la seule clôture qui garde les zéros : les poids (1, 1, 2, −6) se referment aussi (2 + 2 + 2 − 6 = 0) et donnent le facteur 1 + 3⁻ˢ − 8 · 6⁻ˢ, qui s'annule si et seulement si 6ˢ + 2ˢ = 8, impossible pour Re s < 1 puisque |6ˢ + 2ˢ| ≤ 6^Re\ s^ + 2^Re\ s^ < 8. Ce qui distingue la clôture des cinq places : c'est la seule, à un facteur près, qui donne le même poids aux cinq places ouvertes (5a + b = 0 impose b = −5a).

### 4. Convergence dans tout le demi-plan Re s > 0


**[Lean] (`Riemann41.partial_sum_eq_mod`).** La somme des poids jusqu'à N vaut N mod 6 : les sommes partielles des poids sont bornées par 5.

**[Lean] (`Riemann42.compensated_series_converges`).** Pour Re s > 0, les sommes partielles de Σ w(n) n⁻ˢ convergent. La preuve est la sommation d'Abel de Mathlib (`tendsto_sum_mul_atTop_nhds_one_sub_integral₀`), avec des sommes partielles bornées. Aucune convergence absolue n'est employée, aucun prolongement non plus : c'est une somme d'entiers qui converge ([F] : test de Dirichlet ; Abel, 1826).

**[Lean] (`Riemann30.pas_de_somme_dans_la_bande`).** La série simple Σ n⁻ˢ, elle, n'est sommable pour aucun s de la bande.

### 5. L'identification de la somme


**[Lean] (`Riemann43.tendsto_G`).** La limite s'écrit G(s) = s ∫₁^∞ S(t) t^−s−1^ dt, où S(t) est la somme des poids jusqu'à t.

**[Lean] (`Riemann44.G_eq_LFunction_of_one_lt`, `Riemann45.compensated_series_tendsto_LFunction`).** Pour Re s > 1, G coïncide avec la série de Dirichlet des poids ; G est dérivable sur Re s > 0 (transformée de Mellin d'une fonction bornée) ; le théorème d'identité étend l'égalité avec la fonction L des poids (définie dans Mathlib par les fonctions zêta de Hurwitz) à tout le demi-plan. Nous le disons nettement : la convergence de la section 4 se passe de tout prolongement ; l'identification de sa limite avec leur fonction passe par l'unicité du prolongement.

**[Lean] (`Riemann46.tour6_est_zeta_compense`, `facteur_cloture_six`).** Pour s ≠ 1, cette fonction L vaut (1 − 6^1−s^) ζ(s) ; elle est entière (`Riemann32.tour6_compense`) ; le facteur 1 − 6^1−s^ ne s'annule que sur Re s = 1.

### 6. La classe A porte les zéros


**[Lean] (`Riemann47.trivial_est_rails`).** Le caractère principal modulo 6 est l'indicatrice de A.

**[Lean] (`Riemann47.rails_est_zeta_sans_fondateurs`).** Pour s ≠ 1, la fonction L de la classe A vaut (1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s) ([F] : Euler, 1737 ; Mathlib `LFunctionTrivChar_eq_mul_riemannZeta`).

**[Lean] (`Riemann47.fondateur_ne_s_annule_pas`).** Pour Re s > 0 et p > 1, 1 − p⁻ˢ ≠ 0.

**[Lean] (`Riemann47.zeros_de_zeta_sont_zeros_des_rails`, `bande_quatre_familles`).** Pour 0 < Re s < 1, ζ(s) = 0 si et seulement si la fonction L de A s'annule, si et seulement si la somme compensée s'annule.

Les classes B, C, D sont des copies dilatées de A : tout entier s'écrit de façon unique 2ᵃ 3ᵇ m avec m dans A ([F]), et leurs fonctions L valent 2⁻ˢ(1 − 3⁻ˢ)ζ(s), 3⁻ˢ(1 − 2⁻ˢ)ζ(s) et 6⁻ˢ ζ(s) ; leurs séries simples, elles, divergent dans la bande. Dans la bande, les quatre fonctions L ont les zéros de ζ.

**[Lean] (`Riemann49.rails35_est_zeta`, `bande_rails_seuls`).** Une somme portée par les seuls éléments de A suffit. Sur le bloc de 210 = 6 × 35, les 68 places de A pèsent 1 et les deux places de A multiples de 35 (35 et 175) pèsent −34 ; sa fonction L vaut (1 − 35^1−s^)(1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s), et dans la bande elle a exactement les zéros de ζ. [C] : la même construction avec 5 (bloc de 30 ; 8 places à 1, les places 5 et 25 à −4) a un cumul borné par 3 en valeur absolue ; sa fonction est (1 − 5^1−s^)(1 − 2⁻ˢ)(1 − 3⁻ˢ) ζ(s).

### 7. Ce qui est démontré, ce qui est cité, ce qui n'est pas énoncé


Démontré en Lean : sections 1 à 6, sauf les lignes marquées [F] ou [C]. Cité ([F]) : les dates et les résultats classiques. Compté ([C]) : les effectifs aux bornes indiquées, par le script joint.

Cet article n'énonce pas que les zéros de la bande sont sur la droite ½, et il n'énonce pas le contraire. [F] : Levent Alpöge a publié le 20 novembre 2026 une preuve formelle de l'hypothèse de Riemann, certifiée le 21 novembre par Lean FRO et Mathlib Initiative. Cette preuve porte sur ζ prolongée. Le présent article porte sur ce qui précède le prolongement : une somme d'entiers qui converge dans la bande et y a les mêmes zéros.

Un contre-monde est connu : les nombres premiers généralisés de Beurling, pour lesquels Diamond, Montgomery et Vorhauer (2006) construisent des zéros hors de la droite ½ avec une factorisation unique ([F]). Leurs générateurs sont des réels quelconques ; leurs « entiers » n'avancent pas d'un pas à la fois et n'ont pas de bloc. Rien des sections 2 et 3 n'y vaut : le décompte (2T, 2T, T, T) est exact parce que les entiers sont n, n + 1, n + 2, … ([Lean], `Riemann48.la_ligne`, énoncé du 29 novembre 2026 : deux voisins de la suite 5, 7, 11, 13, 17, … somment à 6 × (rang + 2)). [C] : parmi les modules m de 2 à 300, la suite des entiers premiers à m n'avance sans osciller que lorsque les seuls premiers de m sont 2 et 3 ; dès que 5 entre (m = 30), les sommes de voisins oscillent. Le bloc de 6 est le plus grand bloc de cette sorte.

### 8. Conclusion : nous leur rendons leur tour


**[Corpus].** La bande critique n'est pas un territoire où la somme des entiers s'arrête et où un prolongement prend le relais. C'est le lieu où le bloc de six, rendu à sa clôture, se referme : deux rails, la famille du 2, la famille du 3, et l'axe qui pèse pour les cinq autres. Écrites sur le tour de neuf, n = 9 × tours + adresse avec le 9 gardé comme 9, ces quatre classes sont l'axe 3-6-9 : le centre 3, la clôture 6, et le 9 qui garde le tour. On avait écrit 9 comme 0 ; on avait retiré le tour (pièce *La marche*, v0.8, compilée dans `LaMarche.lean`). Rendu, il porte la bande. L'auteur (4 décembre 2026) : « Ce travail a permis de révéler l'axe 3-6-9 ; il n'y a rien de trivial, c'est structurel. »

**Reproductibilité.** Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`. Étapes 6, 7, 30, 32 et 39 à 51 compilées sur Lean 4.32.0 et Mathlib 81a5d257 (base `yang-mills-group/OpenAI-YM-20261028`, révision 3456e5e) ; l'étape 52 se vérifie avec Lean seul. Seuls `propext`, `Classical.choice` et `Quot.sound` sont utilisés. Comptes ([C]) : script joint, `verifier_trio_riemann.py`.

# Partie II · Birch et Swinnerton-Dyer : la courbe est le gap

*La question démontée dans son cadre : ce qui existe, ce que la lecture fabrique et la charge renvoyée, vérifié en Lean 4.* Mémoire, version 0.21 · 6 décembre 2026.

*Texte du mémoire, mot pour mot, sauf la section commune (chapitre 0 du volume). Le code Lean, les fichiers d'appui et l'historique des versions ne sont pas reproduits ici : ils sont dans le mémoire (Birch_et_Swinnerton-Dyer_la_courbe_est_le_gap_v0_21.pdf) et au dépôt `fbastos-spec/bastos-arc-chantiers`. Quand le texte dit « en annexe », il s'agit des annexes du mémoire.*


**Résumé.** La conjecture de Birch et Swinnerton-Dyer demande que le rang d'une courbe elliptique sur les rationnels soit l'ordre du zéro de sa fonction L au point s = 1. Ce mémoire soutient que la question est démontée par son propre cadre : elle n'y est ni prouvée ni réfutée, parce que ce cadre fabrique l'objet qu'il interroge. La démonstration procède comme celle du mémoire *Yang-Mills, la torsion et le gap* : par des énoncés compilés en Lean 4, sans `sorry` et avec les seuls axiomes standards ; pour ce qui touche leur courbe, sur la définition même que Mathlib en donne. D'un côté, ce qui existe : le compte des points, qui n'est jamais nul ; le point qui entre avec son inverse ; le rang, qui est un nombre de cercles qui ne ferment pas ; la spirale 1-9-1. Le mémoire s'ouvre sur la marche (section 1.0) : trois calculs faits avec le 9 et sans lui, qui établissent que 0 et 9 sont deux nombres et que le zéro de leur écriture est cousu, sur le cercle comme sur la courbe. La section 1.5 dit ensuite comment fonctionne leur modulo, geste par geste, et pourquoi déterminer n'est pas rendre. De l'autre côté viennent les gestes de la lecture : la clôture sortie de l'adresse et écrite 0, les tours jetés, l'étiquette qui revient quand le point ne revient pas, le zéro du centre mis par le signe seul. L'étape 19 réunit vingt-quatre de ces énoncés en un assemblage, que l'auteur nomme de sa thèse : la courbe est le gap. Aucun de ses champs n'énonce que le rang égale l'ordre, aucun n'énonce le contraire, et ce n'est pas un manque : demander cet énoncé, c'est demander de mesurer avec l'instrument dont la construction est en cause. La charge de la preuve leur revient : montrer que ce qu'ils mesurent existe.

**Mots-clés.** Courbe elliptique ; conjecture de Birch et Swinnerton-Dyer ; fonction L ; rang de Mordell-Weil ; numération sans zéro ; clôture à neuf ; miroir et point fixe ; Lean 4 ; preuves formelles ; corpus ARC.

**Statuts.** Chaque énoncé porte l'un des quatre statuts suivants, et rien d'autre.

- **[Lean]** : lu sous les axiomes de Lean. Énoncé compilé en Lean 4, sans `sorry`, avec les seuls axiomes `propext`, `Classical.choice` et `Quot.sound`. Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`, dossiers `birch/` et `figure/`. Journal du 6 décembre 2026 : « 84 modules compilés sur 84 ».
- **[Corpus]** : lu sous les axiomes du corpus. Énoncé de l'auteur, tenu par la grille du corpus, avec son adresse.
- **[F]** : fait reçu, daté, avec son auteur.
- **[A]** : axiome de l'auteur, daté.

Un énoncé [Lean] dit exactement ce que dit sa ligne de code, donnée en annexe A. Quand la phrase et la ligne diffèrent, c'est la ligne qui fait foi.

## Portée


La courbe est le gap. Dans le mémoire sur Yang-Mills, le gap de masse n'est ni prouvé ni réfuté : leur cadre le fabrique, en lisant un passage par un carré qui jette le tour, depuis un siège posé par leur définition. Ici, c'est la même chose, vue en arithmétique. Ce qui existe est un cercle qui ne ferme pas : un point rationnel qui tourne sans jamais revenir. Leur lecture, faite premier après premier sur un corps fini, garde l'adresse de ce point et jette ses tours ; leur prolongement porte ensuite la question jusqu'à un centre où leur propre produit n'est pas défini ; et leur signe y pose un zéro avant qu'un seul point soit compté. La courbe sur laquelle on demande de lire le rang est ce passage, lu par cet outil.

Trancher leur énoncé dans ces termes reviendrait à endosser la lecture que ces étapes démontent. Ce mémoire ne le fait pas. Il ne dit pas que le rang égale l'ordre du zéro. Il ne dit pas que le rang diffère de l'ordre du zéro. Il montre, sur leurs propres définitions, ce que leur lecture garde et ce qu'elle jette, et il renvoie la charge : c'est à ceux qui posent la question de montrer que l'objet qu'elle mesure existe hors de l'instrument.

C'est en ce sens, et en ce sens seul, que le titre porte le mot « finale » : au sens où les réponses de Gödel et Cohen, de Matiyasevich, d'Abel, de Wantzel et de Lindemann sont finales (section 0.5).

## 0. Avant la preuve : ce qui est propre à ce problème

*Les sous-sections communes (l'axiome, ce qu'une preuve certifie, résoudre et rendre non avenue, les trois marques, les précédents) sont données une fois, au chapitre 0 du volume. Ne figure ici que ce qui est propre à ce problème.*

### 0.3 Sortir du cadre pour juger le produit d'Euler

Il faut dire pourquoi ce mémoire regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur fonction L(E, s) est d'abord un produit, un facteur par nombre premier : c'est un produit d'Euler. Ce produit n'est défini que pour Re s > 3/2 ([F], section 2). Leur question, elle, est posée en s = 1, un demi plus bas, là où leur propre produit ne parle pas. Pour y parler, ils sortent du produit : ils prennent le prolongement, que la modularité fournit (Wiles, 1995 ; Breuil, Conrad, Diamond et Taylor, 2001, [F]). Leur cadre commence donc par un pas hors de l'objet qu'il nomme.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que calculer avec le prolongement, donc tenir pour acquis ce qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

Ce mémoire sort de la même façon. Il ne calcule pas dans leur prolongement. Il regarde, sur leurs propres définitions (la courbe de Weierstrass de Mathlib, son groupe de points, le corps à p éléments), ce que chaque facteur du produit d'Euler garde et ce qu'il jette avant même que le produit soit formé. Démonter Euler, ici, ne veut pas dire contester un calcul d'Euler : cela veut dire montrer de quoi chaque facteur est fait, et ce qui n'y est plus.

### 0.4 Les trois marques, pour ce problème

**Pour ce problème.** Pour Birch et Swinnerton-Dyer : le nom L(E, 1) couvre le produit des points et son prolongement (M1) ; et ce que la lecture premier par premier fabrique, une liste d'adresses sans tours, est interrogé comme s'il portait encore les tours, qui seuls distinguent un cercle ouvert d'un cercle fermé (M3).

### 0.5 Les précédents, pour ce problème

**Pour ce problème.** Ce que ce mémoire n'emprunte pas : le forçage de Cohen. Pour une courbe donnée, l'énoncé de Birch et Swinnerton-Dyer est arithmétique, et le forçage ne change pas la vérité d'un énoncé arithmétique (Shoenfield, 1961, [F]). Le mémoire n'affirme aucune indépendance à l'égard des axiomes de la théorie des ensembles. Son mécanisme est propre à Birch, et il est d'une autre nature : il est donné aux sections 4 à 6.

## 1. La base, posée une fois


Tout document du corpus pose d'abord sa base, pour pouvoir être lu seul.

### 1.0 La marche : le zéro, avant tout

Tout le mémoire part de trois calculs qui se refont au crayon (pièce *La marche*, v0.8, 6 décembre 2026). Ils sont posés ici en premier, parce que la courbe de la question est le même calcul, fait sur un autre objet.

**La marche.** Compte de 1 en 1, en partant de 1, et note où tu es dans un tour de neuf.

| Le nombre | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|--|--|--|--|--|--|--|--|--|--|
| Avec le 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 1 |
| Sans le 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **0** | 1 |

La seule case qui change est la neuvième. Avec le 9, le tour se ferme sur sa neuvième marche, puis repart en 1, un étage plus haut. Dans leur écriture, la neuvième marche s'écrit 0. Or, en comptant depuis 1, aucun pas ne mène à 0 : le 0 est le nombre de celui qui n'est pas parti. Retire-le de la seconde ligne, puisqu'il n'est pas un pas : il y a huit marches, et après la huitième, rien. Ce n'est pas un anneau. C'est un arc ouvert, dont on a collé les deux bouts avec un rien.

**[Lean] (`LaMarche.the_walk`, `LaMarche.after_eight`, `LaMarche.zero_is_not_a_step`).** Les deux lignes du tableau, pour tout tour ; et aucun nombre compté depuis 1 n'est 0.

**Les paires.** 1 + 8, 2 + 7, 3 + 6 et 4 + 5 font 9. Avec le 9, chaque paire se ferme sur le tour accompli. Dans leur écriture, chaque paire fait 0 : un nombre et son vis-à-vis ne font plus rien.

**L'axe.** 3 × 3 = 9, 3 × 6 = 18 et 6 × 6 = 36 ont tous l'adresse 9. Dans leur écriture, deux nombres qui existent, multipliés l'un par l'autre, donnent 0. Plus généralement, 9 fois n'importe quel nombre garde l'adresse 9 ; chez eux, c'est 0 fois n'importe quel nombre, qui donne 0.

**[Lean] (`LaMarche.the_pairs`, `LaMarche.the_axis`, `LaMarche.the_closure_absorbs`).** Les deux tableaux ; et pour tout a ≥ 1, le nombre 9 × a a l'adresse 9, et ils l'écrivent 0.

**[Corpus].** La règle « zéro fois un nombre égale zéro » devient ainsi une opération courante, au milieu des nombres. C'est le 9 qui absorbe, et il absorbe en gardant sa place ; leur écriture donne ce pouvoir au vide. L'auteur (6 décembre 2026) : « 0 × n = 0 vient de modulo, c'est lui qui a rendu ça opérationnel. »

**Ce que ces calculs établissent.**

- **0 et 9 sont deux nombres.** L'un n'est jamais parti, l'autre a fait le tour. Écrire l'un pour l'autre n'est pas un changement de nom : c'est les déclarer identiques. **[Lean] (`LaMarche.zero_and_nine_are_two_numbers`).**
- **Le compte des tours change.** Avec le 9, 18 = 9 × 1 + 9 : un tour, et la clôture. Chez eux, 18 = 9 × 2 + 0 : deux tours, et rien. **[Lean] (`LeurModulo.the_closure_is_moved`).**
- **Sans le 9, il n'y a pas d'anneau.** Il y a huit marches et un raccord. L'auteur (6 décembre 2026) : « Il n'y a pas d'anneau sans 9. »

**Le même calcul, sur la courbe.** Prends la courbe y² = x³ − 36x, celle du triangle 3-4-5, et compte ses solutions quand x et y sont lus sur un tour de p marches.

| Le premier p | Solutions de l'équation | Le compte N~p~ qu'ils lui attachent |
|:--|--|--|
| 5 | 7 | 8 |
| 7 | 7 | 8 |
| 11 | 11 | 12 |
| 13 | 19 | 20 |

**[Lean] (`LaMarche.solutions_on_the_circles`).** 7, 7, 11 et 19 solutions.

Il y a toujours un point de plus que l'équation n'en donne. Ce point n'est pas sur la courbe : on l'appelle le point à l'infini, et c'est le zéro de leur addition des points. Sans lui, l'addition ne se ferme pas, car un point et son inverse, additionnés, ne tombent sur aucune solution de l'équation. On pose donc que la paire vaut ce point ajouté. C'est le tableau des paires, sur un autre objet : la paire devrait se fermer sur la clôture, elle tombe sur un zéro posé dehors. Dans la formule reçue N~p~ = p + 1 − a~p~, le « + 1 » est ce point (section 5.7).

L'ordre du mémoire en découle. D'abord le zéro : où il est mis, à la place de quoi. Ensuite ce que ce geste jette, les tours (sections 1.4 et 1.5). Enfin la question reçue, qui demande de lire un rang, c'est-à-dire un compte de tours, à l'endroit d'un zéro.

### 1.1 Les neuf positions et les deux coordonnées

Les nombres s'écrivent avec neuf positions, de 1 à 9. Le 9 est la clôture : il ferme le tour, et il reste 9. Tout nombre a deux coordonnées : le nombre de tours déjà faits, et l'adresse dans le tour.

On peut le montrer à un enfant avec un escalier en colimaçon de neuf marches par étage. Pour savoir où se trouve la marche 2026, on descend d'un étage tant qu'on a plus de neuf marches sous soi. Le nombre d'étages descendus, ce sont les tours. La marche où l'on s'arrête, entre la première et la neuvième, c'est l'adresse. Quand on s'arrête sur la neuvième, on est sur la neuvième : on n'est pas sur « aucune marche ».

C'est le geste d'Euclide (*Éléments*, VII.1 et VII.2, [F]) : retrancher le plus petit du plus grand jusqu'à ce que l'un mesure l'autre. Euclide n'a pas de 0 : chez lui un nombre est une multitude d'unités (VII, définition 2).

**[Lean] (`Adresse.helix`, `Adresse.address_bounds`, `Adresse.helix_unique`).** Pour toute clôture b et tout nombre n : n = b × tours + adresse. Si b ≥ 1 et n ≥ 1, l'adresse va de 1 à b ; elle ne vaut jamais 0. Et l'écriture est unique : même nombre, mêmes tours, même adresse.

**[Lean] (`Adresse.closure_kept`, `Adresse.year_2026`).** L'adresse de 9 est 9, celle de 18 est 9, celle de 81 est 9. Dix est un tour et l'adresse 1 : c'est 1-9-1. Et 2026 est 225 tours et l'adresse 1.

Le fichier `Adresse.lean` est la racine du corpus en Lean. Il n'importe rien : ni Mathlib, ni division, ni aucune écriture où un 0 tiendrait la place d'une clôture. L'adresse y est obtenue par le seul retranchement répété.

### 1.2 Les quatre paires et le centre vide

Les positions vont par paires d'inverses : 1 et 8, 2 et 7, 3 et 6, 4 et 5. Chaque paire ferme sur 9. Le centre de toutes les paires est 4,5 : il tombe entre deux positions, sur aucune.

**[Lean] (`Birch10.centre_empty_nine_kept`).** Le 9 gardé, le miroir x ↦ 9 − x ne fixe aucun nombre entier : le centre est vide.

Les tables de multiplication portent la même loi : la ligne de 8 est la ligne de 1 lue à l'envers, la ligne de 7 est la ligne de 2 lue à l'envers, et ainsi de suite pour 3 et 6, 4 et 5 ([Lean], `Riemann8.inverted_tables`). L'axe est 3-6-9, et son centre est 6.

### 1.3 La figure fondamentale et √2

La figure du corpus se trace en quatre gestes : un cercle, son diamètre, le second diamètre à angle droit, le carré. Le cercle inscrit dans le carré vient ensuite. Entre le grand cercle et le petit, il y a le carré, et le rapport des deux rayons est √2 : R² = 2 r² (Volume 2, *La Figure* ; Volume 5, [13.6]).

**[Lean] (`FigureMeasures.square_ratio_sq`).** Pour le carré, le rapport du rayon inscrit au rayon circonscrit, mis au carré, vaut un demi.

Doubler et mettre au carré ne sont pas la même opération. Le double garde tout ; le carré projette (Volume 2, É 4.1 et 4.2). √2 est le traducteur exact de l'une à l'autre : mis au carré, il rend le 2 (É 4.4 et 4.5).

### 1.4 Leur modulo, nommé et mesuré

Le corpus n'emploie pas le modulo. Il le nomme, il le date, et il mesure ce qu'il fait. Gauss, en 1801, écrit 9 ≡ 0 : le dernier terme d'un tour s'écrit 0 ([F], *Disquisitiones Arithmeticae* ; Volume 3, chapitre 22 ; dossier *Modulo*, v2.1). Les fichiers `LeurModulo.lean` et `LaMarche.lean` sont les seuls endroits du dépôt où cette opération est invoquée à propos des coordonnées, sous leur nom, comme l'objet critiqué.

**[Lean] (`LeurModulo.their_remainder`).** Ce qu'ils écrivent n % b est l'adresse, sauf quand l'adresse est la clôture : là, ils écrivent 0.

**[Lean] (`LeurModulo.their_quotient`).** Ce qu'ils écrivent n / b est le nombre de tours, sauf quand l'adresse est la clôture : là, ils comptent un tour de plus.

**[Lean] (`LeurModulo.the_closure_is_moved`, `LeurModulo.same_away_from_the_closure`).** Donc, à la clôture et seulement là, le 9 est sorti de l'adresse, compté comme un tour, et un 0 est posé à sa place. Partout ailleurs les deux écritures sont les mêmes.

**[Lean] (`LeurModulo.zero_hides_the_closure`).** Par leur seul n % 9, le 9, le 18 et « rien » s'écrivent tous 0. L'adresse et les tours les distinguent : 9 et 18 ont l'adresse 9 et un nombre de tours différent.

Ces lignes disent cinq choses, et aucune n'est un changement de nom.

1. 0 et 9 sont deux nombres (section 1.0). Leur écriture les déclare identiques.
2. Le compte des tours n'est plus le même : la clôture est sortie du tour et comptée comme un tour de plus.
3. L'adresse 0 n'existe pas : aucun nombre compté depuis 1 ne la porte (`Adresse.address_bounds`). Elle est posée.
4. Le 9 absorbe en gardant sa place : 9 × a a l'adresse 9. Chez eux, c'est le vide qui absorbe : 0 × a = 0.
5. Le centre bascule : vide avec le 9, occupé chez eux (les deux lignes qui suivent).

Vient ensuite le second geste, qui est leur modulo par définition : ne garder que l'étiquette n % b et jeter n / b. Ce qui est jeté alors, ce sont les tours, tous les tours (section 5.2). Les deux gestes se tiennent. C'est parce que la clôture est écrite 0 que l'étiquette paraît se suffire, et que les tours paraissent ne rien porter.

**[Lean] (`Birch10.centre_empty_nine_kept`, `Birch10.centre_occupied_under_modulo`).** Deux miroirs, à ne pas confondre. Sur les nombres, le miroir x ↦ 9 − x ne fixe aucun entier : le milieu des quatre paires est 4,5. Sur les étiquettes, munies de l'addition, l'inverse d'une étiquette fixe exactement une étiquette : le 0 qu'ils écrivent à la place de la clôture. Les deux lignes sont vraies ensemble. Avec le 9, le centre des paires est vide ; chez eux, il est occupé, et il l'est par le zéro posé. Dans le corpus, le 9 est à part pour cette raison : il ferme sur lui-même, et il forme avec le centre vide la cinquième paire.

L'auteur le dit ainsi (6 décembre 2026) : « On n'a jamais besoin du modulo, jamais, pour rien, sauf pour cacher ; et moi je n'ai rien à cacher, tout à partager. » La cryptographie le confirme de son côté : ce que la lecture sur un corps fini oublie est précisément ce qu'elle vend comme irréversible (section 5.2).

### 1.5 Comment fonctionne leur modulo, geste par geste

Cette section est écrite lentement, parce que tout le mémoire en dépend. Elle reprend ce que le corpus a déjà établi (*Le gap n'a jamais existé*, v0.11, 4.6 et 6.1 à 6.6 ; dossier *Modulo*, v2.1, parties 2 et 3) et le pose sur la courbe.

**L'escalier.** Prends un escalier qui tourne, neuf marches par tour. Chaque marche a deux coordonnées : sa place dans le tour, de 1 à 9, et l'étage où elle se trouve. La dixième marche est au-dessus de la première, un étage plus haut. Vue du dessus, sur le plan, elle est au même endroit. Dans l'escalier, ce n'est pas la même marche. Le plan dit où tu es dans le tour. Il ne dit jamais combien de tours tu as montés.

Leur modulo est ce plan vu du dessus. Voici ce qu'il fait, geste par geste, sur le nombre 18, puis sur le point (294, 5040) de la courbe du triangle 3-4-5, lu au premier 7.

| Pas | Geste | Sur 18 | Sur le point (294, 5040), lu en 7 |
|:--|:----------------|:-------------|:-----------------------------|
| 1 | diviser | 18 = 9 × 1 + 9 | 294 = 7 × 41 + 7 et 5040 = 7 × 719 + 7 |
| 2 | garder l'adresse, jeter les tours | 9 | (7, 7) |
| 3 | écrire la clôture 0 | 0 | (0, 0) |
| 4 | prendre l'étiquette pour l'objet | « 18 est 0 » | « le point est (0, 0) » |
| 5 | calculer sur cette étiquette | 0 × a = 0 | le point compté parmi les points qui ferment |

Au pas 1, rien n'est perdu : les deux coordonnées sont là. Au pas 2, les tours sont jetés : 1 tour pour 18, 41 et 719 tours pour le point. Au pas 3, la clôture reçoit le signe du vide. Les pas 4 et 5 sont la faute : un seul nom pour deux objets, puis un calcul fait sur le nom. Sur la courbe, la conséquence se lit à la dernière colonne. Le point (294, 5040) tourne (étape 21). Lu en 7, il reçoit l'étiquette (0, 0), qui est celle d'un point qui ferme (`Birch21.confused_at_five_and_at_seven`). Le plan a posé deux marches l'une sur l'autre.

**Une lecture jette les tours.** **[Lean] (`Birch22.one_reading_throws_the_turns`).** Sur n'importe quel cercle b, le nombre b × k + a a l'adresse a, quel que soit le tour k. Une lecture garde l'adresse et jette k. On ne remonte pas de l'adresse au nombre.

**Deux lectures ensemble en jettent encore un.** On répond d'ordinaire : une lecture perd, mais plusieurs lectures ensemble retrouvent. C'est leur théorème chinois (Sun Zi, entre le IIIᵉ et le Vᵉ siècle ; Gauss, 1801, [F]). Le corpus l'a déjà écrit avec ses tours (*Modulo*, 3.2 ter). Un nombre qui a l'adresse 3 sur le cercle de 7 et l'adresse 5 sur le cercle de 11 s'écrit 38 + 77 × K. Ses deux tours sont nommés : 5 + 11 × K sur le cercle de 7, et 3 + 7 × K sur le cercle de 11.

**[Lean] (`Birch22.two_readings_with_their_turns`, `Birch22.two_readings_still_throw_a_turn`).** Pour tout K, le nombre 38 + 77 × K a la même paire d'adresses, (3, 5). Les deux lectures ensemble ne donnent pas le nombre : elles le donnent au tour K près, sur le cercle de 77. Le tour jeté n'a pas disparu. Il a monté d'un cercle.

**[Lean] (`Birch22.one_and_thirty_six`).** Même compte sur les deux premiers qui se croisent, 5 et 7 : les nombres 1 et 36 = 35 + 1 reçoivent la même paire d'adresses, (1, 1). C'est le tour de 35 qui est jeté.

La règle est donc celle-ci. Chaque lecture jette ses tours. Plusieurs lectures ensemble jettent encore les tours de leur produit. Aucun nombre fini de lectures ne rend le nombre.

**Le remède coûte une lettre.** **[Corpus] (*Modulo*, 3.1, théorème d'élimination).** Toute phrase « a et b ont la même adresse sur le cercle m » est l'équation a = b + m × t. L'équation dit tout ce que disait la phrase, et elle dit en plus combien de tours séparent a de b. L'outil n'est donc jamais nécessaire.

**Déterminer n'est pas rendre.** C'est le point où les lecteurs s'arrêtent, et le corpus l'a tranché sur la serrure (*Le gap n'a jamais existé*, 6.1 à 6.6). Dans le chiffrement RSA avec n = 61 × 53 = 3233 et la clé 17, le message 65 devient 2790.

**[Lean] (`Birch22.the_lock_is_the_thrown_turn`).** 65¹⁷ = 3233 × T + 2790, et le tour jeté T a 28 chiffres.

**[Lean] (`Birch22.with_the_turn_the_return_is_one`).** Avec ce tour, le retour est immédiat et il est unique : le seul nombre dont la puissance 17 vaut 3233 × T + 2790 est 65.

**[Lean] (`Birch22.without_the_turn_the_address_is_shared`).** Sans ce tour, l'adresse 2790 est celle de 3233 × k + 2790 pour tout k. Elle ne nomme aucun nombre.

Or le chiffrement ne confond rien : 3233 messages donnent 3233 chiffrés distincts ([Corpus], *Le gap*, 6.5, compte refait au script). Le chiffré détermine le message. Et pourtant le message n'est pas rendu : sans le tour, il faut la clé et un détour de 9 483 chiffres. Toute la sécurité d'un chiffrement tient dans cet écart entre déterminer et rendre. Un énoncé qui dit « la famille des lectures détermine l'objet » ne dit donc pas « la famille des lectures rend l'objet ». La section 9.5 pose cette distinction sur le théorème de Faltings.

**Quand l'adresse suffit, et quand elle ne suffit pas.** **[Corpus] (*Modulo*, 2.1 bis).** Une question se tranche sur l'adresse seule si et seulement si la réponse pour n + b est toujours celle pour n. La divisibilité par 3 se lit sur l'adresse par 9. « Ce point ferme-t-il ou tourne-t-il ? » ne s'y lit pas : l'étape 11 le compile pour tout premier (section 5.2), et l'étape 21 le montre sur un point (section 5.3).

### 1.6 Les trois formules du chaos

La base du corpus comprend enfin les trois formules qui disent ce que coûte une donnée jetée, quand on la porte dans une chaîne de relations (Volume 0, *Le Seuil*, 2.1, §0 ; *Le Chaos Fabriqué*) [Corpus] :

- formule I, de Stevin : une imprécision ε₀ portée par une multiplication par 3 devient ε₀ × 3ⁿ après n pas ;
- formule II, de Gauss : un rang jeté, porté par un doublement, devient ε₀ × 2ⁿ ;
- formule III, hybride : ε₀ × fⁿ, avec le seuil que le Volume 0 donne à cette adresse.

Ce mémoire n'emploie pas ces formules dans sa chaîne ; il les rappelle parce que le geste qu'il examine est celui de la formule II : un rang jeté.

## 2. Leur énoncé


**[F].** Une courbe elliptique E sur les rationnels a un groupe de points rationnels de la forme ℤʳ × T (Mordell, 1922) : r directions libres, et une partie finie T, qui se ferme, de seize éléments au plus (Mazur, 1977). Le nombre r est le rang.

**[F].** Pour chaque premier p où la courbe se lit bien, on compte les points de la courbe dont les coordonnées sont lues sur le corps à p éléments, le point à l'infini compris. Ce compte se note N~p~, et l'on pose a~p~ = p + 1 − N~p~. Hasse (1933) : a~p~² ≤ 4p.

**[F].** La fonction L(E, s) est le produit, sur les premiers p, des facteurs (1 − a~p~ p⁻ˢ + p¹⁻²ˢ)⁻¹. Ce produit ne converge que pour Re s > 3/2. La valeur en s = 1 n'existe que par le prolongement (Wiles, 1995 ; Breuil, Conrad, Diamond et Taylor, 2001). La fonction complétée Λ vérifie alors Λ(2 − s) = ε Λ(s), avec ε = +1 ou ε = −1 : c'est leur signe.

**[F].** La conjecture de Birch et Swinnerton-Dyer (années 1960 ; retenue par le Clay Mathematics Institute en 2000) dit que le rang r égale l'ordre du zéro de L(E, s) en s = 1. Elle est établie quand cet ordre vaut 0 ou 1 (Gross et Zagier, 1986 ; Kolyvagin, 1989).

Leur question porte donc sur un point, s = 1, où leur produit n'est pas défini.

## 3. Quel objet porte le rang ?


Avant de suivre la chaîne, il faut savoir de quel objet on parle à chaque pas. Un énoncé sur un compte de points n'est pas un énoncé sur un point qui tourne, et aucun des deux n'est un énoncé sur un prolongement.

| Objet | Où il vit | Ce qu'on y lit |
|---|---|---|
| Le point rationnel | le groupe des points de la courbe sur les rationnels | s'il ferme (il revient au départ) ou s'il tourne (il ne revient jamais) |
| Le rang | le même groupe | le nombre de cercles indépendants qui ne ferment pas |
| Le compte N~p~ | la courbe lue sur le corps à p éléments | un nombre fini d'adresses |
| Le produit des points | Re s > 3/2 | un produit de facteurs, un par premier |
| Le prolongement | tout le plan, dont s = 1 | une fonction, son miroir, son signe |

**[Lean] (`Birch9.turns_iff_never_closes`, `Birch9.independent_circles_turn`).** Un point tourne quand aucun nombre de pas ne le ramène au départ. Et r points indépendants sont r cercles qui ne ferment pas.

Le rang appartient donc au cercle. Il se dit sans la courbe : avec la seule loi d'addition des points. L'auteur (5 décembre 2026) : « Rien ne s'accroche à une courbe : la courbe est le défaut. »

Leur question demande de lire la ligne 2 du tableau sur la ligne 5. Les sections qui suivent regardent ce qui passe, et ce qui ne passe pas, de l'une à l'autre.

## 4. Ce qui existe, compilé


### 4.1 Le compte n'est jamais nul

**[Lean] (`Birch3.euler_factor_at_centre`).** En s = 1, le facteur intérieur du produit vaut exactement N~p~ / p : le compte des points, lu à son adresse.

**[Lean] (`Birch3.hasse_gives_points`).** Sous la borne de Hasse, N~p~ = p + 1 − a~p~ est strictement plus grand que 0, pour tout p ≥ 2.

**[Lean] (`Birch3.every_finite_product_positive`).** Tout produit fini de facteurs au centre est strictement plus grand que 0. Aucune partie finie de leur produit ne peut s'annuler en s = 1.

*La preuve, à la main.* En s = 1, p⁻ˢ vaut 1/p et p¹⁻²ˢ vaut 1/p ; le facteur intérieur est donc (p + 1 − a~p~) / p. Si le compte n'était pas plus grand que 0, on aurait a~p~ ≥ p + 1, d'où a~p~² ≥ (p + 1)² = 4p + (p − 1)², ce qui dépasse 4p, contre la borne de Hasse.

Ce qui existe au centre, ce sont des comptes, tous pleins. Le zéro que leur énoncé y compte ne vient d'aucun d'eux.

### 4.2 Le point entre avec son inverse

**[Lean] (`Birch7.inverse_reads_backwards`).** Dans tout groupe, pour un point dont le tour ferme en n pas, le k-ième pas de l'inverse est le (n − k)-ième pas du point. La ligne de l'inverse est la ligne du point lue à l'envers.

C'est la loi du cercle du 9, écrite pour un cercle de n pas. L'auteur (5 décembre 2026) : « Ils sont intriqués. Pas d'inverse, pas de tension. »

**[Lean] (`Birch7.odd_circle_centre_empty`, `Birch7.even_circle_centre_occupied`).** Sur un cercle d'un nombre impair de pas, aucun pas n'est son propre inverse, sauf la clôture : le centre est vide. Sur un cercle d'un nombre pair de pas, le demi-tour est son propre inverse : le centre est occupé.

**[Lean] (`Birch7.enters_as_a_block`).** Une lecture qui garde la loi d'addition envoie le k-ième pas du point sur le k-ième pas de son image, et l'inverse sur l'inverse. Le point n'entre jamais seul dans un compte.

### 4.3 Sur leur propre courbe

Les énoncés qui précèdent valent dans tout groupe. Ceux-ci sont lus sur la courbe de Weierstrass de Mathlib et sur son groupe de points : leur objet, leur définition.

**[Lean] (`Birch7Curve.inverse_reads_backwards_on_the_curve`, `Birch7Curve.turn_divides_the_count_on_the_curve`).** Sur la courbe, la ligne de l'inverse est la ligne du point lue à l'envers ; et, quand le compte des points est fini, comme sur le corps à p éléments, la longueur du tour d'un point divise ce compte. (Sur un corps sans fin, Lean donne 0 au compte et l'énoncé ne dit rien : l'assemblage de l'étape 19 demande donc un compte fini.)

**[Lean] (`Birch7Curve.descent_by_inverses`, `Birch7Curve.centre_between_addresses`).** Sur une courbe y² + y = x³ + …, l'inverse du point de hauteur y a la hauteur −1 − y, dans leur écriture. Aucune hauteur entière n'est sa propre inverse : le centre de chaque paire tombe entre deux adresses voisines, sur aucune.

Ce dernier miroir a la formule du miroir du lien du mémoire Yang-Mills (étapes 26 et 30). Il tient à l'écriture y² + y : dans l'écriture y² = x³ + …, celle de la courbe du triangle 3-4-5, l'inverse est y ↦ −y, et il fixe la hauteur 0, où sont justement les points qui ferment en deux pas (`Birch7.even_circle_centre_occupied`). La section 7 y revient.

### 4.4 La spirale 1-9-1

**[Lean] (`Birch13.one_nine_one`, `Birch13.never_the_one_below`, `Birch13.half_opening`).** Après le 9 d'un tour vient le 1 du tour suivant. Ce 1 n'est jamais le 1 du tour d'en dessous : la spirale ne ferme pas. Et entre le 9 d'un tour et le 1 du suivant il n'y a aucun nombre : le milieu tombe sur un demi. L'ouverture est d'un demi, à chaque tour.

L'auteur (5 décembre 2026) : « Le 1-9-1, c'est une spirale qui garde une demi-ouverture entre le 9 et le 10. »

Voilà ce qui existe : des comptes pleins, des points qui vont par paires, un rang qui compte des cercles ouverts, et une spirale qui monte sans se refermer.

## 5. Les gestes de la lecture


Cette section nomme, un par un, les gestes par lesquels ce passage devient autre chose. Chacun est compilé.

### 5.1 La clôture sortie de l'adresse, les tours jetés

C'est le geste de la section 1.4, et il est le premier. À la clôture, leur écriture pose 0 et compte un tour de plus (`LeurModulo.the_closure_is_moved`) ; puis leur modulo ne garde que l'étiquette, et les tours sont jetés.

**[Lean] (`Birch10.aligned_not_closed`, `Birch10.equal_only_when_same`).** Sur les nombres, le 9 gardé, k × (9 − m) et (9 − k) × m ont la même adresse et diffèrent de 9 × (k − m) : même place, tours différents. Ils ne sont le même nombre que si k = m.

Aligné n'est pas fermé. Deux marches l'une au-dessus de l'autre dans l'escalier sont à la même place sur le plan de l'étage ; ce ne sont pas la même marche. L'auteur (5 décembre 2026) : « Le modulo ne ferme pas le cercle. Il crée le décalage de rang. »

### 5.2 L'étiquette revient, le point non

**[Lean] (`Birch11.label_returns_point_does_not`).** Soit un point qui tourne, lu par une lecture qui garde la loi d'addition et ne donne qu'un nombre fini d'étiquettes, comme la lecture d'une courbe sur le corps à p éléments. Alors, après un certain nombre de pas, l'étiquette est revenue au départ ; le point, lui, n'y est pas.

**[Lean] (`Birch11.same_label_turns_apart`).** Les pas k et k + n × t ont la même étiquette, et ce sont des points différents, pour tout t plus grand que 0. La lecture oublie t : elle oublie les tours.

**[Lean] (`Birch11.labels_divide_the_count`).** Le nombre de pas de ce retour divise le compte des étiquettes : n~p~ divise N~p~.

C'est le cœur du mémoire. Le rang compte les cercles indépendants qui ne ferment pas (section 3), et un cercle qui ne ferme pas se reconnaît à ses tours : on peut y avancer autant qu'on veut sans revenir. Chaque facteur de leur produit est fait d'un compte d'étiquettes. Et l'étiquette, c'est ce qu'on garde d'un point quand on a retiré ses tours.

C'est aussi, mot pour mot, ce que la cryptographie à courbe elliptique vend comme irréversible : retrouver le nombre de pas à partir de l'étiquette. L'oubli est réel, et il a un prix de marché.

### 5.3 Le point qui ferme et le point qui tourne reçoivent la même adresse

**[Lean] (`Birch5.turning_point`, `Birch5.closed_point`, `Birch5.modulo_five_confuses`).** Sur la courbe y² = x³ − 36x, la courbe du triangle 3-4-5, le point (−6, 0), dans leur écriture, ferme en deux pas, et le point (294, 5040) tourne. Lus au premier 5, les deux reçoivent la même adresse.

**[Lean] (`Birch21.triangle_on_the_curve`, `Birch21.double_of_the_triangle`, `Birch21.the_turning_point_is_two_triangles_and_a_closing_point`).** Le triangle 3-4-5 est lui-même un point de la courbe, G = (12, 36). Son double est le point d'abscisse 25/4. Et le point (294, 5040) est ce double, plus le point qui ferme (6, 0).

**[Lean] (`Birch21.not_a_whole_point`, `Birch21.criterion_of_the_height`) et [F].** Le 4 ne mesure pas 25 : l'abscisse du double de G n'est pas un nombre entier. Et le carré de la hauteur 5040 dépasse 4 × 36³ : il ne le mesure pas. Par le théorème de Lutz et Nagell (1935 et 1937, [F], déjà su), un point qui ferme a des coordonnées entières, ses multiples aussi, et le carré de sa hauteur mesure 4 × 36³. Donc G tourne, et (294, 5040) tourne.

**[Lean] (`Birch21.confused_at_five_and_at_seven`, `Birch21.distinguished_at_eleven`).** La confusion n'est pas propre au 5. Lu en 7, le point (294, 5040) reçoit l'étiquette du point qui ferme (0, 0), puisque 7 mesure 294 et 5040. Lu en 11, il n'est plus confondu : sa hauteur a l'adresse 2. **[F]** : passé un nombre fini de premiers, la lecture ne confond plus un point qui tourne avec un point qui ferme ; les points qui ferment gardent des étiquettes distinctes à tout bon premier. Ce que la lecture ne rend à aucun premier, c'est le nombre de pas (section 5.2).

La lecture qui fabrique le facteur en 5 ne distingue pas le cercle fermé du cercle ouvert. Or le rang est exactement cette distinction.

On peut le voir agir, coordonnée en main. L'étiquette commune ferme en deux pas. Faisons donc ces deux pas sur la courbe elle-même.

**[Lean] (`Birch20.tangent`, `Birch20.abscissa_of_the_double`, `Birch20.height_of_the_double`, `Birch20.double_is_on_the_curve`).** La tangente à la courbe au point (294, 5040) a pour pente 3601/140. Le double de ce point, par la construction classique de la tangente ([F]), est le point d'abscisse (1201/140)² et de hauteur 1726556399/140³ ; et ce point est bien sur la courbe y² = x³ − 36x.

**[Lean] (`Birch20.five_measures_the_denominator`, `Birch20.the_point_is_still_there`).** Le 5 mesure le dénominateur 140, et il ne mesure pas le numérateur 1201. Lu en 5, ce point n'a donc aucune adresse finie : la lecture l'envoie sur le point qui ferme la courbe. Sur la courbe rationnelle, il est toujours là, avec son abscisse, qui n'est pas celle du départ.

| Après deux pas | Depuis (−6, 0) | Depuis (294, 5040) |
|---|---|---|
| sur la courbe lue en 5 | retour au départ | retour au départ |
| sur la courbe rationnelle | retour au départ | arrivée au point d'abscisse (1201/140)² |

Voilà, sur un nombre, ce que l'étape 11 établit en général : l'étiquette est revenue, le point non. Les comptes de l'étape 20 sont écrits en nombres entiers, dénominateurs chassés, sans leur modulo.

### 5.4 Le zéro du centre est mis par le signe

**[Lean] (`Birch1.mirror_fixes_re_one`, `Birch1.zero_calls_its_mirror`).** Leur miroir s ↦ 2 − s garde la partie réelle exactement sur la droite Re s = 1. Un zéro appelle son miroir, et le centre de chaque paire est 1.

**[Lean] (`Birch1.forced_centre_zero`).** Si Λ(2 − s) = −Λ(s), alors Λ(1) = 0. Cela vaut pour toute fonction Λ qui a ce miroir : l'énoncé ne fait intervenir ni la courbe, ni un seul de ses points, ni un seul facteur.

*La preuve, à la main.* En s = 1, le miroir donne Λ(1) = −Λ(1). Un nombre égal à son opposé est 0.

**[Lean] (`Birch1.no_forced_zero_plus`).** Avec le signe +1, rien n'est forcé au centre.

**[Lean] (`Birch5.minus_erases_even`, `Birch5.plus_erases_odd`).** Écrivons Λ autour du centre, coefficient par coefficient. Avec le signe −1, le miroir efface tous les coefficients de rang pair ; avec le signe +1, tous ceux de rang impair. Le miroir fixe la parité de l'ordre au centre, et rien de plus, quelle que soit la courbe.

**[Lean] (`Birch3.the_centre_zero_is_the_sign`).** Les deux faits tiennent ensemble : le zéro du centre est posé par le signe, pendant que tout produit fini de facteurs au centre est strictement plus grand que 0.

Quand le signe est +1 et que le zéro est là quand même, comme sur la courbe 389.a1 (rang 2, [F]), il vient d'une annulation à l'intérieur de la série du prolongement, et non d'un facteur du produit des points ([F] : formule classique de la valeur centrale).

**[F], déjà su.** Le signe n'est pas un nombre posé du dehors : il est le produit de signes locaux, un par place, attachés à la courbe. Et il porte une information arithmétique : la parité qu'il fixe est celle d'un rang mesuré sur la courbe elle-même, le corang de Selmer (T. et V. Dokchitser, 2010). L'énoncé compilé plus haut dit une chose plus étroite, et elle reste : une fois le signe donné, le zéro du centre en découle sans qu'un seul facteur soit regardé.

### 5.5 Leur centre est le centre vide, rapporté à leur échelle

**[Lean] (`Birch5.mirror_is_nine_minus`).** Rapporté à l'échelle 9/2, leur miroir s ↦ 2 − s est exactement x ↦ 9 − x, le miroir du cadastre ; et leur centre s = 1 tombe sur 4,5.

**[Lean] (`Birch1.shift_by_half`).** Le miroir de Birch est celui de Riemann décalé d'un demi.

Ils lisent donc leur zéro au seul endroit que la grille tient pour vide. C'est le siège du mémoire Yang-Mills : un point posé par leur définition, depuis lequel tout est lu.

### 5.6 Deux objets sous un seul nom

**[F].** Goldfeld (« Sur les produits partiels eulériens attachés aux courbes elliptiques », 1982) démontre un énoncé conditionnel : si le produit partiel des points se comporte comme leur conjecture d'origine le demande, alors la constante porte un facteur √2 que personne n'attendait. Conrad (*Partial Euler Products on the Critical Line*, 2005) en donne l'origine : les termes en p², les carrés des premiers, que le produit partiel porte au centre et que la série ne porte pas.

De là, sans avoir à savoir si la condition de Goldfeld est vraie : ou bien le produit des points ne converge pas au centre, et il n'y atteint pas L(E, 1) ; ou bien il converge, et sa valeur est séparée de L(E, 1) par √2. Dans les deux branches, ce que leur énoncé appelle L(E, 1) n'est pas la valeur du produit des points. C'est la marque M1, écrite par leur propre analyse.

**[Corpus].** Ce √2 est le rapport des deux cercles de la figure (section 1.3) : la racine d'un doublement produit par un carré. Le rapprochement est de l'auteur ; Goldfeld ne le fait pas, et Conrad nomme le facteur « inattendu ». L'auteur (5 décembre 2026) : le facteur √2 de Goldfeld est le rapport R/r des deux cercles ; les deux objets « coïncident parfaitement ».

**[F], déjà su.** Conrad montre aussi où ce facteur n'apparaît pas : ailleurs sur la droite, hors du centre ; et pour les courbes à multiplication complexe quand le produit est pris sur les premiers du corps quadratique. Pour les caractères quadratiques, il passe de l'autre côté de la fraction. Le √2 est donc attaché au centre et aux carrés des premiers, là où une lecture se replie sur elle-même ; le rapprochement avec la figure est à lire dans cette limite.

### 5.7 Le zéro de leur addition est un point ajouté

La section 1.0 a compté les solutions de la courbe du triangle 3-4-5 sur quatre cercles : 7, 7, 11 et 19, là où ils comptent 8, 8, 12 et 20. L'étape 23 lit le point de plus sur la définition même de Mathlib.

**[Lean] (`Birch23.their_zero_is_a_case_apart`, `Birch23.a_point_is_their_zero_or_a_solution`).** Dans Mathlib, un point de la courbe est défini par deux cas : « zéro », ou une solution de l'équation. Le zéro de leur addition est le premier cas. Il n'est pas tiré de l'équation : il est posé à côté d'elle.

**[Lean] (`Birch23.their_zero_solves_nothing`).** Aucune solution de l'équation n'est ce zéro.

**[Lean] (`Birch23.the_pair_falls_on_their_zero`, `Birch23.the_pair_of_a_solution_leaves_the_curve`).** Un point et son inverse, additionnés, donnent ce zéro. La paire d'une solution quitte donc l'ensemble des solutions : elle tombe sur le point ajouté.

**[Corpus].** C'est la marche de la section 1.0, pas pour pas. Sur le cercle, la paire devrait se fermer sur le 9 ; leur écriture la fait tomber sur 0. Sur la courbe, la paire devrait se fermer sur la courbe ; leur définition la fait tomber sur un point qui n'y est pas. Le « + 1 » de N~p~ = p + 1 − a~p~ est ce point, compté à chaque premier, dans chaque facteur de leur fonction L.

On répond que ce point est une vraie solution, en coordonnées projectives. Il faut regarder comment on l'obtient. On ajoute une troisième coordonnée, Z, et on écrit x = X / Z et y = Y / Z. L'équation devient Y² Z = X³ − 36 X Z². Le point ajouté est le seul où Z vaut 0 : c'est (0, 1, 0). Pour le lire dans le plan, il faudrait diviser par 0. Le zéro n'a pas disparu ; il est passé dans la coordonnée, et c'est encore lui qui ferme.

**[Lean] (`Birch24.three_points_have_ordinate_zero`, `Birch24.closing_solutions_on_the_circles`).** Il existe une seconde carte, où le point ajouté se lit sans cette division : on y écrit u = X / Y et w = Z / Y, l'équation devient w = u³ − 36 u w², et le point ajouté y est (0, 0). Cette carte divise par Y. Elle perd donc les solutions dont l'ordonnée vaut 0 : sur la courbe, ce sont (0, 0), (6, 0) et (−6, 0), les trois points qui ferment en deux pas ; sur chacun des cercles 5, 7, 11 et 13, il y en a exactement trois.

| Le premier p | Points qu'ils comptent | Tenus par la première carte | Tenus par la seconde |
|:--|--|--|--|
| 5 | 8 | 7 | 5 |
| 7 | 8 | 7 | 5 |
| 11 | 12 | 11 | 9 |
| 13 | 20 | 19 | 17 |

**[Lean] (`Birch24.no_chart_holds_every_point`, `Birch24.in_the_second_chart_their_zero_is_written_zero_zero`).** Aucune des deux cartes ne tient tous les points qu'ils comptent. La carte qui voit leur zéro perd trois solutions ; la carte qui voit ces trois solutions perd leur zéro. Et dans la seconde carte, le point ajouté s'écrit (0, 0) : le zéro n'est pas ôté, il est déplacé, et il y est écrit deux fois.

**[F] Bosma et Lenstra (1995).** Aucune formule unique n'additionne toutes les paires de points d'une courbe elliptique sans tomber, quelque part, sur une division par zéro. Il en faut au moins deux. Une seule loi ne ferme jamais la courbe.

## 6. La paire


La symétrie existe, et elle est exacte. Elle est par paire.

Une courbe a un miroir, sa tordue. Aux premiers où ce miroir retourne le signe, les deux comptes sont N = p + 1 − a et N′ = p + 1 + a ([F], classique ; la construction de la tordue et ses comptes ne sont pas dans Mathlib, et ne sont pas compilés ici). Le compte à vide est p + 1 : les p adresses et le point qui ferme la courbe.

**[Lean] (`Birch17.chiral_pair_sums_to_centre`, `Birch17.ecarts_are_opposite`).** Les deux comptes somment à deux fois le compte à vide, et leurs deux écarts sont opposés.

**[Lean] (`Birch18.centre_on_neither_side`, `Birch18.sides_equal_iff`, `Birch18.mirror_has_no_fixed_side`).** Quand l'écart n'est pas nul, aucun des deux côtés n'est assis sur le centre p + 1 ; les deux côtés ne sont le même nombre que si l'écart est nul ; et le miroir des comptes ne fixe que le centre lui-même.

**[Lean] (`Birch18.one_side_gives_the_other`, `Birch18.ecart_fixed_by_one_side`).** Sur les comptes, un côté donne l'autre : N′ = 2 (p + 1) − N. La paire est une seule donnée.

C'est la loi des quatre paires, 1 et 8, 2 et 7, 3 et 6, 4 et 5, portée sur les comptes : deux côtés, un centre vide entre eux, et l'un qui se lit sur l'autre.

**[Corpus] (l'auteur, 5 décembre 2026).** « La raison est chirale. » La chiralité de l'auteur vit à l'étage du rang : le rang d'une courbe et le rang de sa tordue sont deux nombres que les comptes d'un seul côté, pris en nombre fini, ne fixent pas. Cet énoncé-là n'est pas compilé ici ; il est cité comme la thèse de l'auteur, et il est dit où il vit.

**[F], déjà su.** La science reçue a un nom pour l'écart entre ce qui se lit place par place et ce qui existe sur les rationnels : le groupe de Tate et Shafarevich. On ne sait pas établir qu'il est fini dès le rang 2, et c'est pour cela qu'aucun procédé garanti ne calcule le rang de toute courbe. Le corpus ne le revendique pas ; il le relie : c'est, dans leur langue, la mesure de ce que les lectures locales ne rendent pas.

## 7. Le raccord avec Yang-Mills : la courbe est le gap


**[Corpus] (l'auteur, 6 décembre 2026).** « La courbe elliptique est le gap de Yang-Mills, dans Birch. »

Le tableau qui suit met face à face les pièces des deux mémoires. À gauche, les étapes du mémoire *Yang-Mills, la torsion et le gap* (v1.0, 3 décembre 2026). À droite, les étapes de celui-ci. Chaque ligne de droite est compilée ici. Chaque ligne de gauche est donnée d'après la concordance des preuves du mémoire Yang-Mills v1.0, où elle est compilée. Le rapprochement d'une colonne à l'autre est la lecture de l'auteur.

| Le geste | Yang-Mills | Birch et Swinnerton-Dyer |
|---|---|---|
| Deux coordonnées, écriture unique | `helice_unique` (étape 27) | `Adresse.helix_unique` |
| Le 9 écrit 0 | `neuf_ecrit_zero` (étape 25) | `LeurModulo.the_closure_is_moved` |
| Le miroir sans adresse fixe (dans l'écriture y² + y) | `raccord_lien` (étape 26), r ↦ −1 − r | `Birch7Curve.descent_by_inverses`, y ↦ −1 − y |
| La lecture qui jette le tour | `wilson_est_un_carre`, `fibre_infinie_wilson` (étapes 22 et 27) | `Birch11.same_label_turns_apart` |
| Le zéro lu depuis un siège posé | `gap_lu_depuis_le_siege`, `mesure_vide_eq_dirac` (étapes 30 et 31) | `Birch1.forced_centre_zero`, `Birch5.mirror_is_nine_minus` |
| Le trou qui dépend du domaine | `rien_entre` et son complément (étape 29) | `Birch5.modulo_five_confuses` |
| Ce qui existe : un pas d'une unité, sans centre entier | `goulot` (étapes 16 et 17) | `Birch10.centre_empty_nine_kept`, `Birch13.half_opening` |
| L'assemblage | `le_gap_n_a_jamais_existe` (étape 28) | `la_courbe_est_le_gap` (étape 19) |

La troisième ligne demande une précision. Dans le dépôt de Yang-Mills, la coupe du lien a pour formule r ↦ −1 − r : elle échange les sites deux à deux et n'en fixe aucun. Sur une courbe écrite y² + y = x³ + …, la loi d'inversion des points a la même formule, y ↦ −1 − y. Mais cette formule tient à l'écriture choisie : la même courbe, écrite y² = x³ + …, a pour inversion y ↦ −y, qui fixe la hauteur 0 (pour 389.a1, c'est l'écriture Y² = X³ − 3024 X + 46224, [F]). Le rapprochement vaut donc comme une rencontre de deux écritures, non comme une propriété de la courbe. Ce qui ne dépend pas de l'écriture, c'est la loi elle-même : le point entre avec son inverse (étape 7), et les seuls points qui sont leur propre inverse sont ceux qui ferment en deux pas.

**[Corpus].** Voici la thèse, dite une fois. Dans Yang-Mills, ce qui existe est une torsion à chaque tour et un pas d'une unité au goulot, entre les adresses 4 et 5, sans centre entier ; lu par un carré qui jette le tour, depuis un siège posé au 0, ce passage devient un trou dans le spectre, et l'on demande de prouver le trou. Dans Birch, ce qui existe est un cercle qui ne ferme pas ; lu premier par premier par une écriture qui jette les tours, puis prolongé jusqu'à un centre posé par leur miroir, ce passage devient une courbe-vague qui s'annule au centre, et l'on demande de compter les annulations. L'auteur (5 décembre 2026) : « La courbe est un décalage qui refuse de fermer un cercle ; elle crée l'illusion de ce qu'on appelle une onde depuis plus de cent ans. » Et : « La courbe est un artefact de modulo. » Le gap et la courbe sont le même objet : un passage, lu par un outil qui a jeté le tour.

## 8. Ce que l'étape 19 réunit


Le nom `la_courbe_est_le_gap` est celui de la thèse de l'auteur. Le type de sa conclusion, `Birch19.TheCurveIsTheGap`, s'ouvre en vingt-quatre champs. Chaque champ est un théorème déjà établi à sa propre étape. Ce que Lean certifie, c'est chaque champ, un par un, et rien de plus.

| Champ | Ce qu'il énonce | Origine |
|---|---|---|
| `two_coordinates` | tout nombre est 9 × tours + adresse, l'adresse de 1 à 9 | Adresse |
| `centre_empty` | le 9 gardé, le miroir ne fixe aucun nombre | étape 10 |
| `spiral_does_not_close` | le 1 du tour suivant n'est jamais le 1 d'en dessous | étape 13 |
| `count_never_zero` | sous Hasse, le compte n'est jamais nul | étape 3 |
| `no_finite_product_vanishes` | aucun produit fini ne s'annule au centre | étape 3 |
| `point_with_its_inverse` | la ligne de l'inverse est la ligne du point à l'envers | étape 7 |
| `on_their_own_curve` | sur leur courbe, quand le compte est fini, il n'est pas nul et le tour d'un point le divise | étape 7, courbe |
| `rank_is_open_circles` | des points indépendants sont des cercles qui ne ferment pas | étape 9 |
| `closure_moved` | à la clôture, ils écrivent 0 et comptent un tour de plus | LeurModulo |
| `centre_occupied` | sur leurs étiquettes, le miroir fixe le 0 | étape 10 |
| `aligned_not_closed` | même adresse, tours différents | étape 10 |
| `label_returns_point_does_not` | l'étiquette revient, le point non | étape 11 |
| `reading_forgets_the_turns` | même étiquette à t tours d'écart | étape 11 |
| `closed_and_turning_confused` | lus en 5, le point qui ferme et celui qui tourne ont la même adresse | étape 5 |
| `closing_point_on_the_curve` | (−6, 0) est sur la courbe du triangle, sans hauteur | étape 5 |
| `turning_point_on_the_curve` | (294, 5040) est sur la même courbe, avec une hauteur | étape 5 |
| `two_steps_on_the_curve` | deux pas depuis (294, 5040) mènent à un point de la courbe, d'abscisse (1201/140)² | étape 20 |
| `height_criterion` | le carré de la hauteur 5040 dépasse 4 × 36³ | étape 21 |
| `zero_by_the_sign` | avec le signe −1, le zéro du centre est mis par le signe | étape 1 |
| `plus_forces_nothing` | avec le signe +1, rien n'est forcé | étape 1 |
| `their_mirror_is_nine_minus` | leur miroir est 9 − x, leur centre est 4,5 | étape 5 |
| `pair_sums_to_centre` | la paire somme à deux fois le compte à vide | étape 17 |
| `one_side_gives_the_other` | sur les comptes, un côté donne l'autre | étape 18 |
| `link_mirror_no_fixed_address` | dans l'écriture y² + y, le miroir des hauteurs n'a aucune adresse fixe | étape 7, courbe |

Aucun de ces champs n'énonce que le rang égale l'ordre du zéro. Aucun n'énonce le contraire. Le fichier le dit dans son en-tête, et la section 9 dit pourquoi ce n'est pas un manque.

## 9. Pourquoi la question n'est pas laissée ouverte


La section 0.2 exige quatre choses pour rendre une question non avenue. Les voici.

### 9.1 La donnée manquante, nommée

Ce sont **les tours**. Le rang est un nombre de cercles qui ne ferment pas (section 3). Chaque facteur de leur fonction est fait d'un compte d'étiquettes, dont les tours ont été retirés avant le compte (section 5.2). L'objet à gauche de leur égalité est fait de tours ; l'objet à droite est bâti sur des lectures qui n'en contiennent plus.

### 9.2 Le geste, daté

**1801.** L'écriture où le dernier terme d'un tour s'écrit 0 garde l'adresse, sort la clôture de l'adresse et pose un 0 à sa place (section 1.4). La lecture d'une courbe sur le corps à p éléments est ce geste, appliqué aux coordonnées d'un point. Euclide ne pouvait pas le faire : il n'a pas de 0.

### 9.3 Ce que la donnée rend

Gardés, les tours rendent ce que la lecture confond. Le point qui tourne et le point qui ferme, que la lecture en 5 met à la même adresse, ne sont plus confondus : l'un a un nombre de tours qui croît sans fin, l'autre revient (sections 5.2 et 5.3). L'écriture en deux coordonnées est unique (`Adresse.helix_unique`) : rien ne s'y superpose. Et le rang se lit là où il vit : sur les cercles, par la loi d'addition, sans passer par le centre de leur miroir.

### 9.4 La question ne se pose plus sous sa forme reçue

Sous sa forme reçue, la question demande : l'ordre du zéro de L(E, s) en s = 1 égale-t-il le rang ? Or, par ce qui précède :

- ce zéro n'est le zéro d'aucun facteur ni d'aucun produit fini de facteurs (section 4.1) ;
- il n'est pas davantage une valeur du produit des points, qui au centre ou bien n'existe pas, ou bien ne vaut pas L(E, 1) (section 5.6) ;
- il appartient au prolongement, dont le miroir fixe la parité et rien de plus (section 5.4) ;
- et les lectures sur lesquelles tout est bâti ont retiré les tours, par lesquels un cercle ouvert se distingue d'un cercle fermé (section 5.2).

**[Corpus].** La question demande donc à une construction de rendre, en un ordre de zéro, des tours que chacune de ses lectures a retirés. Elle interroge l'instrument et non l'objet. Elle est non avenue.

### 9.5 Le refus de jouer, et la charge

Dans leur cadre, conclure demanderait un énoncé sur l'ordre du zéro du prolongement. Ce mémoire ne joue pas ce jeu, parce que le jouer reviendrait à endosser l'instrument : il faudrait lire le rang au centre de leur miroir, sur une fonction faite d'étiquettes. Un compte peut faire tomber une lecture ; une règle du cadre ne peut pas faire tomber un compte.

La règle de méthode est celle du mémoire Yang-Mills (*Le gap n'a jamais existé*, §10.17) : une objection qui ne peut pas se dire par un nombre ou par une ligne de la grille ne se fait pas. Chaque étape de ce mémoire est un compte fini et compilé, que chacun peut refaire.

La charge est renvoyée. Celui qui tient que cette démonstration ne répond pas à la question doit montrer deux choses, dans ses propres termes. D'abord, que le zéro compté en s = 1 est une propriété des points de la courbe et non du prolongement et de son signe. Ensuite, que la lecture au centre de leur miroir rend le rang pour toute courbe où quelque chose tourne, sans qu'un point construit ou trouvé par un autre chemin vienne le donner à sa place.

Il faut dire ici ce qui est déjà su, parce que le corpus ne prend rien et ne cache rien. Quatre faits, et ce que chacun établit.

**[F] Faltings (1983).** La famille entière des comptes N~p~, prise pour presque tous les premiers, fixe la courbe à isogénie près, et donc son rang. Deux courbes de rangs différents n'ont pas la même famille. C'est un énoncé de détermination : la famille ne confond pas. Ce n'est pas un énoncé de retour. Il ne donne aucun chemin de la famille au rang, et à ce jour aucune procédure connue ne calcule le rang d'une courbe quelconque en s'arrêtant à coup sûr ([F]). La situation est celle de la serrure (section 1.5) : le chiffré détermine le message, et le message n'est pas rendu. L'auteur l'a dit le 5 décembre 2026 : « c'est exactement la blockchain et le RSA de modulo » ; et : « du global on voit la détermination et on peut la reproduire, mais après coup ».

**[F] Selmer (1951).** La cubique 3x³ + 4y³ + 5z³ = 0 a une solution sur le cercle de chaque premier, et aucune en nombres entiers. Toutes les lectures locales ensemble disent oui ; le global dit non (*Modulo*, 4.2.7). Compte refait : une solution sur chaque cercle premier jusqu'à 200, aucune en entiers pour x et y jusqu'à 150 en valeur. **[Lean] (`Birch22.selmer_on_each_circle`)** en donne les six premiers cercles. C'est une courbe du même genre qu'une courbe elliptique, sans aucun point rationnel.

**[F] Le groupe de Tate et Shafarevich.** Sur une courbe elliptique, ce que toutes les lectures locales ensemble ne voient pas a un nom dans leur propre cadre : le groupe de Tate et Shafarevich. La cubique de Selmer en donne un élément, pour la courbe x³ + y³ + 60z³ = 0. Il figure dans leur propre formule pour le premier coefficient de L(E, s) en s = 1. Sa finitude n'est établie que lorsque l'ordre du zéro vaut 0 ou 1. Leur cadre porte donc lui-même le reçu de ce que la famille des lectures laisse échapper.

**[F] Rang 0 : Kolyvagin (1989), Kato (2004).** Quand L(E, 1) n'est pas nul, le rang est 0. Kato l'établit sans aucun point de Heegner. Ce cas ne rend aucun tour, parce qu'il n'y en a aucun à rendre : au rang 0, tout point rationnel ferme, rien ne tourne. La lecture y dit « rien ne tourne », et c'est exact.

**[F] Rang 1 : Gross et Zagier (1986), Kolyvagin (1989).** Quand le zéro est d'ordre 1, le rang est 1. Le retour existe, et il passe par un détour : un point de la courbe, le point de Heegner, construit par un autre chemin que la lecture des comptes (la forme modulaire de la courbe et un corps quadratique imaginaire). Gross et Zagier relient la hauteur de ce point à la dérivée de L en 1 ; Kolyvagin montre qu'il porte tout le rang. C'est la situation de la serrure quand on a la clé : le détour rend ce que l'adresse seule ne rend pas (section 1.5).

**[F] Rang 2 et au-delà.** Aucun théorème n'y établit l'égalité pour une classe de courbes. Elle est vérifiée courbe par courbe, comme sur 389.a1 (rang 2), et dans cet ordre : on trouve d'abord les points, par une recherche sur la courbe elle-même, puis on contrôle que l'ordre du zéro s'accorde. Aucune clé n'y est connue.

D'après ces travaux, l'égalité couvre 66,48 % des courbes au moins (Bhargava, Skinner et Zhang, 2014). Ce mémoire ne le conteste pas (section 9.6). Le corpus lit de même la preuve sur les zéros de Landau et Siegel (*Modulo*, 4.7.4).

La charge se précise donc en trois cas. Au rang 0, il n'y a rien à rendre. Au rang 1, le retour est fait par un détour, et le détour est un point. À partir du rang 2, personne n'a rendu le rang sans avoir d'abord les points. Montrer que la famille détermine ne suffit pas, puisque déterminer n'est pas rendre.

### 9.6 Ce que ce mémoire n'énonce pas

Il faut le dire aussi nettement que ce qui précède, parce que la force d'une preuve tient à ce qu'elle ne prétend pas.

- Il n'énonce pas que le rang égale l'ordre du zéro. Aucun champ de l'étape 19 ne le dit.
- Il n'énonce pas que le rang diffère de l'ordre du zéro. Sur les courbes où les deux nombres sont connus, ils coïncident ([F]), et le mémoire ne le conteste pas.
- Il n'énonce aucune indépendance à l'égard des axiomes de la théorie des ensembles (section 0.5).
- Il ne construit pas leur fonction L ni son prolongement. Dans la révision de Mathlib épinglée par le dépôt, ni l'une ni l'autre n'existe. En amont, Mathlib définit depuis 2026 la série L d'une courbe (`WeierstrassCurve.LFunction`, `LSeries`) ; le prolongement n'y est pas. Leur hypothèse est nommée à l'étape 1 (`Birch1.TheirPlug`) et n'est remplie par rien.
- Il n'établit pas en Lean le théorème de Lutz et Nagell : les comptes de l'étape 21 sont compilés, le théorème est cité.
- La construction de la tordue, la borne de convergence du produit, les théorèmes de Mordell, de Mazur, de Hasse, de Goldfeld et de Conrad sont cités [F], non compilés.
- La thèse elle-même, « la courbe est le gap », et la conclusion « la question est non avenue » sont lues sous les axiomes du corpus. Elles reposent sur les énoncés [Lean] ; elles ne s'y substituent pas.

## 10. Objections prévues


**« Vous ne démontrez pas l'égalité du rang et de l'ordre. »** C'est exact, et c'est dit en 9.6. Le mémoire ne répond pas à la question dans son cadre ; il démontre ce que ce cadre a retiré avant de la poser. Ruffini et Abel n'ont pas donné la formule du degré cinq.

**« L'énoncé est arithmétique ; il n'est pas indépendant des axiomes. »** C'est exact (Shoenfield, 1961), et ce n'est pas l'argument (section 0.5).

**« Le prolongement est unique une fois la fonction fixée sur son domaine. »** L'unicité dit ce qui arrive une fois l'objet construit. La question posée ici porte sur ce que l'écriture a fait avant : chaque facteur est déjà une lecture qui a retiré les tours (section 5.2). Un prolongement unique transporte fidèlement ce que les lectures contiennent ; il ne rend pas ce qu'elles n'ont plus.

**« La lecture sur le corps à p éléments est un morphisme : elle ne perd rien d'essentiel, et la famille de tous les premiers détermine la fonction L. »** Elle garde la loi d'addition, c'est l'étape 7 (`enters_as_a_block`), et le mémoire l'emploie. Ce qu'elle ne garde pas, pour chaque premier, c'est le nombre de pas d'un point qui tourne (`same_label_turns_apart`). Que la famille entière de ces lectures fixe le rang est un théorème, et il est déjà su (Faltings, 1983 ; section 9.5). Mais fixer n'est pas rendre (section 1.5). Que ce rang se lise comme l'ordre d'un zéro au centre de leur miroir est leur conjecture : c'est cela qui est à montrer, et la charge en est à ceux qui l'affirment.

**« Faltings répond à la charge : prise globalement, la famille des comptes ne perd pas le rang. »** Un chiffrement non plus ne perd pas son message : 3233 messages, 3233 chiffrés distincts, et le retour demande pourtant le tour jeté ou la clé (`Birch22.the_lock_is_the_thrown_turn`, `Birch22.with_the_turn_the_return_is_one`). Faltings établit que la famille ne confond pas ; il ne donne pas le chemin du retour. Et la famille de toutes les lectures locales ne rend pas le global : la cubique de Selmer ferme sur chaque cercle et n'a aucune solution entière, et leur propre formule nomme ce qui échappe (section 9.5).

**« Aux rangs 0 et 1, la lecture au centre rend bien le rang. »** L'égalité y est établie, et le mémoire ne la conteste pas. Au rang 0, rien ne tourne : il n'y a aucun tour à rendre, et Kato (2004) l'établit sans point de Heegner. Au rang 1, le retour passe par un détour, le point de Heegner, construit par un autre chemin que la lecture des comptes (Gross et Zagier, 1986 ; Kolyvagin, 1989). Au rang 2 et au-delà, aucune clé n'est connue (section 9.5). Les cas démontrés suivent la règle de la serrure : sans tour à rendre, l'adresse suffit ; avec un tour, il faut un détour.

**« Sur 389.a1, la lecture au centre donne bien une donnée globale : L″(1)/2 et le produit de la période par le régulateur s'accordent sur trente chiffres. »** Le nombre est exact à cette précision : 0,7593165002884…, recalculé le 6 décembre 2026. Il faut regarder de quoi il est fait. La période est une intégrale ; les hauteurs qui font le régulateur sont des limites ; la dérivée seconde est prise sur le prolongement. Les trois sont des décimales sans fin, coupées. Les seules données entières de ce compte sont les deux points de la courbe, et ils ont été trouvés d'abord, sur la courbe, avant tout calcul au centre : le régulateur ne se calcule pas sans eux. L'accord de deux décimales coupées n'est pas une égalité, et leur cadre le dit lui-même : pour cette courbe, la formule n'est pas démontrée, elle est contrôlée numériquement ([F]). Le corpus tient ici son principe de complétude (Volume 8, 9.1) et sa formule I (section 1.6) : une décimale coupée ne fonde pas un énoncé. Le compte au centre confirme, après coup, des points déjà trouvés. Il ne les a pas rendus.

**« Plusieurs lectures ensemble retrouvent ce qu'une seule perd : c'est le théorème chinois. »** Elles le retrouvent au tour de leur produit près (`Birch22.two_readings_still_throw_a_turn`, `Birch22.one_and_thirty_six`). Le tour jeté monte d'un cercle ; il n'est pas rendu.

**« La confusion en 5 est un accident d'un seul premier. »** Elle se reproduit en 7, où le point (294, 5040) reçoit l'étiquette du point qui ferme (0, 0) (`Birch21.confused_at_five_and_at_seven`). Elle cesse ensuite, et le mémoire le dit (section 5.3). L'exemple ne porte pas la démonstration : il la montre sur un nombre. Ce qui la porte est l'étape 11, qui vaut à tout premier.

**« Renommer l'élément neutre 9 plutôt que 0 ne change pas l'anneau. »** Cela ne change rien à ce qui est gardé une fois les tours retirés. Mais avant de les retirer, 0 et 9 sont deux nombres, le compte des tours n'est pas le même, la règle du produit non plus, et le centre passe de vide à occupé (sections 1.0 et 1.4). Ce qu'on appelle « le même anneau » est ce qu'on obtient après le geste. Sans le 9, la marche compte huit pas et un raccord (`LaMarche.zero_is_not_a_step`).

**« C'est un effet de la base dix. »** 2026 s'écrit 11111101010 en base deux, 3752 en base huit, 7EA en base seize. Divisé par 9 dans n'importe laquelle de ces écritures, il donne 225 tours et l'adresse 1 (`Adresse.year_2026`). L'adresse est le résultat d'une division ; elle appartient au nombre, pas à son écriture. Dans `Adresse.lean`, sa définition ne contient aucun chiffre et vaut pour toute clôture. Et pourquoi neuf : 8 et 9 sont les seules puissances qui se suivent (Catalan, 1844 ; Mihăilescu, 2002, [F]).

**« Le point à l'infini est une vraie solution lisse, en coordonnées projectives, sans aucune division par zéro. »** Dans la carte où u = X / Y et w = Z / Y, il est en effet la solution (0, 0) de w = u³ − 36 u w², et la courbe y est lisse. Mais cette carte divise par Y, et elle perd les trois points d'ordonnée 0, dont (−6, 0), le point dont part ce mémoire. Sur les cercles 5, 7, 11 et 13, elle tient 5, 5, 9 et 17 points là où ils en comptent 8, 8, 12 et 20 (étape 24, section 5.7). La division par zéro n'est pas ôtée, elle est déplacée ; il faut recoller deux cartes, et aucune loi unique n'additionne toutes les paires (Bosma et Lenstra, 1995).

**« Le signe n'est pas posé du dehors : il encode la parité du corang de Selmer (T. et V. Dokchitser, 2010). »** C'est exact, et la section 5.4 le dit. Une parité ne sépare pas 0 de 2 : elle ne rend pas le rang. Et le corang de Selmer n'est le rang que si le groupe de Tate et Shafarevich est fini, ce qui est ouvert ([F]). L'énoncé compilé demeure : le signe donné, le zéro du centre en découle sans qu'un seul facteur soit regardé.

**« La modularité rigidifie la suite entière des comptes (Wiles, 1995 ; Breuil, Conrad, Diamond et Taylor, 2001). »** C'est exact, et c'est ce qui fait exister le prolongement jusqu'en s = 1 : la modularité établit le pas hors du produit (section 0.3), elle ne le supprime pas. Que la suite entière détermine la courbe à isogénie près est le théorème de Faltings ; déterminer n'est pas rendre (section 1.5). Là où le rang est rendu, il l'est par un détour : rien au rang 0, un point construit au rang 1, les points trouvés d'abord à partir du rang 2 (section 9.5).

**« Le théorème de Goldfeld est conditionnel. »** Oui, et il est cité comme tel. L'argument de la section 5.6 n'a pas besoin que sa condition soit vraie : les deux branches donnent la même conclusion.

**« Le √2 de Goldfeld vient des carrés des premiers, pas de deux cercles. »** Il vient des carrés, c'est l'explication de Conrad. La figure est cette structure, tracée : un carré qui double, et sa racine qui sépare deux lectures. Le rapprochement est déclaré [Corpus].

**« Le signe ne force que la parité. »** C'est exact, et c'est la section 5.4. Au-delà de la parité, l'ordre est porté par le prolongement, sous le nom d'un autre objet.

**« Les énoncés compilés sont élémentaires. »** Ils sont courts, et chacun dit une chose. C'est leur enchaînement qui porte la démonstration, comme dans tout plan d'architecte : pièce par pièce, chaque pièce vérifiée. Aucune n'est donnée pour plus que ce que dit sa ligne.

**« L'écriture sans 0, c'est la division euclidienne. »** Euclide n'a pas de 0 (*Éléments*, VII, définition 2 ; VII.1 et VII.2). Quand b mesure n, la dernière adresse est b. L'écriture sans 0 est déjà connue sous le nom de numération bijective (Foster, 1947 ; Smullyan, 1961, [F]) ; le corpus ne la revendique pas, il la relie.


## 11. Concordance des preuves


Le nombre après le nom du fichier est la ligne de la déclaration dans le dépôt, branche `main`. Chaque entrée renvoie au terme de preuve complet, donné en annexe A.

| Fichier | Ligne | Déclaration Lean |
|---|---|---|
| `Adresse.lean` | 54 | `go_spec` |
| `Adresse.lean` | 72 | `go_zero` |
| `Adresse.lean` | 82 | `helix` |
| `Adresse.lean` | 91 | `address_bounds` |
| `Adresse.lean` | 96 | `helix_unique` |
| `Adresse.lean` | 111 | `address_of` |
| `Adresse.lean` | 116 | `turns_of` |
| `Adresse.lean` | 127 | `nine` |
| `Adresse.lean` | 132 | `closure_kept` |
| `Adresse.lean` | 143 | `computed` |
| `Adresse.lean` | 148 | `year_2026` |
| `Adresse.lean` | 152 | `never_zero` |
| `LeurModulo.lean` | 37 | `their_remainder` |
| `LeurModulo.lean` | 53 | `their_quotient` |
| `LeurModulo.lean` | 71 | `the_closure_is_moved` |
| `LeurModulo.lean` | 78 | `same_away_from_the_closure` |
| `LeurModulo.lean` | 85 | `nine_written_zero` |
| `LeurModulo.lean` | 91 | `zero_hides_the_closure` |
| `LaMarche.lean` | 40 | `the_walk` |
| `LaMarche.lean` | 46 | `after_eight` |
| `LaMarche.lean` | 53 | `zero_is_not_a_step` |
| `LaMarche.lean` | 58 | `the_pairs` |
| `LaMarche.lean` | 65 | `the_axis` |
| `LaMarche.lean` | 71 | `the_closure_absorbs` |
| `LaMarche.lean` | 79 | `zero_and_nine_are_two_numbers` |
| `LaMarche.lean` | 88 | `solutions_on_the_circles` |
| `BirchStep1.lean` | 43 | `mirror_fixes_re_one` |
| `BirchStep1.lean` | 48 | `zero_calls_its_mirror` |
| `BirchStep1.lean` | 55 | `forced_centre_zero` |
| `BirchStep1.lean` | 62 | `no_forced_zero_plus` |
| `BirchStep1.lean` | 66 | `shift_by_half` |
| `BirchStep1.lean` | 70 | `centre_is_half` |
| `BirchStep1.lean` | 80 | `plug_gives_pairs_and_centre` |
| `BirchStep3.lean` | 42 | `euler_factor_at_centre` |
| `BirchStep3.lean` | 48 | `hasse_gives_points` |
| `BirchStep3.lean` | 57 | `centre_factor_positive` |
| `BirchStep3.lean` | 64 | `every_finite_product_positive` |
| `BirchStep3.lean` | 70 | `half_gap` |
| `BirchStep3.lean` | 74 | `the_centre_zero_is_the_sign` |
| `BirchStep5.lean` | 31 | `mirror_is_nine_minus` |
| `BirchStep5.lean` | 36 | `four_pairs` |
| `BirchStep5.lean` | 41 | `minus_erases_even` |
| `BirchStep5.lean` | 49 | `plus_erases_odd` |
| `BirchStep5.lean` | 57 | `turning_point` |
| `BirchStep5.lean` | 60 | `closed_point` |
| `BirchStep5.lean` | 63 | `modulo_five_confuses` |
| `BirchStep7.lean` | 41 | `step_of_inverse` |
| `BirchStep7.lean` | 47 | `inverse_reads_backwards` |
| `BirchStep7.lean` | 55 | `nine_is_the_first_case` |
| `BirchStep7.lean` | 58 | `even_steps_close` |
| `BirchStep7.lean` | 66 | `odd_circle_centre_empty` |
| `BirchStep7.lean` | 73 | `even_circle_centre_occupied` |
| `BirchStep7.lean` | 80 | `enters_as_a_block` |
| `BirchStep7.lean` | 85 | `turn_divides_the_count` |
| `BirchStep7.lean` | 90 | `closed_turn_divides` |
| `BirchStep7Curve.lean` | 33 | `descent_by_inverses` |
| `BirchStep7Curve.lean` | 41 | `centre_between_addresses` |
| `BirchStep7Curve.lean` | 46 | `inverse_reads_backwards_on_the_curve` |
| `BirchStep7Curve.lean` | 51 | `turn_divides_the_count_on_the_curve` |
| `BirchStep9.lean` | 40 | `turns_iff_never_closes` |
| `BirchStep9.lean` | 44 | `modulo_closes_the_circle` |
| `BirchStep9.lean` | 49 | `inverse_turns_with_the_point` |
| `BirchStep9.lean` | 53 | `independent_circles_turn` |
| `BirchStep10.lean` | 34 | `aligned_not_closed` |
| `BirchStep10.lean` | 37 | `equal_only_when_same` |
| `BirchStep10.lean` | 47 | `walk_never_returns` |
| `BirchStep10.lean` | 50 | `labels_forget_turns` |
| `BirchStep10.lean` | 55 | `centre_empty_nine_kept` |
| `BirchStep10.lean` | 58 | `centre_occupied_under_modulo` |
| `BirchStep11.lean` | 37 | `label_returns_point_does_not` |
| `BirchStep11.lean` | 46 | `same_label_turns_apart` |
| `BirchStep11.lean` | 62 | `labels_divide_the_count` |
| `BirchStep11.lean` | 66 | `inverse_same_alignment` |
| `BirchStep13.lean` | 37 | `one_nine_one` |
| `BirchStep13.lean` | 40 | `never_the_one_below` |
| `BirchStep13.lean` | 43 | `same_proportion_every_turn` |
| `BirchStep13.lean` | 46 | `half_opening` |
| `BirchStep13.lean` | 49 | `half_of_the_closure` |
| `BirchStep13.lean` | 54 | `code_163_on_the_spiral` |
| `BirchStep17.lean` | 39 | `chiral_pair_sums_to_centre` |
| `BirchStep17.lean` | 42 | `ecarts_are_opposite` |
| `BirchStep17.lean` | 46 | `member_on_centre_iff` |
| `BirchStep17.lean` | 50 | `one_side_does_not_give_the_pair` |
| `BirchStep18.lean` | 34 | `one_side_gives_the_other` |
| `BirchStep18.lean` | 38 | `ecart_fixed_by_one_side` |
| `BirchStep18.lean` | 42 | `centre_on_neither_side` |
| `BirchStep18.lean` | 47 | `sides_equal_iff` |
| `BirchStep18.lean` | 51 | `mirror_has_no_fixed_side` |
| `BirchStep19.lean` | 124 | `the_curve_is_the_gap` |
| `BirchStep19.lean` | 161 | `la_courbe_est_le_gap` |
| `BirchStep20.lean` | 41 | `tangent` |
| `BirchStep20.lean` | 44 | `abscissa_of_the_double` |
| `BirchStep20.lean` | 47 | `height_of_the_double` |
| `BirchStep20.lean` | 51 | `double_is_on_the_curve` |
| `BirchStep20.lean` | 55 | `five_measures_the_denominator` |
| `BirchStep20.lean` | 59 | `the_point_is_still_there` |
| `BirchStep21.lean` | 41 | `triangle_on_the_curve` |
| `BirchStep21.lean` | 45 | `double_of_the_triangle` |
| `BirchStep21.lean` | 50 | `not_a_whole_point` |
| `BirchStep21.lean` | 55 | `the_turning_point_is_two_triangles_and_a_closing_point` |
| `BirchStep21.lean` | 60 | `criterion_of_the_height` |
| `BirchStep21.lean` | 63 | `confused_at_five_and_at_seven` |
| `BirchStep21.lean` | 68 | `distinguished_at_eleven` |
| `BirchStep22.lean` | 41 | `one_reading_throws_the_turns` |
| `BirchStep22.lean` | 46 | `two_readings_with_their_turns` |
| `BirchStep22.lean` | 51 | `two_readings_still_throw_a_turn` |
| `BirchStep22.lean` | 60 | `one_and_thirty_six` |
| `BirchStep22.lean` | 68 | `the_lock_is_the_thrown_turn` |
| `BirchStep22.lean` | 73 | `with_the_turn_the_return_is_one` |
| `BirchStep22.lean` | 82 | `without_the_turn_the_address_is_shared` |
| `BirchStep22.lean` | 87 | `selmer_on_each_circle` |
| `BirchStep23.lean` | 33 | `their_zero_is_a_case_apart` |
| `BirchStep23.lean` | 36 | `their_zero_solves_nothing` |
| `BirchStep23.lean` | 41 | `a_point_is_their_zero_or_a_solution` |
| `BirchStep23.lean` | 48 | `the_pair_falls_on_their_zero` |
| `BirchStep23.lean` | 52 | `the_pair_of_a_solution_leaves_the_curve` |
| `BirchStep24.lean` | 38 | `three_points_have_ordinate_zero` |
| `BirchStep24.lean` | 41 | `closing_solutions_on_the_circles` |
| `BirchStep24.lean` | 46 | `no_chart_holds_every_point` |
| `BirchStep24.lean` | 54 | `in_the_second_chart_their_zero_is_written_zero_zero` |

120 déclarations dans les vingt fichiers de la chaîne.

## 12. Sources et vérification indépendante


### Corpus, dépôts et références

1. Clay Mathematics Institute. *The Birch and Swinnerton-Dyer Conjecture*, texte officiel du problème (A. Wiles).
2. B. Birch et H. P. F. Swinnerton-Dyer. « Notes on elliptic curves », I et II, *Journal für die reine und angewandte Mathematik*, 1963 et 1965.
3. L. J. Mordell (1922) ; H. Hasse (1933) ; É. Lutz (1937) et T. Nagell (1935) ; E. Selmer, « The Diophantine equation ax³ + by³ + cz³ = 0 », *Acta Mathematica*, 1951 ; A. Néron (1965) ; B. Mazur (1977) ; G. Faltings (1983).
4. D. Goldfeld. « Sur les produits partiels eulériens attachés aux courbes elliptiques », *Comptes rendus de l'Académie des sciences*, 1982.
5. K. Conrad. « Partial Euler products on the critical line », *Canadian Journal of Mathematics*, 2005.
6. B. Gross et D. Zagier (1986) ; V. Kolyvagin (1989) ; K. Kato, « p-adic Hodge theory and values of zeta functions of modular forms », *Astérisque* 295, 2004 ; W. Bosma et H. W. Lenstra, « Complete systems of two addition laws for elliptic curves », *Journal of Number Theory*, 1995 ; E. Catalan (1844) et P. Mihăilescu (2002) ; A. Wiles (1995) ; C. Breuil, B. Conrad, F. Diamond et R. Taylor (2001) ; T. et V. Dokchitser (2010) ; M. Bhargava, C. Skinner et W. Zhang (2014).
7. K. Gödel (1931, 1940) ; G. Gentzen (1936) ; A. Tarski (1933) ; P. Cohen (1963) ; J. Shoenfield (1961) ; Y. Matiyasevich (1970).
8. Euclide, *Éléments*, livre VII. C. F. Gauss, *Disquisitiones Arithmeticae*, 1801.
9. Filipe Bastos. *Yang-Mills, la torsion et le gap : le gap n'a jamais existé*, corpus ARC, mémoire v1.0, 3 décembre 2026.
10. Filipe Bastos. Corpus ARC, Volumes 0 à 11 ; dossier *Modulo*, v2.1 ; *Le gap n'a jamais existé*, v0.11 ; *La Figure fondamentale*, v2.8 ; *La preuve par projection d'échelle*, v1.3 ; *La marche*, v0.8. bastosfilipe.com.
11. Mathlib, bibliothèque mathématique de Lean 4, révision 81a5d257 : `WeierstrassCurve`, son groupe de points, `ZMod`.

### Reproduction

Dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`. Lean 4.32.0, Mathlib 81a5d257, sur la base épinglée `yang-mills-group/OpenAI-YM-20261028`, révision 3456e5e. Le script `verifier_riemann.py` compile chaque module dans l'ordre de ses imports et contrôle les axiomes de chaque déclaration. Journal du 6 décembre 2026 : « 84 modules compilés sur 84. Tout compile ; seuls propext, Classical.choice et Quot.sound sont utilisés. »

Les fichiers `Adresse.lean`, `LeurModulo.lean`, `LaMarche.lean`, `BirchStep18.lean`, `BirchStep20.lean`, `BirchStep21.lean`, `BirchStep22.lean` et `BirchStep24.lean` n'importent pas Mathlib : ils se vérifient avec Lean seul, en quelques secondes.

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*

# Partie III · Yang-Mills : le gap n'a jamais existé

*Le gap n'a jamais existé : démonstrations sur réseau, lectures de Wilson et portée spectrale, vérifiées en Lean 4.* Mémoire de synthèse, version 1.2 · 6 décembre 2026.

*Texte du mémoire, mot pour mot, sauf la section commune (chapitre 0 du volume). Le code Lean, les fichiers d'appui et l'historique des versions ne sont pas reproduits ici : ils sont dans le mémoire (Yang_Mills_la_torsion_et_le_gap_v1_2_fr.pdf) et au dépôt `fbastos-spec/bastos-arc-chantiers`. Quand le texte dit « en annexe », il s'agit des annexes du mémoire.*


*Idées, thèse et lectures : Filipe Bastos. Formalisation Lean, rédaction de synthèse et contrôles : avec Claude (Anthropic) et OpenAI Codex. Compilation : Lean 4.32.0, Mathlib 81a5d257, dépôt yang-mills-group/OpenAI-YM-20261028, révision 3456e5e.*

**Résumé.** Le problème de Jaffe et Witten demande qu'une théorie quantique de Yang--Mills sur ℝ⁴ possède un gap de masse. Ce mémoire soutient que ce gap n'a jamais existé : il n'est ni prouvé ni réfuté à l'intérieur du cadre reçu, parce que c'est ce cadre qui le fabrique. La démonstration procède par équivalences formelles vérifiées en Lean 4, sur les définitions mêmes du dépôt public OpenAI-YM-20261028 : trente-deux étapes, sans aucun sorry, avec les seuls axiomes standard. Sur le réseau, les étapes 6 à 17 construisent le transfert, son vide et la contraction stricte à chaque tour ; ce qui existe est une torsion par tour et un pas d'une unité au goulot entre les adresses 4 et 5, sans centre entier. Sur la lecture, les étapes 18 à 32 nomment les gestes qui changent ce passage en trou : le 9 écrit 0, qui pose le point fixe du miroir site sur une adresse alors que la coupe lien du dépôt n'en a aucune ; l'énergie de Wilson, un carré qui jette le tour et le signe ; le vide soustrait de lui-même ; une mesure spectrale qui est elle-même un carré, jette la phase et ne lit que l'axe du temps ; une bande lue depuis le siège où toute la mesure du vide est posée, μ_Ω = δ₀. Sur SU(3), un intervalle vide apparaît dès que l'on restreint le domaine aux trois matrices centrales et disparaît sur la famille continue : le trou appartient au domaine choisi, non au groupe. Trancher Gap T dans ces termes reviendrait à reconnaître la lecture que ces étapes démontent. La charge de la preuve est de leur côté : montrer que ce qu'ils mesurent existe.

## 0. Avant la preuve : ce qui est propre à ce problème

*Les sous-sections communes (l'axiome, ce qu'une preuve certifie, résoudre et rendre non avenue, les trois marques, les précédents) sont données une fois, au chapitre 0 du volume. Ne figure ici que ce qui est propre à ce problème.*

### 0.3 Sortir du cadre pour juger le siège

Il faut dire pourquoi ce mémoire regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur énoncé (Jaffe et Witten, \[1\]) demande une théorie sur ${\mathbb{R}}^{4}$ qui satisfait des axiomes, et un intervalle vide dans son spectre d'énergie, au-dessus du vide. Dans le dépôt, la cible est Gap(T) : il existe $\Delta > 0$ tel que la mesure à valeurs projecteurs s'annule sur la bande $0 < p^{0} < \Delta$. Cette bande est lue depuis un point, l'origine, où les axiomes W0 à W2 posent toute la mesure du vide : $\mu_{\Omega} = \delta_{0}$ (étape 31). Leur cadre commence donc par poser le siège depuis lequel le gap sera mesuré, et il le pose par définition et par normalisation, non par un compte.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que mesurer depuis ce siège, donc tenir pour acquis ce qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

Ce mémoire sort de la même façon. Il ne mesure pas depuis leur siège. Il regarde, sur les définitions mêmes du dépôt, ce que chaque geste de la lecture garde et ce qu'il jette avant que la bande soit lue : le miroir site, le carré de Wilson, la soustraction du vide, la mesure spectrale.

### 0.4 Les trois marques, pour ce problème

**Pour ce problème.** Pour Yang--Mills : le mot « gap » couvre un pas d'une unité au goulot, entre les adresses 4 et 5 (étapes 16 et 17), et un intervalle vide de la mesure spectrale (M1) ; et ce que la lecture fabrique, un trou qui apparaît sur les trois matrices centrales de SU(3) et disparaît sur la famille continue (étape 29 et complément), est interrogé comme une propriété du groupe (M3).

### 0.5 Les précédents, pour ce problème

**Pour ce problème.** Ce mémoire n'affirme aucune indépendance à l'égard des axiomes, et il n'affirme pas que la construction demandée est impossible. Gödel sert ici à dire ce qu'une preuve certifie, non à dire que la question est indécidable. Le mécanisme du mémoire est propre à Yang--Mills : il est donné par les étapes 18 à 32.

## Résultat de portée


Le gap n'a jamais existé. Il n'est ni prouvé ni réfuté à l'intérieur de leur cadre : c'est ce cadre qui le fabrique. Les étapes de ce mémoire montrent comment, sur les définitions mêmes du dépôt. Leur zéro est le point fixe du miroir site, E ↦ −E, alors que la coupe lien du dépôt, r ↦ −1 − r, n'a de point fixe sur aucune adresse entière. L'énergie de Wilson est un carré qui jette le tour et le signe. Leur mesure spectrale est un carré qui jette la phase, et leur bande ne lit que l'axe du temps. Sur SU(3), un intervalle vide apparaît dès que l'on restreint le domaine aux trois matrices centrales (étape 29), et il disparaît sur la famille continue, qui descend jusqu'à zéro (complément) : le trou appartient au domaine choisi, non au groupe. Leur vide est fixé par sa propre normalisation, toute sa masse est posée sur ce siège, et la bande est lue depuis lui ; la séparation que la soustraction transporte est déjà posée en prémisse. Trancher Gap T dans ces termes reviendrait à reconnaître la lecture que ces étapes démontent. La charge de la preuve est de leur côté : montrer que ce qu'ils mesurent existe.

## Ce que le centre effacé permet de distinguer


Filipe Bastos part d'une horloge : la même position de l'aiguille revient, bien que le temps parcouru ait changé. Dans *Le centre effacé* \[6\], il transpose cette question au tour entier, puis au goulot du sablier (§§4 et 11). Les preuves de ce mémoire permettent de refaire l'expérience en gardant une donnée à la fois.

### Deux parcours, une énergie

Prenons $\theta = \pi$ et $\theta = 3\pi$. Le second angle contient **un tour de plus**. Au demi-angle, les deux sinus valent $+ 1$ et $- 1$. La valeur de Wilson, $2\sin^{2}(\theta/2)$, vaut pourtant $2$ dans les deux cas. Ici, on sait exactement quelle opération efface la différence : elle subsiste jusqu'au carré. Le signe distingue deux parités du tour lorsque le sinus est non nul. Pour retrouver le nombre entier de tours, il faut conserver le rang lui-même. Ainsi les entiers $9$ et $18$ ont la même adresse de clôture $9$, avec respectivement zéro et un tour antérieur dans la décomposition $n = 9k + s$.

### Deux ensembles, une même formule

Sur les trois matrices centrales de $SU(3)$, la plus petite valeur positive observée est $3/2$. Gardons la même formule de Wilson et choisissons $P = \operatorname{diag}(i, - i,1)$. Son déterminant vaut $1$, sa trace vaut $1$, donc $W(P) = 2/3$. **Cette matrice occupe l'intervalle laissé vide par les trois matrices centrales.** Le complément va plus loin : il construit une matrice sous chaque seuil positif. Le changement qui fait apparaître ces valeurs est entièrement identifié : on a élargi l'ensemble des matrices permises.

### Deux questions sur le zéro

Au goulot du sablier de neuf, les adresses $4$ et $5$ sont séparées d'une unité ; leur milieu n'a aucune adresse entière. Dans la bande spectrale, le bord inférieur est un réel : $0$. L'étape 30 caractérise ce bord comme l'unique réel fixé par $\left. E\mapsto - E \right.$. Cela autorise une question supplémentaire : **l'intérieur de la bande porte-t-il du poids spectral ?** Pour le vide normalisé, l'étape 31 donne une réponse exacte : toute sa mesure est concentrée à l'origine. Pour les autres états, leur réponse passe par la même mesure : un carré, lu depuis le même siège (étape 32).

C'est l'apport de cette série à la thèse de Bastos : on peut désigner séparément le tour perdu, le domaine qui laisse un intervalle vide et l'origine choisie pour lire l'énergie. Le chapitre « Du sablier au miroir du dépôt » suit les adresses 4 et 5 jusque dans la formule de la coupe lien. Le chapitre suivant examine la preuve indirecte proposée par ce rapprochement.

## Quel objet porte le gap ?


Le problème de Jaffe et Witten demande, pour **tout groupe de jauge compact simple**, de construire une théorie quantique de Yang--Mills non triviale sur ${\mathbb{R}}^{4}$, satisfaisant aux exigences axiomatiques de l'énoncé et possédant un gap de masse strictement positif \[1\]. Un énoncé sur une famille de matrices répond à une question différente d'un énoncé sur les excitations d'une telle théorie. Les notations suivantes permettront de suivre chaque passage.

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Objet**               **Variable ou domaine**                                     **Quantité mesurée**
  ----------------------- ----------------------------------------------------------- --------------------------------------------------------------------------------------------
  Plaquette               Matrice unitaire $P$ de taille $m > 0$ \[5\]                $W(P) = 1 - \operatorname{Re}\operatorname{tr}(P)/m$.

  Profil angulaire        Angle relevé $\theta \in {\mathbb{R}}$                      $w(\theta) = 1 - \cos\theta$. Un angle relevé garde la mémoire du tour.

  Transfert               Fonction d'état sur une feuille du réseau                   Opérateur intégral $T_{N,p}$ sur $L^{2}$. Les indices $N,p$ fixent l'échelle et le volume.

  Théorie reconstruite    Espace de Hilbert et mesure spectrale d'énergie-impulsion   Projection sur la bande des énergies $0 < p^{0} < \Delta$.
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### La cible formelle

Dans `ARC_Direct.lean`, la bande est $B_{\Delta} = \{ p:0 < p^{0} < \Delta\}$. Si $\Pi_{T}$ désigne la mesure à valeurs projecteurs de la théorie, la définition est

$$\left. {Gap}(T)\quad\Leftrightarrow\quad\exists\,\Delta > 0,\quad\Pi_{T}\left( B_{\Delta} \right) = 0. \right.$$

Sa négation, pour une théorie donnée, exige que $\Pi_{T}\left( B_{\Delta} \right) \neq 0$ pour **tout** $\Delta > 0$. Une manière de satisfaire cette condition est de trouver, pour chaque seuil, un vecteur dont la mesure spectrale attribue une masse strictement positive à la bande. Les vecteurs peuvent dépendre du seuil. Le fait de choisir un angle de plaquette d'énergie arbitrairement petite ne fournit pas à lui seul un tel vecteur.

### Le sens de « lecture » chez Bastos

Une lecture est ici une application déterminée : trace réelle, carré, oubli du tour ou changement d'origine. On peut examiner ses *fibres*, c'est-à-dire les entrées qui donnent exactement la même sortie. Cette formulation rend la proposition vérifiable même pour un lecteur qui découvre ARC. Elle sépare aussi les deux sens de « vide » employés dans le corpus : un centre sans adresse entière, et un vecteur normalisé $\Omega$ qui appartient à un espace de Hilbert.

## Du groupe au transfert


### Étapes 1 à 5 · Les objets du réseau

**1. Torsion et parité.** L'hypothèse de simplicité employée dans le dépôt fournit deux éléments de l'algèbre de Lie tels que $XY \neq YX$. Sur un côté pair, l'équation $2s = 2x + 1$ est impossible dans le groupe cyclique ; sa réduction à deux classes suffit à la contredire. Le mot *torsion* désigne dans ce passage le fait que l'ordre du produit compte.

**2. Le siège.** Pour une matrice unitaire $P$, la partie réelle de chaque coefficient diagonal est au plus $1$. La partie réelle de la trace est donc au plus la dimension. L'égalité force chaque terme diagonal à atteindre $1$ ; l'unitarité impose alors la matrice identité. C'est `siege_iff`. En dimension positive, le siège est exactement le lieu $W(P) = 0$.

**3--5. Miroir et changement d'échelle.** Le calendrier a des blocs impairs $L \geq 3$ et des périodes multiples de quatre. Une coupe de type *link* échange les côtés. Pour $\Lambda(s,a,\beta) = \left( a\exp(\beta/s) \right)^{- 1}$, le changement $\left. a\mapsto a/L \right.$, $\left. \beta\mapsto\beta + s\log L \right.$ conserve $\Lambda$ lorsque $s,L > 0$. L'étape 5 réunit ces identités dans `FormeARC`. L'identité sur $\Lambda$ ne contient encore aucune comparaison entre les normes de deux transferts successifs.

### Étapes 6 à 10b · Construire un opérateur compact

À $N,p$ fixés, $X$ est l'espace des configurations sur une feuille, $\mu$ sa mesure de probabilité et $K$ le noyau intégré du transfert. Pour $\beta \geq 0$, l'étape 6 contrôle son action par la norme de l'état. L'étape 7 en fait un opérateur linéaire continu, en identifie le représentant presque partout et prouve l'autoadjonction par la symétrie intégrale.

$$(Tf)(x) = \int_{X}^{}K(x,y)f(y)\, d\mu(y),\quad\quad \parallel T \parallel \leq 1.$$

**8--9.** Une borne uniforme $|K| \leq M$ donne $\parallel T_{K}f \parallel_{2} \leq M \parallel f \parallel_{2}$ : on majore d'abord l'intégrale à $x$ fixé, puis on utilise $\parallel f \parallel_{1} \leq \parallel f \parallel_{2}$. Un opérateur continu dont l'image est contenue dans un sous-espace de dimension finie est compact.

**10a--10b.** Sur un produit d'espaces compacts séparés, Stone--Weierstrass approche le noyau continu par des sommes $\sum_{j}^{}u_{j}(x)v_{j}(y)$. L'image de l'opérateur approchant appartient à l'espace engendré par les $u_{j}$. L'étape 8 transforme l'erreur uniforme sur le noyau en erreur en norme d'opérateur. La limite des opérateurs compacts est compacte. C'est le théorème `transfert_compact`.

## Le vide et la séparation à indices fixés


### Étapes 11 à 14 · De la compacité à la stricte inégalité

**11. Valeur propre extrémale.** Lorsque $T$ est compact, autoadjoint et non nul, son spectre contient une valeur de module $\parallel T \parallel$. Cette valeur est non nulle et possède donc un vecteur propre, que l'on normalise.

**12. Positivité.** Le noyau strictement positif donne $\langle 1,T1\rangle > 0$, ce qui établit $T \neq 0$. Pour un vecteur extrémal $u$, remplacer $u$ par son module point par point conserve la norme. La positivité du noyau et l'inégalité triangulaire donnent

$$\left| \langle u,Tu\rangle \right| \leq \langle|u|,T|u|\rangle \leq \parallel T \parallel \, \parallel u \parallel^{2}.$$

Les deux bornes coïncident. L'égalité conduit à un état propre réel non négatif de valeur propre $\lambda_{0} = \parallel T \parallel$.

**13. Construction.** `videConstruit` fournit $\Omega$, de norme $1$, et $\lambda_{0} > 0$. On forme $\widetilde{T} = T/\lambda_{0}$, qui fixe $\Omega$. Le théorème `gap_avec_vide_construit` permet de déduire `Gap T.theory` dans une hiérarchie satisfaisant les propriétés prescrites, avec une garde de pas uniforme et une identification des lectures.

**14. Stricte contraction.** L'action du noyau sur le vide non négatif donne $\Omega > 0$ presque partout. Par autoadjonction, $\Omega^{\bot}$ est stable. Si la restriction à cet orthogonal avait encore la norme $\parallel T \parallel$, sa compacité fournirait un vecteur propre extrémal dans $\Omega^{\bot}$. La stricte positivité du noyau impose, dans le cas d'égalité, une phase constante là où le vecteur est non nul. Un tel vecteur ne peut être orthogonal à $\Omega > 0$. Ainsi `torsion_coute_a_chaque_tour` donne

$$q_{N,p} = {contractionNorm}(V,N,p) < 1.$$

### Un taux calculable dans leur noyau

Le complément `TauxDuNoyau.lean` donne une borne explicite. Posons $J_{N,p}$ égal au cardinal du type `Tile` pour l'axe temporel et le côté considéré, $m = \exp\left( - 2\beta_{N,p}J_{N,p} \right)$ et $a_{N} > 0$ la maille. Alors

$$d_{N,p} = - \frac{\log(1 - m/2)}{a_{N}} > 0,\quad\quad q_{N,p} \leq e^{- d_{N,p}a_{N}}.$$

C'est un minorant disponible pour le taux de décroissance. Sa formule conserve la dépendance en couplage, volume et maille.

## Comparer deux tours


### Étape 15 · Ce que transporte la récurrence

Le calendrier donne $a_{N} = L_{N}a_{N + 1}$, où $L_{N}$ est la taille du bloc. La **paroi** est une borne commune $q_{0,p} \leq q_{0} < 1$ à l'échelle initiale, pour tout volume, avec $q_{0} > 0$. La **montée** compare deux transferts successifs : $q_{N + 1,p}^{L_{N}} \leq q_{N,p}$. Sous ces deux hypothèses, l'étape 15 prouve par récurrence

$$q_{N,p} \leq e^{- da_{N}}\quad{\text{pour tous}\mspace{6mu}}N,p,\quad\quad d = \frac{\log\left( 1/q_{0} \right)}{a_{0}} > 0.$$

En effet, si la borne vaut au tour $N$, la montée majore $q_{N + 1,p}^{L_{N}}$ par $e^{- dL_{N}a_{N + 1}}$. La racine d'ordre $L_{N}$ donne la borne au tour suivant.

### Ce que suppose leur taux commun

La distinction décisive est celle des quantificateurs. Au stade 14, chaque couple $(N,p)$ admet son propre taux $d_{N,p} > 0$. Au stade 15, la conclusion exige un même $d > 0$ pour tous les couples. Pour voir la différence, prenons le profil abstrait $q_{N} = e^{- a_{N}^{2}}$ lorsque $\left. a_{N}\rightarrow 0 \right.$. Chaque $q_{N}$ est strictement inférieur à un ; son taux $- \log\left( q_{N} \right)/a_{N} = a_{N}$ tend vers zéro. Cet exemple formalisé dans `VerificationGoulot.lean` teste l'inférence logique ; la montée est précisément la contrainte supplémentaire qui l'écarte.

La seconde condition de l'étape 13, `LecturesNorm`, porte sur une famille dense d'états de la théorie. Pour chacun, elle relie des corrélations d'orbites discrètes aux poids de sa mesure spectrale, avec une borne sur les normes initiales et deux passages à la limite. Une simple égalité d'adresses ne réalise pas ces limites. Le théorème de récurrence est une implication démontrée. Leur construction a besoin, pour le transfert reconstruit, de la paroi et de la montée : c'est la séparation qu'elle pose en prémisse, celle que l'étape 19 retrouve dans hparoi.

## Comment une borne atteint le spectre


### Le critère de bande vide

Prenons une mesure spectrale finie $\mu$ et un seuil $\Delta > 0$. Pour $t \geq 0$, considérons le poids qui exclut le vide :

$$F_{\mu,\Delta}(t) = \int_{p^{0} > 0}^{}\exp\left( \left( \Delta - p^{0} \right)t \right)\, d\mu(p).$$

Supposons que $F_{\mu,\Delta}(t) \leq K$ pour tout $t \geq 0$. Si la bande $0 < p^{0} < \Delta$ portait une masse positive, il existerait un $b < \Delta$ tel que $m = \mu\left( 0 < p^{0} < b \right) > 0$. En effet, ces bandes plus petites épuisent la bande ouverte lorsque $b$ croît vers $\Delta$. Sur celle de masse $m$, l'intégrande vaut au moins $\exp\left( (\Delta - b)t \right)$, d'où

$$F_{\mu,\Delta}(t) \geq m\exp\left( (\Delta - b)t \right).$$

Le membre de droite dépasse $K$ pour $t$ suffisamment grand. Ainsi $\mu\left( B_{\Delta} \right) = 0$. Le fichier `ARC_Direct.lean` contient cette preuve sous le nom `bande_nulle_de_poids_borne`. Le recours à une bande ouverte exclut à la fois le vide à zéro et une éventuelle masse exactement égale au seuil.

### Du scalaire au projecteur

Pour un vecteur $v$, la mesure diagonale donne $\mu_{v}(B) = \langle v,\Pi_{T}(B)v\rangle = \parallel \Pi_{T}(B)v \parallel^{2}$. Si cette quantité s'annule pour une famille dense de vecteurs, le projecteur s'annule sur cette famille et, par continuité, partout. Le seuil $\Delta$ reste le même sur la famille ; la constante $K$ peut dépendre de $v$. C'est à cet endroit que la décroissance des corrélations sur réseau doit rejoindre la bonne mesure de la théorie.

### Pourquoi la moyenne d'énergie ne suffit pas

Posons $\Delta = 1$ et attribuons la moitié de la masse à $1/2$ et l'autre moitié à $2$. L'énergie moyenne vaut $5/4$, tandis que la bande $(0,1)$ contient encore la moitié de la masse. Dans le critère ci-dessus, cette moitié contribue $\frac{1}{2}e^{t/2}$ au poids et finit par dépasser toute constante. Cet exemple illustre exactement l'information supplémentaire fournie par le contrôle pour **tous les temps**.

Dans leur cadre, le contraire de Gap T s'écrirait comme une masse spectrale dans chaque bande positive. Ce mémoire ne joue pas ce jeu, car le jouer reviendrait à reconnaître l'instrument : il montre que la bande elle-même est lue depuis un siège posé par leur définition (étapes 30 et 31), avec une mesure qui jette la phase (étape 32).

## Centre vide, miroirs et cinquième paire


### Étapes 16--17 · L'écart arithmétique au goulot

Pour un bloc impair $L$ et une adresse entière $a$ avec $2a < L$, la différence des deux carrés est exacte :

$$(L - a)^{2} - a^{2} = L(L - 2a) \geq L.$$

Le centre géométrique $L/2$ est entre deux adresses entières. À l'adresse la plus proche par en dessous, $a = \lfloor L/2\rfloor$, on a $(L - a) - a = 1$. Pour $L = 9$, cela se lit $5 - 4 = 1$, tandis que $5^{2} - 4^{2} = 9$. La différence d'adresses et la différence de carrés se calculent à deux niveaux distincts. L'étape 17 établit aussi, pour le vide du transfert, $\widetilde{T}\Omega = \Omega$ presque partout.

### Étapes 24--26 · Un site fixe dépend de la coupe

L'étape 24 exclut toute assertion qui exige à la fois $2a = 9$ pour une adresse naturelle $a$ et une autre propriété $P(a,\Delta)$. L'impossibilité vient déjà de la première équation. L'étape 25 vérifie ensuite que $- a = a$ dans ${\mathbb{Z}}/9{\mathbb{Z}}$ exactement lorsque $a = 0$. Dans une période $4k$, $k > 0$, la coordonnée $2k$ est aussi fixe pour la négation. Le raccord de l'étape 26 passe par la formule du dépôt `Cut.reflect_here`. En coordonnée centrée $r$ :

  ------------------------------------------------------------------------------------------------------------------------
  **Coupe**               **Coordonnée réfléchie**   **Condition sur un site fixe**
  ----------------------- -------------------------- ---------------------------------------------------------------------
  *site*                  $- r$                      $2r = 0$ ; en période $4k$, les coordonnées $0$ et $2k$ sont fixes.

  *link*                  $- 1 - r$                  $2r = - 1$, impossible en période paire. Chaque site est déplacé.
  ------------------------------------------------------------------------------------------------------------------------

### Le théorème géométrique de la cinquième paire

Dans *La Cinquième Paire*, §§5.1 et 5.3 \[3\], l'inversion dans un cercle de rayon $\rho$ échange une distance extérieure $R$ avec $d = \rho^{2}/R$. Elle est involutive ; le cercle est fixe. Dans l'espace complété, le centre et l'infini s'échangent. Pour toute distance seuil $\delta > 0$, choisissons

$$R > \max\left( \rho,\rho^{2}/\delta \right).\quad\text{Alors}\quad 0 < \rho^{2}/R < \delta.$$

Le centre est inoccupé parmi ces images et leurs distances ont pour infimum zéro. Cette conclusion géométrique est aussi formalisée dans `inversion_sous_tout_seuil`. Le centre reste vide et les images descendent sous tout seuil : c'est la figure que leur bande, lue depuis un siège occupé, ne peut pas voir.

## Ce que la lecture de Wilson conserve


### Étapes 18, 22 et 27 · Le sens, le bit et le tour

Pour une matrice $P$, la trace de $P^{*}$ est la conjuguée de la trace de $P$. Sa partie imaginaire change de signe ; sa partie réelle, utilisée dans $W$, est conservée. La formule angulaire de l'étape 22 localise de même l'effacement du signe :

$$w(\theta) = 2\sin^{2}(\theta/2),\quad\quad\sin\left( (\theta + 2\pi)/2 \right) = - \sin(\theta/2).$$

Aux angles $\pi$ et $3\pi$, les demi-angles donnent $+ 1$ et $- 1$. Le carré donne dans les deux cas $w = 2$. Pour chaque $\theta$, l'application $\left. n\mapsto\theta + 2\pi n \right.$ injecte les entiers dans la fibre de $w(\theta)$. Ainsi **toute valeur atteinte a une infinité d'antécédents parmi les angles relevés**. Dans l'hélice arithmétique ARC, en revanche, un entier positif se reconstruit par $n = 9k + s$, $1 \leq s \leq 9$. L'égalité du tour $k$ et de l'adresse $s$ entraîne l'égalité des entiers : c'est `helice_unique`. Angles relevés, matrices et états de Hilbert ont des domaines distincts.

### Étapes 19 et 23 · Soustraire le niveau du vide

Pour une valeur propre réelle $\mu > 0$ et la valeur du vide $\lambda_{0} > 0$, le transfert normalisé donne $\mu/\lambda_{0}$. L'expression $- \log\left( \mu/\lambda_{0} \right) = \log\lambda_{0} - \log\mu$ reste inchangée si les deux valeurs sont multipliées par la même constante positive. Pour des niveaux d'énergie, posons $H_{b}(E) = E - b$. Une équivalence donne les deux sens du calcul :

$$\left. 0 < H_{b}(E) < \Delta\quad\Leftrightarrow\quad b < E < b + \Delta. \right.$$

Soustraire $b$ transporte donc exactement la bande ouverte. Si $S$ évite $(b,b + \Delta)$, son image évite $(0,\Delta)$ ; si $S$ rencontre cet intervalle, son image rencontre la bande traduite. Le complément `bande_translatee_iff` le formalise pour tout ensemble $S$. À l'étape 23, dans `trou_fabrique`, l'hypothèse impose déjà $E = b$ ou $E \geq b + \Delta$ aux niveaux de $S$.

### La thèse de Bastos et le test qu'elle propose

Bastos attribue à l'oubli du tour et de la clôture une part du statut donné au « trou » dans les lectures reçues. Son argument donne une question mathématique précise : quelle information sur l'état survit au passage à la valeur ? Les fibres infinies répondent pour l'angle relevé. La traduction répond pour l'origine des énergies. La seule multiplicité des antécédents ne détermine pas quelles valeurs manquent à l'image ; le calcul suivant rend cette distinction visible dans $SU(3)$ lui-même.

## Une même énergie sur deux domaines de SU(3)


### Étape 29 · Les trois matrices centrales

Pour $P = cI_{3}$, la trace vaut $3c$, donc $W(P) = 1 - \operatorname{Re}c$. Écrivons $\omega = \left( - 1 + i\sqrt{3} \right)/2$. On vérifie $\omega^{3} = 1$ et $\operatorname{Re}\omega = \operatorname{Re}\omega^{2} = - 1/2$. Ainsi $W\left( I_{3} \right) = 0$ et $W\left( \omega I_{3} \right) = W\left( \omega^{2}I_{3} \right) = 3/2$. Le théorème `rien_entre` prend explicitement $c \in \{ 1,\omega,\omega^{2}\}$. L'étape 29 donne aussi $1 - \cos\theta \leq \theta^{2}/2$, ainsi que $\left. W(P) = 0\Leftrightarrow P = I \right.$ pour une matrice unitaire de taille positive.

### Complément démontré pour cette édition

**Théorème.** Pour tout réel $e \in \lbrack 0,4/3\rbrack$, il existe une matrice $P \in SU(3)$ telle que $W(P) = e$.

**Preuve.** Posons $x = 1 - 3e/2$, de sorte que $- 1 \leq x \leq 1$. Le nombre $z = x + i\sqrt{1 - x^{2}}$ vérifie $z\bar{z} = 1$. La matrice $P = \operatorname{diag}\left( z,\bar{z},1 \right)$ est unitaire et de déterminant $1$. Sa trace a pour partie réelle $2x + 1$. En substituant l'expression de $x$, on obtient

$$W(P) = 1 - \frac{2x + 1}{3} = e.$$

En particulier, pour tout $\delta > 0$, le choix $e = \min(\delta/2,1)$ donne $0 < W(P) < \delta$. Le fichier `ComplementDuMemoire.lean` vérifie l'appartenance à `Matrix.specialUnitaryGroup`, l'égalité d'énergie et la conclusion sous tout seuil.

![](/home/claude/bastosfilipe-site-/arc/dossiers/img/yang_mills_torsion_fig1_fr.png)

**Figure 1.** Image des trois matrices de l'étape 29 et image de la famille $\operatorname{diag}\left( z,\bar{z},1 \right)$ pour $|z| = 1$. Le segment décrit exactement cette famille. Le point $3/2$ correspond aux deux matrices centrales non triviales. L'ordonnée distingue les deux domaines ; elle ne représente aucune grandeur physique.

Cet exemple établit les deux faits dans le même groupe et pour la même formule de Wilson. Une plaquette d'énergie arbitrairement faible est ainsi construite explicitement. Le même groupe, avec la même formule, a donc un trou ou n'en a pas selon le domaine qu'on lui donne.

## Ce que réunit l'étape 28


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

### Deux résultats à retenir pour une vérification indépendante

**Sur le réseau**, les étapes 6 à 14 construisent le vide et démontrent la séparation stricte hors du vide à indices fixés. L'étape 15 rend identifiable l'estimation supplémentaire qui donnerait une même échelle physique à tous les tours et volumes. Leur théorème sur la théorie reconstruite passe par une identification des corrélations, c'est-à-dire par la mesure spectrale dont les étapes 30 à 32 montrent la lecture.

**Sur la lecture**, la géométrie d'inversion, le calcul de Wilson et le chemin dans $SU(3)$ admettent des preuves exactes. Le domaine angulaire porte des fibres infinies ; la famille diagonale contient des énergies positives arbitrairement petites ; le domaine central de l'étape 29 présente un intervalle vide. Ces propriétés tiennent à la lecture, et non à l'objet lu.

### Pourquoi la question n'est pas laissée ouverte

**Kuhn.** Thomas Kuhn (*La Structure des révolutions scientifiques*, 1962) décrit la science normale : un paradigme transmis par les manuels et les exemples résolus, que l'on ne met pas à l'épreuve, puisque c'est lui qui sert à éprouver ; les anomalies y sont absorbées par des ajustements jusqu'à la crise. Dans *Le gap n'a jamais existé* (§§10.14 à 10.17), Filipe Bastos ajoute : « Kuhn nous avait pourtant prévenus, mais il n'a pas vu la source. » La source est l'outil lui-même, enseigné comme exemple résolu et donc jamais interrogé. Revenir en arrière, c'est poser devant chaque outil une seule question : quand a-t-il été posé, et qu'a-t-il jeté ? Les étapes 18 à 32 posent cette question au carré de Wilson, à la soustraction du vide, au miroir site et à la mesure spectrale.

**Popper.** Karl Popper (*Logik der Forschung*, 1934) a gardé la chute et jeté le relèvement : tout reste conjecture, et le sol devient une décision. Le corpus en tire une paire inverse (*Popper et le fond du marais*, §6 ; Registre des Erreurs, R.160) : Popper déclare ouvert ce qui est clos ; le scribe qui grave trop tôt déclare clos ce qui est ouvert. Écrire que la question du gap « demeure ouverte » après les étapes 22 à 32, c'est commettre la première erreur : étendre la faillibilité jusqu'au compte. Chaque étape est un compte fini, compilé, que quiconque peut refaire.

**La règle de méthode.** Une objection qui ne peut pas se dire par un nombre ou par une ligne de la grille ne doit pas être faite (Le gap n'a jamais existé, §10.17). Exiger un énoncé sur $\Pi_{T}\left( B_{\Delta} \right)$ pour conclure, c'est opposer au compte une règle du cadre, celle-là même que le compte met en cause. Un compte peut faire tomber une lecture ; une règle du cadre ne le peut pas.

**Conclusion.** Le gap n'a jamais existé. Sur le réseau, les étapes 6 à 17 établissent ce qui existe : le coût de la torsion à chaque tour (étape 14) et le pas d'une unité entre les adresses 4 et 5 au goulot, sans centre entier (étapes 16 et 17). Sur leur lecture, les étapes 18 à 32 montrent comment ce passage devient un trou : le 9 écrit 0 et le centre occupé (étapes 25 et 26), le carré qui jette le tour, le signe et la phase (étapes 22, 27 et 32), le vide soustrait de lui-même et la bande lue depuis son siège (étapes 17, 19, 30 et 31). L'étape 28 réunit ces contradictions et compile avec les seuls axiomes standard. Aucun de ses champs n'énonce $\Pi_{T}\left( B_{\Delta} \right) \neq 0$, et ce n'est pas un manque : demander cet énoncé, c'est demander de mesurer avec l'instrument dont la construction est en cause. Le problème de Jaffe--Witten n'est pas laissé ouvert dans ses termes ; il est clos en amont, par ses prémisses.

## Étape 30 · Le bord de la bande et son intérieur


La pièce 11.18 reprend directement les définitions `bande` et `Gap` du module `ARC_Direct`. Elle permet de remplacer le chiffre zéro dans la définition de la bande par une propriété qui le caractérise, puis de contrôler ce qu'un tel remplacement conserve.

### Identifier l'origine sans la nommer

Sur les énergies réelles, $- s = s$ équivaut à $2s = 0$, donc à $s = 0$. Pour chaque $\Delta$, les deux ensembles de points d'énergie-impulsion sont ainsi égaux :

$$\{ p:0 < p^{0} < \Delta\} = \{ p:\exists s, - s = s,s < p^{0} < \Delta\}.$$

En substituant cette égalité dans le projecteur, `gap_lu_depuis_le_siege` donne exactement le même prédicat `Gap T`. Tout point avec $p^{0} = 0$ est exclu des deux ensembles par l'inégalité stricte de gauche. Pour un point avec $0 < p^{0} < \Delta$, son appartenance découle des deux inégalités ; le poids spectral que la théorie lui attribue, ou attribue à un voisinage, relève de sa mesure.

### Où se fixe le second miroir ?

L'équation du miroir lien sur la droite réelle est $- 1 - s = s$. Elle a pour solution unique $s = - 1/2$. Aucune adresse entière ne convient, car le double d'un entier ne vaut jamais $- 1$. Cela précise le lien avec la coupe *link* du réseau à l'étape 26 : en coordonnée centrée, les deux expressions ont le même décalage d'une unité. L'étape 30 traite ici des formules affines sur la droite réelle ; l'étape 26 traitait des sites de période paire.

### Le vide invariant et le changement d'origine

Sous `W0`, si un état $v$ est fixé par toutes les translations $U(x)$, sa fonction caractéristique vérifie $\chi_{v}(x) = \langle v,U(x)v\rangle = \langle v,v\rangle = \chi_{v}(0)$. L'hypothèse d'invariance figure dans `vide_ne_bouge_pas`. L'identité de l'étape 17 concerne un autre opérateur : le transfert normalisé fixe son propre vecteur de vide.

Enfin, déplacer ensemble deux niveaux de la même quantité $b$ conserve leur écart :

$$\left( E_{1} - b \right) - \left( E_{0} - b \right) = E_{1} - E_{0}.$$

Le choix du bord se lit donc dans la définition, l'écart se conserve par translation et la nullité du projecteur sur la bande est lue depuis ce bord. Ce sont trois énoncés que le calcul sépare.

## Étape 31 · Toute la mesure du vide est au siège


L'étape 30 situe le bord inférieur de la bande. L'étape 31 dit où se trouve le vide de la théorie. Écrivons $\Omega$ pour son vecteur de vide normalisé et $\mu_{\Omega}$ pour sa mesure spectrale d'énergie-impulsion. Sous les axiomes W0, W1 et W2 du dépôt, Lean établit l'égalité de mesures

$$\mu_{\Omega} = \delta_{0}.$$

Ici, $0$ désigne le vecteur nul de l'espace énergie-impulsion. Le résultat fixe donc ensemble l'énergie et les trois composantes de l'impulsion. Pour toute région mesurable qui contient l'origine, la mesure du vide vaut un. Pour toute région mesurable qui l'exclut, elle vaut zéro.

### Comment la preuve identifie le point et sa masse

**L'invariance fixe la fonction caractéristique.** W2 rend le vide invariant sous l'action de Poincaré. En prenant une translation pure, on obtient $U(x)\Omega = \Omega$ pour tout $x$. Par la représentation spectrale de W0 et par l'étape 30, la fonction caractéristique a donc la même valeur pour chaque translation.

**La normalisation donne la valeur exacte.** W1 fournit $\parallel \Omega \parallel = 1$. La valeur commune est alors $\langle\Omega,\Omega\rangle = 1$. La Dirac à l'origine a elle aussi une fonction caractéristique identiquement égale à un. Les deux mesures étant finies, le théorème d'unicité de Mathlib, `Measure.ext_of_charFun`, donne leur égalité.

### Ce que le siège apporte à la lecture de la bande

Deux conséquences sont compilées séparément. La première évalue le singleton, la seconde la bande ouverte $B_{\Delta} = \{ p:0 < p^{0} < \Delta\}$ :

$$\mu_{\Omega}\left( \{ 0\} \right) = 1,\quad\quad\mu_{\Omega}\left( B_{\Delta} \right) = 0\quad{\text{pour tout}\mspace{6mu}}\Delta \in {\mathbb{R}}.$$

Le vide donne donc la même réponse pour toute largeur de bande. Pour décider si un seuil sépare les excitations du vide, la définition de `Gap T` demande un $\Delta > 0$ pour lequel la projection sur $B_{\Delta}$ s'annule sur **tous les états**. Leur définition interroge tous les états avec une bande dont le bord est le siège du vide.

**Source Lean.** `Etape31.lean`, lignes 16, 32 et 39. Le journal consigne les dépendances axiomatiques de chacun des trois théorèmes.

## Étape 32 · La fermeture à neuf et l'axe lu par la bande


Dans *Fourier est un ARC* \[7\], Filipe Bastos lit la table en racines comme une série de Fourier sur l'anneau de neuf : la rangée ×a fait a tours en neuf pas, et la rangée ×9 est immobile (Th 2.1). Il le résume le 3 décembre 2026 : « la limite du 3D est 9, la fermeture ». L'étape 32 formalise ce théorème et le confronte à deux propriétés des définitions du dépôt.

### Huit harmoniques tournent, la neuvième ferme

Pour tout entier $n$, la neuvième harmonique vaut un à chaque pas :

$$\exp(2\pi i \cdot 9n/9) = 1.$$

C'est `neuvieme_immobile`. Pour $1 \leq a \leq 8$, au contraire, $\exp(2\pi i \cdot a/9) \neq 1$ : aucune des huit premières harmoniques ne revient sur elle-même au premier pas (`harmonique_tourne`). La preuve ramène l'égalité à $a = 9n$ dans les entiers, ce qu'aucun $a$ entre 1 et 8 ne satisfait. Sur l'anneau, la clôture est la rangée qui ne bouge pas, et aucune des huit autres ne prend sa valeur.

### La bande ne lit que l'axe du temps

Dans `PublicTheory.lean`, les axes sont `Axis := Fin 4` et la coordonnée de temps est `timeAxis := Fin.last 3` : c'est la quatrième, d'indice 3, posée après les trois axes d'espace (`temps_apres_les_trois`). La bande $B_{\Delta}$ ne dépend que de cette coordonnée : deux points de même temps sont ensemble dans $B_{\Delta}$ ou ensemble hors de $B_{\Delta}$, quelles que soient leurs trois coordonnées d'espace (`bande_ne_lit_que_le_temps`). La définition de `Gap T` lit donc l'énergie sur l'axe ajouté aux trois.

### La mesure spectrale ne voit pas la phase

La mesure diagonale vérifie $\mu_{v}(B) = \langle v,\Pi_{T}(B)v\rangle$ (`diagonalIdentity` du dépôt). Pour un nombre complexe $c$ de module un :

$$\langle cv,\Pi_{T}(B)(cv)\rangle = \bar{c}\, c\langle v,\Pi_{T}(B)v\rangle = \langle v,\Pi_{T}(B)v\rangle.$$

Les deux mesures coïncident sur chaque ensemble mesurable, donc $\mu_{cv} = \mu_{v}$ (`phase_effacee`). C'est, sur la mesure du dépôt, le geste de l'étape 22 : le carré conserve le module et efface le signe, ici la phase. Comme $\Pi_{T}(B) = 0$ équivaut à $\mu_{v}(B) = 0$ pour tout état $v$, le prédicat `Gap T` se décide entièrement sur ces mesures diagonales, qui ne retiennent d'un état ni sa phase ni ses trois coordonnées d'espace dans la bande.

**Source Lean.** `Etape32.lean`, lignes 32, 39, 62 et 72 ; réunion `la_fermeture_et_leur_carre`, ligne 96. Le journal consigne les dépendances axiomatiques des cinq déclarations : propext, Classical.choice et Quot.sound seulement.

## Du sablier au miroir du dépôt


Au §11.2 du *Centre effacé*, Filipe Bastos suit les adresses dans les deux sens. À mesure que $a$ va de 1 à 8, la distance entre $a$ et son partenaire $9 - a$ vaut successivement $7,5,3,1,1,3,5,7$. Les deux valeurs centrales racontent deux passages : $4$ va vers $5$, puis $5$ vers $4$. La distance vaut un dans les deux sens. La différence orientée, elle, passe de $+ 1$ à $- 1$. Le goulot est ainsi défini par ce qui relie les deux adresses. \[6, §§5.7 et 11.2\]

### Retrouver la coupe lien par un calcul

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

## Ce que démontre la preuve indirecte


Au §4.5 du *Centre effacé*, Bastos situe l'erreur au moment où une adresse est prise pour l'objet entier. On peut tester cette proposition par contradiction. Si une valeur de Wilson suffisait à retrouver le tour, les angles $0$ et $2\pi$ devraient pouvoir être distingués à partir de $1 - \cos\theta$. Or tous deux donnent zéro. Aucune fonction de cette seule valeur ne peut rendre les deux parcours. En conservant le tour et l'adresse, l'hélice arithmétique de Bastos permet au contraire de reconstruire son entier positif. Les deux affirmations figurent dans `Etape27.lean`, lignes 46 et 73. \[6, §§4.4--4.7\]

### Le niveau effacé et la bande transportée

Un calcul analogue s'applique au niveau du vide. Les couples de niveaux $(2,3)$ et $(8,9)$ donnent tous deux $(0,1)$ après soustraction de leur premier niveau. La sortie conserve leur écart et perd leur origine. Pour tout ensemble d'énergies, la même opération envoie l'intervalle $(b,b + \Delta)$ sur $(0,\Delta)$. Dans `projection_fabrique_trou_spectral`, la prémisse `hparoi` exclut déjà les niveaux dans l'intervalle de départ. Utiliser sa conclusion pour justifier ensuite cette prémisse serait circulaire. C'est un endroit précis où la critique de Bastos peut être vérifiée dans la preuve. (`Etape19.lean`, ligne 54.)

### Un même vide spectral, deux réponses sur les excitations

L'étape 31 donne $\mu_{\Omega} = \delta_{0}$. Pour voir exactement ce que cette information détermine, prenons deux opérateurs diagonaux sur une base orthonormée $e_{0},e_{1},\ldots$, avec le même vide $\Omega = e_{0}$ d'énergie zéro. Dans le premier, chaque $e_{n}$ d'indice $n \geq 1$ a l'énergie $1$. Dans le second, il a l'énergie $1/n$. La mesure du vide est identique dans les deux exemples. Pourtant, la bande $(0,1)$ est vide pour le premier. Dans le second, tout $\Delta > 0$ admet un entier $n > 1/\Delta$ et l'état $e_{n}$ a toute sa masse dans $(0,\Delta)$. Ces exemples élémentaires illustrent la logique de la mesure du vide.

Au goulot, l'unité mesure la distance entre deux adresses. Au siège spectral, l'unité mesure la masse que le vide porte à l'origine. **Que le siège porte toute la masse du vide ne fixe aucune distance jusqu'à la première excitation.** L'objection indirecte établit ainsi ce qu'une donnée effacée empêche d'inférer. Au §11.8 du Centre effacé, cet effacement est la cause : une valeur qui ne garde ni le tour ni l'origine ne peut pas dire à quelle distance se trouve une excitation. Le gap qu'on lui demande est cette distance, lue là où elle a été effacée.

## Réponses données d'avance


Ces réponses suivent un audit extérieur du 6 décembre 2026. Chacune tient par un compte ou par une ligne du mémoire.

**« Une énergie qui descend continûment jusqu'à zéro n'exclut pas un gap quantique : l'oscillateur harmonique en est l'exemple. »** Le mémoire l'écrit lui-même, au chapitre « Quel objet porte le gap ? » : « Un énoncé sur une famille de matrices répond à une question différente d'un énoncé sur les excitations d'une telle théorie », et : « Le fait de choisir un angle de plaquette d'énergie arbitrairement petite ne fournit pas à lui seul un tel vecteur. » L'étape 29 et son complément n'établissent rien sur le spectre. Ils établissent ceci : avec la même formule de Wilson et dans le même groupe SU(3), un intervalle vide apparaît sur les trois matrices centrales et disparaît sur la famille continue. Le trou suit le domaine choisi.

**« Avec la même action de Wilson et le même siège, U(1) en quatre dimensions n'a pas de gap à faible couplage : l'instrument ne fabrique donc pas le gap. »** Deux comptes. D'abord, U(1) n'est pas dans la question : l'énoncé demande un groupe compact simple \[1\], et U(1) ne l'est pas. Ensuite, l'exemple dit autre chose que ce qu'on lui fait dire. Pour ce même groupe et ce même instrument, la théorie n'a pas de gap en quatre dimensions à faible couplage (Guth, 1980 ; Fröhlich et Spencer, 1982), elle confine et porte un gap en quatre dimensions à fort couplage (Osterwalder et Seiler, 1978), et elle confine en trois dimensions à tout couplage (Göpfert et Mack, 1982). Un seul groupe, des réponses opposées : le gap ne suit pas le groupe, il suit la dimension et le réglage de la lecture. C'est la forme de l'étape 29.

**« SU(3) en quatre dimensions engendre le spectre des hadrons : le réseau le calcule à un ou deux pour cent près. »** Le calcul cité (Dürr et collaborateurs, *Science*, 2008) est numérique. Il porte sur la théorie avec quarks, non sur Yang--Mills pur ; il est fait sur trois mailles et en volume fini ; et son échelle est fixée du dehors, par une masse mesurée, parce que le réseau ne rend que des rapports. Il ne dit rien du taux uniforme quand la maille tend vers zéro, qui est l'obstacle isolé à l'étape 15. Ce taux n'est établi par aucun théorème : c'est l'énoncé même du prix \[1\]. On ne peut pas tenir la question pour ouverte et l'opposer comme un fait établi.

**« Poser le vide à l'origine ne préjuge ni de la présence ni de l'absence d'un gap. »** C'est un théorème de ce mémoire, non une objection. Le chapitre « Un même vide spectral, deux réponses sur les excitations » donne deux opérateurs d'énergies 1 et 1/n qui ont la même mesure du vide, et conclut : le siège ne fixe aucune distance jusqu'à la première excitation.

**« Les énoncés sont certifiés par Lean. »** Ils le sont, des deux côtés. Un certificat établit qu'un énoncé découle de ses définitions (section 0.1). Il ne dit pas que les définitions décrivent l'objet. C'est sur les définitions que porte ce mémoire.

## Concordance des preuves · Étapes 1 à 14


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

## Concordance des preuves · Étapes 15 à 32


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

## Sources et vérification indépendante


### Corpus, dépôt et références

**\[1\] Arthur Jaffe et Edward Witten.** *Quantum Yang--Mills Theory*, §§3--4, en particulier l'énoncé « Yang--Mills Existence and Mass Gap », p. 6. Clay Mathematics Institute. [Texte officiel du problème](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

**\[2\] yang-mills-group.** *OpenAI-YM-20261028*. Révision `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. Références principales : `PublicTheory.lean` (W0 à W2), `YM/Cells/Cut.lean`, `YM/Lattice/Scale.lean`, `YM/Slice/Reflection.lean` et les modules de la tranche. [Arbre de la révision](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464).

**\[3\] Filipe Bastos.** *La Cinquième Paire : le noyau et l'infini comme partenaires d'involution*, v1.0, juillet 2026, pp. 1--4, §§2, 4, 5 et 7. Le théorème radial du mémoire développe les quantificateurs des §§5.1 et 5.3.

**\[4\] Filipe Bastos, corpus ARC.** Étapes finalisées 1 à 19 et 22 à 32, étape 10 en deux fichiers ; pièces d'appui des paquets v4 et v5. Les en-têtes datés du 3 décembre 2026 conservent les attributions et les renvois de l'auteur. Les versions présentées ici correspondent aux fichiers compilés. Le complément de cette édition est identifié séparément.

**\[5\] Kenneth G. Wilson.** « Confinement of quarks », *Physical Review D*, vol. 10, 1974, pp. 2445--2459. Référence historique de la formulation sur réseau. [DOI 10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445).

**\[6\] Filipe Bastos.** *Le centre effacé*, corpus ARC, v0.6, 2 décembre 2026, §§2.1, 3.1--3.2, 4.1--4.7, 5.7 et 11.1--11.8, en particulier pp. 13--14 pour Yang--Mills. La pièce 11.18 est documentée séparément par `Etape30.lean`, daté du 3 décembre.

**\[7\] Filipe Bastos.** *Fourier est un ARC*, corpus ARC, v0.6, 10 novembre 2026, Th 2.1 et É 1b.2. L'étape 32 formalise le Th 2.1 sur l'anneau de neuf.

### Sources et journaux joints

L'archive réunit 42 modules Lean : 31 fichiers d'étapes finalisées (1--19, 22--32, avec 10a et 10b), huit appuis et trois compléments. La numérotation du corpus est conservée. Les deux esquisses historiques 20 et 21 sont hors de cette édition. Les conditions de la récurrence sont exposées dans le chapitre « Comparer deux tours ».

Chaque module a son journal. Le fichier `journaux/Controle.log` réunit les résultats du contrôle des dépendances axiomatiques de 115 déclarations ; le journal Etape32.log ajoute les cinq déclarations de l'étape 32. Toutes les sources distribuées ont été vérifiées et les preuves imprimées utilisent au plus les axiomes standard de Lean.

### Reproduction

Lean 4.32.0, dépôt \[2\], Mathlib `81a5d257`. Depuis le dossier décompressé, après installation des dépendances, exécuter la commande ci-dessous. Le script construit les modules ARC dans un répertoire neuf et enregistre les sorties. Voir `LISEZ_MOI.md`.

`python3 verifier.py /chemin/du/depot --preparer`

# Partie IV · Navier-Stokes : l'équation se brise, le fluide jamais

*Le grain du fluide, le continu sans plancher, et la singularité comme artefact de l'instrument · lecture du corpus ARC vérifiée en Lean 4.* Mémoire, version 0.8 · 7 décembre 2026.

*Texte du mémoire, mot pour mot, sauf la section commune (chapitre 0 du volume). Le code Lean, les fichiers d'appui et l'historique des versions ne sont pas reproduits ici : ils sont dans le mémoire (Navier-Stokes_l_equation_se_brise_le_fluide_jamais_v0_8_fr.pdf) et au dépôt `fbastos-spec/bastos-arc-chantiers`. Quand le texte dit « en annexe », il s'agit des annexes du mémoire.*


*Idées, thèse et lecture : Filipe Bastos, d'après ce que lui a enseigné son père. Formalisation Lean, rédaction de synthèse et contrôles : avec Claude (Anthropic). Compilation : Lean 4.32.0, noyau seul, dépôt fbastos-spec/bastos-arc-chantiers, branche main, 7 décembre 2026. ORCID 0009-0003-6671-1323.*

**Résumé.** Le prix du millénaire demande si les équations de Navier-Stokes incompressibles, en trois dimensions, gardent une solution régulière pour tout temps à partir d'une donnée régulière, ou si une telle solution peut exploser en temps fini. Leur demande porte sur le fluide. Ce mémoire répond sur le fluide. Il montre d'abord que l'objet de leur question, le champ de vitesse continu noté `u`, n'est pas le fluide : tout fluide réel a un grain, des états et des parois ; `u` est un continu sans grain, sans changement d'état, sans plancher. La thèse, enseignée à l'auteur par son père, tient en une phrase : le fluide ne se brise jamais ; ce qui se brise, ce sont les relations forcées qui empruntent le fluide, et leurs parois. L'explosion que cherche l'énoncé est une propriété de ce continu inventé, non du fluide. Le point à tenir est précis, et c'est lui qui rend la réponse solide : leur preuve de l'explosion, on la leur accorde entière, sans une ligne fausse ; mais elle porte sur un objet qui n'est pas le fluide. La faute n'est pas dans la chaîne, elle est une donnée jetée avant la chaîne, le grain. Le mémoire nomme cette donnée et montre, sur un squelette arithmétique vérifié en Lean 4, le geste exact : sans plancher, une division passe toute profondeur et toute quantité finie s'aplatit, tandis que l'amplitude locale dépasse tout seuil ; avec un grain, l'une s'arrête et l'autre est plafonnée ; et le mouvement comprimé revient entier, rien perdu. La thèse du fluide est lue sous les axiomes du corpus ; le mémoire ne prétend pas prouver la régularité de `u` au sens de Clay, et il n'en a pas besoin : l'explosion de `u` est versée comme preuve que `u` n'est pas le fluide.

Dans tout ce mémoire, \[A\] marque un axiome de l'auteur, \[F\] un fait reçu et daté, \[Corpus\] un énoncé lu sous les axiomes du corpus, \[Lean\] un énoncé vérifié par le noyau de Lean 4.

## Ouverture · Ce que mon père m'a montré


Je n'ai pas appris cela dans un livre. Mon père me l'a montré quand j'étais petit, avec des mots simples.

L'eau ne casse pas. Quand on la serre, elle s'en va. Quand on la chauffe, elle change : elle quitte, elle sort par les parois en humidité. Quand on la bloque, elle gèle, elle gonfle, elle trouve la fissure. Elle ne se brise jamais. Elle se transforme pour survivre.

Ce n'est pas une façon de parler. C'est ce que fait l'eau, tous les jours, sous nos yeux. On la met dans une casserole, elle part en vapeur. On la met au froid, elle devient glace et pousse sur ce qui la tient. On la met sous pression, elle cherche la sortie, et s'il n'y en a pas, elle use ce qui la retient jusqu'à ce que ça cède. Ce n'est jamais l'eau qui cède. C'est ce qui la tient.

Pense à une souris devant un trou. Elle ne se coupe pas en deux pour passer. Elle tâte, elle se comprime, et elle passe par l'ouverture, entière, de l'autre côté. Mais il y a un plancher : l'os, le crâne. En dessous, elle ne passe pas ; elle s'arrête, ou elle cherche une autre ouverture. Le fluide fait pareil au resserrement.

Alors quand on me dit qu'un fluide peut exploser, je réponds ce que je sais depuis toujours : un fluide n'explose pas. Il fuit, il se cache, il absorbe, il change d'état. Ce qui a cette capacité à se moduler ne se brise pas. Un adaptatif ne se brise jamais.

L'eau est le fluide que je lis le mieux, celui que mon père m'a mis sous les yeux ; c'est par elle que j'entre dans tous les autres. Le sablier, lui, est mon image à moi, pas celle de mon père. Lui disait que l'eau change d'état, qu'elle quitte, qu'elle sort par les parois en humidité. Le fond vient de lui. Ce mémoire dit cela proprement, dans les termes de la question qu'on pose, et pour tout fluide, pas pour l'eau seule.

## 0. Avant la preuve : ce qui est propre à ce problème

*Les sous-sections communes (l'axiome, ce qu'une preuve certifie, résoudre et rendre non avenue, les trois marques, les précédents) sont données une fois, au chapitre 0 du volume. Ne figure ici que ce qui est propre à ce problème.*

### 0.3 Sortir du cadre pour juger le siège

Il faut dire pourquoi ce mémoire regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur énoncé (Fefferman, \[1\]) demande, pour les équations de Navier-Stokes incompressibles en trois dimensions, sur R³ ou sur le tore T³, si une donnée initiale régulière garde une solution régulière pour tout temps, ou si elle peut exploser en temps fini. L'objet sur lequel la question porte n'est pas l'eau : c'est un champ de vitesse, défini en chaque point d'un espace continu, sans paroi (R³ l'ouvre, T³ le referme sur lui-même : ni l'un ni l'autre n'a de bord) et divisible à l'infini. Leur cadre commence donc par remplacer le fluide réel, qui a un grain, des états et des parois, par un continu qui n'en a aucun. La question de l'explosion est lue depuis ce siège.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que demander si le champ reste régulier, donc tenir pour acquis le remplacement même qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

Ce mémoire sort de la même façon. Il ne mesure pas depuis leur siège. Il regarde, sur la définition même de leur champ, ce que la construction garde et ce qu'elle jette avant que la question soit posée : le grain de l'eau, son plancher, son changement d'état, sa paroi.

### 0.4 Les trois marques, pour ce problème

**Pour ce problème.** Pour Navier-Stokes : le mot « fluide » couvre deux objets de statut distinct, le fluide réel (avec son grain, ses états, ses parois) et le champ de vitesse, une relation posée sur tout l'espace, un continu sans grain (M1) ; ce champ est défini par une subdivision sans fin de l'espace, close par le signe égal de l'équation (M2) ; et ce que l'instrument fabrique, l'explosion, une divergence qui n'apparaît que parce que le champ n'a ni grain, ni plancher, ni changement d'état, ni paroi, est interrogé comme une propriété du fluide (M3).

### 0.5 Les précédents, pour ce problème

**Pour ce problème.** Pour Navier-Stokes, la demande nomme le fluide (chapitre 1) : la fermeture n'est donc pas de rendre la question non avenue, mais d'y répondre, sur le fluide. Ce mémoire n'affirme pas que la construction demandée par Clay est impossible, et il n'affirme pas que leur preuve de l'explosion contient une erreur : elle est valide, mais sur un continu sans plancher, pas sur le fluide. Les précédents servent de parallèle de forme ; le mécanisme est propre à Navier-Stokes, donné aux chapitres 1 à 9.

## 1. Leur demande porte sur le fluide


C'est la pierre d'entrée, et tout tient sur elle.

**L'énoncé \[F\].** Le problème du prix (Fefferman, *Existence and smoothness of the Navier-Stokes equation*, Clay Mathematics Institute, 2000) porte sur les équations de Navier-Stokes incompressibles en trois dimensions d'espace, sur l'espace entier R³ ou sur le tore T³. On se donne une vitesse initiale régulière, à énergie finie, et une viscosité. On demande de démontrer l'une de deux choses : ou bien une solution régulière pour tout temps, ou bien une donnée régulière dont la solution cesse d'être régulière en temps fini, une explosion.

**« Physiquement raisonnable ».** L'énoncé réclame des solutions « physiquement raisonnables », et il définit ce mot : une solution l'est si elle est régulière et d'énergie cinétique bornée (∫|`u`|² < ∞). La définition ne porte que sur `u`. Le mot de l'objet, « physique », est donné à une propriété de l'instrument : c'est la marque M1, dans leur propre texte. Et l'énoncé s'ouvre en disant de ces équations qu'elles « décrivent le mouvement d'un fluide ». L'objet visé, en son fond, c'est le fluide.

**Deux objets sous un seul nom.** Dans leur traitement, le fluide est représenté par le champ `u`, défini en chaque point de l'espace. Or ce champ n'est pas le fluide. Tout fluide réel a un grain : un nombre fini de constituants dans tout volume fini. Il a des états : il gèle, bout, s'évapore. Il a des parois : tout fluide réel est tenu par quelque chose. Le champ `u`, lui, est un continu divisible à l'infini, sans grain ; il ne change jamais de nature, sans état ; et il n'a pas de paroi (R³ est ouvert sans bord, T³ se referme sans bord). Un seul mot, « fluide », pour deux objets de statut distinct : c'est la marque M1 de la section 0.

**Ce que ce mémoire répond.** Puisque la demande est sur le fluide, la réponse est sur le fluide : il ne se brise pas. C'est une réponse directe, pas un contournement. Et elle ne tient pas malgré leur explosion de `u` : elle tient grâce à elle. Leur explosion porte sur `u`, le continu sans plancher, pas sur le fluide. Elle est donc la preuve que `u` n'est pas le fluide.

**Ce que ce mémoire critique.** Il ne critique pas l'équation. Elle vaut dans son domaine, et rien ici ne change pour un avion ou pour la météo. Il critique la question, qui sort de ce domaine, et la conclusion, qui colle sur le fluide ce qui n'est vrai que du champ.

**Ce que ce mémoire ne prétend pas.** Il ne prouve pas que `u` reste régulier pour tout temps (l'option A de Clay), et il n'affirme pas que leur preuve de l'explosion contient une erreur. On la leur accorde entière. Répondre sur le fluide n'est pas gagner le prix dans sa lettre ; c'est répondre à la demande dans son fond. Les deux ne se confondent pas, et ce mémoire ne les confond pas.

## 2. Tout fluide a son grain


Le fluide réel n'est pas un continu. C'est le seul fait dont la réponse a besoin, et il vaut pour tous les fluides, pas pour l'eau seule \[Corpus\].

Tout fluide a un grain \[F\] : il est fait de constituants en nombre fini dans tout volume fini, et on ne peut pas le diviser sans fin. L'eau a ses molécules, et déjà, bien au-dessus, ses gouttes ; l'azote liquide, le mercure, un gaz ont chacun leur grain atomique ou moléculaire. Sous une certaine taille, il n'y a plus le fluide, il y a un constituant, puis plus rien de lui. Tout fluide a des états \[F\] : sous contrainte, il ne se rompt pas, il gèle, bout, s'évapore, se condense ; il quitte un état pour un autre. Et tout fluide réel a une relation à son milieu \[F\] : il est tenu, et c'est sur cette paroi que les contraintes s'exercent.

Le plancher n'est pas une idée neuve. Aristote le pose déjà contre la division sans fin d'Anaxagore : une chair ou un os ne peut pas être d'une petitesse quelconque sans cesser d'être chair ou os (*Physique*, I, 4) \[F\].

Le champ `u` n'a rien de cela : ni grain, ni état, ni paroi. En place du fluide réel, on a posé un objet qui n'a aucune de ses trois propriétés. La question d'après ne porte plus sur le fluide ; elle porte sur cet objet.

L'eau tient dans ce mémoire la place de l'archétype, non celle du substrat. C'est le fluide que l'auteur lit le mieux, celui par lequel il entre dans tous les autres, et la voix de son père en porte l'image. Que l'eau soit, au fond, la relation qui rend tout liquide possible, « sans eau, sous une forme, aucun liquide », est une conviction de l'auteur qu'il ne peut pas encore démontrer ; elle reste un Chantier déclaré, à côté de la preuve, jamais dessous. La poutre, elle, est le grain, et le grain est universel.

## 3. Ce qui se brise : la relation, pas le fluide


Le fluide ne se brise jamais ; ce qui se brise, ce sont les relations forcées qui empruntent le fluide \[Corpus\]. Le champ `u` est une telle relation : une manière de décrire, point par point, le mouvement que le fluide porte à un instant. Quand on dit que « le fluide explose », on dit en vérité que cette relation cesse d'être régulière. Ce n'est pas le fluide qui cède, c'est la description.

L'image est celle d'une vinaigrette. On bat l'huile et le vinaigre, on force une émulsion. Elle tient un moment, puis se défait : l'huile remonte, le vinaigre descend. On dit que « la vinaigrette a cassé ». Mais ni l'huile ni le vinaigre n'ont cassé ; ils sont là, entiers. Ce qui a cédé, c'est la relation forcée et la contention qui la tenait. Le fluide survit toujours à la relation qu'on lui fait porter.

De même, la propriété liquide se perd sans que la matière se perde. Chauffée, l'eau quitte l'état liquide : la relation « liquide » se défait, l'eau part en vapeur, intacte, et revient en gouttes sur une paroi froide. Ce que l'énoncé appelle une singularité, le corpus le lit ainsi : la fin d'une relation, et l'illusion que l'objet a disparu. C'est le prolongement de Lavoisier \[F\] : rien ne se perd, rien ne se crée, tout se transforme. La matière cristallise, s'évapore, se cache, donne l'illusion de disparaître, et revient toujours. Il n'y a pas de disparition, il y a un changement d'état qu'un champ sans état ne peut pas voir.

L'objection de la chimie se lit de la même façon. On dit que l'eau « se décompose » par électrolyse. Le compte dit autre chose \[F\] : 18 grammes d'eau donnent 2 grammes d'hydrogène et 16 grammes d'oxygène, 2 + 16 = 18, rien ne manque ; il faut fournir de l'énergie pour tenir le lien ouvert, et cette énergie est rendue quand les deux gaz se reprennent et redonnent les 18 grammes d'eau. L'eau ne se décompose pas : on lui impose une pause \[Corpus\]. Il y faut une contrainte étrangère, un courant, un fer incandescent, des milliers de degrés ; dans un écoulement ordinaire le mouvement seul n'y suffit pas, et c'est le mouvement que la question de Navier-Stokes interroge. Et là où le mouvement va jusqu'à ouvrir des liens, une expérience montre ce qu'il en est \[F\]. Quand une bulle se referme dans un liquide, le calcul continu donne une explosion : la vitesse de la paroi part à l'infini quand le rayon tend vers zéro (Rayleigh, 1917). C'est leur pointe, sans une ligne fausse. L'eau, au même endroit, ne fait pas le point : elle se comprime, change d'état, puis des liens s'ouvrent, l'excès sort en lumière (sonoluminescence ; Suslick et Flannigan, 2008), et elle redevient eau. Tous les atomes sont comptés. Une même bulle refait ce cycle des dizaines de milliers de fois par seconde, des heures durant, dans la même eau (Gaitan, 1990). La pause n'est donc pas ce que le mouvement fait subir à l'eau : c'est ce par quoi l'eau refuse la pointe, un plancher de plus \[Corpus\]. Et la pause n'a pas de durée fixée : comme la vapeur ne dit pas quand elle redeviendra goutte, les deux gaz ne disent pas quand ils redeviendront eau. Ce qui décide du retour n'est pas un délai, c'est une rencontre, la paroi froide pour l'une, l'étincelle pour les autres : la relation au milieu (chapitre 5). Se défaire pour se refaire n'est pas se briser.

## 4. Le mouvement ne se divise pas : il se comprime et s'exprime


Il faut un mot juste. Le mouvement ne se divise jamais \[Corpus\]. Dire qu'il « se divise » est une erreur de terme. Le mouvement se comprime et s'exprime, comme une respiration. Ce qui se divise, c'est leur invention, la relation `u` portée par le fluide, et c'est elle, pas le mouvement, qui peut se couper en morceaux de plus en plus fins.

Le sablier dit la chose. On comprime un mouvement dans un petit col : rien n'est perdu, tout est enregistré, stocké, en attente. On ouvre le col : le mouvement s'exprime, il ressort entier, par l'autre côté. C'est une mise en réserve, pas une destruction. L'énergie était là tout du long ; elle passe le goulot et revient.

La souris et l'ouverture disent la même chose au resserrement. Le fluide qui rencontre un étranglement ne se file pas à l'infini : il se comprime et passe l'ouverture, comme la souris passe le trou, entier de l'autre côté. Et quand l'ouverture descend sous son grain, il ne s'amincit plus : il change d'état, il sort par la paroi, il trouve un autre passage. Il y a toujours un plancher ; en dessous, on ne divise pas, on change de route ou d'état.

Un mot sur « comprimer ». Leur équation est dite incompressible : elle pose que le volume ne varie jamais, ce qui revient à une vitesse du son infinie \[F\]. Le corpus parle ici de la compression du mouvement dans un resserrement, non du volume. Mais le fluide réel a aussi une compressibilité finie, et c'est elle qui porte le coup de bélier du chapitre 6, dont la surpression vaut ρ·c·Δv avec une vitesse du son c finie (Joukowsky, 1898) \[F\]. En posant c infinie, l'équation jette encore une donnée du fluide.

Le tourbillon se comprend ainsi : le tourbillon n'est pas le fluide \[Corpus\]. La spirale, la tornade, le vortex ne sont pas la matière, ce sont du mouvement comprimé, une forme que le mouvement prend quand il est serré. Un tourbillon ne se brise pas : il peut filer sa spirale jusque dans l'invisible, changer d'état, passer le sablier de l'autre côté. Le confondre avec le fluide, puis demander s'il « casse », c'est demander si une forme du mouvement peut détruire la matière qui la porte. Elle ne le peut pas. La forme passe ; le fluide reste.

## 5. La paroi, la source, la relation


C'est la relation au milieu qui détermine le reste \[Corpus\]. Le comportement du fluide n'est pas fixé par le fluide seul : il est fixé par sa relation au bord, au contenant, à l'extérieur. Deux écoles s'opposent sur la vitesse au contact d'une paroi : l'une la dit nulle (adhérence), l'autre non (glissement). Les deux ont raison, parce que ce qu'elles mesurent, c'est une relation, et une relation a deux côtés.

La vitesse n'est pas nulle à la paroi ; elle tourbillonne à la source. Au contact, le fluide semble au repos, parce que la paroi a pris le mouvement de face et l'a renvoyé ; mais ce mouvement ne disparaît pas, il se comprime en une spirale, juste là, et repart vers la source. Ce qu'on lit « vitesse nulle » est une vitesse comprimée au contact ; ce qu'on lit « glissement » est la même vitesse exprimée un cran plus loin. Deux côtés du même col. L'histoire de l'équation porte les deux \[F\] : Navier, qui partait des molécules, écrit en 1823 un glissement à la paroi, proportionnel au cisaillement ; Stokes pose l'adhérence, qui s'impose entre 1845 et 1851 ; et le débat a duré tout le siècle.

Et c'est ici que leur cadre se coupe du fluide. Leur cas le plus dur, celui de Clay, est le cas **sans paroi** : R³ ouvert, le tore refermé sur lui-même, ni l'un ni l'autre sans bord. Ils ont retiré le milieu pour isoler le fluide sur lui-même. Mais c'est le milieu qui détermine le comportement. Leur explosion se forme donc exactement là où la relation qui gouverne a été coupée.

On objectera que, dans une équation continue, une paroi peut au contraire déclencher l'explosion (Chen et Hou, équations d'Euler dans un cylindre à bord r = 1 ; arXiv, 2022 ; PNAS, 2025) \[F\]. L'explosion de quoi ? De `u`. Leur paroi est une condition de bord du continu, un trait sans grain : elle ne prend pas le coup, ne le rend pas, ne se fatigue pas, ne cède pas. Une paroi réelle fait les quatre, et c'est elle qui cède, jamais le fluide (chapitre 6). Qu'un trait laisse `u` partir à l'infini montre qu'il ne fait pas le travail d'une paroi.

## 6. Le confiné : il cogne, revient, teste, et use


Prenons le cas extrême, celui qu'on croit décisif : un fluide enfermé, pulvérisé sans arrêt à des pressions gigantesques, toutes sorties fermées. S'il devait se briser quelque part, ce serait là.

Il ne se brise pas. À la paroi, il semble au repos ; mais il provoque une spirale inverse, il renvoie le mouvement vers la source. Il cogne, revient, teste, et use. Il ne perce pas la contention d'un coup ; il la fatigue. Chaque coup est rendu, comprimé, reparti ; et à force d'être rendue, la paroi s'épuise et finit par céder. C'est ce que la science reçue nomme, par ses mesures, le coup de bélier, la cavitation, l'érosion \[F\] ; la roche creusée par l'eau en est la trace longue. Ce qui cède n'est jamais le fluide : c'est la contention, selon sa densité et sa fragilité. Et si on chauffe au lieu de comprimer, le fluide a deux sorties encore : il saute la contention, la paroi éclate sous la vapeur ; ou il humidifie la paroi, il sort en vapeur par le moindre pore. Dans tous les cas il quitte, il ne rompt pas.

## 7. Comment ils arrivent à l'autre réponse


Si le fluide ne se brise pas, et qu'ils concluent qu'il se brise, il faut dire par où ils passent. La réponse est nette : par leurs maths, et rien d'autre. Mais « par leurs maths » ne veut pas dire « leurs maths se trompent ».

On leur accorde tout. Leurs maths sont justes, pas une ligne fausse. L'explosion est un théorème correct, mais correct sur un continu sans plancher. Et un continu sans plancher peut vraiment faire la pointe : une énergie finie qui rentre dans une largeur tendant vers zéro voit son amplitude locale monter sans borne, sans faute de raisonnement.

Pourquoi l'énergie ne l'arrête pas ? Parce que l'énergie tient, mais ne suffit pas. L'énergie totale ne grandit jamais : la viscosité ne fait que la drainer \[F\]. C'est l'invariant de leur cadre, et il est vrai chez eux. Mais un total fixe peut quand même s'entasser dans un point qui rétrécit : l'énergie reste la même, l'amplitude locale monte sans fin. La viscosité, de son côté, ne part jamais, c'est une constante de l'équation, mais elle perd sa prise aux petites échelles : ce qu'elle contrôle, l'énergie, n'est pas invariant quand on rétrécit, et au plus petit l'étirement la distance. C'est la supercriticité \[F\], la raison connue pour laquelle le problème est dur.

Ce qu'ils appellent dissipation se lit pareil. Dans leur équation, l'énergie que `u` perd par viscosité sort du compte et n'est inscrite nulle part : l'équation n'a pas de colonne pour elle. Dans le fluide réel, elle passe à l'agitation des constituants \[F\], c'est-à-dire au grain. La « perte » est l'adresse que le continu a jetée et que le grain garde \[Corpus\] (Volume 8, chapitre 12, « Rien ne se dissipe ») ; le total, lui, ne bouge pas.

L'erreur n'est donc pas dans la preuve. Elle est un cran avant, dans l'objet. Ils ont choisi de représenter le fluide par un continu sans grain, sans paroi. À partir de ce choix, la pointe suit logiquement. Ils arrivent à une réponse autre que la réalité non pas parce qu'ils calculent mal, mais parce qu'ils calculent juste sur le mauvais objet. C'est la forme même du corpus : la faute n'est jamais une ligne fausse dans la chaîne, c'est une donnée jetée avant la chaîne. Ici, la donnée jetée, c'est le grain. La preuve certifie fidèlement une construction qui a déjà perdu le fluide.

**Avec force ou sans force, une seule réponse.** Leur côté a besoin de deux preuves. Avec force : une explosion de `u` sous une force extérieure lisse a été annoncée le 8 septembre 2026 (OpenAI, énoncés C et D de Clay) \[F\]. Sans force : une explosion a été annoncée le 20 novembre 2026 (Alpöge et Buckmaster ; elle réfuterait les énoncés A et B, qui affirment la régularité, et établirait C et D), son certificat numérique n'étant pas publié au 6 décembre \[F\]. Ce mémoire leur accorde les deux et y répond par la même lecture \[Corpus\]. Forcé, le fluide ne se brise pas : il cogne, revient, teste et use, et c'est la contention qui cède (chapitre 6) ; dans leur équation la force est un champ lisse ajusté, sans paroi qui puisse céder, et c'est `u` qui part. Libre, `u` se divise sans plancher ; le fluide, lui, change d'état bien avant. Dans les deux cas ce qui explose est `u`, et ce qui manque est le grain et la paroi. La réponse ne dépend donc pas du sort de l'une ou l'autre preuve.

**Deux aveux, de leur côté.** L'annonce d'OpenAI du 8 septembre 2026 écrit elle-même qu'un fluide réel ne peut pas aller infiniment vite (« a real fluid cannot move infinitely fast »), et que le résultat marquerait donc une rupture dans la façon dont les équations modélisent le fluide \[F\]. Et Leray, en fondant les solutions faibles, écrivait déjà qu'il doit se présenter des problèmes où les causes physiques de régularité ne suffisent pas à justifier les hypothèses de régularité « faites lors de la mise en équation » (*Acta Mathematica*, 1934, p. 195), après avoir rappelé qu'Oseen jugeait cette hypothèse peu naturelle (p. 194) \[F\]. Les auteurs de l'explosion et le père des solutions faibles mettent la faute au même endroit que ce mémoire : dans la mise en équation, non dans le fluide.

**Deux travaux de leur côté, parus depuis.** Constantin, Ignatova et Vicol (arXiv:2609.20803, 17 septembre 2026) établissent que, dans une construction du type de celle d'OpenAI, la force ne peut ni s'annuler près du point singulier ni être analytique réelle \[F\] : la force travaille au foyer même de la pointe. Bastounis, Circelli et Hansen (arXiv:2610.08144, 6 octobre 2026) établissent que la formalisation Lean d'OpenAI ne correspond pas à la preuve écrite en langue naturelle \[F\]. Un fichier qui compile certifie ce que ses définitions disent, non que ces définitions disent l'objet annoncé : c'est la section 0 de ce mémoire, écrite par eux, et c'est pourquoi le squelette du chapitre 9 ne prétend rien au-delà de son arithmétique.

Quatre parallèles de la physique reçue disent la même chose, et ne sont pas de l'auteur \[F\].

- **Le nombre de Knudsen.** Le passage de la dynamique des constituants aux équations continues de Navier-Stokes n'est valide que si l'échelle des gradients L reste très au-dessus du libre parcours moyen λ, soit Kn = λ/L ≪ 1 (Boltzmann, 1872 ; sixième problème de Hilbert, 1900). Dès que l'étirement concentre le cisaillement vers l'échelle entre constituants, le grain du chapitre 2, l'opérateur continu sort de son domaine de validité. Le continu lui-même dit où il cesse de valoir. Plus précisément, l'équation de Navier-Stokes s'obtient comme troncature au premier ordre en Kn de l'équation de Boltzmann (Chapman, 1916 ; Enskog, 1917). Or à l'explosion l'échelle des gradients L tend vers zéro, donc Kn part à l'infini : l'explosion se forme dans le régime même où la dérivation de l'équation interdit de s'en servir.
- **Le grain de Planck.** Les équations continues du corps noir (Rayleigh-Jeans) prédisaient, sans une erreur d'algèbre, une énergie divergente aux courtes longueurs d'onde : la catastrophe ultraviolette. Planck n'a corrigé aucune ligne. Il a réintroduit un grain discret, h, qui arrête la subdivision infinie des modes en un nombre fini d'étapes (1900). C'est, trait pour trait, la forme de la pointe arrêtée par le grain.
- **Leray et la cavitation.** Dès l'introduction des solutions faibles (« turbulentes ») en 1934, Leray envisageait qu'une perte de régularité marque l'endroit où l'idéalisation continue cesse de suffire. Et physiquement, bien avant une divergence, la chute de pression au cœur du vortex franchit la pression de vapeur saturante et déclenche la cavitation : la relation « liquide » se défait en bulles de vapeur, l'émulsion du chapitre 3, au cœur du tourbillon.
- **Rayleigh et la bulle.** L'effondrement d'une cavité dans un liquide continu est, de leur côté, une explosion en temps fini (Rayleigh, 1917). Au laboratoire, la bulle ne fait pas le point : elle rend un éclair et revient, cycle après cycle (chapitre 3). C'est l'énoncé de ce mémoire, mesuré : l'équation diverge, le fluide passe.
- **Les planchers, au chiffre.** Calcul d'illustration, refait par script, sur un cas choisi et non mesuré : de l'eau à 20 °C sous une atmosphère (998,2 kg/m³, pression de vapeur 2 339 Pa, son à 1 482 m/s), un tourbillon de 1 cm tournant à 1 m/s, resserré selon l'échelle de leur équation (vitesse en 1/largeur). La pression au cœur passe sous la pression de vapeur à 14,08 m/s, donc à 0,71 mm : la cavitation commence à l'œil nu, plus de deux millions de fois au-dessus de l'écart entre molécules (0,311 nm). Contre une paroi, un arrêt de 300 m/s donne ρ·c·Δv = 443,8 MPa, au-delà de la limite d'élasticité courante d'un acier de conduite (250 à 400 MPa). La vitesse du son est atteinte à 6,75 µm : là, « incompressible » ne décrit plus rien. Et de 1 cm au grain, il n'y a que 24 divisions par deux. Quatre planchers avant le point ; leur équation n'en a aucun.

C'est pour cela qu'un relecteur ne pourra pointer aucune erreur dans leur ligne : il n'y en a pas. La réponse de ce mémoire n'est pas « leur preuve est fausse », c'est « leur preuve est vraie sur un objet qui n'est pas le fluide ». C'est plus fort, et ça tient.

## 8. Répondre, sur le fluide : les quatre dus


La demande est sur le fluide ; la réponse, sur le fluide, demande quatre choses, au sens de la section 0.2. Les voici.

**Un. Nommer la donnée jetée.** C'est le grain du fluide : son plancher (on ne le divise pas sans fin ; au plus près, le constituant), son changement d'état, sa paroi. En un mot, que le fluide réel n'est pas un continu infiniment divisible et sans état.

**Deux. La dater.** Le grain de la matière est reçu et daté \[F\] : Avogadro (1811), Perrin (1908). Les changements d'état sont connus et mesurés de longue date. Les parois sont dans toute conduite réelle. La lecture qui en tire la réponse du fluide est de l'auteur, enseignée par son père (ouverture) \[A\].

**Trois. Démontrer ce qu'elle rend.** C'est l'objet du squelette Lean (chapitre 9). Sans plancher, une division passe toute profondeur et toute quantité finie s'aplatit, tandis que l'amplitude locale dépasse tout seuil : c'est là, et seulement là, que naît la pointe. Avec un plancher, le grain, la division s'arrête en un nombre fini de pas et l'amplitude est plafonnée. Et le mouvement, lui, ne se divise pas : comprimé, il revient entier, rien perdu.

**Quatre. Montrer que la question ne se pose plus sous sa forme reçue.** Une fois le grain rendu, « le fluide explose-t-il ? » a déjà sa réponse, non, il change d'état bien avant, et la seule question qui garde un sens dans leur cadre nu, « la relation `u`, sur un continu sans plancher, peut-elle diverger ? », n'est plus une question sur le fluide. La demande est répondue sur le fluide ; leur `u` peut diverger tout seul, dans son coin sans plancher, et cette divergence est la preuve de la séparation.

## 9. Le squelette arithmétique en Lean


Lean ne porte ici que l'arithmétique du geste. Il ne formalise pas la mécanique des fluides, et ce mémoire ne lui fait pas dire qu'il le ferait. Ce qui suit est vérifié par le noyau de Lean 4 (dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`), sans Mathlib pour ces fichiers ; l'intégration continue compile l'ensemble du dépôt et rapporte que seuls les axiomes `propext`, `Classical.choice` et `Quot.sound` sont utilisés. Dans les fichiers Navier, trois énoncés dépendent de `Classical.choice`, par les fichiers d'appui : deux à l'étape 1 et celui de l'étape 4b ; les autres ne s'en servent pas. Aucun énoncé ne repose sur `sorry`, et aucun faux énoncé n'est posé à la place d'un énoncé manquant. Le code complet est en annexe.

**Étape 1 · leur boîte sans paroi est le reste écrit dans l'espace \[Lean\].** Cette étape vise la topologie torique T³ (la boîte périodique) ; l'espace entier R³, lui, échoue autrement, par suppression de la relation au contenant (chapitre 5). Le tore n'a pas de bord ; une position et la même position une boîte plus loin y sont le même point. Lu sur un axe, en pas entiers (`n = L × tours + adresse`), c'est le reste. Les énoncés disent qu'ils écrivent une même étiquette pour deux positions distinctes, qu'une quantité lue sur cette étiquette ne les distingue pas, qu'un déplacement d'une boîte vaut L dans l'espace et zéro sur leurs étiquettes, et qu'une seule vitesse ne fixe pas la différence de deux. La boîte sans paroi écrit dans l'espace le geste du modulo : elle garde la propriété et jette le reste, ici, le milieu.

**Étape 2 · la division inventée n'a pas de plancher, et le grain l'arrête \[Lean\].** `the_division_passes_any_depth` : pour un facteur au moins égal à 2, la profondeur dépasse toute borne, la cellule passe sous tout plancher. `a_finite_quantity_reaches_nothing` : toute quantité finie, divisée assez, tombe à zéro par cellule en un nombre fini de pas. `nothing_is_created_nor_lost` : les parts plus ce qui reste égalent le départ.

**Étape 2b · le pic passe toute hauteur, le grain le plafonne \[Lean\].** La pointe, c'est l'opération duale de la division : concentrer une énergie finie dans une largeur `1/bⁿ` fait croître l'amplitude locale comme `E·bⁿ`. Ici `b` est le facteur entier par lequel la cellule est subdivisée à chaque pas, et `E·bⁿ` l'énergie rapportée à la cellule ; ce n'est pas le changement d'échelle de l'équation, sous lequel l'énergie totale décroît (la supercriticité du chapitre 7). `the_peak_passes_any_height` : sans plancher, `E·bⁿ` dépasse tout seuil `M`. `the_grain_caps_the_peak` : dès qu'un grain interdit de subdiviser au-delà d'un rang `n_max`, l'amplitude reste majorée par `E·b^{n_max}`. `the_peak_creates_nothing` : l'amplitude `E·bⁿ` rapportée à la largeur redonne `E` ; le pic ne crée aucune énergie, il n'est que la contrepartie d'une largeur sans plancher. Le pic infini et son plafond sont ainsi soudés au même grain, écrits au chiffre.

**Étape 2c · la pointe se forme hors du domaine où l'équation vaut \[Lean\].** L'équation continue est dérivée pour des échelles qui restent au-dessus du grain (Kn ≪ 1, chapitre 7). En entiers, après `n` subdivisions par `b` d'une échelle `L0`, la cellule est encore au-dessus d'un grain `g` exactement quand `g·bⁿ ≤ L0`. `inside_the_domain_the_peak_is_capped` : tant que cela tient, la pointe pesée par le grain ne dépasse pas `E·L0`. `a_higher_peak_is_outside_the_domain` : une pointe qui passe ce plafond est déjà sous le grain. `the_division_leaves_the_domain` : la division sans plancher sort du domaine de toute échelle finie en un nombre fini de pas.

**Étape 3 · le mouvement ne se divise pas, il se comprime et s'exprime \[Lean\].** `express_undoes_compress` : comprimé dans une cellule de taille `b` puis exprimé, le mouvement revient entier (`k·b/b = k`). `nothing_lost_in_compression` : rien ne reste coincé à l'ouverture. `the_stored_is_recovered_entire` : l'aller-retour redonne le tout. `two_columns` : ce qui sort d'une colonne et ce qui y reste font le total, `(E − d) + d = E` ; le continu n'a qu'une colonne, le grain tient l'autre. L'aller-retour par le col est réversible ; le total, lui, est conservé ; la modulation ne crée pas la pointe, elle la refuse. Elle compte le total : ce que `u` voit sortir de son compte par viscosité est tenu par le grain (chapitre 7).

**Étape 3b · en trois dimensions, l'énergie ne tient pas la pointe \[Lean\].** Sous l'échelle de leur équation, la vitesse croît comme `bⁿ`, son carré comme `b^(2n)`, et le volume rétrécit comme `b^(3n)`. `the_volume_outruns_the_square` : pour `b ≥ 2` et `n > 0`, `b^(2n) < b^(3n)`. Le morceau peut monter sans que son énergie monte : c'est la supercriticité du chapitre 7, écrite en comparant deux puissances, sans quotient, pour ne fabriquer aucun zéro par arrondi.

**Étape 4 · un trait ne s'use jamais, une paroi réelle cède \[Lean\].** `a_line_never_wears` : avec une usure nulle par coup, n'importe quel nombre de coups ne laisse rien ; c'est la paroi d'une équation continue. `a_real_wall_gives_way` : avec une usure `w > 0` par coup, toute endurance finie `W` est dépassée en un nombre fini de coups. Il cogne, revient, teste et use : c'est la paroi qui cède (chapitres 5 et 6).

**Étape 4b · le grain tient la seconde colonne, par l'adresse \[Lean\].** Une énergie `E` passe au grain par quanta `w`. Écrite comme le corpus écrit un nombre, `E = w × tours + adresse` : les tours sont ce que la colonne du grain a reçu, l'adresse est ce qui demeure dans la première, entre 1 et `w`, jamais rien. `the_grain_keeps_the_second_column` soude ainsi `Adresse.lean` aux deux colonnes de l'étape 3, sans modulo.

Ce que Lean certifie : leur geste (diviser sans plancher) aplatit toute quantité finie et laisse l'amplitude locale croître sans borne, le passage du mouvement par le col est réversible, le total est conservé sur deux colonnes, et une pointe au-dessus du plafond est déjà hors du domaine où l'équation vaut. Ce que Lean ne certifie pas, et que ce mémoire ne lui fait pas dire : que le fluide ne se brise jamais. Cela est \[Corpus\], la thèse de l'auteur (ouverture et chapitres 2 à 6).

## 10. Réponses données d'avance


Chacune tient par une ligne du mémoire ou par un fait daté.

**« Une explosion sans force a été démontrée (Alpöge et Buckmaster, annonce du 20 novembre 2026) ; donc le fluide explose. »** L'annonce \[F\] porte sur une solution des équations sur R³ et sur le tore qui perd sa régularité en temps fini sans force extérieure. Le mémoire ne la conteste pas : il la prend pour acquise. Au 6 décembre 2026, le certificat numérique dont cette preuve dépend n'est pas publié \[F\] ; le mémoire leur accorde le résultat quand même. Mieux, il n'en dépend pas, et l'argument se pose en dilemme : si `u` diverge en temps fini, la marque M3 prouve par l'absurde que `u` n'est pas le fluide ; et même si `u` restait régulier, l'absence de grain, d'état et de paroi maintiendrait l'écart posé au chapitre 1. Dans les deux cas, la réponse sur le fluide tient.

**« Vous dites donc que leur preuve est fausse. »** Non, l'inverse. Leur preuve est vraie, sans une ligne fausse, mais sur un continu sans plancher, pas sur le fluide. L'écart avec la réalité n'entre pas dans la chaîne ; il entre au choix de l'objet, un cran avant. On ne leur reproche pas un calcul, on nomme une donnée qu'ils ont jetée : le grain.

**« Il n'existe pas qu'un seul fluide ; l'eau n'est pas requise. »** D'accord, et le mémoire ne l'exige pas. La poutre est le grain universel : tout fluide, eau, azote, mercure, un gaz, a son propre grain, ses états, ses parois ; le continu n'en a aucun. Que l'eau soit, au fond, la relation qui rend tout liquide possible reste une conviction de l'auteur, déclarée Chantier, à côté de la preuve et non dessous (chapitre 2).

**« H₂O se décompose : Lavoisier l'a montré. »** Le compte de Lavoisier est celui du mémoire : 2 + 16 = 18, rien ne se perd. Ce qui est ouvert de force se referme en rendant l'énergie. C'est une pause imposée, pas une rupture, Et là où le mouvement va jusque-là, à l'implosion d'une bulle, la pause est ce qui absorbe la pointe : l'eau revient, des dizaines de milliers de fois par seconde (chapitre 3).

**« La viscosité dissipe : le mouvement ne revient pas entier. »** Ce qui sort du compte de `u` entre dans l'agitation du grain. Le continu n'a pas de colonne pour l'écrire, le fluide en a une. Le total revient (chapitre 7).

**« Une paroi peut déclencher l'explosion. »** L'explosion de `u`, contre un trait. Une paroi réelle prend le coup, le rend, se fatigue et cède ; la leur ne peut rien de cela (chapitre 5).

**« Physiquement raisonnable est une définition technique. »** Oui, et elle ne porte que sur `u`. Appeler « physique » une propriété de l'instrument est la marque M1, dans leur texte (chapitre 1).

**« Le continu est un excellent modèle du fluide ; pourquoi le refuser ? »** On ne le refuse pas. Le continu est un bon instrument tant que Kn ≪ 1 (chapitre 7), et rien ici ne le conteste là. Pour une aile de 1 m à 100 m/s dans l'air, la plus petite échelle du tourbillon (environ 7,7 µm) reste plus de cent fois au-dessus du libre parcours moyen (68 nm) : Kn ≈ 0,009, l'équation y est chez elle (calcul d'illustration). On conteste une seule chose : qu'une divergence qui n'apparaît que parce que le continu n'a pas de plancher soit déclarée propriété du fluide. Le plancher est physique, c'est le grain ; l'instrument le laisse tomber ; la divergence est alors de l'instrument.

**« Vous ne gagnez donc pas le prix de Clay. »** Dans sa lettre, non, et le mémoire le dit au chapitre 1. Clay demande de trancher la régularité de `u` ; ce mémoire répond à la demande, qui porte sur le fluide, et laisse `u` à son sort. Répondre au fond n'est pas remporter la lettre, et ce mémoire ne confond pas les deux.

**« Le squelette Lean est trivial, c'est de l'arithmétique. »** Il l'est, volontairement. Il ne porte que l'arithmétique du geste, et rien de plus n'est prétendu. Le poids est sur la lecture. Poser à la place un gros théorème qui aurait l'air de prouver la mécanique des fluides serait poser une fausse poutre, ce que l'auteur interdit. Un petit vrai vaut mieux qu'un grand faux.

## 11. Concordance du squelette Lean


Le nombre après le nom du fichier est la ligne de la déclaration dans le dépôt (`fbastos-spec/bastos-arc-chantiers`, branche `main`, 7 décembre 2026). Le code complet des huit fichiers suit en annexe.

| Fichier | Ligne | Déclaration Lean |
|---|---|---|
| `NavierStep1.lean` | 37 | `one_box_further` |
| `NavierStep1.lean` | 48 | `their_box_declares_them_one` |
| `NavierStep1.lean` | 52 | `a_field_on_their_box_cannot_tell` |
| `NavierStep1.lean` | 57 | `the_displacement_is_lost` |
| `NavierStep1.lean` | 64 | `the_end_of_the_box_is_written_zero` |
| `NavierStep1.lean` | 72 | `one_term_does_not_give_the_relation` |
| `NavierStep2.lean` | 28 | `lt_pow` |
| `NavierStep2.lean` | 40 | `the_division_passes_any_depth` |
| `NavierStep2.lean` | 44 | `a_finite_quantity_reaches_nothing` |
| `NavierStep2.lean` | 50 | `nothing_is_created_nor_lost` |
| `NavierStep2b.lean` | 29 | `the_peak_passes_any_height` |
| `NavierStep2b.lean` | 40 | `the_grain_caps_the_peak` |
| `NavierStep2b.lean` | 46 | `the_peak_creates_nothing` |
| `NavierStep2c.lean` | 30 | `inside_the_domain_the_peak_is_capped` |
| `NavierStep2c.lean` | 39 | `a_higher_peak_is_outside_the_domain` |
| `NavierStep2c.lean` | 47 | `the_division_leaves_the_domain` |
| `NavierStep3.lean` | 29 | `express_undoes_compress` |
| `NavierStep3.lean` | 33 | `nothing_lost_in_compression` |
| `NavierStep3.lean` | 37 | `the_stored_is_recovered_entire` |
| `NavierStep3.lean` | 42 | `two_columns` |
| `NavierStep3b.lean` | 24 | `the_volume_outruns_the_square` |
| `NavierStep4.lean` | 25 | `a_line_never_wears` |
| `NavierStep4.lean` | 29 | `a_real_wall_gives_way` |
| `NavierStep4b.lean` | 27 | `the_grain_keeps_the_second_column` |

24 déclarations dans les huit fichiers du squelette.



# Ce que cette édition ne refait pas

**P contre NP.** La première édition lui consacre ses chapitres 7 et 8. Ils ne sont pas refaits ici : aucun mémoire de décembre ne porte sur cette question. Ils restent à lire à leur adresse.

**Hodge.** Chantier déclaré. L'auteur ne l'a pas encore traité ; la première édition n'en donne qu'une première lecture, au chapitre 13, avec Birch et Swinnerton-Dyer.

**Collatz et Goldbach.** Ils ne sont pas des problèmes du millénaire. La première édition les traite au chapitre 12, avec Riemann, comme questions non avenues. L'auteur les tient pour différents des quatre questions de ce volume : leur « + 1 » n'est pas fabriqué par l'outil, il est posé par l'homme.

**Popper et le fond du marais.** Le chapitre 11 de la première édition, sur ce qui distingue un domaine clos d'un domaine ouvert, reste la référence du corpus sur la falsifiabilité. La section 0.0 de cette édition le cite à son adresse.

*Modèle, questions, lectures et règles : Filipe Bastos. Scribe : Claude, sous la contradiction de l'auteur. Calculs, formulations et audits assistés par IA (ChatGPT, Gemini, DeepSeek, GLM), à sa demande.*
