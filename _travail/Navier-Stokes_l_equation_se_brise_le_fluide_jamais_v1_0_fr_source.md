---
title: "Navier–Stokes : l'équation se brise, le fluide jamais"
subtitle: "Le grain du fluide, le continu sans plancher, et la singularité comme artefact de l'instrument · lecture du corpus ARC vérifiée en Lean 4"
author: "Filipe Bastos · Corpus ARC (Architecture de la Cohérence Relationnelle)"
date: "Mémoire, version 1.0 · 20 décembre 2026 · Licence CC BY 4.0"
lang: fr
---

*Idées, thèse et lecture : Filipe Bastos, d'après ce que lui a enseigné son père. Formalisation Lean, rédaction de synthèse et contrôles : avec Claude (Anthropic). Compilation : Lean 4.32.0, noyau seul, dépôt fbastos-spec/bastos-arc-chantiers, branche main, 7 décembre 2026. ORCID 0009-0003-6671-1323.*

**Résumé.** Le prix du millénaire demande si les équations de Navier-Stokes incompressibles, en trois dimensions, gardent une solution régulière pour tout temps à partir d'une donnée régulière, ou si une telle solution peut exploser en temps fini. Leur demande porte sur le fluide. Ce mémoire répond sur le fluide. Il montre d'abord que l'objet de leur question, le champ de vitesse continu noté `u`, n'est pas le fluide : tout fluide réel a un grain, des états et des parois ; `u` est un continu sans grain, sans changement d'état, sans plancher. La thèse, enseignée à l'auteur par son père, tient en une phrase : le fluide ne se brise jamais ; ce qui se brise, ce sont les relations forcées qui empruntent le fluide, et leurs parois. L'explosion que cherche l'énoncé est une propriété de ce continu inventé, non du fluide. Le point à tenir est précis, et c'est lui qui rend la réponse solide : leur preuve de l'explosion, on la leur accorde entière, sans une ligne fausse ; mais elle porte sur un objet qui n'est pas le fluide. La faute n'est pas dans la chaîne, elle est une donnée jetée avant la chaîne, le grain. Le mémoire nomme cette donnée et montre, sur un squelette arithmétique vérifié en Lean 4, le geste exact : sans plancher, une division passe toute profondeur et toute quantité finie s'aplatit, tandis que l'amplitude locale dépasse tout seuil ; avec un grain, l'une s'arrête et l'autre est plafonnée ; et le mouvement comprimé revient entier, rien perdu. La thèse du fluide est démontrée par l'absurde, à partir du grain (chapitre 9) ; le mémoire ne prétend pas prouver la régularité de `u` au sens de Clay, et il n'en a pas besoin : l'explosion de `u` est versée comme preuve que `u` n'est pas le fluide.

Dans tout ce mémoire, \[A\] marque un axiome de l'auteur, \[F\] un fait reçu et daté, \[Corpus\] un énoncé lu sous les axiomes du corpus, \[Lean\] un énoncé vérifié par le noyau de Lean 4.

# Ouverture · Ce que mon père m'a montré

Je n'ai pas appris cela dans un livre. Mon père me l'a montré quand j'étais petit, avec des mots simples.

L'eau ne casse pas. Quand on la serre, elle s'en va. Quand on la chauffe, elle change : elle quitte, elle sort par les parois en humidité. Quand on la bloque, elle gèle, elle gonfle, elle trouve la fissure. Elle ne se brise jamais. Elle se transforme pour survivre.

Ce n'est pas une façon de parler. C'est ce que fait l'eau, tous les jours, sous nos yeux. On la met dans une casserole, elle part en vapeur. On la met au froid, elle devient glace et pousse sur ce qui la tient. On la met sous pression, elle cherche la sortie, et s'il n'y en a pas, elle use ce qui la retient jusqu'à ce que ça cède. Ce n'est jamais l'eau qui cède. C'est ce qui la tient.

Pense à une souris devant un trou. Elle ne se coupe pas en deux pour passer. Elle tâte, elle se comprime, et elle passe par l'ouverture, entière, de l'autre côté. Mais il y a un plancher : l'os, le crâne. En dessous, elle ne passe pas ; elle s'arrête, ou elle cherche une autre ouverture. Le fluide fait pareil au resserrement.

Alors quand on me dit qu'un fluide peut exploser, je réponds ce que je sais depuis toujours : un fluide n'explose pas. Il fuit, il se cache, il absorbe, il change d'état. Ce qui a cette capacité à se moduler ne se brise pas. Un adaptatif ne se brise jamais.

L'eau est le fluide que je lis le mieux, celui que mon père m'a mis sous les yeux ; c'est par elle que j'entre dans tous les autres. Le sablier, lui, est mon image à moi, pas celle de mon père. Lui disait que l'eau change d'état, qu'elle quitte, qu'elle sort par les parois en humidité. Le fond vient de lui. Ce mémoire dit cela proprement, dans les termes de la question qu'on pose, et pour tout fluide, pas pour l'eau seule.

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

Une question se ferme de deux façons. Résoudre, c'est valider la question et lui donner la réponse qu'elle demande, dans son cadre. Rendre **non avenue** (Volume 5, *Les Grands Problèmes*, chapitre 12, §0), c'est démontrer que la question fut posée dans un cadre auquel il manquait une donnée, nommer cette donnée, la dater, démontrer ce qu'elle rend, et montrer qu'une fois rendue la question ne se pose plus sous sa forme reçue : elle interrogeait l'instrument et non l'objet. Le second geste est plus exigeant que le premier : quatre choses sont demandées, et le chapitre « Répondre, sur le fluide : les quatre choses demandées » les rend.

## 0.3 Sortir du cadre pour juger le siège

Il faut dire pourquoi ce mémoire regarde leur construction du dehors, et pourquoi ce regard est légitime.

Leur énoncé (Fefferman, \[1\]) demande, pour les équations de Navier-Stokes incompressibles en trois dimensions, sur R³ ou sur le tore T³, si une donnée initiale régulière garde une solution régulière pour tout temps, ou si elle peut exploser en temps fini. L'objet sur lequel la question porte n'est pas l'eau : c'est un champ de vitesse, défini en chaque point d'un espace continu, sans paroi (R³ l'ouvre, T³ le referme sur lui-même : ni l'un ni l'autre n'a de bord) et divisible à l'infini. Leur cadre commence donc par remplacer le fluide réel, qui a un grain, des états et des parois, par un continu qui n'en a aucun. La question de l'explosion est lue depuis ce siège.

Quand un cadre fait cela, on ne peut pas le juger du dedans. Du dedans, on ne peut que demander si le champ reste régulier, donc tenir pour acquis le remplacement même qu'il s'agit d'examiner. C'est la leçon de Gödel et de Gentzen : la cohérence de l'arithmétique ne s'établit pas dans l'arithmétique ; Gentzen est sorti du système, et c'est en sortant qu'il a pu dire ce que le système tenait. Le parallèle est un parallèle de forme, et il est déclaré tel.

Ce mémoire sort de la même façon. Il ne mesure pas depuis leur siège. Il regarde, sur la définition même de leur champ, ce que la construction garde et ce qu'elle jette avant que la question soit posée : le grain de l'eau, son plancher, son changement d'état, sa paroi.

## 0.4 Trois marques d'un énoncé posé dans un cadre en cause

Les énoncés du prix du millénaire sont écrits dans une langue qui change l'objet en route sans changer son nom (Volume 5, chapitre 1). Trois marques le signalent, toujours les mêmes \[Corpus\] :

- **M1**, un seul nom pour deux objets de statut distinct ;
- **M2**, une file sans fin terminée par un signe égal ;
- **M3**, ce que l'instrument fabrique, déclaré propriété de l'objet.

**Pour ce problème.** Pour Navier-Stokes : le mot « fluide » couvre deux objets de statut distinct, le fluide réel (avec son grain, ses états, ses parois) et le champ de vitesse, une relation posée sur tout l'espace, un continu sans grain (M1) ; ce champ est défini par une subdivision sans fin de l'espace, close par le signe égal de l'équation (M2) ; et ce que l'instrument fabrique, l'explosion, une divergence qui n'apparaît que parce que le champ n'a ni grain, ni plancher, ni changement d'état, ni paroi, est interrogé comme une propriété du fluide (M3).

## 0.5 Les précédents : un parallèle de forme

L'histoire des mathématiques compte, parmi ses grandes résolutions, des réponses qui ne disent ni oui ni non. Elles démontrent que le cadre où la question est posée ne peut pas la trancher, ou que la demande est impossible avec les outils posés. Chacune est tenue pour une résolution complète (\[F\]).

- **L'hypothèse du continu**, premier problème de Hilbert (1900). Gödel (1938, monographie de 1940) démontre qu'on ne peut pas la réfuter à partir des axiomes reçus de la théorie des ensembles ; Cohen (1963) démontre qu'on ne peut pas non plus la démontrer. La réponse est que la question, posée dans ce cadre, n'a pas de réponse dans ce cadre.
- **Le dixième problème de Hilbert.** On demandait un procédé qui décide si une équation diophantienne a des solutions entières. Matiyasevich (1970), achevant les travaux de Davis, Putnam et Robinson, démontre qu'un tel procédé ne peut pas exister.
- **Les équations de degré cinq.** On cherchait une formule par radicaux. Ruffini (1799) puis Abel (1824) démontrent qu'il n'en existe pas en général.
- **Les constructions à la règle et au compas.** La duplication du cube et la trisection de l'angle sont déclarées impossibles par Wantzel (1837) ; la quadrature du cercle par Lindemann (1882).

