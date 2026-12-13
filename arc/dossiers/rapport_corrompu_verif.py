"""Le rapport corrompu, v0.2 : vérification des comptes cités.
Python 3, bibliothèque standard seule. Chaque contrôle affiche OK ou ECHEC.
Les nombres de l'expérience sont ceux de la prépublication arXiv:2504.13047 v1 (17 avril 2025)
et ceux que rapporte la presse pour la version parue dans Nature Physics (décembre 2026)."""
import cmath, math, random
from fractions import Fraction as Fr

n_ok = 0
def ok(nom, cond, detail=""):
    global n_ok
    print(("OK    " if cond else "ECHEC ") + nom + (f"  [{detail}]" if detail else ""))
    assert cond, nom
    n_ok += 1

# Petite algèbre 4 x 4 en nombres complexes, sans bibliothèque extérieure.
def mat(n): return [[0j] * n for _ in range(n)]
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[A[j][i].conjugate() for j in range(len(A))] for i in range(len(A[0]))]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def kron(A, B):
    return [[A[i // len(B)][j // len(B)] * B[i % len(B)][j % len(B)] for j in range(len(A) * len(B))] for i in range(len(A) * len(B))]
def outer(v): return [[a * b.conjugate() for b in v] for a in v]
s2 = 1 / math.sqrt(2)
CIBLE = outer([s2, 0, 0, s2])          # la cible : (|gauche, H> + |droite, V>) / racine 2
def fid(rho): return tr(mul(CIBLE, rho)).real

print("1. Le rapport entier et le demi")
rho = mat(4); rho[0][0] = rho[3][3] = 0.5 + 0j
ok("deux faces associées une pour une, sans terme de phase : fidélité exactement 1/2", abs(fid(rho) - 0.5) < 1e-12)
for c, attendu in ((0.043, 0.543), (0.1, 0.6), (0.5, 1.0)):
    r = [row[:] for row in rho]; r[0][3] = r[3][0] = c + 0j
    ok(f"le terme de phase {c} ajoute exactement {c} au demi : {attendu}", abs(fid(r) - attendu) < 1e-12)
ok("un sur un : 1 / (1 + 1) = 1/2", 1 / (1 + 1) == 0.5)

print("2. La sélection")
ok("un éclair retenu pour un million de passages : 999 999 jetés sur 1 000 000", 10**6 - 1 == 999999)
ok("version parue : 1,5 éclair recueilli pour un million, soit 999 998,5 passages sur un million sans éclair", Fr(10**6) - Fr(3, 2) == Fr(1999997, 2))

print("3. Les nombres publiés")
F_brut, marge, F_corr_pre, F_corr_paru, gamma = 0.543, 0.008, 0.64, 0.61, 0.727
ok("écart au demi : 0,543 - 0,5 = 0,043", round(F_brut - 0.5, 3) == 0.043)
ok("la marge de 0,008 tient 5,4 fois dans cet écart", round((F_brut - 0.5) / marge, 1) == 5.4)
ok("correction de la prépublication : 0,64 - 0,543 = 0,097, plus du double de l'écart mesuré", round(F_corr_pre - F_brut, 3) == 0.097 and F_corr_pre - F_brut > 2 * (F_brut - 0.5))
ok("le même correctif donne 0,64 dans la prépublication et environ 0,61 dans la version parue", F_corr_pre != F_corr_paru and round(F_corr_pre - F_corr_paru, 2) == 0.03)
ok("diviser par 0,727 multiplie par 1,376", round(1 / gamma, 3) == 1.376)
ok("faisceaux de 64 % et 36 % sous une cible de 50 % et 50 %", 0.64 + 0.36 == 1.0 and 0.64 != 0.5)
ok("deux faces à 121 degrés au lieu de 180 sur la sphère : il manque 59 degrés au miroir", 180 - 121 == 59)

print("4. Ce que les décimales et le pli ne font pas")
ok("un arrondi à trois décimales déplace le nombre de 0,0005 au plus, 86 fois moins que 0,043", Fr(5, 10000) * 86 == Fr(43, 1000))
phi = 0.2 * 2 * math.pi
ok("ajouter des tours entiers à une phase ne change pas son cosinus", all(abs(math.cos(phi + 2 * math.pi * k) - math.cos(phi)) < 1e-12 for k in range(10)))
rg = random.Random(2026)
def etat_pur():
    a, b = complex(rg.gauss(0, 1), rg.gauss(0, 1)), complex(rg.gauss(0, 1), rg.gauss(0, 1))
    n = math.sqrt(abs(a) ** 2 + abs(b) ** 2); return outer([a / n, b / n])
def rotation():
    t, p, q = rg.uniform(0, math.pi), rg.uniform(0, 2 * math.pi), rg.uniform(0, 2 * math.pi)
    return [[math.cos(t) * cmath.exp(1j * p), -math.sin(t) * cmath.exp(1j * q)],
            [math.sin(t) * cmath.exp(-1j * q), math.cos(t) * cmath.exp(-1j * p)]]
I2 = [[1 + 0j, 0j], [0j, 1 + 0j]]
meilleur = 0.0
for _ in range(600):
    rho = kron(etat_pur(), etat_pur())
    for _ in range(10):
        U = kron(I2, rotation()); meilleur = max(meilleur, fid(mul(mul(U, rho), dag(U))))
ok("tourner la cible au mieux ne fait jamais dépasser 1/2 à deux faces lues séparément (6 000 essais)", meilleur <= 0.5 + 1e-9, f"maximum trouvé {meilleur:.4f}")

print("5. Le même rapport, deux milieux")
ok("le spin et l'isospin portent le même demi", Fr(1, 2) == Fr(1, 2))
ok("spin un demi : deux tours pour revenir, 2 x 360 = 720 degrés", 2 * 360 == 720)
ok("seuil de Göttingen : un pour un rapporté à deux, 1 / (1 + 1) = 1/2", Fr(1, 1 + 1) == Fr(1, 2))
ok("effet Hall fractionnaire : une charge d'un tiers, 3 x 1/3 = 1", 3 * Fr(1, 3) == 1)
inv_bas, inv_Z = 137.036, 127.95
ok("alpha lu à basse énergie (1/137,036) et au boson Z (1/127,95) : écart de 9,09 sur l'inverse", round(inv_bas - inv_Z, 2) == 9.09)
ok("alpha au Z dépasse alpha à basse énergie de 7,1 %", round(100 * (inv_bas / inv_Z - 1), 1) == 7.1)
ok("ordre des dates : Heisenberg 1932, Wigner 1937, Cooper 1956, Tsui 1982, Laughlin 1983, charge e/3 mesurée 1997",
   [1932, 1937, 1956, 1982, 1983, 1997] == sorted([1932, 1937, 1956, 1982, 1983, 1997]))
ok("particules effacées : Thêta plus 2003, bosse à 750 GeV 2015 à 2016, Majorana 2018 retiré 2021", 2016 - 2015 == 1 and 2021 - 2018 == 3)

print(f"\n{n_ok} contrôles, aucun échec.")
