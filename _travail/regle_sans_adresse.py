# La règle des instances sans adresse.
# Le tiers pour chacun passe toujours tous les comptes. Donc si les comptes fixent le total d'un groupe de joueurs,
# ils le fixent à (taille du groupe) / 3. Si cette taille n'est pas un nombre entier de fois 3, le total fixé
# n'est pas un nombre entier de joueurs : aucune adresse n'est possible.
#   niveau 1 : un joueur seul est fixé (au tiers) ;
#   niveau 2 : un groupe de joueurs a son total fixé à un nombre non entier ;
#   sinon : aucune des deux, on regarde à la main.
import sys
from itertools import combinations, product
from fractions import Fraction
from collections import Counter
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
def run(n):
    T=list(combinations(range(n),3)); V=list(product((0,1),repeat=n)); full=(1<<len(V))-1
    mask=[sum(1<<k for k,v in enumerate(V) if v[a]+v[b]+v[c]==1) for a,b,c in T]
    groupes=[u for u in V if sum(u) and sum(u)!=3*(sum(u)//3)]
    C=Counter(); reste=[]
    def rec(i,sol,bq,ch):
        if i==len(T):
            if sol==0:
                C["sans adresse"]+=1
                if len(bq)==n: C["le tiers seul (tous fixés)"]+=1; return
                if any(dans(bq,[1 if j==k else 0 for j in range(n)]) for k in range(n)): C["un joueur fixé au tiers"]+=1; return
                if any(dans(bq,list(u)) for u in groupes): C["un groupe au total non entier"]+=1; return
                C["ni l'un ni l'autre"]+=1
                if len(reste)<6: reste.append(tuple(ch))
            else:
                C["avec adresse"]+=1
                if any(dans(bq,list(u)) for u in groupes): C["avec adresse MAIS groupe au total non entier"]+=1
            return
        rec(i+1,sol,bq,ch); a,b,c=T[i]; ch.append(T[i])
        rec(i+1,sol&mask[i],addQ(bq,[1 if j in(a,b,c) else 0 for j in range(n)]),ch); ch.pop()
    rec(0,full,[],[])
    print("n =",n,dict(C)); 
    for r in reste: print("    à regarder :",r)
    sys.stdout.flush()
for n in (4,5,6): run(n)