Chacune de ces réponses est finale : personne ne cherche plus la formule du degré cinq, ni le compas qui triple l'angle.

Ces précédents ne sont pas le postulat ; ils en sont un parallèle de forme, déclaré tel. Ce qui leur est emprunté tient en deux choses, qui ne dépendent pas de leur mécanisme : qu'une preuve certifie une construction et non l'objet, et qu'une question se ferme aussi en démontrant ce que son cadre ne peut pas fixer.

**Pour ce problème.** Pour Navier-Stokes, la demande nomme le fluide (chapitre 1) : la fermeture n'est donc pas de rendre la question non avenue, mais d'y répondre, sur le fluide. Ce mémoire n'affirme pas que la construction demandée par Clay est impossible, et il n'affirme pas que leur preuve de l'explosion contient une erreur : elle est valide, mais sur un continu sans plancher, pas sur le fluide. Les précédents servent de parallèle de forme ; le mécanisme est propre à Navier-Stokes, donné aux chapitres 1 à 9.



# 1. Leur demande porte sur le fluide

C'est la pierre d'entrée, et tout tient sur elle.

**L'énoncé \[F\].** Le problème du prix (Fefferman, *Existence and smoothness of the Navier-Stokes equation*, Clay Mathematics Institute, 2000) porte sur les équations de Navier-Stokes incompressibles en trois dimensions d'espace, sur l'espace entier R³ ou sur le tore T³. On se donne une vitesse initiale régulière, à énergie finie, et une viscosité. On demande de démontrer l'une de deux choses : ou bien une solution régulière pour tout temps, ou bien une donnée régulière dont la solution cesse d'être régulière en temps fini, une explosion.

**« Physiquement raisonnable ».** L'énoncé réclame des solutions « physiquement raisonnables », et il définit ce mot : une solution l'est si elle est régulière et d'énergie cinétique bornée (∫|`u`|² < ∞). La définition ne porte que sur `u`. Le mot de l'objet, « physique », est donné à une propriété de l'instrument : c'est la marque M1, dans leur propre texte. Et l'énoncé s'ouvre en disant de ces équations qu'elles « décrivent le mouvement d'un fluide ». L'objet visé, en son fond, c'est le fluide.

**Deux objets sous un seul nom.** Dans leur traitement, le fluide est représenté par le champ `u`, défini en chaque point de l'espace. Or ce champ n'est pas le fluide. Tout fluide réel a un grain : un nombre fini de constituants dans tout volume fini. Il a des états : il gèle, bout, s'évapore. Il a des parois : tout fluide réel est tenu par quelque chose. Le champ `u`, lui, est un continu divisible à l'infini, sans grain ; il ne change jamais de nature, sans état ; et il n'a pas de paroi (R³ est ouvert sans bord, T³ se referme sans bord). Un seul mot, « fluide », pour deux objets de statut distinct : c'est la marque M1 de la section 0.

**Ce que ce mémoire répond.** Puisque la demande est sur le fluide, la réponse est sur le fluide : il ne se brise pas. C'est une réponse directe, pas un contournement. Et elle ne tient pas malgré leur explosion de `u` : elle tient grâce à elle. Leur explosion porte sur `u`, le continu sans plancher, pas sur le fluide. Elle est donc la preuve que `u` n'est pas le fluide.

**Ce que ce mémoire critique.** Il ne critique pas l'équation. Elle vaut dans son domaine, et rien ici ne change pour un avion ou pour la météo. Il critique la question, qui sort de ce domaine, et la conclusion, qui colle sur le fluide ce qui n'est vrai que du champ.

**Ce que ce mémoire ne prétend pas.** Il ne prouve pas que `u` reste régulier pour tout temps (l'option A de Clay), et il n'affirme pas que leur preuve de l'explosion contient une erreur. On la leur accorde entière. Répondre sur le fluide n'est pas gagner le prix dans sa lettre ; c'est répondre à la demande dans son fond. Les deux ne se confondent pas, et ce mémoire ne les confond pas.

# 2. Tout fluide a son grain

Le fluide réel n'est pas un continu. C'est le seul fait dont la réponse a besoin, et il vaut pour tous les fluides, pas pour l'eau seule \[Corpus\].

Tout fluide a un grain \[F\] : il est fait de constituants en nombre fini dans tout volume fini, et on ne peut pas le diviser sans fin. L'eau a ses molécules, et déjà, bien au-dessus, ses gouttes ; l'azote liquide, le mercure, un gaz ont chacun leur grain atomique ou moléculaire. Sous une certaine taille, il n'y a plus le fluide, il y a un constituant, puis plus rien de lui. Tout fluide a des états \[F\] : sous contrainte, il ne se rompt pas, il gèle, bout, s'évapore, se condense ; il quitte un état pour un autre. Et tout fluide réel a une relation à son milieu \[F\] : il est tenu, et c'est sur cette paroi que les contraintes s'exercent.

Le plancher n'est pas une idée neuve. Aristote le pose déjà contre la division sans fin d'Anaxagore : une chair ou un os ne peut pas être d'une petitesse quelconque sans cesser d'être chair ou os (*Physique*, I, 4) \[F\].

Le champ `u` n'a rien de cela : ni grain, ni état, ni paroi. En place du fluide réel, on a posé un objet qui n'a aucune de ses trois propriétés. La question d'après ne porte plus sur le fluide ; elle porte sur cet objet.

L'eau tient dans ce mémoire la place de l'archétype, non celle du substrat. C'est le fluide que l'auteur lit le mieux, celui par lequel il entre dans tous les autres, et la voix de son père en porte l'image. Que l'eau soit, au fond, la relation qui rend tout liquide possible, « sans eau, sous une forme, aucun liquide », est une conviction de l'auteur qu'il ne peut pas encore démontrer ; elle reste un Chantier déclaré, à côté de la preuve, jamais dessous. La poutre, elle, est le grain, et le grain est universel.

# 3. Ce qui se brise : la relation, pas le fluide

Le fluide ne se brise jamais ; ce qui se brise, ce sont les relations forcées qui empruntent le fluide \[Corpus\]. Le champ `u` est une telle relation : une manière de décrire, point par point, le mouvement que le fluide porte à un instant. Quand on dit que « le fluide explose », on dit en vérité que cette relation cesse d'être régulière. Ce n'est pas le fluide qui cède, c'est la description.

L'image est celle d'une vinaigrette. On bat l'huile et le vinaigre, on force une émulsion. Elle tient un moment, puis se défait : l'huile remonte, le vinaigre descend. On dit que « la vinaigrette a cassé ». Mais ni l'huile ni le vinaigre n'ont cassé ; ils sont là, entiers. Ce qui a cédé, c'est la relation forcée et la contention qui la tenait. Le fluide survit toujours à la relation qu'on lui fait porter.

De même, la propriété liquide se perd sans que la matière se perde. Chauffée, l'eau quitte l'état liquide : la relation « liquide » se défait, l'eau part en vapeur, intacte, et revient en gouttes sur une paroi froide. Ce que l'énoncé appelle une singularité, le corpus le lit ainsi : la fin d'une relation, et l'illusion que l'objet a disparu. C'est le prolongement de Lavoisier \[F\] : rien ne se perd, rien ne se crée, tout se transforme. La matière cristallise, s'évapore, se cache, donne l'illusion de disparaître, et revient toujours. Il n'y a pas de disparition, il y a un changement d'état qu'un champ sans état ne peut pas voir.

L'objection de la chimie se lit de la même façon. On dit que l'eau « se décompose » par électrolyse. Le compte dit autre chose \[F\] : 18 grammes d'eau donnent 2 grammes d'hydrogène et 16 grammes d'oxygène, 2 + 16 = 18, rien ne manque ; il faut fournir de l'énergie pour tenir le lien ouvert, et cette énergie est rendue quand les deux gaz se reprennent et redonnent les 18 grammes d'eau. L'eau ne se décompose pas : on lui impose une pause \[Corpus\]. Il y faut une contrainte étrangère, un courant, un fer incandescent, des milliers de degrés ; dans un écoulement ordinaire le mouvement seul n'y suffit pas, et c'est le mouvement que la question de Navier-Stokes interroge. Et là où le mouvement va jusqu'à ouvrir des liens, une expérience montre ce qu'il en est \[F\]. Quand une bulle se referme dans un liquide, le calcul continu donne une explosion : la vitesse de la paroi part à l'infini quand le rayon tend vers zéro (Rayleigh, 1917). C'est leur pointe, sans une ligne fausse. L'eau, au même endroit, ne fait pas le point : elle se comprime, change d'état, puis des liens s'ouvrent, l'excès sort en lumière (sonoluminescence ; Suslick et Flannigan, 2008), et elle redevient eau. Tous les atomes sont comptés. Une même bulle refait ce cycle des dizaines de milliers de fois par seconde, des heures durant, dans la même eau (Gaitan, 1990). La pause n'est donc pas ce que le mouvement fait subir à l'eau : c'est ce par quoi l'eau refuse la pointe, un plancher de plus \[Corpus\]. Et la pause n'a pas de durée fixée : comme la vapeur ne dit pas quand elle redeviendra goutte, les deux gaz ne disent pas quand ils redeviendront eau. Ce qui décide du retour n'est pas un délai, c'est une rencontre, la paroi froide pour l'une, l'étincelle pour les autres : la relation au milieu (chapitre 5). Se défaire pour se refaire n'est pas se briser.

# 4. Le mouvement ne se divise pas : il se comprime et s'exprime

Il faut un mot juste. Le mouvement ne se divise jamais \[Corpus\]. Dire qu'il « se divise » est une erreur de terme. Le mouvement se comprime et s'exprime, comme une respiration. Ce qui se divise, c'est leur invention, la relation `u` portée par le fluide, et c'est elle, pas le mouvement, qui peut se couper en morceaux de plus en plus fins.

Le sablier dit la chose. On comprime un mouvement dans un petit col : rien n'est perdu, tout est enregistré, stocké, en attente. On ouvre le col : le mouvement s'exprime, il ressort entier, par l'autre côté. C'est une mise en réserve, pas une destruction. L'énergie était là tout du long ; elle passe le goulot et revient.

La souris et l'ouverture disent la même chose au resserrement. Le fluide qui rencontre un étranglement ne se file pas à l'infini : il se comprime et passe l'ouverture, comme la souris passe le trou, entier de l'autre côté. Et quand l'ouverture descend sous son grain, il ne s'amincit plus : il change d'état, il sort par la paroi, il trouve un autre passage. Il y a toujours un plancher ; en dessous, on ne divise pas, on change de route ou d'état.

Un mot sur « comprimer ». Leur équation est dite incompressible : elle pose que le volume ne varie jamais, ce qui revient à une vitesse du son infinie \[F\]. Le corpus parle ici de la compression du mouvement dans un resserrement, non du volume. Mais le fluide réel a aussi une compressibilité finie, et c'est elle qui porte le coup de bélier du chapitre 6, dont la surpression vaut ρ·c·Δv avec une vitesse du son c finie (Joukowsky, 1898) \[F\]. En posant c infinie, l'équation jette encore une donnée du fluide.

Le tourbillon se comprend ainsi : le tourbillon n'est pas le fluide \[Corpus\]. La spirale, la tornade, le vortex ne sont pas la matière, ce sont du mouvement comprimé, une forme que le mouvement prend quand il est serré. Un tourbillon ne se brise pas : il peut filer sa spirale jusque dans l'invisible, changer d'état, passer le sablier de l'autre côté. Le confondre avec le fluide, puis demander s'il « casse », c'est demander si une forme du mouvement peut détruire la matière qui la porte. Elle ne le peut pas. La forme passe ; le fluide reste.

# 5. La paroi, la source, la relation

C'est la relation au milieu qui détermine le reste \[Corpus\]. Le comportement du fluide n'est pas fixé par le fluide seul : il est fixé par sa relation au bord, au contenant, à l'extérieur. Deux écoles s'opposent sur la vitesse au contact d'une paroi : l'une la dit nulle (adhérence), l'autre non (glissement). Les deux ont raison, parce que ce qu'elles mesurent, c'est une relation, et une relation a deux côtés.

La vitesse n'est pas nulle à la paroi ; elle tourbillonne à la source. Au contact, le fluide semble au repos, parce que la paroi a pris le mouvement de face et l'a renvoyé ; mais ce mouvement ne disparaît pas, il se comprime en une spirale, juste là, et repart vers la source. Ce qu'on lit « vitesse nulle » est une vitesse comprimée au contact ; ce qu'on lit « glissement » est la même vitesse exprimée un cran plus loin. Deux côtés du même col. L'histoire de l'équation porte les deux \[F\] : Navier, qui partait des molécules, écrit en 1823 un glissement à la paroi, proportionnel au cisaillement ; Stokes pose l'adhérence, qui s'impose entre 1845 et 1851 ; et le débat a duré tout le siècle.

Et c'est ici que leur cadre se coupe du fluide. Leur cas le plus dur, celui de Clay, est le cas **sans paroi** : R³ ouvert, le tore refermé sur lui-même, ni l'un ni l'autre n'a de bord. Ils ont retiré le milieu pour isoler le fluide sur lui-même. Mais c'est le milieu qui détermine le comportement. Leur explosion se forme donc exactement là où la relation qui gouverne a été coupée.

On objectera que, dans une équation continue, une paroi peut au contraire déclencher l'explosion (Chen et Hou, équations d'Euler dans un cylindre à bord r = 1 ; arXiv, 2022 ; PNAS, 2025) \[F\]. L'explosion de quoi ? De `u`. Leur paroi est une condition de bord du continu, un trait sans grain : elle ne prend pas le coup, ne le rend pas, ne se fatigue pas, ne cède pas. Une paroi réelle fait les quatre, et c'est elle qui cède, jamais le fluide (chapitre 6). Qu'un trait laisse `u` partir à l'infini montre qu'il ne fait pas le travail d'une paroi.

