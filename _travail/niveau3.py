# Le troisième niveau des instances sans adresse (6 joueurs).
# Personne n'est fixé au tiers, aucun groupe n'a un total non entier,
# et pourtant aucune adresse : on vérifie que les comptes à la clôture 1
# ont des réponses en nombres entiers, et que chacune compte un joueur sous rien.
import sys
from itertools import combinations, product
from fractions import Fraction
def reduce(B,row):
    r=[Fraction(v) for v in row]
    for p,b in B:
        if r[p]!=0:
            f=r[p]/b[p]; r=[x-f*y for x,y in zip(r,b)]
    return r
def addQ(B,row):
    r=reduce(B,row)
    for i,v in enumerate(r):
        if v!=0: return B+[(i,r)]
    return B
def dans(B,row): return all(v==0 for v in reduce(B,row))
n=6
T=list(combinations(range(n),3)); V=list(product((0,1),repeat=n)); full=(1<<len(V))-1
mask=[sum(1<<k for k,v in enumerate(V) if v[a]+v[b]+v[c]==1) for a,b,c in T]
groupes=[u for u in V if sum(u) and sum(u)%3]
niv3=[]
def rec(i,sol,bq,ch):
    if i==len(T):
        if sol==0 and len(bq)<n \
           and not any(dans(bq,[1 if j==k else 0 for j in range(n)]) for k in range(n)) \
           and not any(dans(bq,list(u)) for u in groupes):
            niv3.append(tuple(ch))
        return
    rec(i+1,sol,bq,ch); a,b,c=T[i]; ch.append(T[i])
    rec(i+1,sol&mask[i],addQ(bq,[1 if j in(a,b,c) else 0 for j in range(n)]),ch); ch.pop()
rec(0,full,[],[])
R=range(-3,4)
ok=0
for inst in niv3:
    entieres=[x for x in product(R,repeat=n) if all(x[a]+x[b]+x[c]==1 for a,b,c in inst)]
    if entieres and all(min(x)<0 for x in entieres): ok+=1
print("troisième niveau :",len(niv3),"instances ; réponses entières à la clôture 1, toutes avec un joueur sous rien :",ok)
