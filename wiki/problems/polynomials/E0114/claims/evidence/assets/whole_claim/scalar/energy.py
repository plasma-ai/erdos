"""Check the line comparisons in Sections 9-11 using independent parameter choices."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, isqrt

if not __debug__:
    raise RuntimeError("Assertions are required")

D = 10**40
C = Q(913,1000)
nu = Q(1000,433)
pl, ph = Q("3.14159265358"), Q("3.14159265360")  # Checked in bounds.py


def lower(x):
    return Q(x*D//1,D)


def upper(x):
    return -lower(-x)


def lowroot(x):
    return Q(isqrt(x*D**2//1),D)


def highroot(x):
    return lowroot(x)+Q(1,D)


def row(m,l,h,prev):
    # Normalize the energy bound to one. Mark a largest root.
    tset = [Q(i,4) for i in range(4*(m-1))]
    A = min((1-m*t*l/((m-1)*(1+t)))/(1-t/(m-1)) for t in tset)
    prefix = [Q(0)]
    for i in range(1,m):
        b = min(i*h,nu-l)
        if i<m-1:
            b = min(b,1+Q(2*i,m-i-1)-l)
        if m >= 5:
            b = min(b,1+i*(nu+1)/(m-1)-l)
        prefix.append(b)
    j, slopes = 0, []
    while j < m-1:
        s,k = max(((prefix[k]-prefix[j])/(k-j),k) for k in range(j+1,m))
        slopes.extend([s]*(k-j))
        j = k
    assert all(sum(slopes[:i])>=prefix[i] for i in range(1,m))
    assert min(slopes) >= 0
    powers = [0,0]+[sum(x**j for x in slopes) for j in range(2,m+1)]
    maj, exp, e = [Q(1),Q(0)], [Q(1),Q(0)], [Q(1),Q(0)]
    u = min(h,(nu-l)/(m-1),(nu*A+h)/(m-1))
    for j in range(2,m+1):
        maj.append((j-1)*h**j/factorial(j))
        exp.append(sum(powers[t]*exp[j-t] for t in range(2,j+1))/j)
        b = sum(maj[t]*exp[j-t] for t in range(j+1))
        b = min(b,comb(m,j)*min(h,nu/m)**j,comb(m-1,j)*u**j+h*comb(m-1,j-1)*u**(j-1))
        shift = prev[j]*A**j if j<m else Q(0)
        for i in range(j):
            f = abs(comb(m-1-i,j-i)-(m-1)*comb(m-1-i,j-i-1))
            shift += f*prev[i]*A**i*(h/(m-1))**(j-i)
        e.append(upper(min(b,shift)))
    return e


@lru_cache(None)
def rows(m,N):
    if m == 2:
        return [(Q(1),Q(1),[Q(1),Q(0),Q(1)])]
    prev = list(map(max,zip(*(v for _,_,v in rows(m-1,N)))))
    return [(Q(j,N),Q(j+1,N),row(m,Q(j,N),Q(j+1,N),prev)) for j in range(N)]


@lru_cache(None)
def trig(k):
    # v = pi/(2k). Bound v/sin v by alternating series.
    y = pl/(2*k)
    x = ph/(2*k)
    hi = sum((-y*y)**j/factorial(2*j+1) for j in range(9))
    lo = sum((-x*x)**j/factorial(2*j+1) for j in range(8))
    cos = sum((-x*x)**j/factorial(2*j) for j in range(8))
    return lower(1/hi),upper(1/lo),upper(1-cos/hi)


def choose(test):
    # Only the successful endpoint is used. No assumption of optimality.
    a,b = 0,8*2**26
    assert test(Q(8))
    while b-a>1:
        m = (a+b)//2
        if test(Q(m,2**26)):
            b=m
        else:
            a=m
    return Q(b,2**26)


def peeled(n):
    L = Q(49,60)
    B = {}
    for sweep in range(4):
        for m in range(2,n-1):
            k = n-m
            e = list(map(max,zip(*(v for _,_,v in rows(m,24)))))
            _,be,co = trig(k)
            E = upper(4*m*(be-1+4*co*Q(95,117)**n/(2*n-1)))
            ids = range(2,m+1)
            w = {j: Q(comb(n,j),comb(m,j)) for j in ids}
            def good(r):
                if r*(2*C-E) >= L:
                    return True
                y = (L/r+E)/(2*C)
                return sum(min(e[j]*y**j,B[n-j]/(w[j]*r**j))
                           if n-j in B else e[j]*y**j for j in ids)<1
            r = choose(good)
            for j in ids:
                b = upper(w[j]*e[j]*((L+E*r)/(2*C))**j)
                B[n-j] = min(B.get(n-j,b),b)
    return B


def terminal(n,B,u,r):
    # For -B coefficients, compute the moments from the logarithmic
    # derivative of the reversed monic derivative polynomial.
    m = n-1
    def moments(d):
        p = [m]
        for l in range(1,2*m+1):
            p.append(sum(d[j]*(l if j==l else p[l-j]) for j in range(1,min(m,l)+1)))
        return p
    b = {**B,1:u,n-1:Q(0)}
    d = [0]+[(n-j)*b[n-j]/n for j in range(1,n)]
    p = moments(d)
    h = [(1-Q(i,n))*b[i] for i in range(1,m)]
    s = sum(x*p[i] for i,x in enumerate(h,1))
    V = sum(x*y*p[i+j] for i,x in enumerate(h,1) for j,y in enumerate(h,1))-s*s/m
    assert V < 2, (n,"variance",upper(V))
    if r is None:
        return
    t = choose(lambda t: t**m >= u/n)-Q(1,2**26)
    assert 0<t and t**m < u/n
    A = {i:upper(b[i]*t**(i-n)) for i in range(2,m)}
    d = [0,Q(0)]+[(n-j)*A[n-j]/n for j in range(2,m)]+[Q(1)]
    assert sum(v/r**i for i,v in enumerate(d)) < 1, (n,upper(sum(v/r**i for i,v in enumerate(d))))
    p = moments(d)
    norm = highroot(sum(v*v for v in d[1:m]))
    error = sum((1-Q(i,n))*A[i]*(p[i-1]+p[i+1]+norm*(1+(r+1)**2*r**(i-1)/4))
                for i in A)
    assert error < m*(m-p[2]), (n,"linear",upper(error))
    return upper(V/2),upper(error/(m*(m-p[2])))


cutoffs = [28,27,25,23,20,17,15,13,11,9,8,7,6]
radii = [1373,1323,1285,1249,1219,1195,1171,1153,1137,1127,1113,1103,1095]
for n in range(15,28):
    print(n,terminal(n,peeled(n),Q(cutoffs[n-15],60),Q(radii[n-15],1000)),flush=True)


def contour(n,m,l,h,e):
    # Select T by a coarse numerical scan. Only the rational check
    # below can contribute a bound. Every T must satisfy the hypotheses.
    k = n-m
    bl,bh,cot = trig(k)
    sigma = min(Q(1),nu/(m*l)) if l else Q(1)
    co = [e[j]/l**j for j in range(m+1)] if l else None
    w = highroot((1+sigma)**m)
    if co:
        w = min(w,sum(co))

    def estimate(T,numeric):
        eta = 1/(T*T)
        sg = float(sigma) if numeric else sigma
        z = (1-eta**2)**(m/2) if numeric else lowroot((1-eta**2)**m)
        a = min(1/(1-eta**2),1+sg*eta**2/(1-eta))
        if co:
            terms = [(float(co[j]) if numeric else co[j])*eta**j for j in range(2,m+1)]
            z = max(z,1-sum(terms))
            a = min(a,1+sum(j*t for j,t in enumerate(terms,2))/(m*z))
        rho = (2*a)**k*(float(w) if numeric else w)/(T**(2*n)*z)
        if numeric:
            return T*(float(bh)-1+(a/2)**0.5*float(cot)*rho/(2*n-1)) if rho<0.999 else 100
        assert 0<rho<1 and z>0 and T>1
        return upper(2*m*T*(bh-1+highroot(a/2)*cot*rho/(2*n-1)))

    j = min(range(105,191),key=lambda j: estimate(j/100,True))
    E = estimate(Q(j,100),False)
    return 2*C*bl-E*h


def conditional(n,L):
    B = {}
    for m in range(2,n-1):
        ids = range(2,m+1)
        ratio = {j:Q(comb(n,j),comb(m,j)) for j in ids}
        val = {j:Q(0) for j in ids}
        for l,h,e in rows(m,128):
            slope = contour(n,m,l,h,e)
            s = upper(L/slope) if slope>0 else None
            if l:
                def test(y):
                    return sum((min(e[j], B[n-j]/(ratio[j]*y**j))
                                if n-j in B else e[j])/l**j for j in ids)<1
                if test(s if s else Q(8)):
                    s = choose(test)
            assert s is not None and (s*slope >= L or (l and test(s)))
            for j in ids:
                val[j] = max(val[j],upper(e[j]*s**j*ratio[j]))
        for j in ids:
            B[n-j] = min(B.get(n-j,val[j]),val[j])
    return B


@lru_cache(None)
def sine(lo,hi):
    # Distance in turns of pi to the nearer zero, then degree eleven.
    if lo//1 != hi//1:
        return Q(0)
    t = min(lo%1,1-hi%1)*pl
    return sum((-1)**i*t**(2*i+1)/factorial(2*i+1) for i in range(6))


def strips(n,B,u,L):
    m,phases,angles,hden = n-1,10,720,1000
    P = 10**10
    def ceil(x):
        return -(-x*P//1)
    b = [Q(0)]+[(j+1)*B[j+1]/n for j in range(1,m-1)]+[Q(0),Q(1)]
    V,W,Z = [],[],[]
    for i in range(hden//2+1):
        H = Q(i,hden)
        V.append(ceil(sum(v*H**j for j,v in enumerate(b))))
        W.append(ceil(sum(j*v*H**(j-1) for j,v in enumerate(b) if j)))
        Z.append(ceil(sum(j*(j-1)*v*H**(j-2) for j,v in enumerate(b) if j>=2)))
    B2 = ceil(b[m-2])
    counts = []
    for a in range(phases):
        total = 0
        for j in range(angles):
            l,h = Q(j,angles),Q(j+1,angles)
            X = sine(n*l,n*h)*P//1
            Y = sine(l+Q(a,2*n*phases),h+Q(a+1,2*n*phases))*P*u//n
            def ok(i):
                d = Y-V[i]
                if X<=0 or d<=0:
                    return False
                R = W[i]**2+d*Z[i]
                T = m*i*i*(m*P**2-X**2)+2*B2*X*hden**2
                return (m*m*X**2*d**2*hden**2 > T*R or
                        m**m*X**2*d**(2*m-2) > R**m)
            start,end = 0,hden//2+1
            while start+1<end:
                i = (start+end)//2
                if ok(i):
                    start = i
                else:
                    end = i
            assert start==0 or ok(start)
            total += start
        counts.append(total)
    assert min(counts)*2*pl > L*angles*hden
    print("strip sums",n,counts,flush=True)


for n in range(8,15):
    if n <= 9:
        L = Q(39,50) if n==8 else Q(41,50)
        B = conditional(n,L)
        u = Q(13,25) if n==8 else Q(12,25)
        print(n, [upper(B[j])*1000000//1 for j in sorted(B)],flush=True)
        terminal(n,B,u,None)
        strips(n,B,u,L)
    else:
        u = Q([66,58,52,45,39][n-10],100)
        r = Q([1445,1385,1340,1290,1260][n-10],1000)
        print(n,terminal(n,conditional(n,Q(7,8)),u,r),flush=True)