# 6. Le confiné : il cogne, revient, teste, et use

Prenons le cas extrême, celui qu'on croit décisif : un fluide enfermé, pulvérisé sans arrêt à des pressions gigantesques, toutes sorties fermées. S'il devait se briser quelque part, ce serait là.

Il ne se brise pas. À la paroi, il semble au repos ; mais il provoque une spirale inverse, il renvoie le mouvement vers la source. Il cogne, revient, teste, et use. Il ne perce pas la contention d'un coup ; il la fatigue. Chaque coup est rendu, comprimé, reparti ; et à force d'être rendue, la paroi s'épuise et finit par céder. C'est ce que la science reçue nomme, par ses mesures, le coup de bélier, la cavitation, l'érosion \[F\] ; la roche creusée par l'eau en est la trace longue. Ce qui cède n'est jamais le fluide : c'est la contention, selon sa densité et sa fragilité. Et si on chauffe au lieu de comprimer, le fluide a deux sorties encore : il saute la contention, la paroi éclate sous la vapeur ; ou il humidifie la paroi, il sort en vapeur par le moindre pore. Dans tous les cas il quitte, il ne rompt pas.

# 7. Comment ils arrivent à l'autre réponse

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

**Les planchers, au chiffre.** Calcul d'illustration, refait par script, sur un cas choisi et non mesuré : de l'eau à 20 °C sous une atmosphère (998,2 kg/m³, pression de vapeur 2 339 Pa, son à 1 482 m/s), un tourbillon de 1 cm tournant à 1 m/s, resserré selon l'échelle de leur équation (vitesse en 1/largeur). La pression au cœur passe sous la pression de vapeur à 14,08 m/s, donc à 0,71 mm : la cavitation commence à l'œil nu, plus de deux millions de fois au-dessus de l'écart entre molécules (0,311 nm). Contre une paroi, un arrêt de 300 m/s donne ρ·c·Δv = 443,8 MPa, au-delà de la limite d'élasticité courante d'un acier de conduite (250 à 400 MPa). La vitesse du son est atteinte à 6,75 µm : là, « incompressible » ne décrit plus rien. Et de 1 cm au grain, il n'y a que 24 divisions par deux. Quatre planchers avant le point ; leur équation n'en a aucun.

C'est pour cela qu'un relecteur ne pourra pointer aucune erreur dans leur ligne : il n'y en a pas. La réponse de ce mémoire n'est pas « leur preuve est fausse », c'est « leur preuve est vraie sur un objet qui n'est pas le fluide ». C'est plus fort, et ça tient.

# 8. Répondre, sur le fluide : les quatre choses demandées

La demande est sur le fluide ; la réponse, sur le fluide, demande quatre choses, au sens de la section 0.2. Les voici.

**Un. Nommer la donnée jetée.** C'est le grain du fluide : son plancher (on ne le divise pas sans fin ; au plus près, le constituant), son changement d'état, sa paroi. En un mot, que le fluide réel n'est pas un continu infiniment divisible et sans état.

**Deux. La dater.** Le grain de la matière est reçu et daté \[F\] : Avogadro (1811), Perrin (1908). Les changements d'état sont connus et mesurés de longue date. Les parois sont dans toute conduite réelle. La lecture qui en tire la réponse du fluide est de l'auteur, enseignée par son père (ouverture) \[A\].

**Trois. Démontrer ce qu'elle rend.** C'est l'objet du squelette Lean (chapitre 9). Sans plancher, une division passe toute profondeur et toute quantité finie s'aplatit, tandis que l'amplitude locale dépasse tout seuil : c'est là, et seulement là, que naît la pointe. Avec un plancher, le grain, la division s'arrête en un nombre fini de pas et l'amplitude est plafonnée. Et le mouvement, lui, ne se divise pas : comprimé, il revient entier, rien perdu.

**Quatre. Montrer que la question ne se pose plus sous sa forme reçue.** Une fois le grain rendu, « le fluide explose-t-il ? » a déjà sa réponse, non, il change d'état bien avant, et la seule question qui garde un sens dans leur cadre nu, « la relation `u`, sur un continu sans plancher, peut-elle diverger ? », n'est plus une question sur le fluide. La demande est répondue sur le fluide ; leur `u` peut diverger tout seul, dans son coin sans plancher, et cette divergence est la preuve de la séparation.

# 9. Le squelette arithmétique en Lean

Lean ne porte ici que l'arithmétique du geste. Il ne formalise pas la mécanique des fluides, et ce mémoire ne lui fait pas dire qu'il le ferait. Ce qui suit est vérifié par le noyau de Lean 4 (dépôt `fbastos-spec/bastos-arc-chantiers`, branche `main`), sans Mathlib pour ces fichiers ; l'intégration continue compile l'ensemble du dépôt et rapporte que seuls les axiomes `propext`, `Classical.choice` et `Quot.sound` sont utilisés. Dans les fichiers Navier, trois énoncés dépendent de `Classical.choice`, par les fichiers d'appui : deux à l'étape 1 et celui de l'étape 4b ; les autres ne s'en servent pas. Aucun énoncé ne repose sur `sorry`, et aucun faux énoncé n'est posé à la place d'un énoncé manquant. Le code complet est en annexe.

