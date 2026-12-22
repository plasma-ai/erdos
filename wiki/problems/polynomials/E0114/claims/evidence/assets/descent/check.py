"""Independent certificate for Proposition 12.2, conditional on Table 7 and the cited reductions.

Run with Python >= 3.10, standard library only. No file inputs or cached outputs.
"""

from bisect import bisect_left
from fractions import Fraction as Q
from functools import cache
from math import ceil, comb, factorial, floor, isqrt


if not __debug__:
    raise RuntimeError("Assertions must be enabled")


# Table 7, in order of increasing y. Each row gives 100 q_i.
PROFILES = {
    "6A": (181,182,184,185,187,188,189,191,192,193,194,195,196,198,198,199,
           200,201,202,203,204,205,206,207,208,208,209,210,211,212,212,213),
    "6B": (201,201,201,203,207,211,216,221,226,231,235,240,244,249,254,259,
           263,267,271,275,279,283,286,290,275,275,275,275,275,275,314,318),
    "7A": (101,107,122,134,145,154,162,169,176,182,188,194,199,204,208,212,
           213,214,215,216,217,218,219,220,221,222,223,224,225,221,221,221),
    "7B": (201,201,201,201,201,201,201,201,212,224,235,245,255,265,274,281,
           285,288,292,296,300,303,286,286,286,290,262,262,286,300,300,300),
}
L = {6: Q(73,100), 7: Q(367,500)}
SIGNED = {"6A": (), "6B": range(24,30), "7A": range(29,32), "7B": range(22,32)}
TARGETS = {"6A": 7309, "6B": 7302, "7A": 7377, "7B": 7352}

# Suggested 100 T and repeat count, from conditional_contours.json.
CONTOUR = {
    (6,2): [(146,83),(145,13),(144,15),(143,5),(142,2),(141,3),(140,2),
            (139,2),(138,1),(137,2)],
    (6,3): [(150,118),(149,7),(148,3)],
    (6,4): [(155,1)],
    (7,2): [(144,65),(143,10),(142,11),(141,11),(140,2),(141,1),(140,4),
            (139,3),(138,3),(137,4),(136,2),(135,3),(134,2),(133,3),(132,2),(131,2)],
    (7,3): [(148,77),(147,13),(146,18),(145,6),(144,3),(143,3),(142,2),
            (141,2),(140,2),(139,2)],
    (7,4): [(151,114),(150,11),(149,3)],
    (7,5): [(155,1)],
}

# Coefficient caps, heights evaluated in V, and trigonometric values use scale S.
# T, its signed offset, and the centered moment bound use scale S^2.
S = 10**14
NU = Q(1000,433)
PI = Q(3141592653589793238,10**18)
PI_HI = PI + Q(1,10**18)


def constants():
    def atan(x, terms):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(terms))

    a, b = Q(1,5), Q(1,239)
    assert PI < 16*atan(a,16) - 4*atan(b,5)
    assert PI_HI > 16*atan(a,15) - 4*atan(b,6)
    assert 3 > Q(433,250)**2
    # A.1 at t=3/2, with positive tails omitted.
    assert 8*22**4 < 37**4 and 2*70**2 < 99**2
    p, r, total = Q(22,37), Q(70,99), Q(0)
    for j in range(8):
        total += p/(2*j+Q(3,2)) + r/(2*j+1)
        p *= (Q(1,2)+j)/(2*j+2)
        r *= (Q(1,4)+j)/(2*j+2)
    assert 2*total > Q(599,250)
    assert Q(599,250)**2/(2*PI_HI) > Q(913,1000)


@cache
def quarter(t):
    """Bounds for S sin(pi t) for 0 <= t <= 1/2."""
    assert 0 <= t <= Q(1,2)
    # Taylor at the lower endpoint, plus the radius in radians by Lipschitz.
    x = t*PI
    low = sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(10))
    high = low + x**21/factorial(21) + t*(PI_HI-PI)
    return max(0,floor(S*low)), min(S,ceil(S*high))


def sqrt_bound(x):
    a = isqrt(floor(x*S*S))
    assert a*a <= x*S*S < (a+1)**2
    return Q(a,S), Q(a+1,S)


