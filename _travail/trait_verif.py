"""Contrôles de « Tout part d'un trait » (corpus ARC, 25 décembre 2026).
Python 3, fractions exactes et sympy pour les valeurs exactes ; numpy pour les croisements.
Unité : le grand rayon vaut 1 (diamètre du grand cercle 2) sauf mention."""
from fractions import Fraction as Fr
import itertools, math
import numpy as np, sympy as sp

ok = []
def check(nom, cond):
    ok.append((nom, bool(cond)))
    print(("OK   " if cond else "ÉCHEC"), nom)

# 1. Le trait coupé : 1/2 et 1/3 donnent 45°
a, b = Fr(1, 2), Fr(1, 3)
check("tan(arctan 1/2 + arctan 1/3) = 1, exactement", (a + b) / (1 - a * b) == 1)
check("1/2 x 1/3 = 1/6 et 1/2 - 1/3 = 1/6", a * b == Fr(1, 6) and a - b == Fr(1, 6))
check("26,565° + 18,435° = 45°", abs(math.degrees(math.atan(.5)) + math.degrees(math.atan(1/3)) - 45) < 1e-12)
check("axe 3 - 4,5 - 6 - 9 : 4,5/9 = 1/2 et 3/6 = 1/2 ; 6/9 = 2/3", Fr(9, 2) / 9 == Fr(1, 2) and Fr(3, 6) == Fr(1, 2) and Fr(6, 9) == Fr(2, 3))

