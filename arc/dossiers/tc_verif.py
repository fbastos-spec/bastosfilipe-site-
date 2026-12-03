# Toutes choses égales par ailleurs v0.4 : vérification (R10). Bibliothèque standard seulement.
import sys, math, cmath
src=open(sys.argv[1],encoding='utf-8').read()
corps=src.split('## Annexe C')[0]
ok=True
def c(l,v):
    global ok; print(('[OK] ' if v else '[ECHEC] ')+l); ok=ok and bool(v)
c("aucun tiret cadratin", '—' not in src)
for ph in ["chaque paire est un diamètre","écrit 9 = 0","accepté par personne","refaire le chemin à la main","Fisher ferait","Boyle, Mill et Fisher"]:
    c("retiré du corps : "+ph, ph not in corps)
c("24m : identite algebrique (6m+1)^2-(6m-1)^2 = 24m (coefficients)", (36-36, 12+12, 1-1)==(0,24,0))
c("24m recompte de 1 a 100 000, rang rendu", all((6*m+1)**2-(6*m-1)**2==24*m for m in range(1,100001)))
c("bords jamais egaux, ecart 2", all((6*m+1)-(6*m-1)==2 for m in range(1,1000)))
c("quatre paires ferment a 9, centre 4,5 vide", all(a+(9-a)==9 for a in range(1,9)) and all(2*a!=9 for a in range(1,10)))
P={k:cmath.exp(2j*math.pi*k/9) for k in range(1,10)}
c("sur neuf positions, aucune paire n'est un diametre", all(abs(P[a]+P[9-a])>1e-9 for a in (1,2,3,4)))
c("les quatre cordes sont paralleles (perpendiculaires a l'axe du 9)", all(abs((P[a]-P[9-a]).real)<1e-12 for a in (1,2,3,4)))
c("10 = 9x1+1, 11 = 9x1+2", 10==9+1 and 11==9+2)
c("demi-tour sous 22/7 : 11 ; avec pi : 10,9956", 22/7*7/2==11 and round(math.pi*7/2,4)==10.9956)
phi=lambda x:0.5*(1+math.erf(x/math.sqrt(2)))
c("Fisher : 1,96 sigma -> 0,0500 ; 2 sigma -> 0,0455", round(2*(1-phi(1.96)),4)==0.05 and round(2*(1-phi(2)),4)==0.0455)
c("dates : 1620-1588 = 32 ; 1801-1620 = 181 ; 2026-1739 = 287", (1620-1588,1801-1620,2026-1739)==(32,181,287))
c("2015 : 36, 39, 47 % tous sous la moitie", all(x<50 for x in (36,39,47)))
n=766788; parts=(4506,631740,130542)
c("graphe de 9.2 : 4 506 + 631 740 + 130 542 = 766 788 ; 0,6 / 82,4 / 17,0 %", sum(parts)==n and [round(100*p/n,1) for p in parts]==[0.6,82.4,17.0])
print("VERDICT :", "TOUTES LES VERIFICATIONS PASSENT" if ok else "AU MOINS UN ECHEC")
