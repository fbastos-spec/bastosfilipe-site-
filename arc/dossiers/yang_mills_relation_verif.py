import numpy as np, math
ok=0
def V(m,c):
    global ok; assert c,m; ok+=1; print("OK",m)
T=lambda n:n*(n+1)//2
V("Nicomaque : T(n)^2 - T(n-1)^2 = n^3, n<=10^4",all(T(n)**2-T(n-1)**2==n**3 for n in range(1,10001)))
V("1 -> 9 : le pas est 8 = 2^3 = 3^2 - 1",T(2)**2-T(1)**2==8==3**2-1)
# puissances consecutives (Catalan / Mihailescu 2002), controle borne
P=set()
for b in range(2,40):
    for e in range(2,60):
        v=b**e
        if v<10**12: P.add(v)
cons=sorted(x for x in P if x+1 in P)
V("puissances consecutives sous 10^12 : seulement 8 et 9",cons==[8])
V("n^2-1 cube parfait seulement pour n=3 (n<=10^6)",[n for n in range(2,10**6+1) if round((n*n-1)**(1/3))**3==n*n-1]==[3])
# adresses : n = 9*tours + adresse, adresse dans 1..9
adr=lambda n:9 if n%9==0 else n%9
V("adresses : 9->9, 27->9, 64->1 (7 tours), 8->8",(adr(9),adr(27),adr(64),64//9)==(9,9,1,7))
V("8^k alterne 8,1",[adr(8**k) for k in range(1,9)]==[8,1]*4)
# singulets de SU(3) par integration de Weyl sur le tore
N=400
a=np.linspace(0,2*np.pi,N,endpoint=False)
A,B=np.meshgrid(a,a)
z1,z2=np.exp(1j*A),np.exp(1j*B); z3=1/(z1*z2)
chi3=z1+z2+z3; chi3b=np.conj(chi3); chi8=abs(chi3)**2-1
vdm=abs((z1-z2)*(z1-z3)*(z2-z3))**2
def sing(ch): return float(np.real(np.mean(ch*vdm))/6)
s=[round(sing(c),6) for c in (chi8,chi8**2,chi8**3,chi3*chi3b,chi3**3)]
print(s)
V("singulets : 8:0, 8x8:1, 8x8x8:2, 3x3b:1, 3x3x3:1",s==[0,1,2,1,1])
V("dimensions : 64=1+8+8+10+10+27 ; 27=1+8+8+10 ; 9=8+1",64==1+8+8+10+10+27 and 27==1+8+8+10 and 9==8+1)
V("le 1 : 2 x 1/2 = 3 x 1/3 = 1",2*0.5==1 and abs(3*(1/3)-1)<1e-15)
print(ok,"controles")
from fractions import Fraction as F
V2=lambda m,c:(print("OK",m) if c else (_ for _ in ()).throw(AssertionError(m)))
V2("aucune position sur le centre : |x - 9/2| >= 1/2 pour tout entier x (|x|<=10^5)",min(abs(F(x)-F(9,2)) for x in range(-0,10**5))==F(1,2))
V2("distances des quatre paires au centre : 1/2, 3/2, 5/2, 7/2",[F(9,2)-x for x in (4,3,2,1)]==[F(1,2),F(3,2),F(5,2),F(7,2)])
V2("deux demis obliges font le 1",F(1,2)+F(1,2)==1)