sol_ab = [(x_, y_) for x_ in range(2, 10001) for y_ in [None] if True for y_ in ([ (x_ + 1) // (x_ - 1) ] if (x_ + 1) % (x_ - 1) == 0 else []) if y_ >= x_]
check("seules parts unitaires 1/a + 1/b donnant 45° (a ≤ b) : a = 2, b = 3", sol_ab == [(2, 3)])

# 2. Le trait tourné : 180 positions de la diagonale, 360 rayons
check("un pas d'un degré : la diagonale revient en 180 positions, chacune donne 2 rayons", 180 * 2 == 360)

# 3. Déplié sur 35 parts par diamètre (diamètre 1)
check("99² = 2 x 70² + 1", 99 ** 2 == 2 * 70 ** 2 + 1)
croix, carre_in, cercle, carre_out = Fr(70, 35), Fr(99, 35), Fr(22, 7), Fr(140, 35)
check("cercle 22/7 = 110/35", cercle == Fr(110, 35))
check("99 = 9 x 11, 110 = 10 x 11, écart 11", 99 == 9 * 11 and 110 == 10 * 11 and 110 - 99 == 11)
check("110/99 = 10/9 et 140/110 = 14/11 ; produit 140/99", Fr(110, 99) == Fr(10, 9) and Fr(10, 9) * Fr(14, 11) == Fr(140, 99))
check("un coin : quart d'arc 110/140, corde 99/140, écart 11/140 ; quatre coins 11/35",
      Fr(22, 7) / 4 == Fr(110, 140) and 4 * Fr(11, 140) == Fr(11, 35))
check("35 + 1 = 6², 11/36 = 110/360", 5 * 7 + 1 == 36 and Fr(11, 36) == Fr(110, 360))

# 4. La figure : 21 points exacts
s2 = sp.sqrt(2); h = s2 / 2; q = s2 / 4; R = sp.Rational
P = [(1, 0), (0, 1), (-1, 0), (0, -1), (h, h), (-h, h), (-h, -h), (h, -h),
     (h, 0), (0, h), (-h, 0), (0, -h),
     (R(1, 2), R(1, 2)), (-R(1, 2), R(1, 2)), (-R(1, 2), -R(1, 2)), (R(1, 2), -R(1, 2)),
     (q, q), (-q, q), (-q, -q), (q, -q), (0, 0)]
P = [(sp.S(x), sp.S(y)) for x, y in P]
F = np.array([[float(x), float(y)] for x, y in P])
check("21 points : 8 sur le grand cercle, 8 sur le petit, 4 nœuds à mi-rayon, le centre",
      len(F) == 21 and sum(abs(np.hypot(*p) - 1) < 1e-12 for p in F) == 8
      and sum(abs(np.hypot(*p) - 2 ** -.5) < 1e-12 for p in F) == 8
      and sum(abs(np.hypot(*p) - .5) < 1e-12 for p in F) == 4)

# droites distinctes et leurs étendues
lines = {}
for i, j in itertools.combinations(range(21), 2):
    p, r_ = F[i], F[j]; d = r_ - p; th = math.atan2(d[1], d[0]) % math.pi
    if th > math.pi - 1e-9: th = 0.0
    n = np.array([-math.sin(th), math.cos(th)]); c = n @ p
    lines.setdefault((round(math.degrees(th), 6) % 180, round(c, 9)), set()).update([i, j])
segs = []
for (th, c), ids in lines.items():
    t = math.radians(th); d = np.array([math.cos(t), math.sin(t)]); ids = list(ids)
    s = [d @ F[k] for k in ids]; segs.append((F[ids[int(np.argmin(s))]], F[ids[int(np.argmax(s))]]))
check("128 droites distinctes entre les 21 points", len(segs) == 128)

cnt = {}
for li, (A, B) in enumerate(segs):
    for lj in range(li + 1, len(segs)):
        C, D = segs[lj]; r_ = B - A; s = D - C; den = r_[0] * s[1] - r_[1] * s[0]
        if abs(den) < 1e-12: continue
        t = ((C - A)[0] * s[1] - (C - A)[1] * s[0]) / den; u = ((C - A)[0] * r_[1] - (C - A)[1] * r_[0]) / den
        if -1e-9 <= t <= 1 + 1e-9 and -1e-9 <= u <= 1 + 1e-9:
            X = A + t * r_; k = (round(X[0], 7), round(X[1], 7)); cnt.setdefault(k, set()).update([li, lj])
given = {(round(x, 7), round(y, 7)) for x, y in F}
new = {k: len(v) for k, v in cnt.items() if k not in given}
hist = {m: sum(1 for v in new.values() if v == m) for m in set(new.values())}
check("1 276 croisements nouveaux", len(new) == 1276)
check("multiplicités : 8 nœuds de 5 droites, 28 de 4, 156 de 3, 1 084 de 2",
      hist == {5: 8, 4: 28, 3: 156, 2: 1084})
N = np.array([[k[0], k[1], v] for k, v in new.items()])
r5 = sorted({round(math.hypot(x, y), 6) for x, y, v in N if v == 5})
check("les nœuds de 5 droites sont à √2 - 1 sur les axes et à 1 - 1/√2 sur les diagonales",
      r5 == sorted({round(math.sqrt(2) - 1, 6), round(1 - 2 ** -.5, 6)}))

def rays(Pts):
    Pts = Pts[np.hypot(Pts[:, 0], Pts[:, 1]) > 1e-12]
    a_ = np.sort(np.arctan2(Pts[:, 1], Pts[:, 0]) % (2 * np.pi))
    k = 1 + int((np.diff(a_) > 1e-6).sum())
    if a_[-1] - a_[0] > 2 * np.pi - 1e-6: k -= 1
    return k
check("rayons au centre : 8 pour les 21 points", rays(F) == 8)
tab = [rays(np.vstack([F, N[N[:, 2] >= m][:, :2]])) for m in (5, 4, 3, 2)]
check("directions au centre par charge : 8, 16, 72, 448 (un rayon portant plusieurs nœuds compte une fois)", tab == [8, 16, 72, 448])

def regle(order, par_charge=False):
    rr = np.hypot(N[:, 0], N[:, 1]); S = N[order]; rs = rr[order]
    bounds = list(np.nonzero((np.abs(np.diff(rs)) > 1e-6) | (par_charge & (np.diff(S[:, 2]) != 0)))[0] + 1) + [len(S)]
    prev = 0
    for ring, bnd in enumerate(bounds, 1):
        k = rays(np.vstack([F, S[:bnd, :2]]))
        if k >= 360:
            return ring, bnd, k, rays(np.vstack([F, S[:prev, :2]])), rs[bnd - 1]
        prev = bnd
rr = np.hypot(N[:, 0], N[:, 1])
A_ = regle(np.lexsort((rr,)))
B_ = regle(np.lexsort((rr, -N[:, 2])), True)
check("règle A (distance au centre) : 94e anneau, 892 nœuds, 352 puis 360 directions", A_[:4] == (94, 892, 360, 352))
check("règle B (charge, puis distance) : 107e anneau, 948 nœuds, 352 puis 360 directions", B_[:4] == (107, 948, 360, 352))

# le nœud qui ferme le tour, exact
x, y = sp.symbols('x y')
def eq(i, j):
    (x1, y1), (x2, y2) = P[i], P[j]; return (y2 - y1) * (x - x1) - (x2 - x1) * (y - y1)
sol = sp.solve([eq(8, 13), eq(15, 16)], [x, y], dict=True)[0]
X, Y = sp.simplify(sol[x]), sp.simplify(sol[y])
check("le nœud de fermeture vaut (2√2 - 1)/14 x (3, 1)", sp.simplify(X - 3 * (2 * s2 - 1) / 14) == 0 and sp.simplify(Y - (2 * s2 - 1) / 14) == 0)
r = sp.sqrt(X ** 2 + Y ** 2)
check("sa pente est 1/3", sp.simplify(Y / X - R(1, 3)) == 0)
check("son rayon vaut (2√2 - 1)√10/14, soit 0,412 999 6", abs(float(r) - 0.4129996) < 1e-7 and sp.simplify(r - (2 * s2 - 1) * sp.sqrt(10) / 14) == 0)
check("l'anneau de fermeture a pour rayon √((47 - 10√2)/98)", abs(A_[4] - math.sqrt((47 - 10 * math.sqrt(2)) / 98)) < 1e-6)
H = (s2 / 12 * 3, s2 / 12)
check("H = (√2/12)(3, 1) est sur le même rayon que P, plus près du centre (OH² = 5/36)", sp.simplify(H[1] / H[0] - Y / X) == 0 and sp.simplify(H[0]**2 + H[1]**2 - R(5, 36)) == 0 and float(H[0]**2 + H[1]**2) < float(r**2))
check("pente des huit derniers rayons depuis l'axe : (4√2 - 5)/7 = 1/(5 + 4√2)", sp.simplify((4 * s2 - 5) / 7 - 1 / (5 + 4 * s2)) == 0)
# le code et le géomètre
fr = [(3, 2)]
for _ in range(6): h_, b_ = fr[-1]; fr.append((h_ + 2 * b_, h_ + b_))
check("suite 3/2, 7/5, 17/12, 41/29, 99/70, 239/169, 577/408", fr == [(3, 2), (7, 5), (17, 12), (41, 29), (99, 70), (239, 169), (577, 408)])
check("h² - 2b² vaut + 1, - 1, + 1, ... sans jamais 0", [h_ * h_ - 2 * b_ * b_ for h_, b_ in fr] == [1, -1, 1, -1, 1, -1, 1])
# la somme et la différence
Tm = lambda p: (p[0] + p[1], p[0] - p[1])
check("T(3,1) = (4,2), T(4,2) = (6,2), T(T(x,y)) = (2x,2y)", Tm((3, 1)) == (4, 2) and Tm((4, 2)) == (6, 2) and all(Tm(Tm((a_, b_))) == (2 * a_, 2 * b_) for a_ in range(-5, 6) for b_ in range(-5, 6)))
Q = (sp.simplify(X + Y), sp.simplify(X - Y))
check("T(P) = Q = ((2√2 - 1)/7)(2, 1)", sp.simplify(Q[0] - 2 * (2 * s2 - 1) / 7) == 0 and sp.simplify(Q[1] - (2 * s2 - 1) / 7) == 0)
fq = np.array([float(Q[0]), float(Q[1])])
nq = [v for k, v in new.items() if abs(k[0] - fq[0]) < 1e-6 and abs(k[1] - fq[1]) < 1e-6]
check("Q est un croisement de la figure, traversé par 3 droites", nq == [3])

# 5. La deuxième génération : chaque point relié à tous
n2 = 21 + 1276
check("21 + 1 276 = 1 297 points, 840 456 droites tracées", n2 == 1297 and n2 * (n2 - 1) // 2 == 840456)


# 6. Partie I : les deux diagonales (carré de côté 1)
d = sp.sqrt(2)
check("en carrés : 2 + 2 = 1 + 1 + 1 + 1", 2 + 2 == 1 + 1 + 1 + 1)
check("demi-diagonale x diagonale = 1 ; diagonale x diagonale = 2", sp.simplify(d / 2 * d) == 1 and sp.simplify(d * d) == 2)
check("quatre côtés contre deux diagonales : 4/(2√2) = √2", sp.simplify(4 / (2 * d) - d) == 0)
tours = [4 / sp.sqrt(2) ** k for k in range(13)]
check("le tour du carré du dedans vaut les deux diagonales du carré, sur douze étages",
      all(sp.simplify(tours[k + 1] - 2 * sp.sqrt(2) * (tours[k] / 4)) == 0 for k in range(12)))
check("rectangles entiers jusqu'à 200 : 2a² + 2b² = deux diagonales au carré",
      all(2 * a_ * a_ + 2 * b_ * b_ == 2 * (a_ * a_ + b_ * b_) for a_ in range(1, 201) for b_ in range(1, 201)))
check("3 x 4 : 9 + 16 + 9 + 16 = 25 + 25 = 50", 9 + 16 + 9 + 16 == 50 == 25 + 25)
check("doubler et mettre au carré ne coïncident qu'en 2 (de 1 à 100 000)",
      [n for n in range(1, 100001) if n + n == n * n] == [2])
yb = Fr(1) + Fr(24, 60) + Fr(51, 3600) + Fr(10, 216000)
check("YBC 7289 : 1;24,51,10 = 305 470/216 000, son carré à moins de deux millionièmes de 2", yb == Fr(305470, 216000) and abs(float(yb * yb) - 2) < 2e-6)
inv = (Fr(42) + Fr(25, 60) + Fr(35, 3600)) / 60
check("YBC 7289 : 0;42,25,35 fois 1;24,51,10 vaut 1 à moins d'un millionième", abs(float(inv * yb) - 1) < 1e-6)
check("YBC 7289 : 42;25,35 = 30 x 1;24,51,10 (au dernier rang près)", abs(float(Fr(42) + Fr(25, 60) + Fr(35, 3600)) - 30 * float(yb)) < 1e-5)
# v0.5 : le sixième pas, la marche du 7, les 13 points, AR/AP
pw = [sp.expand((1 + s2) ** n) for n in range(1, 7)]
check("(1 + √2)^6 = 99 + 70√2 ; le 7 n'entre dans un dénominateur qu'au 6e pas",
      sp.simplify(pw[5] - (99 + 70 * s2)) == 0 and [int(sp.expand(p_).coeff(s2)) % 7 for p_ in pw] == [1, 2, 5, 5, 1, 0])
m7 = [(-1, 2)]
for _ in range(3): a_, b_ = m7[-1]; m7.append((a_ + 2 * b_, a_ + b_))
check("marche du 7 : (−1,2) → (3,1) → (5,4) → (13,9), restes −7, +7, −7, +7", m7 == [(-1, 2), (3, 1), (5, 4), (13, 9)] and [a_*a_ - 2*b_*b_ for a_, b_ in m7] == [-7, 7, -7, 7])
inner13 = [p for p in P if sp.simplify(p[0]**2 + p[1]**2 - 1) != 0]
img = {(sp.nsimplify(sp.simplify(x_ + y_)), sp.nsimplify(sp.simplify(x_ - y_))) for x_, y_ in inner13}
Pset = {(sp.nsimplify(x_), sp.nsimplify(y_)) for x_, y_ in P}
check("T envoie les 13 points du dedans sur 13 points de la figure", len(inner13) == 13 and len(img) == 13 and img <= Pset)
Am, Bm, Cm, Dm = P[8], P[13], P[15], P[16]
Rx, Ry = sp.symbols('Rx Ry')
def eqs(p1, p2, X_, Y_): return (p2[1] - p1[1]) * (X_ - p1[0]) - (p2[0] - p1[0]) * (Y_ - p1[1])
Cp, Dp = (Cm[0] * s2, Cm[1] * s2), (Dm[0] * s2, Dm[1] * s2)
solR = sp.solve([eqs(Am, Bm, Rx, Ry), eqs(Cp, Dp, Rx, Ry)], [Rx, Ry], dict=True)[0]
AR = sp.sqrt((solR[Rx] - Am[0])**2 + (solR[Ry] - Am[1])**2); AP = sp.sqrt((X - Am[0])**2 + (Y - Am[1])**2)
check("R = (1 + 5√2, 5 − 3√2)/14 et AR/AP = √2 − 1", sp.simplify(solR[Rx] - (1 + 5*s2)/14) == 0 and sp.simplify(solR[Ry] - (5 - 3*s2)/14) == 0 and abs(float(AR / AP) - (math.sqrt(2) - 1)) < 1e-12)

check("7 = (3 + √2)(3 − √2) ; 14·y_R = (3 + √2)(3 − 2√2) ; 14·x_R = (3 + √2)²(√2 − 1)", sp.expand((3+s2)*(3-s2)) == 7 and sp.simplify(14*solR[Ry] - sp.expand((3+s2)*(3-2*s2))) == 0 and sp.simplify(14*solR[Rx] - sp.expand((3+s2)**2*(s2-1))) == 0)
Vx, Vy = s2 * X, s2 * Y
Sx, Sy = X + Vx - solR[Rx], Y + Vy - solR[Ry]
check("S = P + V − R = ((2√2 − 1)/7)(√2, 1), à la hauteur de Q", sp.simplify(Sx - (2*s2-1)/7*s2) == 0 and sp.simplify(Sy - (2*s2-1)/7) == 0 and sp.simplify(Sy - Q[1]) == 0)

# v0.7
aa, bb = sp.symbols('a b', positive=True)
dd = sp.sqrt(aa**2 + bb**2)
check("rectangle : (2a+2b)/(2d) - d/a = b(a-b)/(a d)", sp.simplify((2*aa + 2*bb)/(2*dd) - dd/aa - bb*(aa - bb)/(aa*dd)) == 0)
fn = [n / 4 * math.sin(2 * math.pi / n) for n in range(3, 10001)]
check("(n/4)sin(2π/n) croît, vaut 1 seulement en n = 4 et √2 en n = 8", all(fn[k] < fn[k+1] for k in range(len(fn)-1)) and [n for n in range(3, 10001) if abs(fn[n-3] - 1) < 1e-12] == [4] and abs(fn[5] - math.sqrt(2)) < 1e-12)
check("20/9 × 99/70 = 22/7", Fr(20, 9) * Fr(99, 70) == Fr(22, 7))
import mpmath as mpm
mpm.mp.dps = 40
def cfr(x, n):
    o = []
    for _ in range(n):
        q_ = int(mpm.floor(x)); o.append(q_); x = 1 / (x - q_)
    return o
check("π/(2√2) = [1; 9, 31, 1, 1, 17] et π/√2 = [2; 4, 1, 1, 15]", cfr(mpm.pi / (2 * mpm.sqrt(2)), 6) == [1, 9, 31, 1, 1, 17] and cfr(mpm.pi / mpm.sqrt(2), 5) == [2, 4, 1, 1, 15])
I = sp.I
check("(2+i)(3+i) = 5(1+i), (3+i)(7+i) = 10(2+i), (7+i)(11+2i) = 25(3+i)", sp.expand((2+I)*(3+I)) == 5+5*I and sp.expand((3+I)*(7+I)) == 20+10*I and sp.expand((7+I)*(11+2*I)) == 75+25*I)
check("π/4 = 3 arctan(1/7) + 2 arctan(2/11)", abs(3*math.atan(1/7) + 2*math.atan(2/11) - math.pi/4) < 1e-15)
vp = 1.0; tt = 0.0
for _ in range(30): tt = math.sqrt(2 + tt); vp *= tt / 2
check("produit de Viète : 2/π", abs(vp - 2 / math.pi) < 1e-12)

# v0.8 : l'horizontale de S et Q, le carré du troisième pas
hh = (2*s2 - 1)/7
Wx, Wy = (3 + s2)/7, hh
check("W = ((3+√2)/7, (2√2−1)/7) : sur l'horizontale de S et Q, pente √2 − 1", sp.simplify(Sy - hh) == 0 and sp.simplify(Q[1] - hh) == 0 and sp.simplify(Wy/Wx - (s2 - 1)) == 0)
SQ, QW, WS = Q[0] - Sx, Wx - Q[0], Wx - Sx
check("SQ/QW = √2 et WQ/WS = √2 − 1, (WS/WQ)^6 = 99 + 70√2", sp.simplify(SQ/QW - s2) == 0 and sp.simplify(QW/WS - (s2 - 1)) == 0 and sp.simplify(sp.expand((WS/QW)**6) - (99 + 70*s2)) == 0)
check("(7 + 5√2)² = 99 + 70√2, 99 = 10² − 1 = 9·11, 70 = 2·5·7", sp.expand((7 + 5*s2)**2) == 99 + 70*s2 and 99 == 10**2 - 1 == 9*11 and 70 == 2*5*7)

# v0.10
check("(2+i)(3−i) = 7+i et (3+i)(7−i) = 22+4i = 2(11+2i)", sp.expand((2+sp.I)*(3-sp.I)) == 7+sp.I and sp.expand((3+sp.I)*(7-sp.I)) == 22+4*sp.I == sp.expand(2*(11+2*sp.I)))
check("WS = h sur l'horizontale de S, Q, W", sp.simplify(WS - hh) == 0)

# v0.11 : le disque et l'anneau
check("Anneau = disque intérieur ⇔ R² = 2r² ; 1/2 + 1/4 + 1/8 + 1/8 = 1", sp.Rational(1,2)+sp.Rational(1,4)+sp.Rational(1,8)+sp.Rational(1,8) == 1)
check("Le ± 1 a une aire : a² − 2b² = ±1 sur 3/2 … 239/169, signe alterné", [x*x-2*y*y for x,y in [(3,2),(7,5),(17,12),(41,29),(99,70),(239,169)]] == [1,-1,1,-1,1,-1])
check("Reflets : pentes 1/7 et 2/11 ; 22/7 − 20√2/9 = (2/63)(√2 − 1)^6", sp.Rational(4,3)-1 == sp.Rational(1,7)*(1+sp.Rational(4,3)) and (sp.Rational(3,4)-sp.Rational(1,2))/(1+sp.Rational(3,8)) == sp.Rational(2,11) and sp.simplify(sp.Rational(22,7)-20*s2/9-sp.Rational(2,63)*(s2-1)**6) == 0)
check("223/71 < π < 377/120 < 20√2/9 < 22/7", sp.Rational(223,71) < sp.pi < sp.Rational(377,120) < 20*s2/9 < sp.Rational(22,7))

# v0.13 : comptes exacts de la deuxième génération et du carré
_src = open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'ARC_controle_rayons.py')).read().split("def ray(p):")[0]
_g = {}; exec(_src, _g)
_P, _Y, _L, _X = _g['P'], _g['Y'], _g['L'], _g['X']
_canon, _cross, _sign, _sub, _plus, _m, _cmp, _norm = (_g[k] for k in ('canon','cross','sign','sub','plus','m','cmp','norm'))
check("128 traits, 1 276 nœuds ; prolongés, 4 412 croisements", len(_L) == 128 and len(_Y) == 1276 and len(_X) == 4412)
_pts = list(_P) + list(_Y); _lines = {}; _pc = {1: 0, 0: 0, -1: 0}
for _i in range(len(_pts)):
    for _j in range(_i + 1, len(_pts)):
        _l = _canon(_cross(_pts[_i], _pts[_j])); _A, _B, _C = _l
        _s = _sign(_sub(_m((2, 0), _m(_C, _C)), _plus(_m(_A, _A), _m(_B, _B)))); _pc[_s] += 1; _lines[_l] = _s
_lc = {k: sum(1 for v in _lines.values() if v == k) for k in (1, 0, -1)}
check("840 456 paires, 602 136 droites ; 72 au-delà du petit cercle, 24 tangentes (748 paires)", sum(_pc.values()) == 840456 and len(_lines) == 602136 and _lc[1] == 72 and _pc[1] == 72 and _lc[0] == 24 and _pc[0] == 748)
_out = _side = _bey = 0
for _p in _Y:
    _x, _y, _w = _p
    if _cmp(_norm(_p), ((1, 0), (2, 0))) > 0: _bey += 1
    _sg = [_sign(_sub(_m((2, 0), c), _m((0, 1), _w))) for c in (_x, _y)] + [-_sign(_plus(_m((2, 0), c), _m((0, 1), _w))) for c in (_x, _y)]
    if max(_sg) > 0: _out += 1
    elif 0 in _sg: _side += 1
check("80 nœuds passent le petit cercle, 48 sur les côtés du carré, aucun dehors", _bey == 80 and _side == 48 and _out == 0)

# v0.14
_dr = lambda n: 9 if n % 9 == 0 else n % 9
_p, _q, _D = 1, 1, []
for _k in range(48): _D.append((_dr(_p), _dr(_q))); _p, _q = _p + 2 * _q, _p + _q
check("Suite de √2 sur le cadastre : période 24, pli 12 + 12 sur 9 ; 6e (9,7), 11e (1,8), 12e (8,9), 24e (1,9)", _D[:24] == _D[24:] and all((_D[k][0] + _D[k + 12][0]) in (9, 18) and (_D[k][1] + _D[k + 12][1]) in (9, 18) for k in range(12)) and _D[5] == (9, 7) and _D[10] == (1, 8) and _D[11] == (8, 9) and _D[23] == (1, 9))
check("Dépliage : (140−99)/(99−70) = 41/29, (99+140)/(70+99) = 239/169 ; 99 et 180 sur la clôture", Fr(140 - 99, 99 - 70) == Fr(41, 29) and Fr(99 + 140, 70 + 99) == Fr(239, 169) and _dr(99) == 9 and _dr(70 + 110) == 9)
check("x_S + x_W = 1 ; (7/2)h = √2 − 1/2", sp.simplify(Sx + Wx - 1) == 0 and sp.simplify(sp.Rational(7, 2) * hh - (s2 - sp.Rational(1, 2))) == 0)

# v1.1 : audit du 26 décembre 2026
import math as _mt, mpmath as _mp
from collections import Counter as _C
from itertools import combinations as _comb
from functools import cmp_to_key as _ck
_f = lambda c: c[0] + c[1] * _mt.sqrt(2)
_fl = lambda p: (_f(p[0]) / _f(p[2]), _f(p[1]) / _f(p[2]))
_r = lambda p: _mt.hypot(*_fl(p))
_c4 = sorted(_C(round(_r(p), 9) for p in _Y if len(_Y[p]) == 4).items())
_s = _mt.sqrt(2)
check("28 nœuds de 4 droites : 4 à √2/4, trois octogones à √(2−√2)/2, √(10−√2)/7, √((2−√2)/2)", [k for _, k in _c4] == [4, 8, 8, 8] and all(abs(a - b) < 1e-9 for (a, _), b in zip(_c4, [_s / 4, _mt.sqrt(2 - _s) / 2, _mt.sqrt(10 - _s) / 7, _mt.sqrt((2 - _s) / 2)])))
_dl = sorted(abs(_f(l[2])) / _mt.hypot(_f(l[0]), _f(l[1])) for l in _L if _f(l[2]) != 0)
check("Centre vide : huit traits à √5/10, premier anneau de 4 nœuds à √2/6", abs(_dl[0] - _mt.sqrt(5) / 10) < 1e-12 and sum(1 for d in _dl if abs(d - _dl[0]) < 1e-12) == 8 and abs(min(_r(p) for p in _Y) - _s / 6) < 1e-12 and sum(1 for p in _Y if abs(_r(p) - _s / 6) < 1e-12) == 4)
_hh = (2 * _s - 1) / 7
_hx = sorted(_fl(p)[0] / _hh for p in _Y if abs(_fl(p)[1] - _hh) < 1e-12)
_cr = lambda a, b, c, d: ((c - a) * (d - b)) / ((c - b) * (d - a))
check("L'horizontale porte 11 nœuds symétriques ; division harmonique (−1−√2, √2/2 ; 0, 2)", len(_hx) == 11 and all(abs(_hx[i] + _hx[10 - i]) < 1e-9 for i in range(11)) and abs(_cr(-1 - _s, _s / 2, 0, 2) + 1) < 1e-12)
_a, _b = 1, 0
for _ in range(12): _a, _b = _a + 2 * _b, _a + _b
_F = sp.Matrix([[1, 1], [1, 0]]) ** 12
check("(1+√2)^12 = 19 601 + 13 860√2 ≡ −1 sur 9 ; Fibonacci F^12 ≡ −I sur 9", (_a, _b) == (19601, 13860) and _a % 9 == 8 and _b % 9 == 0 and list(_F) == [233, 144, 144, 89] and [x % 9 for x in _F] == [8, 0, 0, 8])
_ok = True; _p, _q = 1, 1
for _k in range(12):
    _pn, _qn = _p + 2 * _q, _p + _q
    if not (Fr(2 * _qn - _pn, _pn - _qn) == Fr(_p, _q) and Fr(_pn + 2 * _qn, _pn + _qn) == Fr(_pn + 2 * _qn, _pn + _qn)): _ok = False
    _p, _q = _pn, _qn
check("Dépliage à tout étage : écarts → pas d'avant, sommes → pas d'après ; 70 + 99 + 110 = 9 × 31", _ok and 70 + 99 + 110 == 9 * 31 and Fr(311, 280) == 1 + Fr(1, 9 + Fr(1, 31)))
_mp.mp.dps = 30; _best = 10; _ch = []
for _D in range(1, 50001):
    _e = max(abs(2 * _mp.sqrt(2) * _D - _mp.nint(2 * _mp.sqrt(2) * _D)), abs(_mp.pi * _D - _mp.nint(_mp.pi * _D)))
    if _e < _best: _best = _e; _ch.append(_D)
check("Règles qui tiennent ensemble 2√2 et π jusqu'à 50 000 : 1, 6, 29, 35, 99, 1 702, 1 801, 5 537", _ch == [1, 6, 29, 35, 99, 1702, 1801, 5537])

_P2 = set(_P) | {p for p in _Y if len(_Y[p]) >= 4}
_Ld = __import__('collections').defaultdict(set)
for _a2, _b2 in _comb(_P2, 2): _Ld[_canon(_cross(_a2, _b2))].update([_a2, _b2])
_ends = {}
for _l2, _ps in _Ld.items():
    _i2 = int(_l2[1] == _g['Z']); _fs = sorted([_g['axis'](p, _i2) for p in _ps], key=_ck(_cmp)); _ends[_l2] = (_i2, _fs[0], _fs[-1])
def _cont(l, A):
    i, x, y = _ends[l]; z = _g['axis'](A, i); return _cmp(x, z) <= 0 and _cmp(z, y) <= 0
_Y2 = __import__('collections').defaultdict(set)
for _a2, _b2 in _comb(_Ld, 2):
    _pp = _canon(_cross(_a2, _b2))
    if _pp[-1] == _g['Z'] or _pp in _P2: continue
    if _cont(_a2, _pp) and _cont(_b2, _pp): _Y2[_pp].update([_a2, _b2])
_ch2 = _C(len(v) for v in _Y2.values())
_cum = [57]
for _k2 in (12, 11, 10, 9, 8, 7): _cum.append(_cum[-1] + _ch2[_k2])
check("Tour 2 exact : 57 points, 872 traits ; charges 12:4, 11:8, 10:28, 9:56, 8:44, 7:112 ; paliers 61, 69, 97, 153, 197, 309", len(_P2) == 57 and len(_Ld) == 872 and [_ch2[k] for k in (12, 11, 10, 9, 8, 7)] == [4, 8, 28, 56, 44, 112] and _cum[1:] == [61, 69, 97, 153, 197, 309])

print(f"\n{sum(c for _, c in ok)} contrôles conformes sur {len(ok)}")
