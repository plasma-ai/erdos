"""Exact finite checks for the convex, anchor, and motion arguments."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, gcd, isqrt


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def norm(v):
    return v[0] ** 2 + v[1] ** 2


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


def circle_points(radius):
    pts = set()
    for x in range(-radius, radius + 1):
        y = isqrt(radius**2 - x*x)
        if x*x + y*y == radius**2:
            pts.update(((x, y), (x, -y)))
    return sorted(pts)


def convex_checks(points):
    m = len(points)
    diff = Counter(sub(p, q) for p in points for q in points)
    energy = sum(v*v for v in diff.values())
    assert diff.pop((0, 0)) == m and max(diff.values()) <= 2
    assert energy <= 3*m*m - 2*m
    counts = Counter(norm(sub(p, q)) for p, q in combinations(points, 2))
    rank = {d: j for j, d in enumerate(sorted(counts), 1)}
    for p in points:
        degrees = Counter(norm(sub(p, q)) for q in points if q != p)
        assert all(k <= 6*rank[d] for d, k in degrees.items())
    q = len(counts)
    rare = sum(k <= m for k in counts.values())
    assert q >= m//2 and q - rare <= m*(m-1)//(2*(m+1))
    assert m <= 2*q*q + 2 and rare >= 1
    return energy, q, rare


def pinned():
    m = 257
    length, pts = [0], [(0, 0)]
    scale = 2*m
    for i in range(1, m):
        dx, dy = scale**2 - i*i, 2*scale*i
        edge_length = scale**2 + i*i
        assert dx*dx + dy*dy == edge_length**2
        assert dx > 0 and dy*dy < 3*dx*dx
        pts.append((pts[-1][0]+dx, pts[-1][1]+dy))
        length.append(length[-1]+edge_length)
    increments = 0
    for i, p in enumerate(pts):
        d = [norm(sub(p, q)) for q in pts]
        for side in (list(range(i+1, m)), list(range(i-1, -1, -1))):
            for pos, j in enumerate(side):
                for k in side[pos+1:]:
                    arc = abs(length[k] - length[j])
                    gap = 4*(d[k]-d[j])-arc**2
                    assert gap >= 0 and gap*gap >= 16*arc*arc*d[j]
                    increments += 1
    all_d = {norm(sub(p, q)) for p, q in combinations(pts, 2)}
    for r in (scale**2, 2*scale**2, 7*scale**2, 33*scale**2):
        s = 1 + sum(d < r*r for d in all_d)
        for i, p in enumerate(pts):
            occupied = Counter()
            for side in (range(i+1, m), range(i-1, -1, -1)):
                bins = defaultdict(list)
                for j in side:
                    bins[isqrt(norm(sub(pts[j], p)))//r].append(j)
                for t, js in bins.items():
                    start = length[js[0]]
                    assert abs(start-length[js[-1]]) < 2*r
                    parts = Counter(2*abs(length[j]-start)//r for j in js)
                    assert max(parts) < 4 and max(parts.values()) <= 2*s-1
                    occupied[t] += len(js)
            assert max(occupied.values()) <= 8*(2*s-1)
    print("Pinned arc inequalities", increments, "vertices", m)


def deletion():
    m = 640
    r = 16*m**3
    C = [(r*i, i*i) for i in range(m)]
    F0 = [(p, (p[0], p[1]+r)) for p in C[::16]]
    # All cluster differences are distinct and less than r.
    cluster = [(2*m*m*i+i*i, -10*r) for i in range(m)]
    A = C + [v for _, v in F0] + cluster
    distances = {norm(sub(p, q)) for p, q in combinations(A, 2)}
    q, M, E = len(distances), 8, len(F0)
    T = ceil(F(12*M*q, m)) + 1
    bins = Counter(isqrt(d)//r for d in distances)
    bad = {i for i, count in bins.items() if count > T}
    enlarged = {j for i in bad for j in (i-1, i, i+1) if j >= 0}
    assert 0 in bad and len(bad)*T <= q and 12*M*q <= T*m
    types, survivors = Counter(), []
    for p, v in F0:
        lost, kept = 0, 0
        for x in C:
            d1, d2 = norm(sub(x, p)), norm(sub(x, v))
            a, b = isqrt(d1)//r, isqrt(d2)//r
            assert abs(a-b) <= 1
            if d1 and a in enlarged:
                lost += 1
                continue
            sign = cross(sub(v, p), sub(x, p))
            if sign:
                assert a not in bad and b not in bad
                types[d1, d2, sign > 0] += 1
                kept += 1
        assert lost*T <= 3*M*q and kept*2 >= m
        survivors.append(kept)
    assert len(types) <= 6*q*T
    matches = sum(t*t for t in types.values())
    assert matches*24*q*T >= E*E*m*m
    print("Deletion n,m,E,q,T,bad,least retained,types,matches",
          len(A), m, E, q, T, sorted(bad), min(survivors), len(types), matches)


def regular_anchors(N=1260, j=3):
    m = N//6 + 1
    C = set(range(m))
    anchors = [(p, (p + d) % N) for p in sorted(C) for d in (j, -j)]
    E, q = len(anchors), N//2
    T = ceil(F(240*j*N, m)) + 1
    assert q <= T and E <= min(N, 6*j*m)
    types = Counter()
    for p, v in anchors:
        for x in C - {p, v}:
            u, w = (x-p) % N, (x-v) % N
            types[min(u, N-u), min(w, N-w), (v-p) % N < u] += 1
    f, nu = Counter(), {}
    for (p, v), (a, b) in product(anchors, repeat=2):
        if (v-p) % N == (b-a) % N:
            key = ("rotation", (a-p) % N)
            if key not in nu:
                nu[key] = sum((x+key[1]) % N in C for x in C)
        else:
            key = ("two intersections", tuple(sorted(((p, a), (v, b)))))
            nu[key] = 1 + int(v in C and b in C)
        f[key] += 1
    assert sum(f.values()) == E*E
    assert all(v <= min(E, 6*j*nu[g]) for g, v in f.items())
    assert len(types)*m <= 1452*j*N*N
    matches = sum(v*v for v in types.values())
    overlap = sum(v*nu[g] for g, v in f.items())
    assert matches <= overlap
    assert matches*6000*j*N*N >= E*E*m**3
    kappa = F(m, 24*q*(ceil(F(12*8*(2*j-1)*q, m))+1))
    rich = [g for g in f if nu[g] >= kappa*m/2]
    assert sum(f[g] for g in rich) >= kappa*E*E/2
    assert len(rich) >= kappa*E/2
    k = F(m**3, 12000*j*N*N)
    dyadic = Counter()
    for g, v in nu.items():
        if v >= k:
            t = k
            while 2*t <= v:
                t *= 2
            dyadic[t] += 1
    assert E*E*k <= 24*j*sum(t*t*s for t, s in dyadic.items())
    print("Regular anchors N,m,E,types,matching pairs,motions,overlap bound",
          N, m, E, len(types), matches, len(f), overlap)


# A direct motion is (real and imaginary parts of a and b, common denominator)
# acting by z -> az+b. Normalize to make equality and counting exact.
def normalized(a, b, c, d, den):
    t = gcd(a, b, c, d, den)
    return a//t, b//t, c//t, d//t, den//t


def motion(p, q, u, v):
    x, y = sub(q, p)
    X, Y = sub(v, u)
    den = x*x + y*y
    a, b = x*X+y*Y, x*Y-y*X
    return normalized(a, b, den*u[0]-a*p[0]+b*p[1],
                       den*u[1]-b*p[0]-a*p[1], den)


def compose(g, h):
    a, b, c, d, D = g
    e, f, u, v, W = h
    return normalized(a*e-b*f, a*f+b*e, a*u-b*v+c*W, b*u+a*v+d*W, D*W)


def inv(g):
    a, b, c, d, D = g
    return normalized(a*D, -b*D, -a*c-b*d, b*c-a*d, D*D)


def image(g, p):
    a, b, c, d, D = g
    X, Y = a*p[0]-b*p[1]+c, b*p[0]+a*p[1]+d
    return None if X % D or Y % D else (X//D, Y//D)


def motion_checks(C, quadratic_sample=False):
    m = len(C)
    C = set(C)
    seg = defaultdict(list)
    for p, q in product(C, repeat=2):
        if p != q:
            seg[norm(sub(p, q))].append((p, q))
    all_counts = Counter()
    for same in seg.values():
        for (p, q), (u, v) in product(same, repeat=2):
            all_counts[motion(p, q, u, v)] += 1
    all_nu = {}
    for g, v in all_counts.items():
        k = sum(image(g, p) in C for p in C)
        assert k*(k-1) == v
        all_nu[g] = k
    tail = {t: sum(k >= t for k in all_nu.values()) for t in range(2, m+1)}
    G = max(F(t*t*count, m**3) for t, count in tail.items())
    S0 = sorted(all_nu, key=lambda g: (-all_nu[g], g))
    S = S0[:m*m if quadratic_sample else 5*m]
    inverses = {g: inv(g) for g in S}
    one = (1, 0, 0, 0, 1)
    assert all(compose(g, inverses[g]) == one for g in S)
    roots = {g: {p for p in C if image(g, p) in C} for g in S}
    quot, prod = Counter(), Counter()
    for g, h in product(S, repeat=2):
        quot[compose(g, inverses[h])] += 1
        prod[compose(g, h)] += 1
    energy = sum(r*r for r in quot.values())
    energy_star = sum(r*r for r in prod.values())
    assert energy_star <= energy
    # Count nonvertical lines by their common source for a fixed member.
    V = max(Counter((F(a,D), F(b,D)) for a,b,c,d,D in S).values())
    diffs = Counter(sub(p,q) for p,q in product(C,repeat=2))
    for a,b,D in {(a//v,b//v,D//v) for a,b,c,d,D in S for v in [gcd(a,b,D)]}:
        mixed = Counter((D*q[0]-a*p[0]+b*p[1], D*q[1]-b*p[0]-a*p[1])
                        for p,q in product(C,repeat=2))
        scaled = Counter({(a*x-b*y,b*x+a*y):v for (x,y),v in diffs.items()})
        mixed_energy = sum(v*v for v in mixed.values())
        assert mixed_energy == sum(v*scaled[D*x,D*y] for (x,y),v in diffs.items())
        assert mixed_energy <= sum(v*v for v in diffs.values())
    H = 1
    for g in S:
        centers = Counter()
        for h in S:
            a, b, c, d, D = compose(inverses[g], h)
            if a == D and b == 0:
                continue
            B = (D-a)**2 + b*b
            centers[F(c*(D-a)-d*b, B), F(d*(D-a)+c*b, B)] += 1
        H = max(H, 1 + max(centers.values(), default=0))
    circle_triples = Counter()
    for p, q, r in combinations(sorted(C), 3):
        x, y = sub(q, p)
        X, Y = sub(r, p)
        D = 2*(x*Y-y*X)
        i, j = norm(q)-norm(p), norm(r)-norm(p)
        u, v = F(i*Y-j*y,D), F(x*j-X*i,D)
        circle_triples[u, v, (p[0]-u)**2+(p[1]-v)**2] += 1
    h = max(t for t in range(3,m+1) if t*(t-1)*(t-2) <= 6*max(circle_triples.values()))
    s, k = len(S), min(all_nu[g] for g in S)
    assert V*k*k <= 3*m*m and H*(k-1) <= m*h
    # Unknown absolute constants in the two outside estimates are left symbolic
    # in the proof. For this sample, the affine inequality even holds with 1.
    excess = max(energy,energy_star)-H*s*s
    assert excess <= 0 or excess*excess <= V*s**5
    nu = {g: all_nu[g] if g in all_nu else sum(image(g,p) in C for p in C)
          for g in quot}
    common = sum(len(roots[g] & roots[h]) for g, h in product(S, repeat=2))
    weighted = sum(quot[g]*v for g,v in nu.items())
    second = sum(v*v for v in nu.values())
    third = sum(v**3 for v in nu.values())
    assert k*k*s*s <= m*common <= m*weighted
    assert weighted**2 <= energy*second
    assert second <= s*s + 4*G*m**3*(m.bit_length()-1)
    assert third <= s*s + 3*G*m**4
    assert k**6*s**4 <= m**3*third*energy
    print("Motion set m,h,#(overlap>=2),s,k,V,H,E,E*,one-point quotients,G(sample)",
          m,h,len(all_nu),s,k,V,H,energy,energy_star,sum(v == 1 for v in nu.values()),G)


def witnesses():
    m = 41
    P = set(range(m))
    lhs = sum(x+1 in P for x in P)
    assert (lhs, len(P)) == (40, 41)
    N = 1009
    pairs = {(i, (i+a) % N) for i in range(N) for a in range(N)}
    pairs.add(("center", "center"))
    assert len(pairs) == N*N + 1 < N*(N+1)
    print("Common-source and center witnesses", lhs, len(P), len(pairs), N*(N+1))

    def ratios(X,Y):
        rep = Counter()
        for (u,v),(x,y) in product(X,Y):
            a,b,d = u*x+v*y,v*x-u*y,x*x+y*y
            common = gcd(a,b,d)
            rep[a//common,b//common,d//common] += 1
        return rep
    P = {(0,0),*circle_points(65)}
    z = (0,0)
    for target in ((0,0),(65,0),(23,-4)):
        X = {sub(p,target) for p in P if p != target}
        Y = {sub(p,z) for p in P if p != z}
        xx,yy,mixed = ratios(X,X),ratios(Y,Y),ratios(X,Y)
        energy = sum(v*v for v in mixed.values())
        assert energy == sum(v*yy[a] for a,v in xx.items())
        assert energy**2 <= sum(v*v for v in xx.values())*sum(v*v for v in yy.values())
        for (a,b,d), count in mixed.items():
            if a*a+b*b != d*d:
                continue
            u,v = target
            g = normalized(a,b,d*u,d*v,d)
            actual = sum(image(g,p) in P for p in P)
            assert actual == count+int(target in P)


if __name__ == "__main__":
    for radius in (5, 65, 1105, 32045):
        C = circle_points(radius)
        print("Integer circle r,m,energy,q,R", radius,len(C),*convex_checks(C))
    pinned()
    deletion()
    regular_anchors()
    motion_checks(circle_points(65))
    motion_checks([(i, i*i) for i in range(-12, 13)], quadratic_sample=True)
    witnesses()