def binom(n, j):
    return 0 if j < 0 or j > n else comb(n,j)


@cache
def envelopes(m):
    if m == 2:
        return [(Q(1),Q(1),[Q(1),Q(0),Q(1)])]
    prev = [max(v[j] for _,_,v in envelopes(m-1)) for j in range(m)]
    u = m-1
    choices = [Q(t) for t in range(u)] + [Q(1,4),Q(1,2)] + [Q(t*u,4) for t in (1,2,3)]
    result = []
    for cell in range(128):
        a, b = Q(cell,128), Q(cell+1,128)
        smaller = min((u-m*a*t/(1+t))/(u-t) for t in choices)
        assert smaller >= 0
        avg = min(b,(NU-a)/u,(NU*smaller+b)/u)
        caps = [Q(0)]
        for i in range(1,m):
            cap = min(i*b, NU-a)
            if i < u:
                cap = min(cap, 1+Q(2*i,u-i)-a)
            if m >= 5:
                cap = min(cap, 1+i*(NU+1)/u-a)
            caps.append(cap)
        # Upper concave envelope at integer points via all spanning chords.
        roof = [max([caps[j]]+[
            ((h-j)*caps[l]+(j-l)*caps[h])/(h-l)
            for l in range(j) for h in range(j+1,m)]) for j in range(m)]
        slopes = [roof[i+1]-roof[i] for i in range(u)]
        assert slopes == sorted(slopes, reverse=True) and min(slopes) >= 0
        # Direct expansion of the exponential in Lemma 9.1 through degree 5.
        p = [sum(x**i for x in slopes) for i in range(6)]
        exp = [1,0,p[2]/2,p[3]/3,p[4]/4+p[2]**2/8,p[5]/5+p[2]*p[3]/6]
        front = [1,0]+[(i-1)*b**i/factorial(i) for i in range(2,m+1)]
        bounds = [Q(1),Q(0)]
        for j in range(2,m+1):
            centered = sum(prev[i]*smaller**i*(b/u)**(j-i)
                           * abs(binom(u-i,j-i)-u*binom(u-i,j-i-1))
                           for i in range(min(j,u)+1))
            moment = sum(exp[i]*front[j-i] for i in range(j+1))
            whole = comb(m,j)*min(b,NU/m)**j
            marked = binom(u,j)*avg**j + b*binom(u,j-1)*avg**(j-1)
            bounds.append(min(centered, moment, whole, marked))
        result.append((a,b,bounds))
    return result


@cache
def radius_rows(n, m):
    k = n-m
    v0, v1 = PI/(2*k), PI_HI/(2*k)
    sl, sh = quarter(Q(1,2*k))
    cl, _ = quarter(Q(k-1,2*k))
    beta_low, beta_high = v0*S/sh, v1*S/sl
    loss = 1-v0*cl/sh
    contours = [Q(t,100) for t,count in CONTOUR[n,k] for _ in range(count)]
    rows = []
    for (a,b,e), t in zip(envelopes(m), contours, strict=True):
        assert t > 1
        eta = 1/t**2
        sigma = min(1,NU/(m*a)) if a else 1
        z = sqrt_bound((1-eta**2)**m)[0]
        w = sqrt_bound((1+sigma)**m)[1]
        alpha = min(1/(1-eta**2), 1+sigma*eta**2/(1-eta))
        if a:
            z = max(z,1-sum(e[j]*(eta/a)**j for j in range(2,m+1)))
            w = min(w,1+sum(e[j]/a**j for j in range(2,m+1)))
            alpha = min(alpha,1+sum(j*e[j]*(eta/a)**j for j in range(2,m+1))/(m*z))
        assert z > 0 and loss >= 0
        rho = (2*alpha)**k*w/(t**(2*n)*z)
        assert 0 < rho < 1
        err = 2*m*t*(beta_high-1+sqrt_bound(alpha/2)[1]*loss*rho/(2*n-1))
        gain = 2*Q(913,1000)*beta_low-b*err
        geo = ceil(S*L[n]/gain) if gain > 0 else None
        factors = [Q(comb(n,j),comb(m,j)) for j in range(m+1)]
        transfer = [ceil(S*factors[j]*e[j]) for j in range(2,m+1)]
        # Precompute multipliers for both alternatives under each min in (10.6).
        fixed = [(ceil(S*e[j]/a**j), 1/(a**j*factors[j])) for j in range(2,m+1)] if a else []
        rows.append((geo,transfer,fixed))
    return rows


