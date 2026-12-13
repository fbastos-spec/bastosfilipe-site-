"""Le Pont final, v0.10 : vérification des comptes cités.
Python 3, bibliothèque standard seule. Chaque contrôle affiche OK ou ECHEC."""
from fractions import Fraction as F
import math, itertools, hashlib, random

n_ok = 0
def ok(nom, cond, detail=""):
    global n_ok
    print(("OK    " if cond else "ECHEC ") + nom + (f"  [{detail}]" if detail else ""))
    assert cond, nom
    n_ok += 1

def tours_adresse(n):
    t = (n - 1) // 9
    return t, n - 9 * t

print("1. Le calendrier des tours")
ok("2026 = 9 x 225 + 1", tours_adresse(2026) == (225, 1))
ok("1801 = 9 x 200 + 1", tours_adresse(1801) == (200, 1))
ok("2026 - 1801 = 225 = 15 x 15", 2026 - 1801 == 225 == 15 * 15)
ok("18 = 9 x 1 + 9 (le 9 gardé)", tours_adresse(18) == (1, 9))
ok("écriture unique n = 9 x tours + adresse jusqu'à 10^5",
   all(9 * tours_adresse(n)[0] + tours_adresse(n)[1] == n and 1 <= tours_adresse(n)[1] <= 9 for n in range(1, 100001)))

print("2. Ce que le pli jette")
bits_total, bits_adr = math.log2(10**6), math.log2(9)
ok("pli : part jetée 84,10 %", round(100 * (1 - bits_adr / bits_total), 2) == 84.10, f"{bits_total:.2f} bits, {bits_adr:.2f} bits")
ok("10, 19, 28 et 1 000 000 ont la même adresse 1 et des tours distincts",
   {tours_adresse(n)[1] for n in (10, 19, 28, 10**6)} == {1} and len({tours_adresse(n)[0] for n in (10, 19, 28, 10**6)}) == 4)