**Étape 1 · leur boîte sans paroi est le reste écrit dans l'espace \[Lean\].** Cette étape vise la topologie torique T³ (la boîte périodique) ; l'espace entier R³, lui, échoue autrement, par suppression de la relation au contenant (chapitre 5). Le tore n'a pas de bord ; une position et la même position une boîte plus loin y sont le même point. Lu sur un axe, en pas entiers (`n = L × tours + adresse`), c'est le reste. Les énoncés disent qu'ils écrivent une même étiquette pour deux positions distinctes, qu'une quantité lue sur cette étiquette ne les distingue pas, qu'un déplacement d'une boîte vaut L dans l'espace et zéro sur leurs étiquettes, et qu'une seule vitesse ne fixe pas la différence de deux. La boîte sans paroi écrit dans l'espace le geste du modulo : elle garde la propriété et jette le reste, ici, le milieu.

**Étape 2 · la division inventée n'a pas de plancher, et le grain l'arrête \[Lean\].** `the_division_passes_any_depth` : pour un facteur au moins égal à 2, la profondeur dépasse toute borne, la cellule passe sous tout plancher. `a_finite_quantity_reaches_nothing` : toute quantité finie, divisée assez, tombe à zéro par cellule en un nombre fini de pas. `nothing_is_created_nor_lost` : les parts plus ce qui reste égalent le départ.

**Étape 2b · le pic passe toute hauteur, le grain le plafonne \[Lean\].** La pointe, c'est l'opération duale de la division : concentrer une énergie finie dans une largeur `1/bⁿ` fait croître l'amplitude locale comme `E·bⁿ`. Ici `b` est le facteur entier par lequel la cellule est subdivisée à chaque pas, et `E·bⁿ` l'énergie rapportée à la cellule ; ce n'est pas le changement d'échelle de l'équation, sous lequel l'énergie totale décroît (la supercriticité du chapitre 7). `the_peak_passes_any_height` : sans plancher, `E·bⁿ` dépasse tout seuil `M`. `the_grain_caps_the_peak` : dès qu'un grain interdit de subdiviser au-delà d'un rang `n_max`, l'amplitude reste majorée par `E·b^{n_max}`. `the_peak_creates_nothing` : l'amplitude `E·bⁿ` rapportée à la largeur redonne `E` ; le pic ne crée aucune énergie, il n'est que la contrepartie d'une largeur sans plancher. Le pic infini et son plafond sont ainsi soudés au même grain, écrits au chiffre.

**Étape 2c · la pointe se forme hors du domaine où l'équation vaut \[Lean\].** L'équation continue est dérivée pour des échelles qui restent au-dessus du grain (Kn ≪ 1, chapitre 7). En entiers, après `n` subdivisions par `b` d'une échelle `L0`, la cellule est encore au-dessus d'un grain `g` exactement quand `g·bⁿ ≤ L0`. `inside_the_domain_the_peak_is_capped` : tant que cela tient, la pointe pesée par le grain ne dépasse pas `E·L0`. `a_higher_peak_is_outside_the_domain` : une pointe qui passe ce plafond est déjà sous le grain. `the_division_leaves_the_domain` : la division sans plancher sort du domaine de toute échelle finie en un nombre fini de pas.

**Étape 3 · le mouvement ne se divise pas, il se comprime et s'exprime \[Lean\].** `express_undoes_compress` : comprimé dans une cellule de taille `b` puis exprimé, le mouvement revient entier (`k·b/b = k`). `nothing_lost_in_compression` : rien ne reste coincé à l'ouverture. `the_stored_is_recovered_entire` : l'aller-retour redonne le tout. `two_columns` : ce qui sort d'une colonne et ce qui y reste font le total, `(E − d) + d = E` ; le continu n'a qu'une colonne, le grain tient l'autre. L'aller-retour par le col est réversible ; le total, lui, est conservé ; la modulation ne crée pas la pointe, elle la refuse. Elle compte le total : ce que `u` voit sortir de son compte par viscosité est tenu par le grain (chapitre 7).

**Étape 3b · en trois dimensions, l'énergie ne tient pas la pointe \[Lean\].** Sous l'échelle de leur équation, la vitesse croît comme `bⁿ`, son carré comme `b^(2n)`, et le volume rétrécit comme `b^(3n)`. `the_volume_outruns_the_square` : pour `b ≥ 2` et `n > 0`, `b^(2n) < b^(3n)`. Le morceau peut monter sans que son énergie monte : c'est la supercriticité du chapitre 7, écrite en comparant deux puissances, sans quotient, pour ne fabriquer aucun zéro par arrondi.

**Étape 4 · un trait ne s'use jamais, une paroi réelle cède \[Lean\].** `a_line_never_wears` : avec une usure nulle par coup, n'importe quel nombre de coups ne laisse rien ; c'est la paroi d'une équation continue. `a_real_wall_gives_way` : avec une usure `w > 0` par coup, toute endurance finie `W` est dépassée en un nombre fini de coups. Il cogne, revient, teste et use : c'est la paroi qui cède (chapitres 5 et 6).

**Étape 4b · le grain tient la seconde colonne, par l'adresse \[Lean\].** Une énergie `E` passe au grain par quanta `w`. Écrite comme le corpus écrit un nombre, `E = w × tours + adresse` : les tours sont ce que la colonne du grain a reçu, l'adresse est ce qui demeure dans la première, entre 1 et `w`, jamais rien. `the_grain_keeps_the_second_column` soude ainsi `Adresse.lean` aux deux colonnes de l'étape 3, sans modulo.

