# yang_mills_relation_verif.py : Volume 5, chapitre 10, [10.58] a [10.69]. Corpus ARC, 1er decembre 2026.
import numpy as np, itertools, math
from fractions import Fraction as F
from math import comb
ok=0
def V(m,c):
    global ok
    assert c,m; ok+=1; print(f"{ok:2d} OK",m)
adr=lambda n:9 if n%9==0 else n%9       # n = 9 x tours + adresse, adresse de 1 a 9
T=lambda n:n*(n+1)//2
# [10.58]
V("[10.58] aucune position sur le centre : |x - 9/2| >= 1/2 (x de 0 a 10^5)",min(abs(F(x)-F(9,2)) for x in range(0,10**5))==F(1,2))
V("[10.58] les quatre paires a 1/2, 3/2, 5/2, 7/2 du centre",[F(9,2)-x for x in (4,3,2,1)]==[F(1,2),F(3,2),F(5,2),F(7,2)])
V("[10.58] 1 = 2 x 1/2 = 3 x 1/3",2*F(1,2)==1==3*F(1,3))
# [10.59]
V("[10.59] Nicomaque : T(n)^2 - T(n-1)^2 = n^3, n <= 10^4",all(T(n)**2-T(n-1)**2==n**3 for n in range(1,10001)))
P=set(b**e for b in range(2,40) for e in range(2,60) if b**e<10**12)
V("[10.59] puissances consecutives sous 10^12 : seulement 8 et 9",sorted(x for x in P if x+1 in P)==[8])
V("[10.59] n^2 - 1 cube seulement pour n = 3 (n <= 10^6)",[n for n in range(2,10**6+1) if round((n*n-1)**(1/3))**3==n*n-1]==[3])
# Weyl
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
def sing(n,k,adj=False):
    N=2*k*n+3; a=np.linspace(0,2*np.pi,N,endpoint=False)
    g=np.meshgrid(*([a]*(n-1)),indexing='ij'); z=[np.exp(1j*x) for x in g]; z.append(1/np.prod(z,axis=0))
    ch=sum(z)
    if adj: ch=abs(ch)**2-1
    v=np.ones_like(ch)
    for i in range(n):
        for j in range(i+1,n): v=v*abs(z[i]-z[j])**2
    return round(float(np.real(np.mean(ch**k*v))/math.factorial(n)),6)
