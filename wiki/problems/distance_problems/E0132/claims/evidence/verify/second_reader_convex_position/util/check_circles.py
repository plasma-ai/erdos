"""Cosine incidence, additive covering and weighted distances, using exact roots of unity."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import ceil, comb


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def divide_monic(p, q):
    p = list(p)
    quotient = [0]*max(0, (len(p)-len(q)+1))
    while len(p) >= len(q):
        i, a = len(p)-len(q), p[-1]
        quotient[i] = a
        for j, b in enumerate(q):
            p[i+j] -= a*b
        trim(p)
    assert not p
    return quotient


@cache
def cyclotomic(n):
    p = [-1] + [0]*(n-1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p = divide_monic(p, cyclotomic(d))
    return tuple(p)


class Angles:
    def __init__(self, n):
        self.n = n
        phi = cyclotomic(n)
        d = len(phi)-1
        self.one = (1,) + (0,)*(d-1)
        p = self.one
        powers = []
        for _ in range(n):
            powers.append(p)
            shift = (0,)+p[:-1]
            p = tuple(v-p[-1]*w for v,w in zip(shift, phi))
        assert p == self.one and len(set(powers)) == n
        self.twocos = [tuple(a+b for a,b in zip(powers[i],powers[-i]))
                       for i in range(n)]

    def affine(self, c, a, x):
        return (c+a*x[0],) + tuple(a*t for t in x[1:])

    def sq(self, r, s, delta):
        return self.affine(r*r+s*s, -r*s, self.twocos[delta % self.n])

    def base(self, a, b, den):
        # den*cos(y) = a*cos(x)+b.
        values = defaultdict(list)
        for y, w in enumerate(self.twocos):
            values[self.affine(0, den, w)].append(y)
        return {(x, y) for x, w in enumerate(self.twocos)
                for y in values[self.affine(2*b, a, w)]}


def diff(U, V, n):
    return {(u-v) % n for u in U for v in V}


def plus(U, V, n):
    return {(u+v) % n for u in U for v in V}


def ceil_cuberoot(x):
    lo, hi = 0, 1
    while hi**3 < x:
        hi *= 2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if mid**3 >= x:
            hi = mid
        else:
            lo = mid
    return 0 if x == 0 else hi


def curve_test(A, a, b, den):
    n = A.n
    base = A.base(a, b, den)
    U = {i for i in range(n) if i % 8 not in (1,4) and i % 11 != 2}
    V = {i for i in range(n) if i % 7 not in (2,3)}
    du, dv = diff(U,U,n), diff(V,V,n)
    P = set(product(du, dv))
    E = len(base & set(product(U,V)))
    if abs(b) > den+a:
        assert not base and E == 0
        return len(base), 0, 0
    if abs(b) == den+a:
        assert len(base) == 1
    # Intersections in both the parameter and the point torus reduce to the same differences.
    differences = Counter(((x-u) % n,(y-v) % n) for x,y in base for u,v in base)
    stab = {(0,0)} if b else {(0,0),(n//2,n//2)}
    assert all(differences[d] == len(base) for d in stab)
    max_inter = max((k for delta,k in differences.items() if delta not in stab), default=0)
    assert max_inter <= 9

    def antipodal(p):
        return (p[0]+n//2) % n, (p[1]+n//2) % n

    def key(p):
        return p if b else min(p, antipodal(p))

    curves = Counter(key(((-s) % n,(-t) % n)) for s,t in product(U,V))
    assert max(curves.values()) <= 2
    reps = {p for p in P if b or antipodal(p) not in P or p < antipodal(p)}
    I, kept, weighted, arc_edges = 0, 0, 0, 0
    edges = Counter()
    for (u,v), rep_count in curves.items():
        pts = {((x+u) % n,(y+v) % n) for x,y in base} & P
        I += len(pts)
        weighted += rep_count*len(pts)
        keep = pts & reps
        kept += len(keep)
        xcuts, ycuts = sorted((u,(u+n//2) % n)), sorted((v,(v+n//2) % n))
        arcs = defaultdict(list)
        for x,y in keep:
            if x not in xcuts and y not in ycuts:
                ix = sum(x > t for t in xcuts)
                iy = sum(y > t for t in ycuts)
                arcs[ix,iy].append((x,y))
        assert len(arcs) <= 9 and len(keep)-sum(map(len,arcs.values())) <= 8
        for pts_on_arc in arcs.values():
            pts_on_arc.sort()
            for p,q in zip(pts_on_arc, pts_on_arc[1:]):
                edges[p,q] += 1
                arc_edges += 1
    assert arc_edges >= kept-17*len(curves)
    assert max(edges.values(), default=0) <= 9
    assert 2*kept >= I and weighted >= E*len(U)*len(V) and 2*I >= weighted
    # Conservative integer majorant of (7), established in the written proof.
    assert I <= 128*(ceil_cuberoot((len(P)*len(curves))**2) + len(P)+len(curves))
    uv = len(U)*len(V)
    excess = F(E,256)-F(len(P),uv)-1
    assert excess <= 0 or excess**3*uv <= len(P)**2
    return len(base), max_inter, I


def crossing_sample(n):
    e, cr = comb(n,2), comb(n,4)
    p = F(4*n,e)
    means = [F(0), F(0), F(0)]
    for t in range(n+1):
        weight = comb(n,t)*p**t*(1-p)**(n-t)
        for j, val in enumerate((t, comb(t,2), comb(t,4))):
            means[j] += weight*val
    assert means == [p*n, p*p*e, p**4*cr]
    assert means[1] <= 3*means[0]+means[2]
    assert 64*n*n*cr >= e**3


def covering(Bs, n, K):
    B = Bs[0]
    D = diff(B,B,n)
    X = set()
    for Bi in Bs:
        assert len(diff(Bi,B,n)) <= K*len(B)
        occupied, Xi = set(), set()
        for x in sorted(Bi):
            copy = {(x-b) % n for b in B}
            if occupied.isdisjoint(copy):
                Xi.add(x)
                occupied |= copy
        assert len(Xi) <= K and Bi <= plus(Xi,D,n)
        X |= Xi
    four = plus(D,D,n)
    eight = plus(four,four,n)
    sharp_K = F(len(D),len(B))
    assert len(four) <= sharp_K**4*len(B) and len(eight) <= sharp_K**8*len(B)
    T = plus(diff(X,X,n),four,n)
    assert all(diff(b,c,n) <= T for b,c in product(Bs,repeat=2))
    assert len(B) <= len(T) <= len(X)**2*K**4*len(B)
    assert len(diff(T,T,n)) <= len(X)**4*K**8*len(B)


def circle_family(A, radii, Bs, center):
    N = A.n
    zero = (0,)*len(A.one)
    assert len(radii) == len(set(radii)) and all(Bs)
    pts = [(i,x) for i,B in enumerate(Bs) for x in sorted(B)]
    n, m, k = len(pts)+int(center), len(Bs[0]), len(Bs)
    sq = {(i,j): [A.sq(r,s,t) for t in range(N)]
          for i,r in enumerate(radii) for j,s in enumerate(radii)}
    types = defaultdict(Counter)
    for (i,x),(j,y) in combinations(pts,2):
        types[i,j][sq[i,j][(y-x) % N]] += 1
    total = sum(types.values(), Counter())
    o_dist = Counter()
    if center:
        for i,B in enumerate(Bs):
            o_dist[A.affine(radii[i]**2,0,A.one)] += len(B)
        total.update(o_dist)
    assert sum(total.values()) == comb(n,2) and zero not in total
    q = len(total)
    R = sum(v <= n for v in total.values())
    assert q-R <= comb(n,2)//(n+1) and n <= 2*q*q+2
    assert q >= F(m-1,2)
    if q > n:
        assert R > F(n,2)
    assert len({(r*r+s*s, 2*r*s) for i,r in enumerate(radii) for s in radii[i:]}) == k*(k+1)//2
    for (i,j), cnt in types.items():
        lim = len(Bs[i]) if i == j else 2*min(len(Bs[i]),len(Bs[j]))
        assert max(cnt.values()) <= lim <= n
    problematic = set(o_dist)
    for a,b in combinations(types.values(),2):
        problematic.update(a.keys() & b.keys())
    for (i,j),(k1,k2) in combinations(types,2):
        ri,rj,rs,rt = radii[i],radii[j],radii[k1],radii[k2]
        a,den = 2*ri*rj,2*rs*rt
        b = rs*rs+rt*rt-ri*ri-rj*rj
        left = diff(Bs[i],Bs[j],N)
        right = diff(Bs[k1],Bs[k2],N)
        common = {sq[i,j][x] for x in left} & {sq[k1,k2][y] for y in right}
        via_cos = {sq[i,j][x] for x,y in A.base(a,b,den) if x in left and y in right}
        assert common == via_cos
    assert all(count <= n for r,count in total.items() if r not in problematic)
    assert R >= q-len(problematic)

    H = F(2*(q+1),m)
    assert H >= 1 and len(diff(Bs[0],Bs[0],N)) <= H*m
    if q <= n:
        assert H <= F(4*n,m)
    covering(Bs,N,H)
    # For one point at each radius check the pin formula and the union bound.
    pins = []
    for i, B in enumerate(Bs):
        x = min(B)
        spec = {sq[0,i][(y-x) % N] for y in Bs[0]}
        assert 2*len(spec) >= m and spec <= set(total)|{zero}
        for j, old in enumerate(pins):
            z = min(Bs[j])
            ratio, const, den = 2*radii[0]*radii[i], radii[j]**2-radii[i]**2, 2*radii[0]*radii[j]
            rel = A.base(ratio,const,den)
            xs = {(y-x) % N for y in Bs[0]}
            ys = {(y-z) % N for y in Bs[0]}
            assert len(spec & old) <= sum(s in xs and t in ys for s,t in rel)
        pins.append(spec)
    size = len(set().union(*pins))
    assert q+1 >= size >= sum(map(len,pins))-sum(len(a&b) for a,b in combinations(pins,2))
    # Ordered chord coincidences by independent cosine-difference weights.
    anchor = types[0,0]
    E = sum(a*(total[r]-a) for r,a in anchor.items())
    center_E = sum(anchor[r]*cnt for r,cnt in o_dist.items())
    assert center_E <= m*n
    pos = 0
    B0 = Bs[0]
    angle_weight = Counter((y-x) % N for x,y in product(B0,repeat=2))
    for i,j in product(range(k),repeat=2):
        if i == j == 0:
            continue
        other = Counter((v-u) % N for u,v in product(Bs[i],Bs[j]))
        a = 2*radii[0]**2
        b = radii[i]**2+radii[j]**2-a
        den = 2*radii[i]*radii[j]
        assert (a,b) != (den,0)
        intersections = A.base(a,b,den)
        Eij = sum(angle_weight[x]*other[y] for x,y in intersections)
        positive = sum(angle_weight[x]*other[y] for x,y in intersections if x)
        psize, csize = m*len(Bs[i]), m*len(Bs[j])
        assert Eij <= 256*(ceil_cuberoot((psize*csize)**2)+psize+csize)
        pos += positive
    assert pos == 4*(E-center_E)
    excess = E-128*m*k*n-m*n
    assert excess <= 0 or excess**3 <= 64**3*m**4*k**2*n**4
    assert E >= (n+1-m)*(comb(m,2)-m*R)
    assert sum(map(len,Bs)) <= n <= k*m+1
    if 2*m <= n:
        # Linear upper bound resulting from division in (3), without rounding.
        assert R >= F(m-1,2)-F(E,m*(n+1-m))
        excess = (F(m-1,2)-R)/256-k-1
        assert excess <= 0 or excess**3 <= m*k*k*n
    assert R >= F(m-1,2) and R >= F(m,4)
    if q <= n:
        assert (q-R)**3 <= n*n
    print("Concentric n,m,k,q,R,E,4(E-center),discarded,union",
          n,m,k,q,R,E,pos,len(problematic),size)


def cyclic_addition():
    num = 0
    for n in (37,64,91,512):
        examples = [set(range(min(n,17))), set(range(0,n,4)),
                    {(i*i+7*i) % n for i in range(47)}, set(range(n))]
        for U,V in product(examples,repeat=2):
            K = F(len(plus(U,V,n)),len(U))
            hV = [{0}]
            for _ in range(8):
                hV.append(plus(hV[-1],V,n))
            for r in range(9):
                for s in range(9-r):
                    if r+s > 1:
                        assert len(diff(hV[r],hV[s],n)) <= K**(r+s)*len(U)
                        num += 1
    print("Two-set Plunnecke--Ruzsa instances", num)


if __name__ == "__main__":
    A = Angles(84)
    for a,b,den in ((1,0,2),(2,0,1),(1,1,1),(1,-1,1),(1,4,3),(2,15,8),(2,4,1)):
        print("Torus a,b,den; base,largest ordinary intersection,I",
              a,b,den,*curve_test(A,a,b,den))
    crossing_sample(25)
    crossing_sample(73)
    A = Angles(252)
    circle_family(A,[1],[set(range(252))],False)
    circle_family(A,[1,2],[set(range(252)),set(range(252))],True)
    circle_family(A,[2,3,4],[set(range(252)),set(range(252)),set(range(252))],False)
    circle_family(A,[1,2,3,4,7],[set(range(252)),set(range(1,252,2)),
                  set(range(0,252,3)),set(range(0,252,4)),set(range(2,252,9))],True)
    cyclic_addition()