Ce que Lean certifie : leur geste (diviser sans plancher) aplatit toute quantité finie et laisse l'amplitude locale croître sans borne, le passage du mouvement par le col est réversible, le total est conservé sur deux colonnes, et une pointe au-dessus du plafond est déjà hors du domaine où l'équation vaut. **Théorème (par l'absurde).** Tout fluide a un grain \[F\] (chapitre 2). Supposons qu'un fluide se brise au sens de leur énoncé, c'est-à-dire qu'il porte une pointe sans borne. Cette pointe passe alors le plafond `E·L0`, donc la cellule est déjà sous le grain \[Lean\] (`a_higher_peak_is_outside_the_domain`, étape 2c). Ici `g·bⁿ ≤ L0` est l'écriture en entiers de Kn ≪ 1 (chapitre 7) : c'est le fait physique qui relie la ligne au fluide \[F\]. Sous le grain, il n'y a plus de fluide \[F\]. Contradiction. Donc aucun fluide ne porte la pointe de leur énoncé : ce qui diverge est `u`, hors du fluide, et le fluide ne se brise pas. La même ligne se lit dans l'autre sens : au-dessus du grain, la pointe est plafonnée (`inside_the_domain_the_peak_is_capped`). L'hypothèse du théorème est le grain, qui est un fait daté. Ce que le fluide fait à la place, changer d'état, user sa paroi, se comprimer et s'exprimer, est \[Corpus\], la lecture de l'auteur (ouverture et chapitres 2 à 6).

# 10. Réponses données d'avance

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

**« Le squelette Lean est trivial, c'est de l'arithmétique. »** Il l'est, volontairement. Il ne porte que l'arithmétique du geste, et rien de plus n'est prétendu. Le poids est sur le grain, qui est un fait, et sur la ligne qui le relie à la pointe (théorème du chapitre 9). Poser à la place un gros théorème qui aurait l'air de prouver la mécanique des fluides serait poser une fausse poutre, ce que l'auteur interdit. Un petit vrai vaut mieux qu'un grand faux.

# 11. Concordance du squelette Lean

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


# Annexe. Le code Lean du squelette

Les huit fichiers, tels qu'ils sont au dépôt. Les identifiants sont en anglais ; leur sens est donné au chapitre 9.


## `navier/NavierStep1.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import LeurModulo

/-!
# Navier–Stokes, step 1 · Their periodic box is the residue written in space

The prize statement poses the fluid in the whole space or in a periodic box (the torus): in
both there is no wall. This step reads the periodic box on one axis, counted in whole steps.
A position is `n = L × turns + address`, the address from 1 to `L`, the end of the box kept as
`L`. Their box declares a position and the same position one box further to be one point.
Their writing appears only in the statements marked "they write". The file imports no Mathlib.

(a) `one_box_further`: one box further, the address is the same and the count of turns is one
    more. The two positions are two positions.
(b) `their_box_declares_them_one`: they write the same label for both.
(c) `a_field_on_their_box_cannot_tell`: any quantity read on their label takes the same value
    at both positions, whatever the quantity.
(d) `the_displacement_is_lost`: a particle carried one box further has moved by `L`; on their
    labels it has moved by nothing.
(e) `the_end_of_the_box_is_written_zero`: the last place of the box has the address `L`; they
    write 0, and glue it to the first place of the next box.
(f) `one_term_does_not_give_the_relation`: the difference between two speeds is not fixed by
    one of them: for the same first speed, two second speeds give two differences.
Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.Navier1

open Bastos.ARC.Adresse Bastos.ARC.LeurModulo

/-- (a) One box further: same address, one turn more. -/
theorem one_box_further (L n : Nat) (hL : 0 < L) (hn : 0 < n) :
    address L (n + L) = address L n ∧ turns L (n + L) = turns L n + 1 := by
  have hb := address_bounds L n hL hn
  have hx := helix L n
  have e : n + L = L * (turns L n + 1) + address L n := by
    rw [Nat.mul_add, Nat.mul_one]; omega
  constructor
  · rw [e]; exact address_of L (turns L n + 1) (address L n) hb
  · rw [e]; exact turns_of L (turns L n + 1) (address L n) hb

/-- (b) They write one label for the two positions. -/
theorem their_box_declares_them_one (L n : Nat) : (n + L) % L = n % L := by
  simp

/-- (c) Whatever is read on their label takes the same value at both positions. -/
theorem a_field_on_their_box_cannot_tell {α : Type} (f : Nat → α) (L n : Nat) :
    f ((n + L) % L) = f (n % L) := by
  rw [their_box_declares_them_one]

/-- (d) Carried one box further: moved by `L`; on their labels, by nothing. -/
theorem the_displacement_is_lost (L n : Nat) :
    (n + L) - n = L ∧ (n + L) % L - n % L = 0 := by
  constructor
  · omega
  · rw [their_box_declares_them_one]; omega

/-- (e) The end of the box has the address `L`; they write 0 and glue it to the next place. -/
theorem the_end_of_the_box_is_written_zero (L : Nat) (hL : 0 < L) :
    address L L = L ∧ L % L = 0 ∧ address L (L + 1) = address L 1 := by
  refine ⟨?_, Nat.mod_self L, (one_box_further L 1 hL (by decide)).1 ▸ ?_⟩
  · have := address_of L 0 L ⟨hL, Nat.le_refl L⟩
    simpa using this
  · rw [Nat.add_comm]

/-- (f) One speed does not give the difference of two. -/
theorem one_term_does_not_give_the_relation (u : Nat) (hu : 0 < u) :
    ∃ s s' : Nat, u - s ≠ u - s' :=
  ⟨0, 1, by omega⟩

#print axioms one_box_further
#print axioms a_field_on_their_box_cannot_tell
#print axioms the_end_of_the_box_is_written_zero

end Bastos.ARC.Navier1
```


## `navier/NavierStep2.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Navier–Stokes, step 2 · The invented division has no floor; the grain stops it

Their blow-up object is a self-similar field: the scaling `u ↦ λ·u(λ x, λ² t)` divides the length
by a factor at each turn. This step reads that division on the integers, with no Mathlib. These are
arithmetic statements about division on `ℕ`; they carry the corpus reading, they do not formalise
fluid dynamics.

(a) `the_division_passes_any_depth`: for a factor `b ≥ 2`, the depth `bⁿ` exceeds any bound; the
    cell `1/bⁿ` passes under any floor. The division of their invention never ends.
(b) `a_finite_quantity_reaches_nothing`: any finite quantity `E`, divided by `bⁿ`, reaches `0` per
    cell in finite steps (below `1`, the grain, is `0`). Divided enough, the energy flattens.
(c) `nothing_is_created_nor_lost`: `k·(E / k) + E % k = E`. Dividing keeps the whole: the shares
    plus what stays equal the start. Nothing created, nothing lost.
-/

namespace Bastos.ARC.Navier2

/-- Depth grows past itself: `n < bⁿ` for `b ≥ 2`. -/
theorem lt_pow (b : Nat) (hb : 2 ≤ b) : ∀ n, n < b ^ n := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
    have hsucc : b ^ (k + 1) = b ^ k * b := Nat.pow_succ b k
    have hmul : 2 * b ^ k ≤ b ^ k * b := by
      rw [Nat.mul_comm (b ^ k) b]
      exact Nat.mul_le_mul hb (Nat.le_refl (b ^ k))
    omega

/-- (a) The division passes any depth: the cell under any floor. -/
theorem the_division_passes_any_depth (b : Nat) (hb : 2 ≤ b) (N : Nat) : ∃ n, N < b ^ n :=
  ⟨N + 1, by have h := lt_pow b hb (N + 1); omega⟩

/-- (b) A finite quantity divided enough reaches nothing per cell. -/
theorem a_finite_quantity_reaches_nothing (b : Nat) (hb : 2 ≤ b) (E : Nat) :
    ∃ n, E / b ^ n = 0 := by
  obtain ⟨n, hn⟩ := the_division_passes_any_depth b hb E
  exact ⟨n, Nat.div_eq_of_lt hn⟩

/-- (c) Dividing keeps the whole: nothing created, nothing lost. -/
theorem nothing_is_created_nor_lost (E k : Nat) : k * (E / k) + E % k = E :=
  Nat.div_add_mod E k

#print axioms the_division_passes_any_depth
#print axioms a_finite_quantity_reaches_nothing
#print axioms nothing_is_created_nor_lost

end Bastos.ARC.Navier2
```


## `navier/NavierStep2b.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import NavierStep2

/-!
# Navier–Stokes, step 2b · The peak passes any height; the grain caps it

Step 2 reads the division: a finite quantity shared among `bⁿ` cells reaches nothing per cell.
This step reads the dual gesture, the one that makes their spike: a finite quantity `E` held in a
width `1/bⁿ` has a local amplitude that grows like `E·bⁿ`. These are arithmetic statements on `ℕ`;
they carry the corpus reading, they do not formalise fluid dynamics. No Mathlib.

(a) `the_peak_passes_any_height`: with no floor, `E·bⁿ` exceeds any threshold `M`.
(b) `the_grain_caps_the_peak`: once a grain forbids subdividing past a rank `nmax`, the amplitude
    stays bounded by `E·b^nmax`.
(c) `the_peak_creates_nothing`: amplitude times width gives back `E`. The peak is only the
    counterpart of a width with no floor.
-/

namespace Bastos.ARC.Navier2b

open Bastos.ARC.Navier2

/-- (a) With no floor, the local peak passes any height. -/
theorem the_peak_passes_any_height (E b : Nat) (hE : 0 < E) (hb : 2 ≤ b) (M : Nat) :
    ∃ n, M < E * b ^ n := by
  have h := lt_pow b hb (M + 1)
  refine ⟨M + 1, ?_⟩
  have hb1 : 1 ≤ E := hE
  have hle : b ^ (M + 1) ≤ E * b ^ (M + 1) := by
    have := Nat.mul_le_mul hb1 (Nat.le_refl (b ^ (M + 1)))
    simpa using this
  omega

/-- (b) A grain caps the peak. -/
theorem the_grain_caps_the_peak (E b nmax n : Nat) (hb : 1 ≤ b) (hn : n ≤ nmax) :
    E * b ^ n ≤ E * b ^ nmax := by
  have hpow : b ^ n ≤ b ^ nmax := Nat.pow_le_pow_right hb hn
  exact Nat.mul_le_mul (Nat.le_refl E) hpow

/-- (c) The peak creates nothing: the amplitude `E·bⁿ` over the width factor `bⁿ` is `E`. -/
theorem the_peak_creates_nothing (E b n : Nat) (hb : 0 < b) : E * b ^ n / b ^ n = E :=
  Nat.mul_div_cancel E (Nat.pow_pos hb)

#print axioms the_peak_passes_any_height
#print axioms the_grain_caps_the_peak
#print axioms the_peak_creates_nothing

end Bastos.ARC.Navier2b
```


## `navier/NavierStep2c.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import NavierStep2

/-!
# Navier–Stokes, step 2c · The peak forms outside the domain where the equation holds

The continuous equation is derived for scales that stay above the grain. In whole numbers: after
`n` subdivisions by `b` of a starting scale `L0`, the cell is still at or above a grain `g` exactly
when `g * b ^ n ≤ L0`. No division is written, no Mathlib. These are arithmetic statements; they
carry the corpus reading, they do not formalise fluid dynamics.

(a) `inside_the_domain_the_peak_is_capped`: while `g * b ^ n ≤ L0`, the peak `E * b ^ n`, weighed
    by the grain, never passes `E * L0`.
(b) `a_higher_peak_is_outside_the_domain`: a peak that passes this cap is already under the grain,
    `L0 < g * b ^ n`.
(c) `the_division_leaves_the_domain`: for `b ≥ 2` and a grain `g > 0`, the floorless division
    leaves the domain of any finite scale in a finite number of steps.
-/

namespace Bastos.ARC.Navier2c

open Bastos.ARC.Navier2

/-- (a) Inside the domain, the peak is capped. -/
theorem inside_the_domain_the_peak_is_capped (E L0 g b n : Nat) (h : g * b ^ n ≤ L0) :
    g * (E * b ^ n) ≤ E * L0 := by
  have h1 : E * (g * b ^ n) ≤ E * L0 := Nat.mul_le_mul_left E h
  have h2 : g * (E * b ^ n) = E * (g * b ^ n) := by
    rw [← Nat.mul_assoc g E (b ^ n), Nat.mul_comm g E, Nat.mul_assoc E g (b ^ n)]
  rw [h2]
  exact h1

/-- (b) A peak above the cap is already under the grain. -/
theorem a_higher_peak_is_outside_the_domain (E L0 g b n : Nat)
    (hpeak : E * L0 < g * (E * b ^ n)) : L0 < g * b ^ n := by
  by_cases h : g * b ^ n ≤ L0
  · have hcap := inside_the_domain_the_peak_is_capped E L0 g b n h
    omega
  · omega

/-- (c) The floorless division leaves the domain in a finite number of steps. -/
theorem the_division_leaves_the_domain (L0 g b : Nat) (hg : 0 < g) (hb : 2 ≤ b) :
    ∃ n, L0 < g * b ^ n := by
  have h := lt_pow b hb (L0 + 1)
  refine ⟨L0 + 1, ?_⟩
  have hle : 1 * b ^ (L0 + 1) ≤ g * b ^ (L0 + 1) :=
    Nat.mul_le_mul hg (Nat.le_refl (b ^ (L0 + 1)))
  rw [Nat.one_mul] at hle
  omega

#print axioms inside_the_domain_the_peak_is_capped
#print axioms a_higher_peak_is_outside_the_domain
#print axioms the_division_leaves_the_domain

end Bastos.ARC.Navier2c
```


## `navier/NavierStep3.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Navier–Stokes, step 3 · The movement does not divide; it compresses and expresses

The movement of a fluid is not a fragmentation. It compresses, it expresses, and nothing is
lost in the passage. This step reads that round trip on the integers, with no Mathlib. These are
arithmetic statements; they carry the corpus reading, they do not formalise fluid dynamics.

(a) `express_undoes_compress`: packing `k` into a cell of size `b`, then releasing it, gives back
    `k`. Compressed is not destroyed, it is stored; expressed, it returns whole.
(b) `nothing_lost_in_compression`: a packed quantity leaves no remainder on release. Nothing of the
    stored movement is lost.
(c) `the_stored_is_recovered_entire`: the round trip equals the start. The energy was recorded the
    whole time, and it comes out whole through the neck.
(d) `two_columns`: what leaves one column and what stays in it make the total. The continuum has
    one column; the grain keeps the other.
-/

namespace Bastos.ARC.Navier3

/-- (a) Compression stores, expression returns. -/
theorem express_undoes_compress (k b : Nat) (hb : 0 < b) : k * b / b = k :=
  Nat.mul_div_cancel k hb

/-- (b) Nothing is lost in compression. -/
theorem nothing_lost_in_compression (k b : Nat) : k * b % b = 0 :=
  Nat.mul_mod_left k b

/-- (c) The round trip returns the whole: comprimé puis exprimé, rien perdu. -/
theorem the_stored_is_recovered_entire (k b : Nat) (hb : 0 < b) :
    (k * b / b) * b = k * b := by
  rw [express_undoes_compress k b hb]

/-- (d) Two columns: what leaves the first and what stays in it make the total. -/
theorem two_columns (E d : Nat) (h : d ≤ E) : (E - d) + d = E :=
  Nat.sub_add_cancel h

#print axioms express_undoes_compress
#print axioms nothing_lost_in_compression
#print axioms the_stored_is_recovered_entire
#print axioms two_columns

end Bastos.ARC.Navier3
```


## `navier/NavierStep3b.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# Navier–Stokes, step 3b · In three dimensions the energy does not hold the peak

Shrink a piece of the field `n` times by a factor `b`, with the scaling of the equation: the speed
grows as `bⁿ`, its square as `b^(2n)`, and the volume shrinks as `b^(3n)`. The energy of the piece
is the square of the speed times the volume. The statement compares the two powers and writes no
quotient, so that no zero is made by rounding. No Mathlib. This is an arithmetic statement; it
carries the corpus reading, it does not formalise fluid dynamics.

`the_volume_outruns_the_square`: for `b ≥ 2` and `n > 0`, `b ^ (2 * n) < b ^ (3 * n)`. The piece
can rise without its energy rising: a bounded total does not stop the peak (chapter 7).
-/

namespace Bastos.ARC.Navier3b

/-- In three dimensions the volume shrinks faster than the square of the speed grows. -/
theorem the_volume_outruns_the_square (b n : Nat) (hb : 2 ≤ b) (hn : 0 < n) :
    b ^ (2 * n) < b ^ (3 * n) := by
  have hpos : 0 < b ^ (2 * n) := Nat.pow_pos (by omega)
  have hsucc : b ^ (2 * n + 1) = b ^ (2 * n) * b := Nat.pow_succ b (2 * n)
  have hmul : b ^ (2 * n) * 2 ≤ b ^ (2 * n) * b := Nat.mul_le_mul (Nat.le_refl _) hb
  have hpow : b ^ (2 * n + 1) ≤ b ^ (3 * n) := Nat.pow_le_pow_right (by omega) (by omega)
  omega

#print axioms the_volume_outruns_the_square

end Bastos.ARC.Navier3b
```


## `navier/NavierStep4.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Navier–Stokes, step 4 · A line never wears; a real wall gives way

In a continuous equation a wall is a boundary condition: a line with no grain. It takes no blow
and keeps no trace. A real wall wears a little at each blow, and it has a finite endurance. This
step reads that contrast on the integers, with no Mathlib. These are arithmetic statements; they
carry the corpus reading, they do not formalise fluid dynamics.

(a) `a_line_never_wears`: with a wear of nothing per blow, any number of blows leaves nothing.
(b) `a_real_wall_gives_way`: with a wear `w > 0` per blow, any finite endurance `W` is passed in a
    finite number of blows. It is the wall that gives way.
-/

namespace Bastos.ARC.Navier4

/-- (a) A line never wears. -/
theorem a_line_never_wears (n : Nat) : n * 0 = 0 :=
  Nat.mul_zero n

/-- (b) A real wall gives way in a finite number of blows. -/
theorem a_real_wall_gives_way (W w : Nat) (hw : 0 < w) : ∃ n, W < n * w := by
  refine ⟨W + 1, ?_⟩
  have h : (W + 1) * 1 ≤ (W + 1) * w := Nat.mul_le_mul (Nat.le_refl (W + 1)) hw
  rw [Nat.mul_one] at h
  omega

#print axioms a_line_never_wears
#print axioms a_real_wall_gives_way

end Bastos.ARC.Navier4
```


## `navier/NavierStep4b.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse
import NavierStep3

/-!
# Navier–Stokes, step 4b · The grain keeps the second column, by address, with no modulo

An energy `E > 0` is handed to the grain by quanta of size `w > 0`. Written as the corpus writes a
number, `E = w × turns + address`: the turns are what the grain column has received, the address
is what stays in the first column, and it is never nothing. No modulo, no Mathlib. This is an
arithmetic statement; it carries the corpus reading, it does not formalise fluid dynamics.

`the_grain_keeps_the_second_column`: the grain column `w * turns w E` fits in `E`; the two columns
give `E` back; the first column is the address, between `1` and `w`.
-/

namespace Bastos.ARC.Navier4b

open Bastos.ARC.Adresse Bastos.ARC.Navier3

/-- The two columns, read by turns and address. -/
theorem the_grain_keeps_the_second_column (E w : Nat) (hE : 0 < E) (hw : 0 < w) :
    w * turns w E ≤ E ∧
    (E - w * turns w E) + w * turns w E = E ∧
    E - w * turns w E = address w E ∧
    1 ≤ address w E ∧ address w E ≤ w := by
  have hx : E = w * turns w E + address w E := helix w E
  have hb := address_bounds w E hw hE
  have hd : w * turns w E ≤ E := by omega
  exact ⟨hd, two_columns E (w * turns w E) hd, by omega, hb.1, hb.2⟩

#print axioms the_grain_keeps_the_second_column

end Bastos.ARC.Navier4b
```


## Fichiers d'appui

Les deux fichiers que le squelette importe, pour que ce mémoire se lise seul : l'adresse (`n = L × tours + adresse`) et leur écriture en reste.


### `figure/Adresse.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# The address and the turns, without the modulo

The author (6 December 2026): « No modulo. We never need the modulo, never, for anything, except
to hide; and I have nothing to hide, everything to share. »

This file is the root of the corpus in Lean. It imports nothing: no Mathlib, no modulo, no
division, no 0 written in place of a closure. The address is found by the gesture of Euclid
(*Elements*, VII.1 and VII.2): take the closure away as long as more than the closure remains.
What is left is the address, from 1 to the closure, the closure kept as itself. The number of
times the closure was taken away is the number of turns.

For the closure 9: n = 9 × turns + address, the address from 1 to 9, the 9 kept as 9.

(a) `address`, `turns`: the two coordinates, for any closure b, by subtraction alone.
(b) `helix`: every number is b × turns + address.
(c) `address_bounds`: for a number n ≥ 1 and a closure b ≥ 1, the address is from 1 to b.
    It is never 0.
(d) `helix_unique`: two writings b × k + a with a from 1 to b of the same number are the same
    writing: same turns, same address.
(e) `address_of`, `turns_of`: the address of b × k + a is a, and its turns are k.
(f) `closure_kept`: the address of the closure is the closure: the address of 9 is 9, of 18 is 9,
    of 81 is 9; and ten is one turn and the address 1 (1-9-1).
(g) `computed`: the two coordinates are computed by the gesture itself, step by step: 28 on the
    circle of 8 is three turns and the address 4; 140 on the circle of 9 has the address 5.
Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.Adresse

/-- The gesture, counted: at most `f` subtractions of the closure b. -/
def go (b : Nat) : Nat → Nat → Nat
  | 0, n => n
  | f + 1, n => if b < n then go b f (n - b) else n

/-- The number of subtractions made. -/
def goT (b : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | f + 1, n => if b < n then goT b f (n - b) + 1 else 0

/-- (a) The address: take the closure b away as long as more than b remains. -/
def address (b n : Nat) : Nat := go b n n

/-- (a) The turns: the number of times the closure was taken away. -/
def turns (b n : Nat) : Nat := goT b n n

theorem go_spec (b : Nat) (hb : 0 < b) : ∀ (f n : Nat), n ≤ f →
    n = b * goT b f n + go b f n ∧ (0 < n → 1 ≤ go b f n ∧ go b f n ≤ b)
  | 0, n, h => by
      have h0 : n = 0 := by omega
      subst h0
      exact ⟨by simp [go, goT], fun h' => by omega⟩
  | f + 1, n, h => by
      by_cases hlt : b < n
      · have ih := go_spec b hb f (n - b) (by omega)
        have e1 : go b (f + 1) n = go b f (n - b) := by simp [go, hlt]
        have e2 : goT b (f + 1) n = goT b f (n - b) + 1 := by simp [goT, hlt]
        rw [e1, e2, Nat.mul_succ]
        exact ⟨by omega, fun _ => ih.2 (by omega)⟩
      · have e1 : go b (f + 1) n = n := by simp [go, hlt]
        have e2 : goT b (f + 1) n = 0 := by simp [goT, hlt]
        rw [e1, e2]
        exact ⟨by simp, fun h' => by omega⟩

theorem go_zero : ∀ (f n : Nat), go 0 f n = n
  | 0, n => by simp [go]
  | f + 1, n => by
      by_cases hlt : 0 < n
      · have ih := go_zero f (n - 0)
        simp [go, hlt]
        simpa using ih
      · simp [go, hlt]

/-- (b) Every number is b × turns + address. -/
theorem helix (b n : Nat) : n = b * turns b n + address b n := by
  by_cases hb : 0 < b
  · exact (go_spec b hb n n (Nat.le_refl n)).1
  · have h0 : b = 0 := by omega
    subst h0
    unfold address
    rw [go_zero, Nat.zero_mul, Nat.zero_add]

/-- (c) The address of a number n ≥ 1 is from 1 to the closure. It is never 0. -/
theorem address_bounds (b n : Nat) (hb : 0 < b) (hn : 0 < n) :
    1 ≤ address b n ∧ address b n ≤ b :=
  (go_spec b hb n n (Nat.le_refl n)).2 hn

/-- (d) Same number, same turns, same address. -/
theorem helix_unique (b k a k' a' : Nat) (ha : 1 ≤ a ∧ a ≤ b) (ha' : 1 ≤ a' ∧ a' ≤ b)
    (h : b * k + a = b * k' + a') : k = k' ∧ a = a' := by
  have key : ∀ (k k' a a' : Nat), 1 ≤ a → a ≤ b → 1 ≤ a' → a' ≤ b →
      b * k + a = b * k' + a' → ¬ k < k' := by
    intro k k' a a' h1 h2 h3 h4 e hlt
    have hm : b * (k + 1) ≤ b * k' := Nat.mul_le_mul_left b hlt
    rw [Nat.mul_succ] at hm
    omega
  have h1 : ¬ k < k' := key k k' a a' ha.1 ha.2 ha'.1 ha'.2 h
  have h2 : ¬ k' < k := key k' k a' a ha'.1 ha'.2 ha.1 ha.2 h.symm
  have hk : k = k' := by omega
  subst hk
  exact ⟨rfl, by omega⟩

/-- (e) The address of b × k + a is a. -/
theorem address_of (b k a : Nat) (ha : 1 ≤ a ∧ a ≤ b) : address b (b * k + a) = a :=
  ((helix_unique b _ _ k a (address_bounds b _ (by omega) (by omega)) ha
    (helix b (b * k + a)).symm).2)

/-- (e) The turns of b × k + a are k. -/
theorem turns_of (b k a : Nat) (ha : 1 ≤ a ∧ a ≤ b) : turns b (b * k + a) = k :=
  ((helix_unique b _ _ k a (address_bounds b _ (by omega) (by omega)) ha
    (helix b (b * k + a)).symm).1)

/-- The address on the circle of 9. -/
def addr (n : Nat) : Nat := address 9 n

/-- The turns on the circle of 9. -/
def tours (n : Nat) : Nat := turns 9 n

/-- n = 9 × turns + address, the address from 1 to 9. -/
theorem nine (n : Nat) (hn : 0 < n) : n = 9 * tours n + addr n ∧ 1 ≤ addr n ∧ addr n ≤ 9 :=
  ⟨helix 9 n, address_bounds 9 n (by omega) hn⟩

/-- (f) The closure is kept: the address of 9, of 18 and of 81 is 9, never 0; and ten is one
    turn and the address 1. -/
theorem closure_kept :
    addr 9 = 9 ∧ addr 18 = 9 ∧ addr 81 = 9 ∧ addr 10 = 1 ∧ tours 10 = 1 ∧ tours 9 = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact address_of 9 0 9 (by omega)
  · exact address_of 9 1 9 (by omega)
  · exact address_of 9 8 9 (by omega)
  · exact address_of 9 1 1 (by omega)
  · exact turns_of 9 1 1 (by omega)
  · exact turns_of 9 0 9 (by omega)

/-- (g) The gesture computes: no table, no division, only the subtraction repeated. -/
theorem computed :
    address 8 28 = 4 ∧ turns 8 28 = 3 ∧ address 8 29 = 5 ∧ turns 8 29 = 3 ∧
    address 9 140 = 5 := by decide

/-- (g) 2026 is 225 turns of 9 and the address 1. -/
theorem year_2026 : address 9 2026 = 1 ∧ turns 9 2026 = 225 :=
  ⟨address_of 9 225 1 (by omega), turns_of 9 225 1 (by omega)⟩

/-- The address is never 0. -/
theorem never_zero (b n : Nat) (hb : 0 < b) (hn : 0 < n) : address b n ≠ 0 := by
  have := address_bounds b n hb hn
  omega

end Bastos.ARC.Adresse

#print axioms Bastos.ARC.Adresse.helix
#print axioms Bastos.ARC.Adresse.address_bounds
#print axioms Bastos.ARC.Adresse.helix_unique
#print axioms Bastos.ARC.Adresse.address_of
#print axioms Bastos.ARC.Adresse.turns_of
#print axioms Bastos.ARC.Adresse.nine
#print axioms Bastos.ARC.Adresse.closure_kept
#print axioms Bastos.ARC.Adresse.computed
#print axioms Bastos.ARC.Adresse.year_2026
#print axioms Bastos.ARC.Adresse.never_zero
```


### `figure/LeurModulo.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Their modulo, named and measured against the address

The corpus does not use the modulo (`Adresse.lean` is written without it). This file is, with
`LaMarche.lean`, the only place where it appears, under their name, as the object that is
criticised. It states exactly
what their two operations, `n % b` and `n / b`, do to the two coordinates of a number.

Write n = b × turns + address, the address from 1 to b, the closure b kept as b.

(a) `their_remainder`: their `n % b` is the address, except when the address is the closure:
    there they write 0.
(b) `their_quotient`: their `n / b` is the number of turns, except when the address is the
    closure: there they count one turn more.
(c) `the_closure_is_moved`: so, at the closure, the b is taken out of the address and counted
    as a turn, and 0 is written in its place. Everywhere else the two writings agree.
(d) `nine_written_zero`: for 9, 18 and 81 they write 0; the address is 9.
(e) `zero_hides_the_closure`: from their `n % 9` alone, the 9 and the 18 cannot be told apart,
    and neither can be told apart from « nothing »: all three are written 0. The address and
    the turns tell them apart.
Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.LeurModulo

open Bastos.ARC.Adresse

/-- (a) Their remainder is the address, with the closure written 0. -/
theorem their_remainder (b n : Nat) (hb : 0 < b) (hn : 0 < n) :
    n % b = if address b n = b then 0 else address b n := by
  have hx := helix b n
  have hbd := address_bounds b n hb hn
  by_cases h : address b n = b
  · rw [if_pos h]
    rw [h] at hx
    have e : n = b * (turns b n + 1) := by rw [Nat.mul_succ]; exact hx
    rw [e]
    exact Nat.mul_mod_right b _
  · rw [if_neg h]
    have hlt : address b n < b := by omega
    have e : n % b = (b * turns b n + address b n) % b := by rw [← hx]
    rw [e, Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]

/-- (b) Their quotient is the turns, with one turn more at the closure. -/
theorem their_quotient (b n : Nat) (hb : 0 < b) (hn : 0 < n) :
    n / b = if address b n = b then turns b n + 1 else turns b n := by
  have hx := helix b n
  have hbd := address_bounds b n hb hn
  by_cases h : address b n = b
  · rw [if_pos h]
    rw [h] at hx
    have e : n = b * (turns b n + 1) := by rw [Nat.mul_succ]; exact hx
    have e2 : n / b = (b * (turns b n + 1)) / b := by rw [← e]
    rw [e2]
    exact Nat.mul_div_cancel_left _ hb
  · rw [if_neg h]
    have hlt : address b n < b := by omega
    have e : n / b = (b * turns b n + address b n) / b := by rw [← hx]
    rw [e, Nat.mul_add_div hb, Nat.div_eq_of_lt hlt]
    rfl

/-- (c) At the closure, the b leaves the address, is counted as a turn, and 0 is written. -/
theorem the_closure_is_moved (b n : Nat) (hb : 0 < b) (hn : 0 < n) (h : address b n = b) :
    n % b = 0 ∧ n / b = turns b n + 1 := by
  refine ⟨?_, ?_⟩
  · rw [their_remainder b n hb hn, if_pos h]
  · rw [their_quotient b n hb hn, if_pos h]

/-- (c) Away from the closure, the two writings agree. -/
theorem same_away_from_the_closure (b n : Nat) (hb : 0 < b) (hn : 0 < n) (h : address b n ≠ b) :
    n % b = address b n ∧ n / b = turns b n := by
  refine ⟨?_, ?_⟩
  · rw [their_remainder b n hb hn, if_neg h]
  · rw [their_quotient b n hb hn, if_neg h]

/-- (d) For 9, 18 and 81 they write 0; the address is 9. -/
theorem nine_written_zero :
    (9 % 9 = 0 ∧ 18 % 9 = 0 ∧ 81 % 9 = 0) ∧ (addr 9 = 9 ∧ addr 18 = 9 ∧ addr 81 = 9) :=
  ⟨by decide, closure_kept.1, closure_kept.2.1, closure_kept.2.2.1⟩

/-- (e) Their 0 hides the closure: 0, 9 and 18 have the same remainder; the 9 and the 18 have
    the address 9 and different turns. -/
theorem zero_hides_the_closure :
    (0 % 9 = 9 % 9 ∧ 9 % 9 = 18 % 9) ∧ (addr 9 = 9 ∧ addr 18 = 9 ∧ tours 9 ≠ tours 18) := by
  refine ⟨by decide, closure_kept.1, closure_kept.2.1, ?_⟩
  have h9 : tours 9 = 0 := turns_of 9 0 9 (by omega)
  have h18 : tours 18 = 1 := turns_of 9 1 9 (by omega)
  omega

end Bastos.ARC.LeurModulo

#print axioms Bastos.ARC.LeurModulo.their_remainder
#print axioms Bastos.ARC.LeurModulo.their_quotient
#print axioms Bastos.ARC.LeurModulo.the_closure_is_moved
#print axioms Bastos.ARC.LeurModulo.same_away_from_the_closure
#print axioms Bastos.ARC.LeurModulo.nine_written_zero
#print axioms Bastos.ARC.LeurModulo.zero_hides_the_closure
```

# Corrections et évolution

Rien n'est effacé ; les ajouts sont datés.

**Version 1.0 (20 décembre 2026).** Version officielle. Le texte est celui de la version 0.11 du 9 décembre 2026 ; seuls le numéro et la date changent. Les renvois aux autres pièces gardent le numéro qu'elles portaient à cette date. La version 0.11 demeure en ligne.

**Version 0.11 (9 décembre 2026).** Une phrase ajoutée dans le théorème du chapitre 9 : `g·bⁿ ≤ L0` est l'écriture en entiers de Kn ≪ 1, le fait physique qui relie la ligne compilée au fluide. L'étape 2c le disait déjà ; le théorème le redit à l'endroit où il conclut.

**Version 0.10 (9 décembre 2026).** Faute de statut du scribe corrigée. Le résumé et la fin du chapitre 9 rangeaient sous \[Corpus\] l'énoncé « le fluide ne se brise pas », alors qu'il suit, par l'absurde, du grain \[F\] et de la ligne compilée de l'étape 2c. Il est écrit comme théorème, avec son hypothèse. Au chapitre 10, « le poids est sur la lecture » devient « le poids est sur le grain et sur la ligne ». Aucune ligne Lean n'est changée.

**Version 0.9 (9 décembre 2026).** Quatre fautes du scribe corrigées, rien d'autre. Chapitre 5 : « ni l'un ni l'autre sans bord » devient « ni l'un ni l'autre n'a de bord », comme en 0.3. Chapitre 7 : le calcul des planchers est séparé des quatre parallèles. Section 0.2 et chapitre 8 : « les quatre dus » devient « les quatre choses demandées ». Chapitre 10 : une majuscule fautive. Contrôlé ce jour : les énoncés du chapitre 9 contre leurs lignes Lean, les 24 lignes de la concordance et les dix fichiers de l'annexe contre le dépôt.

**Version 0.8 (7 décembre 2026).** Après un sixième audit extérieur, dont seuls les comptes refaits sont repris. Lecture de l'auteur aux chapitres 3, 7 et 10 : l'implosion d'une bulle (Rayleigh, 1917 ; sonoluminescence) est l'expérience même du mémoire, l'équation y diverge et l'eau y passe par une pause, qui est un plancher de plus ; le scribe l'avait d'abord lue comme une exception. Ajouts au chapitre 7 : Constantin, Ignatova et Vicol (17 septembre 2026) et Bastounis, Circelli et Hansen (6 octobre 2026) ; les quatre planchers de l'eau, au chiffre, en calcul d'illustration. Ajout au chapitre 10 : le nombre de Knudsen d'une aile. Trois fichiers Lean ajoutés, étapes 2c, 3b et 4b (cinq énoncés) ; le chapitre 9 dit quels énoncés dépendent de `Classical.choice`. Correction d'une faute du scribe : les tirets longs de la prose française, contraires à la règle du corpus, sont retirés. Non repris, faute de vérification : Hertz, Wilson, l'hélium superfluide, les fluides supercritiques, Maxwell 1879, Caffarelli, Kohn et Nirenberg, Golse et Saint-Raymond.

**Version 0.7 (6 décembre 2026).** Après un cinquième audit extérieur et des précisions de l'auteur. Ajouts : ce que le mémoire critique (la question et la conclusion, non l'équation), au chapitre 1 ; deux aveux, celui de l'annonce d'OpenAI du 8 septembre 2026 et celui de Leray en 1934, au chapitre 7 ; l'adresse du Volume 8, chapitre 12, pour la dissipation ; la précision sur `b` à l'étape 2b ; une étape Lean 4 (un trait ne s'use jamais, une paroi réelle cède) ; les deux fichiers d'appui en annexe. Corrections de fautes du scribe : l'annonce du 20 novembre réfuterait A et B et établirait C et D (la v0.5 écrivait « énoncés A et B ») ; la phrase sur la cavitation promettait un retour « en un instant » que l'auteur n'a jamais affirmé : la pause n'a pas de durée fixée, comme pour la vapeur.

**Version 0.6 (6 décembre 2026).** Après un troisième audit extérieur. Corrections de fautes du scribe : deux restes de « l'eau, seul fluide réel » dans la section 0 (0.3 et 0.4), alignés sur le chapitre 2 ; « trois fichiers » et « chapitre 8 » dans la concordance et l'annexe, corrigés en quatre et 9 ; le fichier `NavierStep2b.lean` reçoit son en-tête, sa description et sa fermeture, et réutilise le lemme de l'étape 2 (énoncés inchangés). Le résumé et le chapitre 1 disent de leur preuve « on la leur accorde », comme le chapitre 7. Le commentaire de `NavierStep3.lean` disait encore « the one fluid » : corrigé. Deux énoncés Lean ajoutés : `the_peak_creates_nothing` (étape 2b) et `two_columns` (étape 3) ; le mot « réversible » est réservé au passage par le col, « conservé » au total. Ajouts : Chapman et Enskog sur la troncature (chapitre 7) ; Aristote sur la grandeur minimale (chapitre 2) ; « comprimer » et « incompressible », avec la vitesse du son et Joukowsky (chapitre 4) ; Navier 1823 et Stokes sur la paroi (chapitre 5).

**Version 0.5 (6 décembre 2026).** Ajout au chapitre 7 : « Avec force ou sans force, une seule réponse », qui pose côte à côte l'annonce du 8 septembre 2026 (avec force) et celle du 20 novembre 2026 (sans force), et leur répond par la même lecture. Référence Chen et Hou complétée (arXiv 2022, PNAS 2025). Rien d'autre n'est changé.

**Version 0.4 (6 décembre 2026).** Après un second audit extérieur, relu dans la logique du mémoire. Aucune thèse n'est retirée. Ajouts : « physiquement raisonnable » lu comme marque M1 dans l'énoncé même (chapitre 1, à la place de la précision de la v0.3) ; l'eau ne se décompose pas, on lui impose une pause, avec le compte 2 + 16 = 18 (chapitre 3) ; la paroi d'une équation continue est un trait, pas une paroi (chapitre 5) ; la dissipation comme adresse jetée par le continu et gardée par le grain (chapitre 7) ; quatre réponses données d'avance. Le résultat du 20 novembre 2026 est accordé, son certificat n'étant pas publié à cette date. Aucun énoncé Lean n'est changé.

**Version 0.3 (6 décembre 2026).** Après un audit extérieur du même jour. Le chapitre 2, « Un seul fluide : l'eau », devient « Tout fluide a son grain » : la poutre est le grain universel (tout fluide a son grain, ses états, ses parois), et l'eau y est l'archétype par lequel l'auteur lit, non le substrat nécessaire ; la conviction « sans eau aucun liquide » est posée en Chantier, à côté de la preuve. Ajouts : la précision sur « physiquement raisonnable » = énergie cinétique bornée (chapitre 1) ; le nombre de Knudsen, le grain de Planck et Leray-cavitation (chapitre 7) ; la précision T³ pour l'étape 1 (chapitre 9) ; une étape Lean 2b (le pic passe toute hauteur sans plancher, le grain le plafonne) ; la réponse à Alpöge-Buckmaster reformulée en dilemme. Numérotation corrigée. Aucun énoncé Lean antérieur n'est changé.

**Version 0.2 (6 décembre 2026).** Charpente « répondu, sur le fluide » : la demande de Clay nomme le fluide, et leur preuve de l'explosion est vraie mais sur un continu sans plancher, pas sur le fluide.

**Version 0.1 (6 décembre 2026).** Première rédaction, sur le modèle « rendue non avenue » des trois autres preuves du corpus.
