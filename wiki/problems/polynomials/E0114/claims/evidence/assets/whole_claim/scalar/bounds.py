"""Scalar inequalities. No imports from the supplement."""
from fractions import Fraction as Q
from math import factorial, isqrt, prod

if not __debug__:
    raise RuntimeError("These checks require assertions")

D = 10**12


def lower(a):
    return Q(a * D // 1, D)


def upper(a):
    return -lower(-a)


def root(a, n=2):
    """Lower endpoint, with error strictly less than 1/D."""
    b = a * D**n // 1
    if n == 2:
        return Q(isqrt(b), D)
    h = 1 << ((b.bit_length() + n - 1) // n)
    while True:
        k = ((n - 1) * h + b // h**(n-1)) // n
        if k >= h:
            assert h**n <= b < (h+1)**n
            return Q(h, D)
        h = k


def up(a, n=2):
    return root(a, n) + Q(1, D)


def beta(x, y=Q(1,2)):
    # Euler product, with integral bounds on the log of the denominator tail.
    N = 1024
    assert 0 < x <= 2 and 0 < y <= 2
    p = (x+y)/(x*y) / prod(1+x*y/(i*(i+x+y)) for i in range(1,N+1))
    # a/(1+a) <= log(1+a) <= a. The lower fraction is xy/((i+x)(i+y)).
    return lower(p*(1-x*y/N)), upper(p/(1+x*y/(N+3)))


def atan(q, terms):
    return sum(Q((-1)**i, q**(2*i+1)*(2*i+1)) for i in range(terms))


pl, ph = Q("3.14159265358"), Q("3.14159265360")
assert pl < 16*atan(5,10)-4*atan(239,5) < 16*atan(5,11)-4*atan(239,4) < ph

# Dahlke Lemma 5.1, bounding sec(3pi/8) + tan(3pi/8) from above.
a = up(2)-1
assert (1+a*a)**3 < Q("1.573")**3*(root(2)-1)
assert up(4+2*up(2))+1+up(2) < sum(Q("1.615")**i/factorial(i) for i in range(11))
assert 3*ph/8 < Q("1.179")
assert Q("1.573")**3*Q("1.179")*Q("1.615")**2 < Q("2.29")**3
assert ph/(2*root(2)) < Q(10,9) and 3*Q("2.29")+Q(10,9) < 8

# Sections 4 to 6
C = Q(913,1000)
assert beta(Q(3,4))[0]**2 > 2*ph*C
W, u, r = Q(46,5), Q(33,256), Q(19,20)
assert 33*W**2/(446*(223-W)) < Q(1,32)
e0 = ph/2 * (ph/12/(1-ph**2/(24*1024))+ph/511)
assert e0 < Q(423,1000)
t = Q(221,2)
assert 2*t/(1+t+up(t)) > Q(181,100)
d = Q(4,5)/(Q(181,100)-e0)
S = Q(229,100)
assert d < Q(577,1000) and 2*(Q(4,5)+e0*d)/C < S
assert S/(r*(1-u)-Q(577,1000)) < W
assert S/((1-u)*Q(23,48)) < 6 and Q(11,4)**6 < 500
assert sum(Q(1,factorial(i)) for i in range(6)) + Q(7,6*720) < Q(11,4)
assert 1-Q(3,4)/pl > Q(19,25)
assert S*6 < Q(55,4) and (2*S+Q(4,5))/(pl*Q(15,256)) < Q(59,2)
assert (1-u)*Q(19,25)-u-(Q(55,4)+1+Q(59,2))/256 > Q(9,25)
assert 20**25 * Q(20,29)**2304 * Q(5,2)**825 < 1
assert Q(115,171)**256 * Q(243,20)**33 < 1
assert 4*3**10*36864000*u*r*Q(3,4)**256 < 1 and r**16 < Q(1,2)
assert (500+64)*r**256 < Q(1,4)
assert 2*ph-16*sum(Q(1,3**(2*j+1)*(2*j+1)) for j in range(4)) < Q(739,1000)
q = Q(739,800)
assert 8**6 < Q(3,10)**6*128**5
assert q**28 < Q(1,9) and 29*q*q < 28 and 28/pl < 9
assert Q(27,56)*root(Q(80,81)) > Q(7,15) and 2*pl*Q(27,56)**2 > Q(4,3)
assert up(28/pl)/(128*28**2) < Q(1,120) and 128*28**2*Q(13,20)**28 < 1
assert Q(4,5)*Q(13,20)+Q(4,3)*(Q(11,48)-Q(1,16)) > Q(739,1000)
print("Cubic and uniform constants passed")


def short(n, tau, h, Bx, Bb, U, H):
    # Use the actual kernel up to j+k = 32n. On the rest bound a row
    # by the geometric sum with at most one term of each total index.
    R = Q(5,2) if n == 4 else Q(3)
    x = Q(1,n)
    b0 = Q(2,5)
    c = 1/(1-b0)
    assert 0 < tau < b0 < 1-1/R and tau*R <= Q(1,2)
    e = tau*R/root(1-(tau*R)**2)
    M = U/pl * up(R/2,n)*Bb
    A = H*up(R,n)*(c/R)**2/((2-x)*root(1-(c/R)**4))
    tail = 2*H**2*up(c**4/R**3,n)/(3*x*(1-(c/R)**4))
    s0 = R/up(1+(tau*R)**2)
    z = up(1/s0,n)
    assert z < 1

    def kernel(v,m):
        assert v > 1
        return 1+1/v+(1+ph*m/2)/min(v-1,1)

    N = 32*n
    powers = [Q(1)]
    for _ in range(N+1):
        powers.append(upper(powers[-1]*z))
    rest = powers[-1]*((3+2*(N+1)*x)/(1-z)+2*x*z/(1-z)**2)
    T = max(sum(upper(kernel((j+k-1)*x,abs(j-k)*x)*powers[j+k])
                for k in range(2+(j-2)%n, N-j+1,n) if j+k>n+1)
            for j in range(2,N))+rest
    B = up(sum((kernel(i-x,i)*powers[n*i])**2 for i in range(2,33)))+rest
    return (M*(e+e**2)+(1+x)*tau**2*R**2*up(R,n)/(2+x),
            (4*A+2*tail)*tau/(b0-tau),
            2*h*Bx*up(tau**(n-1),n),
            2*tau*R*up(R,n)*(H**2*T+2*H*B))


for n in range(4,28):
    x = Q(1,n)
    b = (1-x)/2
    bxl,bxh = beta(x/2)
    bbl,bbh = beta(b)
    f = root(2,n)
    H2 = upper(n/(f*bbl))
    U = upper(2*ph*(1+H2))
    gap = upper(U-f*bxl)
    H = up(H2)
    I = lower(4*n/((n-1)*up(2,n)*bbh))
    assert I > 1
    J = lower(bbl/(ph*up(2,n)))
    L = {4:Q(29,20),5:Q(17,16),6:Q(73,100),7:Q(367,500),8:Q(39,50),
         9:Q(41,50)}.get(n,Q(7,8) if n <= 14 else Q(49,60))
    cap = {4:Q(1,8),5:up(Q(1,32)),6:Q(27,100),7:Q(9,25),8:Q(53,100),9:Q(9,10)}
    tau = Q(1,{4:64,5:120,6:200,7:300,8:300,9:320}.get(n,(8 if n<=14 else 128)*n*n))
    if n <= 14:
        h = cap[n]/2+b*tau if n in cap else H
        E = short(n,tau,h,bxh,bbh,U,H)
        limit = {4:Q(11,8),5:Q(9,10),6:Q(681,1000),7:Q(131,250),8:Q(7,10),
                 9:Q(4,5)}.get(n,Q(5,8))
        assert sum(E) < limit < L, n
    else:
        assert Q(4,5) < L
    start = 2*tau/(1+tau*tau)
    if n == 4:
        assert U < Q(2353,200) and f*bxl > Q(1107,100)
        assert pl*2*b**2*Q(73,200)**2 > Q(47,400)
        assert 15*139**4 < 275**4 and Q(21,50)**4 < start
        assert Q(139,200)-Q(47,400) == Q(11,8)*Q(21,50)
        print("Quartic scalar comparison passed")
        continue

    # Partition in the nth root of the diameter parameter.
    cutoff = Q(173,200) if n <= 8 else Q(1,2)
    step = Q(1,1024)
    lo = lower(root(start,n))
    assert L*root(cutoff,n)*(J if n <= 8 else 1) > gap, n
    margin = Q(1)
    while lo**n < cutoff:
        hi = lo+step
        a, d = lower(lo**n), min(upper(hi**n),cutoff)
        c = root(1-d*d)
        if n <= 8:
            K = cap[n]
            g = up(1/(2*(1+c)))
            d1 = max(0,b*c-K*g*d)
            t = b**2*(1-b)*(b+3)/4
            d2 = max(0,t*(c*c-2*K*g*d*up(1-a*a)/b)
                     - d*d*(b*(b+8*K/3)+b*(b+1)*H/2))
            e = 2*pl*((I-1+b*b/H2)*d1**2+d2**2)
            rhs = e+L*J*lo
        else:
            e = 2*pl*(I-1)*max(0,b*c-cap.get(n,H)*d)**2
            rhs = e+L*lo
        margin = min(margin, rhs-gap)
        lo = hi
    assert margin > 0, n
    print("Circle comparison passed", n, "inner margin units of 1e-6", margin*10**6//1)


# Proposition 8.1. Integrate the reciprocal derivative kernel for arctan
# by a geometric expansion around the midpoint of its denominator range.
from functools import lru_cache
from math import comb


@lru_cache(None)
def chi(x):
    t = x*x/(2+x*x)
    moments = [sum(Q(comb(j,i)*(-2)**i,(2*i+1)*(2*i+2)) for i in range(j+1))
               for j in range(20)]
    return upper(2*x/pl/(1+x*x/2)*(sum(a*t**j for j,a in enumerate(moments))
                                  +t**20/(2*(1-t))))


def interpolation(n):
    L = Q(4,5)
    if n <= 30:
        k,r,s,H,g = 7,Q(1),Q(11,50),Q(9,50),Q(1,25)
    elif n == 31:
        k,r,s,H,g = 7,Q(26,25),Q(17,100),Q(4,25),Q(1,25)
    elif n <= 37:
        k,r,s,H,g = 8,Q(24,25),Q(3,20),Q(4,25),Q(3,200)
    else:
        k,r,s,H,g = 1+isqrt((961*n-1)//400),Q(97,100),Q(3,20),Q(7,50),Q(1,25)
    m = n-k
    E = 2*ph*m*ph/k**2*(Q(1,12)/(1-ph**2/(24*k*k))+Q(95,117)**n/(2*n-1))
    assert m >= 5 and E < 2*C
    A = upper(L/(2*C-E))
    S = 1000*A/433
    d = (S+A)/(m-1)
    c = m-k-1-(m*chi(H/s)+(2*S+L)/(pl*H))/(1-g)
    assert c > 0, (n,"zeros",lower(c))
    a = Q(n-1,m)*(Q(65,64) if n <= 36 else 1)
    w = a*A/r
    assert 0 < w < 1
    y = w-(S-A)*d*(a/r)**2/(2*(1-a*d/r))
    assert y >= 0
    Z = (1-w)*sum(y**j/factorial(j) for j in range(12))

    # Nonnegative upward rounding of the symmetric function majorants.
    scale = 10**160
    p = [0,0]
    f = [scale,0]
    T = [Q(1),Q(0)]
    for j in range(2,m+1):
        p.append(-(-(A**j+(S-A)*d**(j-1))*scale//1))
        newton = sum(p[i]*f[j-i] for i in range(2,j+1))
        f.append(min(-(-newton//(j*scale)), -(-comb(m,j)*(S/m)**j*scale//1)))
        F = Q(f[j],scale)
        T.append(F*comb(n,j)/comb(m,j))
        Z -= F*abs(Q(comb(n-1,j),comb(m,j))-a**j)/r**j
    assert Z > 0, (n,"Rouche",lower(Z))
    B = up(s*s+H*H+Q(p[2],scale*m))**m
    V = 0
    u = r+H
    for j in range(k):
        i, factor = j, Q(1)
        while i < k:
            length = min(1+i,k-i)
            factor *= (s if i == j else 2*s)**length/factorial(length)
            i += length
        K = factor*B*factorial(n)/(factorial(m)*factorial(j))
        K += sum(t*comb(n-i,j)*H**(n-i-j) for i,t in enumerate(T))
        op = u**j/(g*H)
        for l in range(2,j+1,2):
            op += 2*Q(2,3)**l*factorial(j)/factorial(j-l)*H**(l-1)*u**(j-l)
        V += 2*K*op
    Y = sum(j*t*r**(n-j)/n for j,t in enumerate(T)) + r*(1+Q(1,n))*V
    assert V < n*r**(n-1)*Z and Y < 1, (n,"terminal",upper(V/(n*r**(n-1)*Z)),upper(Y))
    return lower(c),lower(Z),upper(V/(n*r**(n-1)*Z)),upper(Y)


records = [interpolation(n) for n in range(28,256)]
print("Interpolation bounds", len(records), min(r[0] for r in records),
      min(r[1] for r in records), max(r[2] for r in records), max(r[3] for r in records))
