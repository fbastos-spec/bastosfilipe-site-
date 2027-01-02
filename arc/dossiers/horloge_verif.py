# Controles de L'horloge compte, le temps passe v0.1
c=299792458.0;nu=429228004229873;g=9.797248;h=452.596;R=6.371e6
def A(n,t): assert t,'ECHEC '+n
r=g*h/c**2
A('rapport',abs(r-4.9337e-14)<1e-18); A('21,18',abs(r*nu-21.18)<0.005)
A('ns/jour',abs(r*86400e9-4.26)<0.005); A('ans',abs(1/r/31557600-642000)<500)
A('c2/g',abs(c*c/g-9.17e15)<0.01e15)
A('3 K',abs(4*3/300*2.28-0.09)<0.005); A('deux cents',21.18/(4*3/300*2.28)>200)
A('pendule',abs(450/R*86400-6.1)<0.05)
A('Rainier',abs(9.8*1340/c**2*42*3600e9-22)<0.5)
A('NTS2',abs(442.5e-12*86400e6-38.2)<0.05)
A('mm',abs(9.8e-3/c**2-1.1e-19)<2e-21); A('33cm',abs(9.8*.33/c**2-3.6e-17)<1e-18); A('PR',abs(9.8*22.5/c**2-2.5e-15)<1e-16)
A('quartz',2**15==32768)
print('controles passes')
A('GPS boucle',abs(2**15*2**-43/4.465e-10-8.3)<0.1); print('GPS ok')