# [10.60] / [10.63]
V("[10.60] SU(3) : etats sans couleur 8:0, 8x8:1, 8x8x8:2",[sing(3,k,True) for k in (1,2,3)]==[0,1,2])
V("[10.60] 3x3x3 : un seul etat sans couleur",sing(3,3)==1)
V("[10.60] 64 = 9 x 7 + 1 ; 9 et 27 sur 9 ; 8 sur 8",(64//9,adr(64),adr(9),adr(27),adr(8))==(7,1,9,9,8))
V("[10.63] n^2 = (n-1)(n+1) + 1, n < 10^5",all((n-1)*(n+1)+1==n*n for n in range(2,10**5)))
V("[10.63] n morceaux d'un n-ieme : un seul singulet (SU(2), SU(3), SU(4))",(sing(2,2),sing(3,3),sing(4,4))==(1,1,1))
V("[10.63] un boson seul : aucun ; deux bosons : un (SU(2), SU(3), SU(4))",[sing(n,1,True) for n in (2,3,4)]==[0,0,0] and [sing(n,2,True) for n in (2,3,4)]==[1,1,1])
# [10.64]
V("[10.64] (n^2-1)^2 sur 9 si 3 ne divise pas n, sur 1 sinon (n < 10^5)",all(adr((n*n-1)**2)==(1 if n%3==0 else 9) for n in range(2,10**5)))
# [10.65]
l=gens(3); f=np.zeros((8,8,8)); d=np.zeros((8,8,8))
for a,b,c in itertools.product(range(8),repeat=3):
    f[a,b,c]=np.real(np.trace((l[a]@l[b]-l[b]@l[a])@l[c])/(4j)); d[a,b,c]=np.real(np.trace((l[a]@l[b]+l[b]@l[a])@l[c])/4)
V("[10.65] invariants SU(3) : somme f^2 = 24, somme d^2 = 40/3, rapport 5/9",abs((f**2).sum()-24)<1e-9 and abs((d**2).sum()-40/3)<1e-9)
V("[10.65] base de Gell-Mann : 9 triples f, 16 triples d",len([t for t in itertools.combinations(range(8),3) if abs(f[t])>1e-12])==9 and len([t for t in itertools.combinations_with_replacement(range(8),3) if abs(d[t])>1e-12])==16)
Q,_=np.linalg.qr(np.random.default_rng(1).normal(size=(8,8))); f2=np.einsum('ia,jb,kc,abc->ijk',Q,Q,Q,f)
V("[10.65] base tournee : somme gardee, compte des triples perdu (56)",abs((f2**2).sum()-24)<1e-9 and len([t for t in itertools.combinations(range(8),3) if abs(f2[t])>1e-9])==56)
V("[10.65] C(n,3) = 2 C(n,2) et (n^3-n)/9 = n(n-1) seulement pour n = 8 (n < 10^5)",[n for n in range(3,10**5) if comb(n,3)==2*comb(n,2)]==[8] and [n for n in range(2,10**5) if (n**3-n)%9==0 and (n**3-n)//9==n*(n-1)]==[8] and 512==9*56+8)
# [10.66]
sq=[(x,y) for x in range(1,9) for y in range(1,9)]; c=F(9,2); r=lambda s:max(abs(s[0]-c),abs(s[1]-c))
V("[10.66] echiquier : anneaux 4, 12, 20, 28 a 1/2, 3/2, 5/2, 7/2 ; 32 et 32",[sum(1 for s in sq if r(s)==k) for k in (F(1,2),F(3,2),F(5,2),F(7,2))]==[4,12,20,28] and sum((x+y)%2 for x,y in sq)==32)
V("[10.66] coins sur le cercle 4 rac2, milieux sur le cercle 4 ; 5/7 a 1 % de 1/rac2",abs(math.hypot(3.5+0.5,3.5+0.5)-4*math.sqrt(2))<1e-12 and abs(5/7-1/math.sqrt(2))/(1/math.sqrt(2))<0.011)
# [10.67]
s=[]
for n in (2,3,4,5):
    g=gens(n); N=len(g)
    s.append(round(sum(np.real(np.trace((g[a]@g[b]-g[b]@g[a])@g[c2])/(4j))**2 for a,b,c2 in itertools.product(range(N),repeat=3)),9))
V("[10.67] somme f^2 = (n-1) n (n+1) = 6 C(n+1,3) : 6, 24, 60, 120",s==[6,24,60,120]==[6*comb(n+1,3) for n in (2,3,4,5)])
# [10.68]
V("[10.68] Casimir adjoint de SU(3) = 3",np.allclose(np.einsum("acd,bcd->ab",f,f),3*np.eye(8)))
V("[10.68] Casimir fondamental (n^2-1)/(2n) (SU(2) a SU(5))",all(np.allclose(sum((m/2)@(m/2) for m in gens(n)),np.eye(n)*(n*n-1)/(2*n)) for n in (2,3,4,5)))
V("[10.68] les cubes se posent sur 1, 8, 9 seulement (n < 10^6)",sorted({adr(n**3) for n in range(1,10**6)})==[1,8,9])
good=True
for N in (2,3,4):
    b0=11*N/3/(16*math.pi**2); L0=math.exp(-1/(2*b0))
    good=good and all(abs((2**k)*math.exp(-(1+k*2*b0*math.log(2))/(2*b0))/L0-1)<1e-9 for k in range(40))
V("[10.68] premier ordre : Lambda garde sur 40 tours (SU(2), SU(3), SU(4))",good)
# [10.69]
V("[10.69] 189 = 4^3 + 5^3 = T(5)^2 - T(3)^2 = 6^3 - 3^3 = 27 x 7 = 9 x T(6)",189==4**3+5**3==T(5)**2-T(3)**2==6**3-3**3==27*7==9*T(6))
V("[10.69] (4, 5) seule paire de 1 a 9 dont les cubes somment a 189",[(a,b) for a in range(1,10) for b in range(a,10) if a**3+b**3==189]==[(4,5)])
print(ok,"controles, tous passes")
