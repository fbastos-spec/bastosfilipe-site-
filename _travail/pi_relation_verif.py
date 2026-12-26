from fractions import Fraction as F
from mpmath import mp, mpf, pi, sin, tan, sqrt
mp.dps=40
ok=0
def c(name,cond):
    global ok
    assert cond,name; ok+=1; print('OK',name)
# 1. regle
c("9/9 = 10/10 = 1", F(9,9)==F(10,10)==1)
c("1/3 ne tombe pas juste en dixiemes (3 ne divise aucune puissance de 10)", all((10**k)%3 for k in range(1,40)))
c("1/7 ne tombe pas juste en dixiemes", all((10**k)%7 for k in range(1,40)))
c("22/7 = 3 + 1/7", F(22,7)==3+F(1,7))
c("periode de 1/7 en dixiemes : 142857, six chiffres", str(F(10**6,7)//1)=="142857")
# 2. briques
c("3 - 2 = 1 et 2^2 - 3 = 1", 3-2==1 and 2**2-3==1)
c("2 x 3 - (2 + 3) = 1", 2*3-(2+3)==1)
# 3. hexagone et carre
c("hexagone inscrit, diametre 1 : tour 3", abs(6*sin(pi/6)-3)<mpf(10)**-30)
c("carre circonscrit, diametre 1 : tour 4", abs(4*tan(pi/4)-4)<mpf(10)**-30)
c("carre inscrit, diametre 1 : tour 2 racine 2", abs(4*sin(pi/4)-2*sqrt(2))<mpf(10)**-30)
# 4. marche d'Archimede
prev=None; rows=[]
for k in range(8):
    n=6*2**k; e=pi-n*sin(pi/n); rows.append((n,e, prev/e if prev else None)); prev=e
for n,e,r in rows: print(n, mp.nstr(e,6), mp.nstr(r,7) if r else '')
c("rapport des ecarts tend vers 4", abs(rows[-1][2]-4)<mpf('0.0001'))
c("96 = 3 x 2^5", 96==3*2**5)
c("22/7 - 223/71 = 1/497", F(22,7)-F(223,71)==F(1,497))
# 5. premier pas
c("ecart au pas du 6 : 0,14159 (arrondi 0,1416)", abs((pi-3)-mpf('0.14159265'))<mpf(10)**-8)
# geste d'Euclide sur le ruban
x=+pi; terms=[]
for _ in range(5):
    a=int(x); terms.append(a); x=1/(x-a)
c("geste d'Euclide sur le ruban : 3, 7, 15, 1, 292", terms==[3,7,15,1,292])
c("7 = 6 + 1 ; 15 = 3 x 5 ; 292 = 4 x 73", 7==6+1 and 15==3*5 and 292==4*73)
# 6. depliage sur 35
D=F(99,70)  # diagonale sur la regle de 70
c("99/70 au carre : 9801/4900, a 1/4900 de 2", D*D-2==F(1,4900))
diag2=2*D; cercle=F(22,7); cotes=F(4); croix=F(2)
c("carre inscrit deplie = 4 x 99/140 = 99/35", 4*(D/2)==diag2==F(99,35))
c("croix du carre inscrit = 2 diametres = 70/35", croix==F(70,35))
c("carre inscrit / croix = 99/70", diag2/croix==D)
c("140/70 = 2", cotes/croix==2)
c("140/110 = 14/11 et 10/9 x 14/11 = 140/99", cotes/cercle==F(14,11) and F(10,9)*F(14,11)==F(140,99))
c("cercle = 110/35", cercle==F(110,35))
c("quatre cotes = 140/35", cotes==F(140,35))
c("cercle - diagonales = 11/35", cercle-diag2==F(11,35))
c("cotes - cercle = 30/35", cotes-cercle==F(30,35))
c("cercle / diagonales = 110/99 = 10/9", cercle/diag2==F(10,9))
c("cotes / diagonales = 140/99 = 2 / (99/70)", cotes/diag2==F(140,99)==2/D)
c("(cercle/diag)(cotes/cercle) = cotes/diag", (cercle/diag2)*(cotes/cercle)==cotes/diag2)
c("99 = 9x11, 110 = 10x11, 11 = 1x11", 99==9*11 and 110==10*11)
c("cercle = 10/9 x 2 x 99/70 donne la forme 20/9 x racine", F(10,9)*2==F(20,9))
# 7. coins
arc=cercle/4; corde=D/2
c("quart d'arc = 110/140", arc==F(110,140))
c("corde (cote du carre inscrit) = 99/140", corde==F(99,140))
c("chaque coin : 11/140 ; quatre coins : 11/35", arc-corde==F(11,140) and 4*(arc-corde)==F(11,35))
c("140 = 4 x 35", 140==4*35)
# 8. 35 et 36
c("35 = 5 x 7, 36 = 6 x 6 = 35 + 1", 35==5*7 and 36==6*6==35+1)
c("11/36 < 11/35", F(11,36)<F(11,35))
c("11/36 = 110/360", F(11,36)==F(110,360))
print(ok,'controles conformes')
