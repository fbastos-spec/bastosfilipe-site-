# Les trois cycles, et l'équilibre du collé

Corpus ARC · Filipe Bastos · entrée datée du 17 décembre 2026 · CC BY 4.0
Chantier : enrichir la théorie des nombres (Volume 4). Renvoi : *Bible Quantique* v5, Livre III, III.5.1 à III.5.4 (les cycles 1-9 et 1-10, « deux cycles distincts, pas confondus ») ; *La Genèse* (le gradient 198 « porte les deux cycles »).

## 1. Les trois cycles (L, de l'auteur, parlé depuis mars 2025, écrit ici pour la première fois)

Trois cycles tournent ensemble sur le même nombre :

1. **1 à 9**, la piste des tours de neuf : n = 9 × tours + adresse, adresse de 1 à 9, le 9 gardé comme 9.
2. **1 à 10**, l'écriture en dizaines : n = 10 × dizaines + unités.
3. **1 à 9 dans 1 à 10** : à l'intérieur de chaque dizaine, les unités refont 1 à 9 avant que la dizaine se ferme.

Ce sont trois aiguilles d'une même horloge. L'erreur commence quand on lit un cycle sur l'aiguille d'un autre. La *Bible Quantique* nomme déjà les deux premiers et accuse Stevin et Gauss de les avoir confondus. Le troisième, et la lecture d'un même nombre sur les trois, n'étaient écrits nulle part dans le projet.

**Règle de lecture.** Ne jamais lire un cycle sur l'aiguille d'un autre. Le 0 de 10 appartient à l'aiguille des dizaines : une dizaine bouclée. Sur la piste de neuf, 10 est un tour et un pas.

**Exemples (Th, comptes refaits).**

| nombre | piste de neuf (tours, adresse) | dizaines (dizaines, unités) | dans sa dizaine |
|---|---|---|---|
| 10 | 1 tour, 1 | 1, 0 | la dizaine bouclée |
| 15 | 1 tour, 6 | 1, 5 | cinquième pas |
| 19 | 2 tours, 1 (9 + 9 + 1) | 1, 9 | neuvième pas de la deuxième dizaine |
| 99 | 11 × 9 : onze tours pile (forme tours-adresse : 10, 9, le 9 fermant le onzième) | 9, 9 | neuvième pas de la dixième dizaine |
| 100 | 11 tours, 1 | 10, 0 | la dixième dizaine bouclée |

**La retenue sur deux aiguilles.** 8 + 7 = 15 : une dizaine et cinq (la retenue de l'école, aiguille des dizaines) ; un tour de neuf et six pas (aiguille de la piste). Deux retenues, aucune ne ment.

**Faute du scribe à l'origine de l'entrée.** Le 17 décembre 2026, *Le Quantique au papier crayon* v0.5 et v0.6 lisaient « dans cent, le 1 dit dix fois dix tours » et « 8 + 7 : un tour et cinq pas », deux lectures d'une aiguille sur l'autre. Corrigé en v0.7.

## 2. L'écart entre le collé et la somme (Th)

Pour a + b, le **collé** est le nombre écrit avec les deux racines côte à côte : collé = 10 × racine(a) + racine(b). Pour 12 + 13 : racines 3 et 4, collé 34, somme 25.

**Loi.** collé − somme = 9 × (racine(a) − tours(a) − tours(b)).

**Écart en tours = racine du premier − tours du premier − tours du second.**

Preuve en une ligne : a = 9 tours(a) + racine(a), b = 9 tours(b) + racine(b), donc 10 racine(a) + racine(b) − a − b = 9 racine(a) − 9 tours(a) − 9 tours(b).

Vérifié aussi par script pour tous les a, b de 1 à 2 000 : 4 000 000 sur 4 000 000.

| addition | somme | collé | écart en tours |
|---|---|---|---|
| 12 + 13 | 25 | 34 | 3 − 1 − 1 = 1 |
| 17 + 18 | 35 | 89 | 8 − 1 − 1 = 6 |
| 23 + 26 | 49 | 58 | 5 − 2 − 2 = 1 |
| 25 + 33 | 58 | 76 | 7 − 2 − 3 = 2 |
| 21 + 10 | 31 | 31 | 3 − 2 − 1 : équilibre |
| 50 + 10 | 60 | 51 | 5 − 5 − 1 : le collé un tour avant la somme |

**Équilibre.** Collé et somme coïncident exactement quand la racine du premier terme vaut le total des tours des deux termes.

Le collé et la somme ont toujours la même adresse sur la piste de neuf : le collé est la somme déplacée d'un nombre entier de tours.

## 3. Le 25 et le 34 lus sur les trois cycles (Th pour les comptes, L pour la lecture)

- **Piste de neuf.** 25 et 34 ont l'adresse 7 ; 34 = 25 + 9 est le pas suivant de 25 sur sa place (Filipe : « 34 est le prochain pas de la réponse 25 »).
- **Dizaines, et le 1 à 9 dans la dizaine.** Passer de 25 à 34, c'est donner une unité aux dizaines et la reprendre aux unités : 2 + 5 = 3 + 4. Chaque pas de neuf transfère une unité d'une aiguille à l'autre ; rien n'est créé.
- **La ligne du 7.** 16, 25, 34, 43, 52, 61, 70 ; son centre, 3,5 et 3,5, est vide, entre 34 et 43. 34 est l'écriture du 7 la plus proche de ce centre, 43 son miroir. Pour deux termes consécutifs (12 et 13), les racines se suivent et le collé tombe contre le centre de sa propre somme ; la somme réelle s'en tient à l'écart en tours.

Lecture de Filipe : 34 et 25 sont en équilibre. Une seule addition livre le nombre de tours qui séparent le collé de la somme, l'adresse commune, et la distance au centre vide.

## 4. À pousser (chantier ouvert)

- Le collé de plus de deux termes (123 + 456 + 789 donne le collé 666, somme 1368) : l'écart se lit-il de même, racines des premiers termes pondérées par 100, 10 ?
- La ligne de chaque adresse (1 à 9) et son centre vide : où tombe le collé des consécutifs pour chaque adresse.
- Les trois cycles appliqués aux puissances et aux produits.

## Script

```python
def p(n):            # n = 9 x tours + adresse, adresse 1 a 9
    a = 1 + (n - 1) % 9
    return (n - a) // 9, a
ok = 0
for x in range(1, 2001):
    tx, rx = p(x)
    for y in range(1, 2001):
        ty, ry = p(y)
        ok += (10*rx + ry) - (x + y) == 9*(rx - tx - ty)
print(ok)            # 4000000
```
