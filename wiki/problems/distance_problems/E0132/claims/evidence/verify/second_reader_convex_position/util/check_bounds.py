"""Exact algebra, dyadic endpoints, polygon partition and cover checks."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb


def polynomial_identities():
    # Evaluate polynomials over Q. The grids exceed the degrees in each variable,
    # so vanishing on the Cartesian grid also verifies these polynomial identities.
    checks = 0
    for a,b,X,Y in product(range(1,9),range(-5,6),range(-5,6),range(-5,6)):
        Fxy = X*(Y*Y+1)-a*Y*(X*X+1)-2*b*X*Y
        middle = a*X*X+2*b*X+a
        assert Fxy == X*Y*Y-middle*Y+X
        minus, plus = middle-2*X, middle+2*X
        assert middle**2-4*X*X == minus*plus and plus-minus == 4*X
        assert (b-1)**2-(b+1)**2 == -4*b
        assert (((b-1)**2 == a*a == (b+1)**2) == (a == 1 and b == 0))
        if X and Y:
            laurent = F(Y,2)+F(1,2*Y)-F(a*X,2)-F(a,2*X)-b
            assert Fxy == 2*X*Y*laurent
        if a == 1 and b == 0:
            assert Fxy == (Y-X)*(X*Y-1)
        checks += 1
    radii = set()
    for r in range(1,50):
        for s in range(r,50):
            u, v = r*r+s*s, 2*r*s
            assert u+v == (r+s)**2 and u-v == (s-r)**2
            assert (u,v) not in radii
            radii.add((u,v))
    print("Polynomial instances and unordered radius pairs", checks,len(radii))


# Each tuple gives the exponents of a monomial. Substitution is exact linear algebra.
class Powers(tuple):
    def __mul__(self, other):
        return Powers(x+y for x,y in zip(self,other))

    def __truediv__(self, other):
        return Powers(x-y for x,y in zip(self,other))

    def __pow__(self, r):
        return Powers(x*r for x in self)

    def replace(self, var, with_term):
        exponent = self[var.index(1)]
        return self/(var**exponent)*with_term**exponent


def exponents():
    E,m,j,n,lam,h,L,s,t,Q,H = (
        Powers(F(i == k) for i in range(11)) for k in range(11))
    k = m**3/(j*n**2)
    P = E**2*m**3/(j*n**2)
    assert (t**4*s**4/m**2)/(m/t*s**2) == t**5*s**2/m**3
    assert k**5/(m**3*n) == m**12/(j**5*n**11)
    assert (m**6*lam/t**5)**F(2,3) == m**4*lam**F(2,3)/t**F(10,3)
    assert (m**6*lam*h/t**5)**F(1,2) == m**3*(h*lam)**F(1,2)/t**F(5,2)
    x = j*m**4*lam**F(2,3)/k**F(4,3)
    y = j*m**3*(h*lam)**F(1,2)/k**F(1,2)
    assert (P/x)**3 == E**6*m**9/(j**10*n**14*lam**2)
    assert (P/y)**2 == E**4*m**3/(j**5*n**6*h*lam)
    term1 = j*(j**5*n**11)**F(1,12)
    term2 = (j**19*n**14*lam**2)**F(1,15)
    term3 = (j**8*n**6*h*lam)**F(1,7)
    assert term1 == j**F(17,12)*n**F(11,12)
    assert ((P/x)**3).replace(m,E/j) == (E/term2)**15
    assert ((P/y)**2).replace(m,E/j) == (E/term3)**7
    assert (n/L/term1)**12 == n/(L**12*j**17)
    assert (n/L/term2)**15 == n/(L**15*j**19*lam**2)
    term3 = term3.replace(h,n**F(7,8))
    assert term3 == j**F(8,7)*n**F(55,56)*lam**F(1,7)
    assert (n/L/term3)**56 == n/(L**56*j**64*lam**8)
    assert (n/(L**56*lam**8))**F(1,64) == n**F(1,64)/(L**F(7,8)*lam**F(1,8))
    assert (n**F(1,56)/lam**F(1,7)/L)**F(7,8) == n**F(1,64)/(L**F(7,8)*lam**F(1,8))
    assert (H**F(10,3)*m**F(2,3)/(H*m))**3 == H**7/m
    assert (m/H**7).replace(H,Q/m) == m**8/Q**7
    assert (m*n*(Q/m)**2).replace(n,Q)**F(1,3) == Q/m**F(1,3)
    assert (F(2,1)**4) > 2**3 and F(3,4)**2 > F(1,2)
    print("Energy, absorption, two geometric sums, circle and cover exponents agree")


def sum_squares(n):
    return n*(n+1)*(2*n+1)//6


def large_levels():
    # A regular 6m-gon. C consists of 0,...,m-1 and the m anchors are (i,i+1).
    # Signed displacement d has overlap and anchor multiplicity m-|d|.
    for power in (12,30,128,256):
        m = 2**power
        n, j, E = 6*m, 1, m
        k = F(m**3,12000*j*n*n)
        P = F(E*E*m**3,6000*j*n*n)
        all_matches = (m-1)**2+2*sum_squares(m-2)
        assert P <= all_matches <= m**3+2*sum_squares(m-1)
        t = k
        sum_t, num, last, levels = F(0), 0, None, 0
        while t <= m:
            lo, hi = max(1,ceil(t)), min(m,ceil(2*t)-1)
            if last is not None:
                assert lo == last+1 or hi < lo
            st = max(0, 2*(hi-lo+1)-int(lo <= m <= hi))
            if st:
                last = hi
                num += st
                sum_t += t*t*st
                # h=m and log(2n)>1. The h term alone suffices here with constant 4.
                assert t**5*st**2 <= 4*m**7
            t *= 2
            levels += 1
        first = max(1,ceil(k))
        assert num == 2*(m-first)+1 and last == m
        assert 24*j*sum_t >= P/2
        # The test constant 4 here only selects branches for a numerical exercise.
        regime = "low" if k<2 else "unabsorbed" if k**5<=4*m**3*n else "absorbed"
        print("Compressed regular polygon m=2^p, levels, regime",power,levels,regime)


def thresholds():
    C1 = 512
    C2 = (36*(C1+1))**3
    for H in (F(1),F(3,2),F(127,11),F(1024),F(2**120)):
        m = ceil(C2*H**7)
        Q = H*m/2
        num_radii = ceil(2*H)
        assert 2*H <= num_radii <= 3*H and F(num_radii*m,2) >= 2*Q
        # Each of the two union error terms is strictly below Q/2.
        assert (18*C1)**3*H**7 < m and 18*C1*H**3 < m
        assert m**8 >= 2**7*C2*Q**7
    for n in (1,2,3,4,12,144,2**72,12**56):
        for j in (1,2,7):
            for b in {0,n,n//(12*j),(n//(12*j))+1}:
                if 12*j*b > n:
                    assert j > F(n,12*(b+1))
                else:
                    assert n-6*j*b >= F(n,2)


def hull(S):
    points = sorted(S)
    if len(points) <= 2:
        return points

    def half(ordered):
        h = []
        for x,y in ordered:
            while len(h) >= 2:
                (a,b),(c,d) = h[-2:]
                if (c-a)*(y-d) > (d-b)*(x-c):
                    break
                h.pop()
            h.append((x,y))
        return h
    return half(points)[:-1]+half(reversed(points))[:-1]


def sector(v):
    x,y = v
    # Eight half-open sectors of width pi/4. Axis equality belongs to its CCW sector.
    if x > 0 and y >= 0:
        return int(y >= x)
    if y > 0 and x <= 0:
        return 2+int(-x >= y)
    if x < 0 and y <= 0:
        return 4+int(-y >= -x)
    return 6+int(x >= -y)


def chains(polygon):
    if len(polygon) < 3:
        return [polygon]
    edges = [(q[0]-p[0],q[1]-p[1]) for p,q in zip(polygon,polygon[1:]+polygon[:1])]
    sectors = list(map(sector,edges))
    i = sectors.index(min(sectors))
    while sectors[i-1] == sectors[i]:
        i = (i-1) % len(sectors)
    out, last = [], -1
    for k in range(i,i+len(sectors)):
        t = k % len(sectors)
        assert sectors[t] >= last
        if sectors[t] != last:
            out.append([])
        out[-1].append(polygon[t])
        last = sectors[t]
    assert len(out) <= 8 and sum(map(len,out)) == len(polygon)
    return out


def grid():
    A = [(i,j) for i in range(41) for j in range(41)]
    n = len(A)
    def distance(p,q):
        return (p[0]-q[0])**2+(p[1]-q[1])**2
    edges = []
    counts = Counter()
    for p,q in combinations(A,2):
        d = distance(p,q)
        counts[d] += 1
        if d == 1:
            edges.append((p,q))
    ranks = {d:i for i,d in enumerate(sorted(counts),1)}
    for p in A:
        deg = Counter(distance(p,q) for q in A if q != p)
        assert all(v <= 6*ranks[d] for d,v in deg.items())
    p,q = A[0],A[-1]
    lenses = Counter((distance(p,x),distance(q,x)) for x in A if x not in (p,q))
    assert max(lenses.values()) <= 2
    left, layers = set(A),[]
    while left:
        C = hull(left)
        layers.append(chains(C))
        left.difference_update(C)
    j = min(ranks[d] for d in counts if counts[d] > n)
    R = sum(v <= n for v in counts.values())
    assert j == 1 and j <= R+1 and len(edges) > n
    chosen = edges[:n]
    for L in (1, len(layers)//2, len(layers)-1, len(layers)):
        owner = {p:(layer_id,part_id) for layer_id,layer in enumerate(layers[:L])
                 for part_id,part in enumerate(layer) for p in part}
        b = n-len(owner)
        assigned = Counter()
        for p,q in chosen:
            if p in owner:
                assigned[owner[p]] += 1
            elif q in owner:
                assigned[owner[q]] += 1
        assert n-sum(assigned.values()) <= 6*j*b
        if 12*j*b <= n:
            assert max(assigned.values())*24*L >= n
        else:
            assert 12*(b+1)*(R+1) > n
        # log(2n)>1. This instance satisfies the powered filing bounds with c=1.
        assert L**56*(R+1)**64 >= n
        print("Lattice n,q,R,first-rich edges,L,b,most assigned",
              n,len(counts),R,len(edges),L,b,max(assigned.values(),default=0))
    for n in range(1,4097):
        for q in (0,1,(n-1)//2,n):
            if n <= 2*q*q+2:
                assert 2*(q+1)**2 >= n
    # A center with the six vertices at unit distance in Eisenstein coordinates.
    shell = {(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)}
    assert len(shell) == 6 and all(x*x+x*y+y*y == 1 for x,y in shell)


if __name__ == "__main__":
    polynomial_identities()
    exponents()
    large_levels()
    thresholds()
    grid()
