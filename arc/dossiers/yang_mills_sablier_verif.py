# yang_mills_sablier_verif.py : Yang-Mills, le sablier, v0.1. Corpus ARC, 1er decembre 2026.
import itertools, math, numpy as np
from fractions import Fraction as F
ok=0
def V(m,c):
    global ok
    assert c,m; ok+=1; print(f"{ok:2d} OK",m)
adr=lambda n:9 if n%9==0 else n%9
# 1. le sablier
L=[(a,9-a) for a in range(1,9)]
V("1. ecarts du sablier : 7,5,3,1 puis 1,3,5,7",[abs(a-b) for a,b in L]==[7,5,3,1,1,3,5,7])
V("1. chaque moitie fait 16 = 4^2, le tout 32 = 64/2",sum(abs(a-b) for a,b in L[:4])==16 and sum(abs(a-b) for a,b in L)==32)
V("1. le goulot vaut 1 = 1/2 + 1/2, jamais 0",min(abs(a-b) for a,b in L)==1==F(1,2)+F(1,2))
V("1. distances au centre 9/2 : 1/2, 3/2, 5/2, 7/2 ; aucune nulle",sorted({abs(F(a)-F(9,2)) for a in range(1,9)})==[F(1,2),F(3,2),F(5,2),F(7,2)])
V("1. le goulot en volume : 4^3 + 5^3 = 189",4**3+5**3==189)
# 2. la table
T={(a,b):adr(a*b) for a in range(1,10) for b in range(1,10)}
V("2. table : gauche-droite, paires a 9 ou 18",all(T[(a,b)]+T[(9-a,b)] in (9,18) for a in range(1,9) for b in range(1,10)))
V("2. table : haut-bas, paires a 9 ou 18",all(T[(a,b)]+T[(a,9-b)] in (9,18) for a in range(1,10) for b in range(1,9)))
V("2. table : le goulot rend la meme valeur",all(T[(9-a,9-b)]==T[(a,b)] for a in range(1,9) for b in range(1,9)))
V("2. lignes 3 et 6 : seulement 3, 6, 9",{T[(3,b)] for b in range(1,10)}|{T[(6,b)] for b in range(1,10)}=={3,6,9})
# 3. le vortex unique
good=[sorted(S) for k in range(1,10) for S in map(set,itertools.combinations(range(1,10),k)) if all(adr(a+b) in S for a in S for b in S) and all(adr(a*x) in S for a in S for x in range(1,10))]
V("3. seuls {9}, {3,6,9} et le tout sont fermes et absorbants",good==[[9],[3,6,9],list(range(1,10))])
V("3. le triangle est le seul polygone de 3 a 9 avec r/R = 1/2",[n for n in range(3,10) if abs(math.cos(math.pi/n)-0.5)<1e-12]==[3])
w=np.exp(2j*np.pi/3)
V("3. centre de SU(3) : rotations de 1/3, 2/3, 1 tour, determinant 1",all(abs(np.linalg.det(w**k*np.eye(3))-1)<1e-12 for k in (1,2,3)))
R=np.array([[0,-1,0],[0,0,-1],[-1,0,0]])
V("3. cube : R^2 tiers de tour (vortex), R^3 = inversion (goulot), R^6 = 1",(np.linalg.matrix_power(R,3)==-np.eye(3)).all() and (np.linalg.matrix_power(R,6)==np.eye(3)).all() and (np.linalg.matrix_power(R,2)@np.ones(3)==np.ones(3)).all())
V("3. (3 + 6)/2 = 9/2",F(3+6,2)==F(9,2))
# 4. le vide borne
r=1; Rg=math.sqrt(2)
V("4. bord du vide octogonal = avance de la vis = r/rac10",abs(Rg*math.sqrt(5)/10-r/math.sqrt(10))<1e-15)
V("4. aire du vide R^2/6 = 1/3 du petit disque en r^2",abs(Rg**2/6-1/3)<1e-15)
# 5. la relation et le moteur
def gens(n):
    G=[]
    for i in range(n):
        for j in range(i+1,n):
            m=np.zeros((n,n),complex); m[i,j]=m[j,i]=1; G.append(m)
            m=np.zeros((n,n),complex); m[i,j]=-1j; m[j,i]=1j; G.append(m)
    for k in range(1,n):
        m=np.zeros((n,n),complex)
        for i in range(k): m[i,i]=1
        m[k,k]=-k; G.append(m*np.sqrt(2/(k*(k+1))))
    return G
s=[]
for n in (2,3,4):
    g=gens(n); N=len(g)
    s.append(round(sum(np.real(np.trace((g[a]@g[b]-g[b]@g[a])@g[c])/(4j))**2 for a,b,c in itertools.product(range(N),repeat=3)),9))
V("5. relation des bosons (n-1)n(n+1) : 6, 24, 60",s==[6,24,60])
V("5. b0 = 11/3 x (somme f^2 / bosons) = 11 n /3",all(F(11,3)*F((n-1)*n*(n+1),n*n-1)==F(11*n,3) for n in range(2,10)))
V("5. second coefficient 34N^2/3 = 9 b0 + N seulement pour N = 3",[N for N in range(2,50) if F(34*N*N,3)==9*F(11*N,3)+N]==[3])
V("5. Casimir fondamental = 1/2 x (n^2-1)/n",all(np.allclose(sum((m/2)@(m/2) for m in gens(n)),np.eye(n)*(n*n-1)/(2*n)) for n in (2,3,4)))
good=True
for Nc in (2,3,4):
    b0=11*Nc/3/(16*math.pi**2); L0=math.exp(-1/(2*b0))
    good=good and all(abs((2**k)*math.exp(-(1+k*2*b0*math.log(2))/(2*b0))/L0-1)<1e-9 for k in range(40))
V("5. premier ordre : Lambda garde sur 40 tours d'echelle",good)
# 6. le contre-exemple Z2
b=0.5*math.log(1+math.sqrt(2))
V("6. Z2 : point auto-dual beta = 0,4407, fixe par la dualite",abs(-0.5*math.log(math.tanh(b))-b)<1e-12 and abs(b-0.4407)<1e-4)
print(ok,"controles, tous passes")
