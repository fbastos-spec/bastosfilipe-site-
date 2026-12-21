# The Riemann Zeros Explained, v1.1 : independent recount (Python 3, numpy, mpmath)
import sys, math, cmath, numpy as np, mpmath as mp
mp.mp.dps = 25
ok=[]
def c(name,cond,info=""):
    ok.append((name,bool(cond))); print(("OK   " if cond else "FAUX ")+name+(" : "+str(info) if info!="" else "")); sys.stdout.flush()
part = sys.argv[1] if len(sys.argv)>1 else "all"

def closed_sum(weights, s, N):
    """direct integer sum of a closed sum (period P = len(weights)), read as the mean over the last period"""
    P=len(weights); N=(N//P)*P
    n=np.arange(1,N+1,dtype=np.float64); w=np.tile(np.array(weights,dtype=np.float64),N//P)
    return complex(np.cumsum(w*np.exp(-s*np.log(n)))[-P:].mean())

if part in ("all","A"):
    # Theorem 1, p=1, q=2 : w(n) = a(n) - 2 a(n/4) on multiples of 4 ; period 8
    a=lambda n: 1 if n%2 else -1
    w8=[a(n)-(2*a(n//4) if n%4==0 else 0) for n in range(1,9)]
    c("Th1 weights, period 8, sum to nothing over a period", sum(w8)==0, w8)
    L=lambda s:(1-mp.power(2,1-s))*(1-mp.power(2,1-2*s))*mp.zeta(s)
    for s in (complex(0.3,7.7),complex(0.5,20.0),complex(0.8,33.3)):
        d=closed_sum(w8,s,8*500000); f=complex(L(s))
        c(f"Th1 direct integer sum = (1-2^(1-s))(1-2^(1-2s)) zeta(s) at s={s}", abs(d-f)<2e-3, f"{abs(d-f):.1e}")
    step=2*math.pi/math.log(4)
    c("step of manufactured zeros on the line 1/2 = 4.5324", f"{step:.4f}"=="4.5324")
    big=[abs(closed_sum(w8,complex(0.5,k*step),8*500000)) for k in range(1,9)]
    gen=abs(closed_sum(w8,complex(0.5,2.2),8*500000))
    c("direct sum at the 8 first manufactured points is nothing (to the truncation)", max(big)<5e-3 and gen>0.1, f"max {max(big):.1e}, generic point {gen:.2f}")
    tab=[4.5323601,9.0647203,13.5970804,18.1294406,22.6618007,27.1941609,31.7265210,36.2588811]
    c("table: manufactured heights k x 4.5323601", all(abs(k*step-t)<6e-7 for k,t in zip(range(1,9),tab)))
    zz=[14.1347251,21.0220396,25.0108576,30.4248761,32.9350616,37.5861782]
    c("table: the six zeros of zeta below 38", all(abs(float(mp.im(mp.zetazero(k+1)))-z)<6e-8 for k,z in enumerate(zz)))
    m=min(abs(mp.zeta(mp.mpc(0.5,k*step))) for k in range(1,400))
    c("399 manufactured points up to 1808 : min |zeta| = 0.0040", f"{float(m):.4f}"=="0.0040" and 399*step<1809, f"{float(m):.5f}, top {399*step:.1f}")
    for b,v in ((2,"9.0647"),(3,"5.7192"),(6,"3.5067"),(35,"1.7672")):
        c(f"closure of {b}: own zeros on the line 1, step {v}", f"{2*math.pi/math.log(b):.4f}"==v)
    c("ln 2 / ln 3 = 0.6309", f"{math.log(2)/math.log(3):.4f}"=="0.6309")
    w6=[1,1,1,1,1,-5]
    for s in (complex(0.75,20.0),complex(0.6,50.3)):
        d=closed_sum(w6,s,6*400000); f=complex((1-mp.power(6,1-s))*mp.zeta(s))
        c(f"turn of 6 direct sum = (1-6^(1-s)) zeta(s) at s={s}", abs(d-f)<2e-3, f"{abs(d-f):.1e}")
    for t in (14.134725,20.0,33.3):
        s=mp.mpc(0.5,t); S6=(1-mp.power(6,1-s))*mp.zeta(s)
        lhs=mp.expj(mp.siegeltheta(t))*(1-mp.sqrt(6)*mp.expj(t*mp.log(6)))*S6
        rhs=(7-2*mp.sqrt(6)*mp.cos(t*mp.log(6)))*mp.siegelz(t)
        c(f"Z6(t) = (7 - 2 sqrt6 cos(t ln 6)) Z(t) at t={t}", abs(lhs-rhs)<mp.mpf(10)**-18 and abs(mp.im(lhs))<mp.mpf(10)**-18, mp.nstr(abs(lhs-rhs),3))
    c("prefactor between (sqrt6-1)^2 = 2.101 and (sqrt6+1)^2 = 11.899", f"{(6**.5-1)**2:.3f}"=="2.101" and f"{(6**.5+1)**2:.3f}"=="11.899")

if part in ("all","A"):
    # class closure: weight 1 on the places prime to 6, 2 returned on the multiples of 6 ; factor 1 - 2^-s - 3^-s - 6^-s
    P=lambda s: 1-mp.power(2,-s)-mp.power(3,-s)-mp.power(6,-s)
    w=[1,0,0,0,1,-2]
    d=closed_sum(w,complex(0.7,12.3),6*400000); f=complex(P(mp.mpc(0.7,12.3))*mp.zeta(mp.mpc(0.7,12.3)))
    c("class closure: direct sum = (1 - 2^-s - 3^-s - 6^-s) zeta(s)", abs(d-f)<2e-3, f"{abs(d-f):.1e}")
    roots=[mp.findroot(P,mp.mpc(a,b)) for a,b in ((0.157,7.048),(0.559,10.424),(0.926,17.597))]
    c("its own zeros scattered in the strip: 0.157 + 7.048 i ; 0.559 + 10.424 i ; 0.926 + 17.597 i",
      all(abs(r-mp.mpc(a,b))<6e-4 for r,(a,b) in zip(roots,((0.157,7.048),(0.559,10.424),(0.926,17.597)))), [mp.nstr(r,6) for r in roots])
    c("none of these three is a zero of zeta", all(abs(mp.zeta(r))>0.05 for r in roots))

if part in ("all","D"):
    T=float(mp.grampoint(10141))
    c("Gram point of index 10141 = 9999.177", f"{T:.3f}"=="9999.177", T)
    NT=int(mp.nzeros(T)); c("N(9999.177) = 10142", NT==10142, NT)
    def theta(t): return t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
    def Z(t):
        a=np.sqrt(t/(2*np.pi)); N=np.floor(a).astype(int); p=a-N; th=theta(t); z=np.zeros_like(t)
        for n in range(1,N.max()+1):
            m=N>=n; z[m]+=2*np.cos(th[m]-t[m]*math.log(n))/math.sqrt(n)
        den=np.cos(2*np.pi*p); den=np.where(np.abs(den)<1e-9,1e-9,den)
        return z+(-1.0)**(N-1)*a**-0.5*np.cos(2*np.pi*(p*p-p-1/16))/den
    lo=np.array([float(mp.siegelz(x)) for x in np.arange(1.0,200.0,0.02)])
    s1=int(np.sum(np.sign(lo[1:])!=np.sign(lo[:-1])))
    t=np.arange(200.0-0.02,T+1e-9,0.004); t[-1]=T; z=Z(t)
    idx=np.nonzero(np.sign(z[1:])!=np.sign(z[:-1]))[0]
    weak=[i for i in idx if min(abs(z[i]),abs(z[i+1]))<2e-3]   # crossings read too close to the axis: confirm exactly
    # a weak crossing is confirmed on a wider window with the exact Z: the exact signs at both ends must differ
    # exactly when the window holds an odd number of crossings
    iset=set(int(i) for i in idx); bad=0
    for i in weak:
        a,b=max(i-3,0),min(i+4,len(t)-1); k=sum(1 for j in range(a,b) if j in iset)
        differ = mp.sign(mp.siegelz(t[a]))!=mp.sign(mp.siegelz(t[b]))
        if differ!=(k%2==1): bad+=1
    s2=len(idx)-bad
    c("sign changes of Z from 0 to 9999.177 = 10142", s1+s2==10142, f"{s1} below 200 (exact Z), {s2} above ({len(weak)} weak crossings confirmed with the exact Z, {bad} refused)")
    for TT,nn in ((1420.0,1000),(float(mp.grampoint(5071)),5072)):
        k=int(mp.nzeros(TT)); sc=s1+int(np.sum(t[idx]<TT))
        c(f"up to {TT:.3f}: N(T) = {nn} and as many sign changes", k==nn and sc==nn, f"N={k}, changes={sc}")

if part in ("all","E"):
    M=2_000_000; sieve=np.ones(M+1,dtype=bool); sieve[:2]=False
    for i in range(2,int(M**.5)+1):
        if sieve[i]: sieve[i*i::i]=False
    pr=np.nonzero(sieve)[0]; ns=[];ws=[]
    for p in pr:
        q=int(p)
        while q<=M: ns.append(q); ws.append(math.log(p)/math.sqrt(q)); q*=int(p)
    ln=np.log(np.array(ns,dtype=np.float64)); ws=np.array(ws)
    # what the primes and powers ring, minus what the bare count of places 1..M would ring (no zeta function anywhere)
    tg=np.arange(10.0,52.0,0.01)
    cont=lambda x: ((M**(0.5-1j*x)-1)/(0.5-1j*x)).real
    F=np.array([-(np.dot(ws,np.cos(x*ln))-cont(x)) for x in tg])
    pk=[(F[i],tg[i]) for i in range(1,len(F)-1) if F[i]>F[i-1] and F[i]>F[i+1]]; pk.sort(reverse=True)
    top=sorted(round(float(x),2) for _,x in pk[:11]); print("     peaks:",top)
    want=[14.17,21.08,25.01,30.4,32.88,37.58,40.97,43.28,47.99,49.75]
    c("primes and their powers up to 2 000 000 ring at the heights of the piece", all(min(abs(x-w) for x in top)<0.11 for w in want))
    zs=[float(mp.im(mp.zetazero(k))) for k in range(1,11)]
    c("these heights are the ten first zeros of the strip, to a few hundredths", all(min(abs(x-zv) for x in top)<0.12 for zv in zs), [round(v,2) for v in zs])

if part in ("all","F"):
    g=np.array([float(mp.im(mp.zetazero(k))) for k in range(1,201)])
    def kind(x):
        f={};m=x;d=2
        while d*d<=m:
            while m%d==0: f[d]=f.get(d,0)+1; m//=d
            d+=1
        if m>1: f[m]=f.get(m,0)+1
        return len(f)
    val={x:-float(np.sum(np.cos(g*math.log(x)))) for x in range(2,64)}
    pw=[val[x] for x in val if kind(x)==1]; cr=[val[x] for x in val if kind(x)>1]
    c("200 zeros added: every prime and prime power up to 63 rings louder than every mix of two primes", min(pw)>max(cr), f"quietest power {min(pw):.1f}, loudest mix {max(cr):.1f}")
    c("delfines: 25 reads 19.5 and 49 reads 12.2 ; 35 and 55 do not ring", f"{val[25]:.1f}"=="19.5" and f"{val[49]:.1f}"=="12.2" and val[35]<1 and val[55]<1, (round(val[35],2),round(val[55],2)))

if part in ("all","G"):
    n0=8424432925592889329288197322308900672459420460792433; p=8936582237915716659950962253358945635793453256935559
    c("gcd(n^17+9, (n+1)^17+9) at the stated n = the stated 52-digit number", math.gcd(n0**17+9,(n0+1)**17+9)==p and len(str(p))==52)
    def mr(n):
        d=n-1;r=0
        while d%2==0: d//=2;r+=1
        for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53):
            x=pow(a,d,n)
            if x in (1,n-1): continue
            for _ in range(r-1):
                x=x*x%n
                if x==n-1: break
            else: return False
        return True
    c("that number is prime (Miller-Rabin, 16 bases)", mr(p))
    def pmod(a,b):   # polynomial remainder mod p, coefficient lists high->low
        a=a[:]; inv=pow(b[0],-1,p)
        while len(a)>=len(b):
            f=a[0]*inv%p
            for i in range(len(b)): a[i]=(a[i]-f*b[i])%p
            a.pop(0)
        while a and a[0]==0: a.pop(0)
        return a
    A=[1]+[0]*16+[9]; B=[math.comb(17,k)%p for k in range(17,-1,-1)]; B[-1]=(B[-1]+9)%p; B=B[::-1] if False else [math.comb(17,17-i)%p for i in range(18)]; B[-1]=(1+9)%p
    while B: A,B=B,pmod(A,B)
    root=(-A[1]*pow(A[0],-1,p))%p if len(A)==2 else None
    c("mod that prime the two polynomials share exactly one root, and it is the stated n : no break before it", root==n0)
    try:
        import sympy as sp; x=sp.symbols('x'); R=sp.resultant(x**17+9,(x+1)**17+9,x); c("the resultant of the two polynomials is that prime", abs(int(R))==p)
    except ImportError: print("     (sympy absent: resultant not recomputed)")

if part in ("all","H"):
    r1=mp.zetazero(1); r2=mp.zetazero(2)
    def F(s,a,b,cc,d):
        x=2**(-s); y=3**(-s); return a*(1-x)*(1-y)+b*x*(1-y)+cc*y*(1-x)+d*x*y
    a,b,cc,d=-0.29940,-0.00304,-0.39512,1
    c("real weights on the four families: the turn is closed (2a+2b+c+d = 0)", abs(2*a+2*b+cc+d)<1e-12)
    c("their factor is worth 0.00002 at the first zero of zeta", abs(F(r1,a,b,cc,d))<5e-5, mp.nstr(abs(F(r1,a,b,cc,d)),3))
    c("the same weights miss the second zero: 0.24", f"{float(abs(F(r2,a,b,cc,d))):.2f}"=="0.24")
    z=complex(r1); x=2**(-z); y=3**(-z); best=9.0; bw=None
    A=(1-x)*(1-y); B=x*(1-y); C=y*(1-x); D=x*y
    for i in range(-40,41):
        for j in range(-40,41):
            for k in range(-40,41):
                if i==j==k==0: continue
                l=-(2*i+2*j+k); v=abs(i*A+j*B+k*C+l*D)/max(abs(i),abs(j),abs(k),abs(l))
                if v<best: best=v; bw=(i,j,k,l)
    c("integer weights up to 40: the closest closure stays at 0.0013 from the first zero", f"{best:.4f}"=="0.0013", bw)
    s0=mp.log(2)/mp.log(3)+1j; f0=(1-2*2**(-s0))*(1-2*3**(-s0))
    c("on the line 0.6309 the factor vanishes at points, not everywhere: -0.73 + 0.46i at height 1", f"{float(f0.real):.2f}"=="-0.73" and f"{float(f0.imag):.2f}"=="0.46")

if part in ("all","H"):
    w=[1,-1,-1,1,0,0]; n=np.arange(1,600001,dtype=float); S=float(np.sum(np.tile(w,100000)*np.sqrt(n)))
    c("below zero, at one half: weights 1,-1,-1,1,0,0 summed turn by turn give -0.2153, the lone term is 774", f"{S:.4f}"=="-0.2153" and int(600001**0.5)==774, round(S,5))

bad=[n for n,v in ok if not v]; print(len(ok),"checks;",len(ok)-len(bad),"conforming; FAUX:",bad)
