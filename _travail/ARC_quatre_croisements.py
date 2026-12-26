"""Contrôle indépendant de √2 et π, version 0.4, Filipe Bastos, §§ III.4–III.9.
Python 3.9 ou ultérieur, bibliothèque standard. Exécuter sans option -O.
Les segments joignent les 21 points deux à deux. Seuls les nouveaux
croisements sont versés aux anneaux. Les huit directions de départ sont
conservées. Un anneau de B partage à la fois une charge et une distance.
Aucun arrondi. Chaque paire (a,b) représente a + b√2. Les points et les
droites ont trois coordonnées homogènes, les fractions en ont deux.
"""
from itertools import combinations, product
from collections import Counter, defaultdict
from math import gcd
from functools import cmp_to_key
Z = (0, 0)
U = (1, 0)

def m(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1], a[1] * b[0] + a[0] * b[1])

def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def plus(a, b):
    return (a[0] + b[0], a[1] + b[1])

def det(a, b, c, d):
    return sub(m(a, d), m(b, c))

def cross(A, B):
    a, b, c = A
    d, e, f = B
    return (det(b, c, e, f), det(c, a, f, d), det(a, b, d, e))

def canon(L):
    """Rend la dernière coordonnée non nulle entière positive et élimine le facteur commun."""
    for a, b in reversed(L):
        if a or b:
            break
    else:
        return None
    v = [m(c, (a, -b)) for c in L]
    d = gcd(*(e for c in v for e in c)) * (1 if a * a > 2 * b * b else -1)
    return tuple(((x // d, y // d) for x, y in v))

def sign(c):
    """Le terme de plus grande valeur absolue décide du signe."""
    a, b = c
    x = a if a * a > 2 * b * b else b
    return (x > 0) - (x < 0)

def cmp(a, b):
    return sign(sub(m(a[0], b[1]), m(b[0], a[1])))

def axis(A, i):
    return (A[i], A[2])

def norm(A):
    a, b, c = A
    return canon((plus(m(a, a), m(b, b)), m(c, c)))

# Les 21 points de départ, grand rayon égal à 1.
P = {(Z, Z, U)}
for a in [(4, 0), (0, 2)]:
    for i, j in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        P.add(canon((m((i, 0), a), m((j, 0), a), (4, 0))))
for a in [(0, 2), (2, 0), (0, 1)]:
    for i, j in product((1, -1), repeat=2):
        P.add(canon((m((i, 0), a), m((j, 0), a), (4, 0))))

# Fusionner les supports confondus puis garder les deux extrémités extrêmes.
L = defaultdict(set)
for a, b in combinations(P, 2):
    L[canon(cross(a, b))].update([a, b])
ends = {}
for l, ps in L.items():
    i = int(l[1] == Z)
    f = sorted([axis(p, i) for p in ps], key=cmp_to_key(cmp))
    ends[l] = (i, f[0], f[-1])

def contains(l, A):
    i, x, y = ends[l]
    z = axis(A, i)
    return cmp(x, z) <= 0 and cmp(z, y) <= 0

# X contient les croisements prolongés et Y ceux des segments de la figure.
X = defaultdict(set)
Y = defaultdict(set)
for a, b in combinations(L, 2):
    p = canon(cross(a, b))
    if p[-1] == Z or p in P:
        continue
    X[p].update([a, b])
    if contains(a, p) and contains(b, p):
        Y[p].update([a, b])

def ray(p):
    """Conserve le sens. Deux nœuds alignés du même côté donnent une seule clé."""
    a, b, c = p
    return (canon((a, b)), sign(b if b != Z else a))

def T(p):
    x, y, w = p
    return canon((plus(x, y), sub(x, y), w))

def compter(methode):
    anneaux = defaultdict(list)
    for p, lignes in Y.items():
        anneaux[-len(lignes) if methode == 'B' else 0, norm(p)].append(p)
    ordre = sorted(anneaux, key=cmp_to_key(lambda a, b: a[0] - b[0] or cmp(a[1], b[1])))
    vus = {ray(p) for p in P if p[:2] != (Z, Z)}
    rang = {}
    bilan = {}
    n = 0
    for i, k in enumerate(ordre, 1):
        groupe = anneaux[k]
        anciennes = vus.copy()
        vus.update((ray(p) for p in groupe))
        n += len(groupe)
        for p in groupe:
            rang[p] = i
        bilan[i] = (n, len(vus), len(vus - anciennes), len(groupe))
        if len(vus) == 360 and len(anciennes) < 360:
            seuil = (i, n, vus.copy(), vus - anciennes, k[1])
    print('Règle', methode, '• anneaux', len(ordre), '• premier passage à 360', seuil[:2])
    print('Rang, cumul des nœuds, directions, directions ajoutées, nœuds ajoutés')
    for i in [29, 42, 43, 44, 45, 53, 54, 93, 94, 95, 96, 97, 126] if methode == 'A' else [106, 107, 108, 136]:
        print(i, *bilan[i])
    return (rang, bilan, seuil)

# Contrôles des dénombrements et des deux transformations.
assert (len(P), len(L), len(Y)) == (21, 128, 1276)
assert Counter(map(len, Y.values())) == {2: 1084, 3: 156, 4: 28, 5: 8}
print('Départ', len(P), '• supports', len(L), '• croisements des segments', len(Y), '• des droites prolongées', len(X))
A, ba, sa = compter('A')
B, bb, sb = compter('B')
assert ba[43] == (396, 240, 0, 8) and ba[126][1] == 448
assert sa[:2] == (94, 892) and sb[:2] == (107, 948)
assert sa[2:] == sb[2:] and sa[4] == ((47, -10), (98, 0))
assert ba[94][1:] == bb[107][1:] == (360, 8, 16)
assert ba[93][1] == bb[106][1] == 352

def miroir(p):
    x, y, w = p
    return canon((plus(x, y), sub(x, y), m((0, 1), w)))
assert {miroir(p) for p in Y if A[p] == 94 and ray(p) in sa[3]} == {p for p in Y if A[p] == 94 and ray(p) not in sa[3]}
p = ((-3, 6), (-1, 2), (14, 0))
q = T(p)
h = ((0, 3), (0, 1), (12, 0))
assert A[h] == 29 and A[p] == 43 and (A[q] == 97) and (ray(h) == ray(p))
assert norm(h) == ((5, 0), (36, 0)) and norm(p) == ((45, -20), (98, 0))
assert q == ((-2, 4), (-1, 2), (7, 0))
assert len(Y[p]) == 2 and len(Y[q]) == 3
a, b, c, d, e = (((0, 1), Z, (2, 0)), ((-1, 0), U, (2, 0)), (U, (-1, 0), (2, 0)), ((0, 1), (0, 1), (4, 0)), (U, Z, U))

def ligne(a, b):
    return canon(cross(a, b))
assert {a, b, c, d, e, T(a), T(b), T(c), T(d)} <= P
assert Y[p] == {ligne(a, b), ligne(c, d)}
assert Y[q] == {ligne(T(a), T(b)), ligne(T(c), T(d)), ligne(e, d)}
assert T(d) == a
traces = [v for v in Y if T(v) in Y]
assert len(traces) == 304
assert all((T(T(v)) == canon((m((2, 0), v[0]), m((2, 0), v[1]), v[2])) for v in Y))
print('Nœuds dont le transformé appartient aux croisements', len(traces))
print('P et Q, rang et nombre de supports', A[p], len(Y[p]), A[q], len(Y[q]))
print('Passages entre les deux pentes dans le premier huitième', sorted(((A[v], A[T(v)]) for v in traces if sign(v[1]) > 0 and v[0] in (m((2, 0), v[1]), m((3, 0), v[1])))))

# Complément v0.4. Seules les égalités sur des entiers décident des rangs et des pentes.
def agrandir(v):
    x,y,w = v
    return canon((m((0,1), x), m((0,1), y), w))

def difference(v, u, i):
    return canon((sub(m(v[i],u[2]),m(u[i],v[2])),m(v[2],u[2])))

def debut(v):
    return min(A[z] for z in Y if ray(z) == ray(v))

def pente(v):
    return canon((v[1],v[0]))

assert all(agrandir(v) in P for v in (a,b,c,d))
l0, l1 = ligne(a,b), ligne(agrandir(a),agrandir(b))
k0, k1 = ligne(c,d), ligne(agrandir(c),agrandir(d))
points = {}
for nom, l, k in [('P',l0,k0), ('S',l1,k0), ('R',l0,k1), ('V',l1,k1)]:
    v = canon(cross(l,k))
    assert v in Y and Y[v] == {l,k}
    points[nom] = v
    print(nom, 'Anneaux A et B', A[v], B[v], 'pente', pente(v), 'direction vue dès', debut(v))
p0,s,r,v0 = points.values()
assert p0 == p and v0 == agrandir(p) and miroir(v0) == q
assert [A[z] for z in points.values()] == [43,58,94,97]
assert [debut(z) for z in points.values()] == [29,7,94,29]
assert pente(s) == ((0,1),(2,0))
assert r == ((1,5),(5,-3),(14,0))
assert pente(r) == ((-5,4),(7,0)) and m(r[1],(5,4)) == r[0]
assert ray(r) in sa[3] and ray(r) in sb[3]
assert debut(miroir(r)) == 50 and A[miroir(r)] == 94
for i in (0,1):
    assert difference(r,p,i) == difference(v0,s,i)
    assert difference(s,p,i) == difference(v0,r,i)
    u,w = difference(p,a,i)
    assert difference(r,a,i) == canon((m((-1,1),u),w))
assert m((-1,2),r[1]) == m((3,-2),r[0])
assert m((-1,2),(1,1)) == (3,1) and m((3,1),(1,1)) == (5,4)
assert [(k, k*k-2*j*j) for k,j in [(-1,2),(3,1),(5,4)]] == [(-1,-7),(3,7),(5,-7)]
for k in [2,3]:
    premier = min((z for z in Y if sign(z[1])>0 and z[0]==m((k,0),z[1])), key=A.get)
    assert A[premier] == {2:9,3:29}[k]
    print('Première pente 1/'+str(k), A[premier], 'distance au carré',norm(premier))
assert Counter(ba[t][2] for t in range(1,95)) == {0:55,8:34,16:5}
print('Les quatre intersections et les deux lectures sont vérifiées.')