ok("écriture sans perte : a et b de même adresse par m s'écrivent a = b + m x t",
   all((a - b) % m == 0 and a == b + m * ((a - b) // m) for m in (6, 9, 24) for b in range(1, 40) for a in range(b, 400, m)))

print("3. La grille et les quatre familles")
def premier(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0: return False
        d += 2
    return True
N = 10**6
crible = bytearray([1]) * (N + 1); crible[0] = crible[1] = 0
for i in range(2, int(N**0.5) + 1):
    if crible[i]: crible[i*i::i] = bytearray(len(crible[i*i::i]))
ok("axe stérile : aucun premier > 3 d'adresse 3, 6 ou 9 jusqu'à 10^6",
   all(tours_adresse(p)[1] not in (3, 6, 9) for p in range(5, N + 1) if crible[p]))
g = [n for n in range(5, 5000) if n % 6 in (1, 5)]
ok("auto-génération : deux voisins de la grille somment sur un axe 6m",
   all((g[i] + g[i+1]) % 6 == 0 and (g[i]+g[i+1]-1) % 6 == 5 for i in range(len(g) - 1)))
ok("5 + 7 = 12 désigne (11, 13) ; 23 + 25 = 48 désigne (47, 49)", (5+7-1, 5+7+1) == (11, 13) and (23+25-1, 23+25+1) == (47, 49))
def famille_delfine(n):
    a = 1
    while (6*a - 1)**2 <= n:
        for e1 in (1, -1):
            gq = 6*a + e1
            if n % gq == 0 and n // gq > 1 and (n // gq) % 6 in (1, 5): return True
        a += 1
    return False
ok("les quatre lignées 6ab ± a ± b épuisent les delfines jusqu'à 2 x 10^5",
   all(famille_delfine(n) == (not premier(n)) for n in range(5, 200001) if n % 6 in (1, 5)))
T = 1000
fam = {"rails": 0, "deux": 0, "trois": 0, "axe": 0}
for n in range(1, 6*T + 1):
    r = n % 6
    fam["rails" if r in (1, 5) else "deux" if r in (2, 4) else "trois" if r == 3 else "axe"] += 1
ok("quatre familles sur T tours : 2T, 2T, T, T", (fam["rails"], fam["deux"], fam["trois"], fam["axe"]) == (2*T, 2*T, T, T))
ok("rails + famille du 2 + famille du 3 = 5 x axe", fam["rails"] + fam["deux"] + fam["trois"] == 5 * fam["axe"])
ok("miroir x -> 6 - x autour du centre 3 : {1,5}, {2,4}, {3}", sorted({frozenset({x, 6 - x}) for x in range(1, 6)}, key=min) == [frozenset({1,5}), frozenset({2,4}), frozenset({3})])
p5 = sum(1 for p in range(5, N + 1) if crible[p] and p % 6 == 5)
p1 = sum(1 for p in range(5, N + 1) if crible[p] and p % 6 == 1)
d1 = sum(1 for n in range(7, N + 1) if n % 6 == 1 and not crible[n])
d5 = sum(1 for n in range(5, N + 1) if n % 6 == 5 and not crible[n])
ok("balance des rails à 10^6 : générateurs 39 265 / 39 231", (p5, p1) == (39265, 39231))
ok("balance des rails à 10^6 : delfines 127 435 / 127 401, écart rendu", (d1, d5) == (127435, 127401) and p5 - p1 == d1 - d5)
L = 999996
t1 = sum(1 for n in range(1, L + 1) if n % 6 == 1); t5 = sum(1 for n in range(1, L + 1) if n % 6 == 5)
d1f = sum(1 for n in range(7, L + 1) if n % 6 == 1 and not crible[n]); d5f = sum(1 for n in range(5, L + 1) if n % 6 == 5 and not crible[n])
ok("au tour fermé 999 996 : 166 666 places par rail, delfines 127 434 / 127 401, écart 33 + le 1 = 34", (t1, t5, d1f, d5f) == (166666, 166666, 127434, 127401) and p5 - p1 == (d1f - d5f) + 1)
ok("999 997 = 757 x 1 321, delfine du rail du 1", 999997 == 757 * 1321 and 999997 % 6 == 1)
ok("le joint (6m-1)(6m+1) = 36m^2 - 1, d'adresse 8, jusqu'à m = 10^5",
   all((6*m-1)*(6*m+1) == 36*m*m - 1 and tours_adresse(36*m*m - 1)[1] == 8 for m in range(1, 100001)))
ok("35 = 5 x 7 = 6 x 6 - 1", 35 == 5*7 == 6*6 - 1)

print("4. La table de multiplication lue par ses adresses")
adr = lambda n: tours_adresse(n)[1]
ok("tables x a et x (9 - a) miroirs, colonne par colonne", all(adr(a*k) + adr((9-a)*k) in (9, 18) for a in range(1, 9) for k in range(1, 10)))
ok("12345678 + 87654321 = 99 999 999", 12345678 + 87654321 == 99999999)
ok("48372615 + 51627384 = 99 999 999", 48372615 + 51627384 == 99999999)
ok("99 999 999 = 3^2 x 11 x 73 x 101 x 137", 9 * 11 * 73 * 101 * 137 == 99999999)

print("5. Les trois formules du chaos")
e0 = F(1, 3) - F(3333, 10000)
ok("formule I : 1/3 - 0,3333 = 1/30 000", e0 == F(1, 30000))
ok("formule I : écart x 3^100 vers 1,7 x 10^43", abs(float(e0 * 3**100) - 1.7e43) < 0.1e43, f"{float(e0*3**100):.3e}")
ok("formule I : seuil 1 + p / log10 3 = 34,5 pour p = 16, l'unité atteinte au pas 35", round(1 + 16 / math.log10(3), 1) == 34.5 and min(n for n in range(100) if F(1, 3 * 10**16) * 3**n >= 1) == 35)
x, y = F(1, 5), F(1, 5) + F(1, 256)
for _ in range(8):
    x, y = 2*x, 2*y
    x, y = x - int(x), y - int(y)
X, Y = F(1, 5) * 2**8, (F(1, 5) + F(1, 256)) * 2**8
ok("formule II : après 8 pliages, même position 1/5", x == y == F(1, 5))
ok("formule II : tours jetés 51 et 52", (int(X), int(Y)) == (51, 52))
ok("formule II : sans le pli, l'écart vaut exactement 1", Y - X == 1)
f2 = lambda z: 2*z - int(2*z)
ok("formule II : 1/5 et 7/10 ont la même image 2/5", f2(F(1, 5)) == f2(F(7, 10)) == F(2, 5))
ok("formule III : seuil 52 bits de mantisse, p / log2 2 = 52", 52 / math.log2(2) == 52)
ok("Lorenz, 1961 : 0,506 coupe 0,506127 de 0,000127", F(506127, 10**6) - F(506, 1000) == F(127, 10**6))
ok("5 fait 7 pas et 7 fait 5 pas : rencontre à 35", 5 * 7 == 7 * 5 == 35)
H = lambda q: -sum(v * math.log2(v) for v in q if v > 0)
ok("regroupement : 3 états sur 1, entropie des cases 0,81 bit", round(H([3/4, 1/4]), 2) == 0.81)

print("6. Le second temps : les noms")
mn, mp, me = 939.56542052, 938.27208816, 0.51099895
Q = mn - mp - me
ok("clôture du neutron Q = 0,782 MeV", round(Q, 3) == 0.782)
ok("paire de complément x + (Q - x) = Q", all(abs(x_ + (Q - x_) - Q) < 1e-12 for x_ in (0.1, 0.3, 0.7)))
ok("positronium : spins opposés 1/2 - 1/2 = 0, deux dépôts de 511 keV ; parallèles 1/2 + 1/2 = 1",
   F(1, 2) - F(1, 2) == 0 and F(1, 2) + F(1, 2) == 1 and 2 * 511 == 1022)
mont = lambda u: 1 - (math.sin(math.pi*u) / (math.pi*u))**2
ok("Montgomery : 0 à la distance 0, 1 à chaque battement entier", mont(1e-9) < 1e-12 and all(abs(mont(u) - 1) < 1e-12 for u in (1, 2, 3)))
ok("le demi du centre : 4,5 / 9 = 1/2", F(9, 2) / 9 == F(1, 2))
ok("Ellis et Wooster, 1927 : 0,344 MeV de chaleur moyenne, moins du tiers de la pointe 1,16 MeV", 0.344 / 1.16 < 1/3, f"{0.344/1.16:.3f}")
Npas = 200000; num = den = 0.0; best = (0.0, 0.0)
for i in range(1, Npas):
    Tc = Q * i / Npas; En = Tc + me; pc = math.sqrt(En*En - me*me); w = pc * En * (Q - Tc)**2
    num += w * Tc; den += w
    if w > best[0]: best = (w, Tc)
ok("spectre permis du neutron, sans correction coulombienne : électron 38,7 % de Q en moyenne, pic à 31,6 %",
   round(100 * num / den / Q, 1) == 38.7 and round(100 * best[1] / Q, 1) == 31.6)
ok("eau : 15,999 / 2,016 = 7,94 parts d'oxygène pour 1 d'hydrogène", round(15.999 / 2.016, 2) == 7.94)
ok("frères Wright : 0,005 corrigé vers 0,0033, soit les deux tiers", abs(0.0033 / 0.005 - 0.66) < 1e-9)
ok("corde : 694 - 496 = 198 = 2 x 99, axe 595", 694 - 496 == 198 == 2 * 99 and F(694 + 496, 2) == 595)
ok("durée de vie du neutron : 888 s en faisceau, 877,8 s en piège, écart 10,2 s", round(888 - 877.8, 1) == 10.2)

print("7. Les machines qui écrivent")
ok("abstention : 24 % justes, 75 % d'erreurs, 1 % d'abstention", 24 + 75 + 1 == 100)
ok("abstention : 22 % justes, 26 % d'erreurs, 52 % d'abstention", 22 + 26 + 52 == 100)
ok("au classement par exactitude seule, le modèle qui devine passe devant (24 > 22) avec près de trois fois plus d'erreurs", 24 > 22 and 2.8 < 75 / 26 < 2.9)
ok("date devinée : une chance sur 365 contre zéro pour l'aveu", F(1, 365) > 0)
ok("une erreur pénalisée d'un point : parler ne paie qu'au-dessus de 1/2 de confiance",
   all((p - (1 - p) > 0) == (p > F(1, 2)) for p in (F(k, 100) for k in range(0, 101))))
occ = len({int.from_bytes(hashlib.sha256(f"texte {i}".encode()).digest(), "big") % 512 for i in range(1000)})
ok("tiroirs : mille textes pliés dans 512 cases en confondent forcément", occ <= 512 < 1000, f"{occ} cases occupées dans cet essai")
rg = random.Random(2026); mu, sd = 0.0, 1.0; traj = {0: sd}
for gen in range(1, 101):
    xs = [rg.gauss(mu, sd) for _ in range(10)]
    mu = sum(xs) / 10; sd = math.sqrt(sum((v - mu)**2 for v in xs) / 10)
    if gen in (25, 50, 100): traj[gen] = sd
ok("récursion : cent générations apprises chacune sur dix sorties de la précédente, l'écart-type s'effondre",
   traj[0] > traj[25] > traj[50] > traj[100] and traj[100] < 1e-4, ", ".join(f"g{k}: {v:.2g}" for k, v in traj.items()))
suite = [7]
for _ in range(4): suite.append(3 * suite[-1])
ok("3n sans son + 1 : 7, 21, 63, 189, 567, toujours impair", suite == [7, 21, 63, 189, 567] and all(v % 2 == 1 for v in suite))
h1 = hashlib.sha256(b"bloc 1").digest(); h2 = hashlib.sha256(b"bloc 2").digest()
ok("hachage : même bloc, même empreinte", hashlib.sha256(b"bloc 1").digest() == h1)
chg = bin(int.from_bytes(h1, "big") ^ int.from_bytes(h2, "big")).count("1")
ok("hachage : un caractère changé, environ la moitié des 256 bits changent", 96 <= chg <= 160, f"{chg} bits dans cet essai")
c1 = hashlib.sha256(b"genese").digest(); c2 = hashlib.sha256(c1 + b"bloc 2").digest()
ok("chaîne : modifier le bloc passé casse la soudure avec le suivant", hashlib.sha256(hashlib.sha256(b"genesE").digest() + b"bloc 2").digest() != c2)

print("8. Le climat (comptes de La mesure et la peur)")
ok("CO2 2025 : 426,8 ppm, environ 153 % du niveau de 1750", round(426.8 / 279 * 100) == 153)
ok("rythme de la hausse triplé : 0,8 puis 2,4 ppm par an", round(2.4 / 0.8, 9) == 3)
ok("niveau de la mer : 4,75 mm/an contre 2,65 mm/an, rapport 1,79", round(4.75 / 2.65, 2) == 1.79)
ok("température 2025 : 1,43 ± 0,13 °C", 1.43 - 0.13 < 1.5 <= 1.43 + 0.13)
wC, wG, wM = round(4.5 - 1.5, 1), round(4.0 - 2.5, 1), round(5.6 - 1.8, 1)
ok("sensibilité : largeur 3,0 °C en 1979 ; 1,5 °C à l'évaluation de 2021 ; 3,8 °C dans les modèles CMIP6", (wC, wG, wM) == (3.0, 1.5, 3.8))
ok("l'évaluation s'est resserrée de moitié, les modèles se sont élargis au-delà de 1979", wG == wC / 2 and wM > wC)
ok("enquête de 2021 : 32 + 27 = 59 % ; 59 + 25 = 84 %", 32 + 27 == 59 and 59 + 25 == 84)
ok("projections 1970-2007 : 14 sur 17 justes sur la température mondiale", round(14 / 17 * 100) == 82)

print("9. La cité")
ok("registres croisés : 3 240 paires, 1 296 incomparables, 40 %",
   (lambda P: (len(P), sum(1 for (a, b), (c, d) in P if (a - c) * (b - d) < 0)))(list(itertools.combinations([(a, b) for a in range(1, 10) for b in range(1, 10)], 2))) == (3240, 1296) and F(1296, 3240) == F(2, 5))
ok("n termes : n(n-1)/2 relations, n(n+1)/2 en tout ; 2 font 3, 3 font 6, 4 font 10",
   [(k*(k-1)//2, k*(k+1)//2) for k in (2, 3, 4)] == [(1, 3), (3, 6), (6, 10)])
ok("aucune position de 1 à 8 n'est son propre inverse ; le centre 4,5 n'est pas une position", all(9 - k != k for k in range(1, 9)) and F(9, 2).denominator == 2)

print("10. La figure")
r, R = 1, math.sqrt(2)
ok("figure : r^2 / R^2 = 1/2, le disque égale l'anneau", abs(r**2 / R**2 - 0.5) < 1e-12 and abs(math.pi*r**2 - (math.pi*R**2 - math.pi*r**2)) < 1e-12)
ok("figure : seul le carré donne cos^2(pi/n) = 1/2 de 3 à 12", [n for n in range(3, 13) if abs(math.cos(math.pi/n)**2 - 0.5) < 1e-12] == [4])
ok("triangle : un quart ; hexagone : trois quarts", abs(math.cos(math.pi/3)**2 - 0.25) < 1e-12 and abs(math.cos(math.pi/6)**2 - 0.75) < 1e-12)
ok("cascade : huit aires 1, 1/2, ..., somme 255/128", sum(F(1, 2**k) for k in range(8)) == F(255, 128))
ok("paires d'inversion : écarts 7, 5, 3, 1, somme 16", [9 - 2*k for k in range(1, 5)] == [7, 5, 3, 1] and sum([7, 5, 3, 1]) == 16)
ok("Ménon : le carré sur la diagonale du carré de côté 2 a l'aire 8", abs((2*math.sqrt(2))**2 - 8) < 1e-12)

print("11. Tsirelson et les nombres purs")
E = lambda a, b: -math.cos(math.radians(a - b))
S = lambda a, a2, b, b2: E(a, b) - E(a, b2) + E(a2, b) + E(a2, b2)
ok("singulet : |S| = 2 racine 2 aux réglages 0, 90, 45, 135", abs(abs(S(0, 90, 45, 135)) - 2*math.sqrt(2)) < 1e-12)
best = max(abs(S(0, a2, b, b2)) for a2 in range(0, 180, 3) for b in range(0, 180, 3) for b2 in range(0, 180, 3))
ok("aucun réglage ne dépasse 2 racine 2 (pas de 3 degrés)", best <= 2*math.sqrt(2) + 1e-9, f"{best:.6f}")
ok("trois plafonds 2, 2 racine 2, 4 en raison racine 2", abs(2*math.sqrt(2) / 2 - math.sqrt(2)) < 1e-12 and abs(4 / (2*math.sqrt(2)) - math.sqrt(2)) < 1e-12)
ok("2 racine 2 / 4 = r / R", abs(2*math.sqrt(2) / 4 - r / R) < 1e-12)
ok("S = 4 x 1/2 x racine 2", abs(4 * 0.5 * math.sqrt(2) - 2*math.sqrt(2)) < 1e-12)
ok("densité plate 1/2 : la réponse rend exactement la projection", all(abs(2*(0.5 + 0.5*c) - 1 - c) < 1e-12 for c in (-0.7, 0, 0.3, 1)))
s = 1 / math.sqrt(2); Zm = [[1, 0], [0, -1]]; Xm = [[0, 1], [1, 0]]
kron = lambda A, B: [[A[i][j] * B[k][l] for j in range(2) for l in range(2)] for i in range(2) for k in range(2)]
lin = lambda A, B, c: [[A[i][j] + c * B[i][j] for j in range(len(A))] for i in range(len(A))]
B1 = [[s * (Zm[i][j] + Xm[i][j]) for j in range(2)] for i in range(2)]; B2 = [[s * (Zm[i][j] - Xm[i][j]) for j in range(2)] for i in range(2)]
Bell = lin(kron(Zm, lin(B1, B2, 1)), kron(Xm, lin(B1, B2, -1)), 1)
Bell2 = [[sum(Bell[i][k] * Bell[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
v = [1, 0.3, 0.2, 0.9]
for _ in range(200):
    w = [sum(Bell2[i][j] * v[j] for j in range(4)) for i in range(4)]; nv = math.sqrt(sum(t*t for t in w)); v = [t / nv for t in w]
ok("identité de Landau : la plus grande valeur propre du carré vaut 8 = 2^2 + 2^2, racine 2 racine 2", abs(nv - 8) < 1e-9 and abs(math.sqrt(8) - 2*math.sqrt(2)) < 1e-12)
ok("gravité : vitesse d'échappement / vitesse d'orbite = racine 2", abs(math.sqrt(2*1) / math.sqrt(1) - math.sqrt(2)) < 1e-12)
# éléments moyens J2000 (Standish, JPL) : demi-grand axe a (UA) et longitude moyenne par siècle (degrés)
kep = []
for a_, L_ in ((1.00000261, 35999.37245), (1.52371034, 19140.30268), (5.20288700, 3034.74612), (9.53667594, 1222.49362)):
    Tp = 36000 / L_
    kep.append(round(Tp * Tp / a_**3, 4))
ok("Kepler : T^2 / a^3 = 1,0000 ; 1,0000 ; 0,9991 ; 0,9998 (Terre, Mars, Jupiter, Saturne)", kep == [1.0, 1.0, 0.9991, 0.9998])

print("12. Ajouts de la version 0.5")
import datetime
def sans_zero(n):
    d = []
    while n > 0:
        t = (n - 1) // 9; d.append(n - 9 * t); n = t
    return d[::-1]
ok("2026 s'écrit 2 6 9 1 sans zéro : 2 x 729 + 6 x 81 + 9 x 9 + 1", sans_zero(2026) == [2, 6, 9, 1] and 2*729 + 6*81 + 9*9 + 1 == 2026)
def base9(n):
    d = []
    while n: d.append(n % 9); n //= 9
    return d[::-1]
ok("la base neuf ordinaire écrit 2026 sous la forme 2 7 0 1", base9(2026) == [2, 7, 0, 1])
ok("écriture sans zéro unique et réversible jusqu'à 10^5", all(sum(c * 9**i for i, c in enumerate(reversed(sans_zero(n)))) == n and 0 not in sans_zero(n) for n in range(1, 100001)))
ok("à 10^18, le pli jette 94,70 %", round(100 * (1 - math.log2(9) / math.log2(10**18)), 2) == 94.70)
ok("l'adresse ne dit ni la parité ni la primalité : 10, 19 et 28 ont l'adresse 1", {adr(n) for n in (10, 19, 28)} == {1} and 10 % 2 != 19 % 2 and premier(19) and not premier(28))
ok("la divisibilité par 3 se lit sur l'adresse jusqu'à 10^5", all((n % 3 == 0) == (adr(n) in (3, 6, 9)) for n in range(1, 100001)))
ok("Wieferich : 2^(p-1) = 1 + p x q avec q multiple de p pour 1093 et 3511, aucun autre sous 20 000",
   [p for p in range(3, 20000, 2) if premier(p) and pow(2, p - 1, p * p) == 1] == [1093, 3511])
ok("Erdős-Straus : 840 = 24 x 35, six classes qui sont les carrés de 1, 11, 13, 17, 19, 23", 840 == 24 * 35 and sorted(k * k % 840 for k in (1, 11, 13, 17, 19, 23)) == [1, 121, 169, 289, 361, 529])
ok("rotation : 405° = un tour + 45° ; la vis avance de 9/8 de pas et non de 1/8", 405 == 360 + 45 and F(405, 360) == F(9, 8) and F(45, 360) == F(1, 8))
ok("Therac-25 : une variable d'un octet revient à zéro au 256e passage", 2**8 == 256)
ok("Boeing 787 : 2^31 centièmes de seconde font 248,55 jours", round(2**31 / 100 / 86400, 2) == 248.55)
ok("Windows 98 : 2^32 millièmes de seconde font 49,71 jours", round(2**32 / 1000 / 86400, 2) == 49.71)
ok("disques : 32 768 heures = 2^15", 2**15 == 32768)
d0 = datetime.date(1980, 1, 6)
ok("GPS : 1 024 semaines après le 6 janvier 1980, minuit du 21 au 22 août 1999 ; 2 048 semaines, minuit du 6 au 7 avril 2019",
   d0 + datetime.timedelta(weeks=1024) == datetime.date(1999, 8, 22) and d0 + datetime.timedelta(weeks=2048) == datetime.date(2019, 4, 7))
ok("an 2038 : 2^31 - 1 secondes après le 1er janvier 1970, le 19 janvier 2038 à 3 h 14 min 7 s",
   datetime.datetime(1970, 1, 1) + datetime.timedelta(seconds=2**31 - 1) == datetime.datetime(2038, 1, 19, 3, 14, 7))
ok("Deep Impact : 2^32 dixièmes de seconde après le 1er janvier 2000, le 11 août 2013",
   (datetime.datetime(2000, 1, 1) + datetime.timedelta(seconds=2**32 / 10)).date() == datetime.date(2013, 8, 11))
tq, rr = divmod(65**17, 3233)
ok("chiffrement : 65^17 divisé par 3 233 laisse 2 790, le tour jeté a 28 chiffres, la clé 2 753 rend 65", rr == 2790 and len(str(tq)) == 28 and pow(2790, 2753, 3233) == 65)
ok("Dhahran : 0,000000095 par dixième de seconde, 0,34 s après cent heures", round(0.000000095 * 10 * 3600 * 100, 2) == 0.34)
ok("un tiers doublé quinze fois sans pli : 32 768/3", F(1, 3) * 2**15 == F(32768, 3))
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
impairs = range(1, 131072, 2)
ok("Collatz : 65 536 impairs, 131 072 moitiés, deux par frappe", len(impairs) == 65536 and sum(v2(3*n + 1) for n in impairs) == 131072)
ok("Collatz : la moitié reçoit une moitié, le quart deux, le huitième trois", [sum(1 for n in impairs if v2(3*n + 1) == k) for k in (1, 2, 3)] == [32768, 16384, 8192])
n27, up, down, haut = 27, 0, 0, 27
while n27 != 1:
    if n27 % 2: n27 = 3 * n27 + 1; up += 1
    else: n27 //= 2; down += 1
    haut = max(haut, n27)
ok("Collatz : le chemin de 27 compte 41 montées et 70 descentes, sommet 9 232", (up, down, haut) == (41, 70, 9232))
ok("les deux briques sont étrangères : pgcd(9, 2^k) = 1", all(math.gcd(9, 2**k) == 1 for k in range(1, 64)))

print("13. Ajouts de la version 0.7")
ok("radium E : la face non lue vaut en moyenne 1,16 - 0,344 = 0,816 MeV", round(1.16 - 0.344, 3) == 0.816)
def cercles_point_interne(c1, r1, c2, r2):
    d = abs(c2 - c1); x = c1 + (c2 - c1) * r1 / (r1 + r2)
    return abs(x - c1) > r1 and abs(x - c2) > r2
ok("deux cercles séparés : le point de Monge intérieur n'est dans aucun des deux", all(cercles_point_interne(0, r1, d, r2) for r1 in (1, 2, 3) for r2 in (1, 2, 5) for d in (r1 + r2 + 0.5, r1 + r2 + 4)))
ok("deux cercles qui se coupent : le même point est dans les deux", not cercles_point_interne(0, 2, 2, 2))
import itertools
ok("table jointe 1/4 (1 - AB cos t) : marges 1/2, même table dans les deux ordres", all(abs(sum(0.25*(1 - A*B*math.cos(t)) for B in (1, -1)) - 0.5) < 1e-12 for A in (1, -1) for t in (0.3, 1.1, 2.0)))
# Version 0.10 : deux outils, deux corruptions
ok("neutron : 888 s en faisceau, 877,8 s en piège, écart de 10,2 s", round(888 - 877.8, 1) == 10.2)
ok("rayon du proton : 0,88 fm électronique, 0,84 fm muonique, écart de 0,04 fm, soit 4,5 %", round(0.88 - 0.84, 2) == 0.04 and round(100 * 0.04 / 0.88, 1) == 4.5)
ok("répulsion de Dyson : composantes du réel, du complexe, du quaternion = 1, 2, 4", [len(("re",)), len(("re", "im")), len(("re", "i", "j", "k"))] == [1, 2, 4])
print(f"\n{n_ok} contrôles, aucun échec.")
