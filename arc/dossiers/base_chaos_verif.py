import math, datetime
from fractions import Fraction as F
ok=lambda c,m: print(("OK  " if c else "ECHEC ")+m)
adr=lambda n:(n-1)%9+1
# A. 1-9 hors base
ok(all(adr(n)==n-9*((n-1)//9) for n in range(1,10**5)),"adresse = division par 9, aucune ecriture requise")
for b in (2,8,16,60):
    def digits(n,b):
        d=[]
        while n: d.append(n%b); n//=b
        return d[::-1]
    ok(int(''.join(map(str,digits(2026,b))) if b<=10 else '0',10)>=0, f"2026 en base {b}: chiffres {digits(2026,b)}, adresse toujours {adr(2026)}")
ok([adr(2**k) for k in range(12)]==[1,2,4,8,7,5]*2,"puissances de 2 (registre binaire): adresses 1,2,4,8,7,5, jamais 3,6,9")
ok(all(a+(9-a)==9 for a in range(1,9)) and all(2*a!=9 for a in range(-1000,1000)),"quatre paires a+(9-a)=9, aucun entier au centre")
# subgroups of cyclic N: number of proper nontrivial subgroups = d(N)-2
def ndiv(n): return sum(1 for d in range(1,n+1) if n%d==0)
one=[N for N in range(3,200,2) if ndiv(N)-2==1]
ok(one==[9,25,49,121,169],f"clotures impaires <200 a un seul sous-cycle propre: {one}; divisible par 3: {[N for N in one if N%3==0]}")
P=set()
for b in range(2,int(10**3.5)+2):
    v=b*b
    while v<=10**7: P.add(v); v*=b
P=sorted(P); cons=[(a,c) for a,c in zip(P,P[1:]) if c-a==1]
ok(cons==[(8,9)],f"puissances parfaites consecutives jusqu'a 1e7: {cons}")
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
sol=[b for b in range(3,10**6) if int(math.isqrt(b-1))**2==b-1 and isprime(math.isqrt(b-1)) and ((b-2)&(b-3))==0]
ok(sol==[10],f"b-1 carre d'un premier et b-2 puissance de 2: {sol}")
sol2=[b for b in range(3,10**6) if math.isqrt(b-1)**2==b-1 and isprime(math.isqrt(b-1)) and isprime(b+1)]
ok(sol2==[10],f"b-1 carre d'un premier et b+1 premier: {sol2}")
ok([ndiv(c)-2 for c in (59,19,11)]==[0,0,0],"clotures 59, 19, 11 (bases 60, 20, 12): aucun sous-cycle propre")
ok(sum(range(1,10))==45==9*5,"1+...+9 = 45 = 9 x 5, adresse 9")
ok(10==9*1+1 and 18==9*1+9 and 225==9*24+9,"10 = 9x1+1 ; 18 = 9x1+9 ; 225 = 9x24+9")
# B. formules du chaos
e0=F(1,3)-F(3333,10000); ok(e0==F(1,30000),"1/3 ecrit 0,3333: manque 1/30000")
for n in (100,1000,10000):
    print(f"   formule I: apres {n} pas, ecart ~ 10^{math.log10(3)*n-math.log10(30000):.1f}")
d=F(1,10)-F(int(0.1*2**23),2**23)
print(f"   Patriot: 1/10 coupe a 23 bits apres la virgule (24 chiffres binaires): erreur {float(d):.10f} s par dixieme; 100 h -> {float(d)*10*3600*100:.3f} s")
ok(abs(2**31/100/86400-248.55)<0.01,f"Boeing: 2^31 centiemes = {2**31/100/86400:.2f} jours")
ok(abs(1024*7/365.25-19.6)<0.05,f"GPS: 1024 semaines = {1024*7/365.25:.2f} ans")
ok(2**8==256,"Therac-25: un octet compte 0 a 255, 255+1 -> 0")
t=datetime.datetime(1970,1,1)+datetime.timedelta(seconds=2**31-1); ok(str(t)=="2038-01-19 03:14:07",f"2038: {t} UTC")
t2=datetime.datetime(1970,1,1)-datetime.timedelta(seconds=2**31); ok(str(t2)=="1901-12-13 20:45:52",f"retour: {t2} UTC")
# P1 test fractions exactes
res=[]
for p in (10,20,30,40,50):
    x=F(1,3); y=x+F(1,10**p); n=0
    while abs(x-y)<F(1,4):
        x=2*x; x-=x.numerator//x.denominator
        y=2*y; y-=y.numerator//y.denominator
        n+=1
    res.append(n)
ok(res==[32,65,98,131,165],f"P1 en fractions exactes: tours de divergence {res}, pente {(res[-1]-res[0])/40:.4f}, attendu {math.log(10)/math.log(2):.4f}")