def energy_cap(geo, fixed, inputs):
    """An upper bound for S U(G)/(2 c_*). Only successful tests provide bounds."""
    if not fixed:
        assert geo and geo > 0
        return geo
    # For A=w/S the j-th term times S*w**j is bounded by
    # min(c*w**j, ceil(M_{n-j}*S/(a**j*factor))*S**j).
    terms = [(c,None if b is None else ceil(b*ratio)*S**j)
             for j,((c,ratio),b) in enumerate(zip(fixed,inputs,strict=True),2)]

    def excluded(w):
        margin = S*w
        power = w
        for c, other in terms:
            power *= w
            bound = c*power
            margin = margin*w - (bound if other is None else min(other,bound))
            if margin <= 0:
                return False
        return True

    h = geo or 32*S
    if not excluded(h):
        assert geo and geo > 0
        return geo
    l = 0
    while h-l > 10**6:
        mid = (l+h)//2
        if excluded(mid):
            h = mid
        else:
            l = mid
    assert excluded(h)
    return h


def refine(n, upper, lower, count, record):
    upper = upper.copy()
    for rep in range(count):
        for m in range(2,n-1):
            indices = list(range(n-2,n-m-1,-1))
            known = [upper[j] for j in indices]
            retained = []
            for geo,transfer,fixed in radius_rows(n,m):
                w = energy_cap(geo,fixed,known)
                candidates = [-(-(mul*w**p)//S**p) for p,mul in enumerate(transfer,2)]
                if all(x >= lower[j] for x,j in zip(candidates,indices,strict=True)):
                    retained.append(candidates)
            record.append(len(retained))
            # R=0 gives the zero vector in these coordinates.
            if not retained:
                if any(lower[j] > 0 for j in indices):
                    return None
                retained.append([0]*len(indices))
            for j,col in zip(indices,zip(*retained),strict=True):
                bound = max(col)
                upper[j] = bound if upper[j] is None else min(upper[j],bound)
                if upper[j] < lower[j]:
                    return None
    return upper


def coefficients(label, i, start, end, conditioned, record):
    n = int(label[0])
    ymax = Q(5,16) if label[1] == "A" else Q(9,4)
    scale = L[n]*100/PROFILES[label][i]

    def pair(s,y):
        f, g = (s*s,y*s**3) if label[1] == "A" else (y*s*s,s**3)
        return (S*comb(n,2)*f/3, S*comb(n,3)*g)

    upper = [None]*(n-1) + [0,S]
    lower = [Q(0)]*(n+1)
    lower[n-2], lower[n-3] = pair(start*scale,ymax*i/32)
    upper[n-2], upper[n-3] = map(ceil,pair(end*scale,ymax*(i+1)/32))
    upper = refine(n,upper,lower if conditioned else [0]*(n+1),2,record)
    if upper is None:
        return None, lower
    step = S//10000
    for j in range(2,n-1):
        upper[j] = -(-upper[j]//step)*step
    return upper, lower


def variance(n, upper, b):
    # Critical point power sums by logarithmic differentiation of F'/n.
    # P[r] stores the r-th sum times (n*S)**r.
    m = n-1
    base = n*S
    u = [0,b]+upper[2:]
    d = [0]+[(n-i)*u[n-i]*base**(i-1) for i in range(1,n)]
    p = [m]
    for r in range(1,2*m-1):
        new = r*d[r] if r <= m else 0
        p.append(new+sum(d[i]*p[r-i] for i in range(1,min(r-1,m)+1)))
    # At a critical point -F = sum_j (n-j) M_j z^j / n.
    w = [(n-j)*u[j]*base**(m-1-j) for j in range(1,m)]
    tot = sum(c*p[i] for i,c in enumerate(w,1))
    sq = sum(c*b*p[i+j] for i,c in enumerate(w,1) for j,b in enumerate(w,1))
    return Q(m*sq-tot*tot,m*base**(2*m))


def linear(n, upper, den):
    assert S%den == 0
    left,right = 0,4*den
    while right-left > 1:
        mid = (left+right)//2
        if variance(n,upper,mid*S//den) < 2:
            left = mid
        else:
            right = mid
    if not left:
        return 0
    u = left*S//den
    assert 0 <= variance(n,upper,u) < 2
    return u


@cache
def at(t):
    f = t%1
    lo, hi = quarter(min(f,1-f))
    return (lo,hi) if floor(t)%2 == 0 else (-hi,-lo)


def span(a,b):
    # Split at every multiple of pi/2 (angles in units of pi).
    lo,hi = at(a)
    end0,end1 = at(b)
    lo,hi = min(lo,end0),max(hi,end1)
    for j in range(ceil(2*a),floor(2*b)+1):
        v = (0,S,0,-S)[j%4]
        lo,hi = min(lo,v),max(hi,v)
    return lo,hi


def magnitude(a,b):
    low,high = span(a,b)
    return max(0,low,-high)


@cache
def grid(n,d,t,p,g):
    data = []
    period = 1 if p else Q(1,2*n)
    for i in range(t):
        a,b = Q(i,t),Q(i+1,t)
        lo,hi = span(n*a,n*b)
        x = max(0,lo,-hi)
        if x == 0:
            continue
        y = [magnitude(d*a+Q(j,g)*period,d*b+Q(j+1,g)*period) for j in range(g)]
        sign = []
        for j in range(p):
            r,s = span((n-2)*a+Q(j,n*p),(n-2)*b+Q(j+1,n*p))
            sign.append(r if lo > 0 else -s)
        data.append((x,max(hi,-lo),sign,y))
    return data


def series(n,d,upper,N,max_h):
    # Integer coefficients of S*V(k/N) with common denominator C*N^m.
    m,C = n-d,comb(n,d)
    a = [0]+[comb(d+j,d)*upper[d+j]*N**(m-j) for j in range(1,m+1)]
    den = C*N**m
    v,e = [0],[0]
    w,z = [-(-N*a[1]//den)],[-(-2*N*N*a[2]//den)]
    for k in range(1,max_h+1):
        terms = [c*k**j for j,c in enumerate(a)]
        v.append(-(-sum(terms)//den))
        e.append(-(-sum(terms[::2])//den))
        w.append(-(-N*sum(j*c for j,c in enumerate(terms))//(k*den)))
        z.append(-(-N*N*sum(j*(j-1)*c for j,c in enumerate(terms))//(k*k*den)))
    return v,e,w,z


@cache
def base(m,x,N,max_h):
    a = m*(m*S*S-x*x)
    return [-(-(a*k*k)//(N*N)) for k in range(max_h+1)]


def unsigned(n,upper,u):
    t,g,N = 432,8,512
    m = n-1
    v,_,w,z = series(n,1,upper,N,N)
    acc = [0]*g
    for x,_,_,ys in grid(n,1,t,0,g):
        coeff = m**m*x*x
        forward = m**m*x**(2*m-2)
        offset = -(-(2*(n-2)*upper[n-2]*x)//n)
        tv = base(m,x,N,N)
        for i,y in enumerate(ys):
            c = u*y//(S*n)

            def passes(k):
                D = c-v[k]
                if D <= 0:
                    return False
                T = tv[k]+offset
                r = w[k]**2+D*z[k]
                return (forward*D**2 > T**m
                        or m*m*x*x*D**2 > T*r
                        or coeff*D**(2*m-2) > r**m)

            lo,hi = 0,N+1
            while hi-lo > 1:
                mid = (lo+hi)//2
                if passes(mid):
                    lo = mid
                else:
                    hi = mid
            assert lo == 0 or passes(lo)
            acc[i] += 2*lo
    return min(acc),t*N,(acc.index(min(acc)),)


def sweep(m,x,constant,tv,offset,V,k):
    """Sweep increasing lower bounds on S v Y/C, increasing admissible k only."""
    out = []
    limit = len(V)-1
    if m == 6:
        fac = 216*x**5
        for c in constant:
            while k < limit:
                D = c-V[k+1]
                if D <= 0 or fac*D <= (tv[k+1]+offset)**3:
                    break
                k += 1
            out.append(k)
    else:
        fac = m**m*x**(2*m-2)
        for c in constant:
            while k < limit:
                D = c-V[k+1]
                if D <= 0 or fac*D*D <= (tv[k+1]+offset)**m:
                    break
                k += 1
            out.append(k)
    return out


def signed(n,d,upper,v,low,high,mesh):
    t,p,g,N = mesh
    m,C = n-d,comb(n,d)
    max_h = N//2
    V,E,_,_ = series(n,d,upper,N,max_h)
    tc = base(m,S,N,max_h)
    top = 2*comb(n-2,d)
    acc = [[0]*g for _ in range(p)]
    for x,x1,sign,y in grid(n,d,t,p,g):
        tv = base(m,x,N,max_h)
        ordered = sorted(set(y))
        positions = {value:j for j,value in enumerate(ordered)}
        permutation = [positions[value] for value in y]
        constant = [v*value//(C*S) for value in ordered]
        for j,j0 in enumerate(sign):
            product = low*x if j0 >= 0 else high*x1
            offset = ceil(Q(-top*j0*product,C*S))
            # Count both signs when the centered second moment must be negative.
            k = max(0,bisect_left(tc,-offset)-1)
            assert (k == 0 or tc[k]+offset < 0)
            assert k == max_h or tv[k+1]+offset >= tc[k+1]+offset >= 0
            both = sweep(m,x,constant,tv,offset,V,k)
            extra = sweep(m,x,constant,tv,offset,E,k) if n == 7 else both
            amounts = [h+r for h,r in zip(both,extra,strict=True)]
            row = acc[j]
            for a,i in enumerate(permutation):
                row[a] += amounts[i]
    value,j,i = min((min(row),j,row.index(min(row))) for j,row in enumerate(acc))
    return value,t*N,(j,i)


def line(label,i):
    n = int(label[0])
    cond = label == '7B' and i in (26,27)
    if i not in SIGNED[label]:
        upper,_ = coefficients(label,i,0,1,False,[])
        u = linear(n,upper,512)
        assert u > 0
        value,den,phase = unsigned(n,upper,u)
        return [(Q(value,den),0,0,1,phase,Q(u,S))]
    points = (0,80,88,92,95,97,99,100) if cond else (0,80,90,95,100)
    parts = 4 if cond else 2
    mesh = (980,12,196,700) if cond else (
        (840,12,144,600) if label == '7B' and i == 28 else (420,8,96,400))
    results = []
    for a,b in zip(points,points[1:]):
        log = []
        upper,lower = coefficients(label,i,Q(a,100),Q(b,100),cond,log)
        if upper is None:
            assert cond and a >= 92
            print('excluded',label,i,a,b,log,flush=True)
            continue
        for part in range(parts):
            c = upper.copy()
            low = lower.copy()
            assert c[2]%parts == 0
            low[2],c[2] = part*c[2]//parts,(part+1)*c[2]//parts
            if cond:
                history = []
                c = refine(n,c,low,1,history)
                if c is None:
                    print('excluded',label,i,a,b,part,history,flush=True)
                    continue
            u = linear(n,c,1024)
            trials = []
            for d,v in ((1,u),(2,low[2])):
                if d == 1 and not u:
                    continue
                value,den,phase = signed(n,d,c,v,low[n-2],upper[n-2],mesh)
                trials.append((Q(value,den),a,part,d,phase,Q(v,S)))
                if PI*value > den*L[n]:
                    break
            results.append(max(trials))
    expected = 12 if cond else 8
    assert len(results) == expected, (label,i,len(results))
    return results


@cache
def upper_cos(r):
    # Decreasing on [0,pi], evaluated at a lower argument. Last retained
    # term is positive and the alternating tail starts with a negative term.
    assert 0 <= r <= 1
    x = r*PI
    bound = sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(15))
    return Q(ceil(S*bound),S)


def upper_sine(a,b,peak):
    # Maximum of cos(pi (t-peak)), a <= t <= b.
    n = floor((a-peak)/2)
    return upper_cos(max(0,min(a-peak-2*n,peak+2*(n+1)-b)))


def tight_phase(i):
    # Reconstruct the tightest paired boxes directly in unscaled rationals.
    rec = []
    c,low = coefficients('7B',i,Q(22,25),Q(23,25),True,rec)
    hi = Q(c[5],S)
    low[2] = 3*c[2]//4
    c = refine(7,c,low,1,rec)
    u = linear(7,c,1024)
    print('tight',i,rec,c[2:6],Q(u,S),'floor(1e7 variance)',floor(10**7*variance(7,c,u)))
    assert u == 177*S//512 and variance(7,c,u+S//1024) >= 2
    full,even = [],[]
    for k in range(351):
        h = Q(k,700)
        terms = [Q(j*c[j],7*S)*h**(j-1) for j in range(2,8)]
        full.append(sum(terms))
        even.append(sum(terms[1::2]))
    two,one = 0,0
    for j in range(980):
        a,b = Q(j,980),Q(j+1,980)
        peak,trough = Q(1,2),Q(3,2)
        if ceil(7*a) <= 7*b:
            continue
        if floor(7*a)%2:
            peak,trough = trough,peak
        x = -upper_sine(7*a,7*b,trough)
        x1 = upper_sine(7*a,7*b,peak)
        assert 0 < x <= x1
        j0 = -upper_sine(5*a+Q(4,84),5*b+Q(5,84),trough)
        y = max(0,*(-upper_sine(a+Q(75,196),b+Q(76,196),t) for t in (peak,trough)))
        A = -Q(10,7)*j0*(x*low[5]/S if j0 >= 0 else x1*hi)

        def good(k,values):
            h = Q(k,700)
            if 30*h*h+A < 0:
                return True
            D = Q(u,7*S)*y-values[k]
            return D > 0 and 6**6*x**10*D**2 > (6*h*h*(6-x*x)+A)**6

        def height(values):
            l,r = 0,351
            while r-l > 1:
                mid = (l+r)//2
                if good(mid,values):
                    l = mid
                else:
                    r = mid
            assert not l or good(l,values)
            return l

        h2,h1 = height(full),height(even)
        assert h2 <= h1
        two += h2
        one += h1
    print('paired sums',i,two,one,two+one,flush=True)
    return Q(two+one,686000)


def run():
    constants()
    assert span(Q(-1,2),Q(3,2)) == (-S,S)
    assert magnitude(Q(5,6),Q(7,6)) == 0
    assert quarter(Q(1,6))[0] <= S//2 <= quarter(Q(1,6))[1]
    # z^6 - b z^3 has critical values 0,0,-b^2/4,-b^2/4,-b^2/4.
    assert variance(6,[0,0,0,2*S,0,0,S],0) == Q(6,5) < 2
    assert variance(6,[0,0,0,4*S,0,0,S],0) == Q(96,5) > 2
    for label,profile in PROFILES.items():
        assert len(profile) == 32
        n = int(label[0])
        all_boxes = []
        for i in range(32):
            checked = line(label,i)
            assert all(b[3] == 1 and b[5] > 0 for b in checked)
            worst = min(checked)
            area = PI*worst[0]
            target = TARGETS[label]
            if label == '7B' and i in (26,27):
                target = 7483 if i == 26 else 7511
                assert worst[1:5] == (88,3,1,(4,75))
                assert tight_phase(i) == worst[0]
            print(label,i,len(checked),
                  'floor(1e8 area)',floor(10**8*area),'minimum',worst,flush=True)
            assert area > Q(target,10000) > L[n], (label,i,area)
            all_boxes.extend((b[0],i,b[1:]) for b in checked)
        print('certified',label,len(all_boxes),min(all_boxes),flush=True)


if __name__ == '__main__':
    run()
