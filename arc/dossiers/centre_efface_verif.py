import math, sys
from fractions import Fraction as F
sys.set_int_max_str_digits(0)
ok=lambda c,m: print(("OK  " if c else "ECHEC ")+m)
# 1 coupe mesuree
N=10**6
cnt=[0]*10
for n in range(1,N+1): cnt[(n-1)%9+1]+=1
bits_tot=math.log2(N); bits_pos=math.log2(9)
ok(cnt[1]==111112 and cnt[2]==111111, f"position 1: {cnt[1]}, autres {cnt[2]}")
print(f"   bits {bits_tot:.2f}, gardes {bits_pos:.2f}, jetes {(1-bits_pos/bits_tot)*100:.2f}%")
# 2 cascade 2026 -> 2 6 9 1
def cascade(n):
    d=[]
    while n>0:
        a=(n-1)%9+1; d.append(a); n=(n-a)//9
    return d[::-1]
ok(cascade(2026)==[2,6,9,1], f"2026 en tours gardes: {cascade(2026)}")
ok(all(sum(c*9**i for i,c in enumerate(cascade(n)[::-1]))==n for n in range(1,10**5)),"cascade rend tout n jusqu'a 1e5")
# 3 RSA
n,e,d,m=3233,17,2753,65
t,a=divmod(m**e,n); ok(a==2790 and len(str(t))==28,f"65^17 = 3233 x t + 2790, t a {len(str(t))} chiffres")
lo,hi=1,10**4
while lo<hi:
    mid=(lo+hi)//2
    if mid**e<a+n*t: lo=mid+1
    else: hi=mid
ok(lo==65,"avec le tour, racine 17e entiere = 65")
t2,a2=divmod(a**d,n); ok(a2==65,f"detour par la cle: t' a {len(str(t2))} chiffres")
ok(len({pow(x,e,n) for x in range(n)})==n,"3233 messages -> 3233 chiffres distincts")
# 4 chaos doublement
x,y=F(1,5),F(1,5)+F(1,256); Tx=Ty=0
for k in range(8):
    x*=2;y*=2; tx=x.numerator//x.denominator; ty=y.numerator//y.denominator
    x-=tx;y-=ty; Tx=2*Tx+tx; Ty=2*Ty+ty
ok(x==y==F(1,5),f"8 pas: meme position 1/5, tours cumules {Tx} et {Ty}")
x0=F(7,23);x=x0;T=0
for k in range(40):
    x*=2;t=x.numerator//x.denominator;x-=t;T=2*T+t
ok((x+T)/2**40==x0,"40 pas depuis 7/23 remontes exactement avec les tours")
# machine
z=1/3;k=0
for k in range(1,60):
    z=(2*z)%1.0
    if z==0: break
print(f"   double precision: 1/3 tombe sur 0 au pas {k}")
# 5 entropie: chat d'Arnold sur grille 64x64, fin vs grossier
L=64
pts={(i,j) for i in range(4) for j in range(4)}
def H(counts):
    s=sum(counts);return -sum(c/s*math.log2(c/s) for c in counts if c)
fine=[];coarse=[]
for step in range(9):
    fine.append(H([1]*len(pts)))
    cells={}
    for (i,j) in pts: cells[(i*8//L,j*8//L)]=cells.get((i*8//L,j*8//L),0)+1
    coarse.append(H(list(cells.values())))
    pts={((2*i+j)%L,(i+j)%L) for (i,j) in pts}
ok(len(set(fine))==1,f"entropie fine constante {fine[0]:.2f} bits ; grossiere {', '.join(f'{c:.2f}' for c in coarse)}")
# 6 spineur
def rot(th):
    c,s=math.cos(th/2),math.sin(th/2); return (c,s)
c,s=rot(2*math.pi); ok(abs(c+1)<1e-12,"spineur: un tour de 360 deg donne le facteur cos(pi) = -1")
c,s=rot(4*math.pi); ok(abs(c-1)<1e-12,"deux tours de 360 deg rendent l'etat")
# 7 Aharonov-Bohm : phase = w * phi ; reduite, w perdu
phi=0.7
phases=[w*phi for w in range(-3,4)]
red=[p%(2*math.pi) for p in phases]
ok(len(set(round(p,9) for p in phases))==7,"AB: 7 enroulements -> 7 phases distinctes avec tours")
phi2=2*math.pi
ok(len(set(round(w*phi2%(2*math.pi),9) for w in range(-3,4)))==1,"flux d'un quantum: 7 enroulements -> 1 seule phase reduite")
# 8 axe 6 : premiers jumeaux autour de 6k ; biais rails
M=10**7
sv=bytearray([1])*(M+1); sv[0]=sv[1]=0
for i in range(2,int(M**.5)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
tw=[p for p in range(5,M-1) if sv[p] and sv[p+2]]
ok(all((p+1)%6==0 for p in tw),f"{len(tw)} paires jumelles jusqu'a 1e7, toutes autour d'un point de l'axe 6k")
r5=r7=0;lead7=0
for p in range(5,M+1):
    if sv[p]:
        if p%6==5: r5+=1
        else: r7+=1
        if r7>r5: lead7+=1
ok(lead7==0,f"jusqu'a 1e7: rail du 5 {r5}, rail du 7 {r7}, rail du 7 jamais devant")
# 9 p^2 = 1 + 24 tours
ok(all((p*p-1)%24==0 for p in range(5,M+1) if sv[p]),"tout premier p>=5 : p^2 = 1 + 24 x tours (jusqu'a 1e7)")
# 10 Yang-Mills: sablier, table, 3-6-9
ec=[abs(a-(9-a)) for a in range(1,9)]
ok(ec==[7,5,3,1,1,3,5,7],"sablier: ecarts 7,5,3,1,1,3,5,7")
adr=lambda n:(n-1)%9+1
ok(all(adr(a*b)==adr((9-a)*(9-b)) for a in range(1,9) for b in range(1,9)),"table: case (9-a,9-b) = case (a,b)")
S=[3,6,9]; ok(all(adr(a+b) in S and adr(a*b) in S for a in S for b in S),"{3,6,9} garde sommes et produits")
ok(all(adr(a*b) in S for a in S for b in range(1,10)),"{3,6,9} absorbe tout produit")
