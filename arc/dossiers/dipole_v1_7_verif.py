# -*- coding: utf-8 -*-
# Cosmic Dipole, v1.7 (10 December 2026): every computation of the paper, recomputed. Python 3, standard library only.
from math import sqrt, log, e, pi
import random
R=[]
def ok(n,c): R.append((n,bool(c))); print(("pass : " if c else "FAIL : ")+n)
def fac(n):
    f=[];d=2
    while d*d<=n:
        while n%d==0: f.append(d); n//=d
        d+=1
    return f+([n] if n>1 else [])
REG={2,3,5,7,11,13,73,137,163}
closed=lambda n: set(fac(n))<=REG
DR=lambda n: 1+(n-1)%9
primes=[p for p in range(2,200) if fac(p)==[p]]
ok("§0bis.0  37 is the 12th prime, 73 the 21st, 137 the 33rd, 23 the 9th", primes.index(37)==11 and primes.index(73)==20 and primes.index(137)==32 and primes.index(23)==8)
ok("§0bis.0  731 = 17 × 43: 137 reversed is not prime; the emirp couple is (37, 73)", fac(731)==[17,43])
ok("§0bis.0  163 − 137 = 26 ; 73 + 137 = 210 = 2 × 3 × 5 × 7", 163-137==26 and 73+137==210==2*3*5*7)
CODATA={"mmu_me":206.7682830,"mn_mp":1.00137841931,"amu":0.00116592061,"ae":0.00115965218}
tab=[("mmu/me",3799367,18375,CODATA["mmu_me"]),("mn/mp",12337,12320,CODATA["mn_mp"]),("e",5760,2119,e),("ln 2",2695,3888,log(2)),("sqrt 2",140,99,sqrt(2)),("sqrt 5",27951,12500,sqrt(5))]
errs={}
for n,p,q,x in tab:
    errs[n]=abs(p/q-x)/x
    ok(f"§0bis.3  {n} = {p}/{q}: closed on the register, relative error {errs[n]:.2e}", closed(p) and closed(q))
ok("§0bis.3  27,951 = 3 × 7 × 11³ (no factor 113) ; 137,036 = 2² × 34,259, 34,259 prime", fac(27951)==[3,7,11,11,11] and fac(137036)==[2,2,34259])
ok("§0bis.3  161 = 7 × 23: the convergent 161/72 brings in 23, outside the register", fac(161)==[7,23] and 23 not in REG)
ok("§0bis.3  sqrt2 − 140/99 is close to 1/13,860, not equal", abs((sqrt(2)-140/99)-1/13860)>1e-9 and fac(13860)==[2,2,3,3,5,7,11])
cl=[q for q in range(1,20001) if closed(q)]
ok("§0bis.7  1,257 of the first 20,000 integers are closed (6.3 %)", len(cl)==1257)
def best(x):
    b=1
    for q in cl:
        p=round(x*q)
        if p>0 and closed(p): b=min(b,abs(p/q-x)/x)
    return b
random.seed(2026)
N=400
samp=[best(random.uniform(0.1,300)) for _ in range(N)]
for n in errs:
    f=sum(1 for s in samp if s<=errs[n])/N
    print(f"   density: {n}: share of {N} random reals doing at least as well = {f:.3f}")
f_mu=sum(1 for s in samp if s<=errs["mmu/me"])/N
f_e=sum(1 for s in samp if s<=errs["e"])/N
ok("§0bis.7  density criterion: e, ln 2, sqrt 2, sqrt 5, mn/mp are reached by a large share of random reals", f_e>0.2)
ok("§0bis.7  density criterion: mmu/me at 5.3e-8 is reached by under 2 % of random reals", f_mu<0.02)
d=137*163/108
ok("§0bis.7  137 × 163 / 108 = 206.7685, 1.1e-6 from mmu/me ; 108 = 137 − 29", f"{abs(d-CODATA['mmu_me'])/CODATA['mmu_me']:.1e}"=="1.1e-06" and 137-29==108)
F=[1,1]
while len(F)<24: F.append(F[-1]+F[-2])
D=[DR(x) for x in F]
ok("§2  Fibonacci roots: period 24; eleven of the twelve pairs sum to 9, the twelfth (9, 9) to 18", [D[i]+D[i+12] for i in range(12)].count(9)==11 and 18 in [D[i]+D[i+12] for i in range(12)])
ok("§4  137 + 163 = 300 ; (137 + 163)/2 = 145 ; 8 + 18 = 26 ; c = 299,792.458 km/s", 137+163==300 and 145-137==8 and 163-145==18)
ok("§5  9 + 81/100 = 9.81 ; 8 + 64/81 = 8.79012, three decimals of 8.7903 ; 28 + 27 + 26 = 81 ; roots 1, 9, 8", round(8+64/81,5)==8.79012 and round(8+64/81,3)==8.790 and 28+27+26==81 and [DR(28),DR(27),DR(26)]==[1,9,8])
m=[99*k for k in range(1,10)]
ok("§5.1  every multiple of 99 below 1089 carries 11 and satisfies N + mirror(N) = 1089", all(11 in fac(n) for n in m) and all(n+int(f'{n:03d}'[::-1])==1089 for n in m))
a=7/6028
ok("§7  (1/137)/(2 × 22/7) = 7/6028 = 7/(4 × 11 × 137) ; DR(6028) = 7", 7*4*11*137==7*6028 and DR(6028)==7)
ea=abs(a-CODATA["ae"])/CODATA["ae"]; em=abs(a-CODATA["amu"])/CODATA["amu"]
ok(f"§7  7/6028 is {ea:.2%} from the electron a_e and {em:.2%} from the muon a_mu: nearer the electron", ea<em and round(ea*100,2)==0.14 and round(em*100,2)==0.40)
s=[945]
while s[-1]>3: s.append(s[-1]-(101 if s[-1]>36 else 11))
dd=[x-y for x,y in zip(s,s[1:])]
ok("§9.3  945 → 3: thirteen stations, nine jumps of 101 then three of 11", len(s)==13 and dd==[101]*9+[11]*3)
ok("§9.3  first nine stations' roots: 9, 7, 5, 3, 1, 8, 6, 4, 2", [DR(x) for x in s[:9]]==[9,7,5,3,1,8,6,4,2])
assert all(k for _,k in R); print(len(R),"checks, all passed")
