"""Independent arithmetic checks for the referee report. Run with python3 -I -S -B verify.py."""

from array import array
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm, prod


LIMIT = 2**20
SCALE = 10**18


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def unit_log(x):
    """Rational enclosures of log(x), 1 <= x <= 2, by its atanh series."""
    z = (x - 1) / (x + 1)
    z2 = z * z
    power = z
    total = F(0)
    for j in range(32):
        total += 2 * power / (2*j + 1)
        power *= z2
    return total, total + 2 * power / (65 * (1 - z2))


LOG2 = unit_log(F(2))


@cache
def log_bounds(x):
    x = F(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    unit = x / F(2)**k
    if unit < 1:
        k -= 1
        unit *= 2
    assert 1 <= unit < 2
    lo, hi = unit_log(unit)
    a, b = (LOG2 if k >= 0 else LOG2[::-1])
    return F(floor(SCALE * (k*a + lo)), SCALE), F(ceil(SCALE * (k*b + hi)), SCALE)


def reciprocals(values):
    # Round each summand outward onto a common rational grid.
    lo = hi = 0
    for n in values:
        k, rem = divmod(SCALE, n)
        lo += k
        hi += k + bool(rem)
    return F(lo, SCALE), F(hi, SCALE)


@cache
def factors(n):
    result = []
    d = 2
    while d*d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            result.append((d, e))
        d += 1
    if n > 1:
        result.append((n, 1))
    return result


@cache
def divisors(n):
    return sorted(prod(terms) for terms in product(*(
        [p**k for k in range(e + 1)] for p, e in factors(n))))


@cache
def phi(n):
    return prod((p - 1)*p**(e - 1) for p, e in factors(n))


@cache
def kappa(n):
    value = sum((F(phi(d), d) for d in divisors(n)), F(0))
    fac = factors(n)
    assert value == prod(1 + e*(1-F(1, p)) for p, e in fac)
    assert sum(phi(d) for d in divisors(n)) == n
    assert value <= len(divisors(n)) == prod(e+1 for p, e in fac)
    assert len(divisors(n)) <= 2**sum(e for p, e in fac)
    return value


def finite_count(classes, twice_cutoff):
    # Work in units of point counts, i.e. multiply each mass c_i by T.
    classes = [(q, a % q) for q, a in classes]
    T = F(twice_cutoff, 2)
    end = floor(T)
    owners = bytearray(end+1)
    weights = []
    faces = defaultdict(int)
    period = lcm(*(q for q, a in classes))
    z = [0]*period
    covered = bytearray(period)
    for q, a in classes:
        weight = 0
        for n in range(q+a, end+1, q):
            if not owners[n]:
                owners[n] = 1
                weight += 1
        weights.append(weight)
        for d in divisors(q):
            faces[d, a % d] += weight
        for h in range(a, period, q):
            covered[h] = 1
            z[h] += q*weight
    total = sum(weights)
    if end <= 100:
        for n in range(1, end+1):
            assert owners[n] == any(n >= q and n % q == a for q, a in classes)
    for (d,b), mass in faces.items():
        assert mass <= max(0, (end-b)//d) <= T/d
    first = sum(z)
    second = sum(w*w for w in z)
    assert first == period*total
    pairs = 0
    for (q,a), left in zip(classes,weights):
        for (s,b), right in zip(classes,weights):
            g = gcd(q,s)
            if (a-b) % g == 0:
                pairs += g*left*right
    assert second == period*pairs
    face_energy = sum(phi(d)*mass**2 for (d,b), mass in faces.items())
    weighted = sum((w*kappa(q) for (q,a), w in zip(classes,weights)), F(0))
    assert weighted == sum((F(phi(d)*mass,d) for (d,b),mass in faces.items()), F(0))
    assert pairs <= face_energy <= T*weighted
    beta = F(sum(covered), period)
    assert total**2 <= beta*pairs <= beta*T*weighted
    max_kappa = max((kappa(q) for q,a in classes), default=0)
    rank = max((sum(e for p,e in factors(q)) for q,a in classes), default=0)
    assert total <= T*beta*max_kappa <= T*beta*2**rank
    return total, beta, pairs/T**2, face_energy/T**2


def check_finite_lemma():
    for q in range(1,65):
        for a in range(q):
            for twice_T in (1,2*q-1,2*q,2*(q+a)-1,2*(q+a),4*q+2*a+1):
                T = F(twice_T,2)
                direct = sum(n >= q and n % q == a for n in range(1,floor(T)+1))
                assert direct == max(0,floor((T-a)/q)) <= T/q
    for q in range(1,25):
        for s in range(1,25):
            g = gcd(q,s)
            P = lcm(q,s)
            residues = {(h % q,h % s) for h in range(P)}
            assert len(residues) == P and q*s == g*P
            for a in range(q):
                for b in range(s):
                    assert ((a,b) in residues) == ((a-b) % g == 0)
    choices = [(q,a) for q in range(1,5) for a in range(q)]
    cutoffs = (2, 3, 8, 15, 24, 51, 129)
    for mask in range(1 << len(choices)):
        family = [pair for i,pair in enumerate(choices) if mask >> i & 1]
        for twice_T in cutoffs:
            finite_count(family, twice_T)
    assert finite_count([(2,0),(2,1)],8) == (3,1,F(5,8),F(7,8))
    for q in range(1,16385):
        kappa(q)
    for n in range(1,257):
        assert phi(n) == sum(gcd(j,n) == 1 for j in range(1,n+1))
    family = []
    for i,q in enumerate(divisors(55440)):
        if q >= 6:
            a = (7*i*i+3*i-q//3) % q
            family.append((q,a-3*q))
            if i % 3 == 0:
                family.extend([(q,a+1),(q,a)])
    total,beta,_,_ = finite_count(family,2_000_007)
    print("finite lemma:", 2**len(choices)*len(cutoffs), "small tests;",
          len(family), "classes, period 55440, T=2000007/2:", total,beta)

    # Optional harmonic half of the lemma. Give each point its exact weight.
    N = 256
    H = [F(0)]
    for n in range(1,N+1):
        H.append(H[-1]+F(1,n))
    for d in range(1,N+2):
        for b in range(d):
            value = sum((F(1,n) for n in range(b+d,N+1,d)),F(0))
            assert value <= H[N//d]/d <= H[N]/d
    for classes in ([],[(1,0)],[(2,0),(2,1)],family[::7]):
        beta = finite_count(classes,2*N)[1]
        mask = mask_classes(classes,N,delayed=True)
        B_mass = sum((F(1,n) for n in range(1,N+1) if mask[n]),F(0))
        assert B_mass <= beta*H[N]*max((kappa(q) for q,a in classes),default=0)


def arithmetic_tables():
    smallest = array('I',range(LIMIT+1))
    for p in range(2,isqrt(LIMIT)+1):
        if smallest[p] == p:
            for n in range(p*p,LIMIT+1,p):
                if smallest[n] == n:
                    smallest[n] = p
    primes = [p for p in range(2,LIMIT+1) if smallest[p] == p]
    sf = bytearray([1])*(LIMIT+1)
    for p in primes:
        if p*p > LIMIT:
            break
        for n in range(p*p,LIMIT+1,p*p):
            sf[n] = 0
    powerful = []
    ranks = bytearray([255])*(LIMIT+1)
    groups = [[] for j in range(8)]
    for n in range(1,LIMIT+1):
        x = n
        m = t = a = b = 1
        omega = big_omega = rank = 0
        while x != 1:
            p = smallest[x]
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            omega += 1
            big_omega += e
            if e == 1:
                t *= p
                rank += 1
            else:
                m *= p**e
                if e % 2:
                    b *= p
                    a *= p**((e-3)//2)
                else:
                    a *= p**(e//2)
        assert n == m*t and gcd(m,t) == 1 and sf[t]
        assert m == a*a*b**3 and sf[b] and rank <= omega <= big_omega
        assert bool(sf[n]) == (m == 1)
        if t == 1:
            powerful.append(n)
        if m == 1:
            ranks[n] = rank
            groups[rank].append(n)
    generated = []
    b = 1
    while b**3 <= LIMIT:
        if sf[b]:
            generated.extend(a*a*b**3 for a in range(1,isqrt(LIMIT//b**3)+1))
        b += 1
    assert sorted(generated) == powerful
    assert groups[0] == [1] and groups[1] == primes
    return primes,powerful,ranks,groups


def summation_by_parts(Y,X,rank,ranks):
    Y, X = F(Y), F(X)
    count = sum(ranks[n] <= rank for n in range(1,floor(Y)+1))
    initial = count
    integral = direct = F(0)
    last = Y
    for n in range(floor(Y)+1, floor(X)+1):
        integral += count*(1/last-F(1,n))
        if ranks[n] <= rank:
            direct += F(1,n)
            count += 1
        last = F(n)
    integral += count*(1/last-1/X)
    assert direct == count/X - initial/Y + integral
    assert direct <= count/X + integral


def check_estimates(primes,powerful,ranks,groups):
    tail_sum = sum((F(1,m) for m in powerful), F(0))
    assert tail_sum <= 3
    prime_bits = 0
    for p in primes:
        prime_bits += p.bit_length()
        assert prime_bits*LOG2[1] <= 3*p
    for T in (1,2,16,81,257,4096,65536,LIMIT):
        power = powerful[:bisect_right(powerful,T)]
        assert len(power)**2 <= 9*T
        tail = tail_sum - sum((F(1,m) for m in power),F(0))
        assert T*tail**2 <= 36
        L0 = lcm(*power)
        assert L0 <= prod(power) <= T**len(power)
        prime_powers = []
        for p in primes:
            if p*p > T:
                break
            v = p*p
            while v*p <= T:
                v *= p
            prime_powers.append(v)
        assert L0 == prod(prime_powers)
        plo,phi_upper = reciprocals(primes[:bisect_right(primes,T)])
        h_lower = log_bounds(log_bounds(3*T)[0])[0]
        assert 1 + phi_upper <= 64*h_lower
        lower = upper = F(0)
        count = 0
        for r,group in enumerate(groups):
            size = bisect_right(group,T)
            add_lo,add_hi = reciprocals(group[:size])
            lower += add_lo
            upper += add_hi
            count += size
            assert upper <= (64*h_lower)**r
            if r != 1:
                assert upper <= (1+plo)**r
            else:
                assert (lower,upper) == (1+plo,1+phi_upper)
            if r and T > 1:
                assert count*log_bounds(T)[1] <= 7*T*(1+plo)**(r-1)
        if T < 16:
            continue
        root = isqrt(T)
        for Y in (root + (root*root < T), T//2, T-1):
            upper = F(0)
            for r,group in enumerate(groups):
                upper += reciprocals(group[bisect_right(group,Y):bisect_right(group,T)])[1]
                if r:
                    rhs = 7*(1+plo)**(r-1)*(1/log_bounds(T)[1]
                                    + log_bounds(F(T,Y))[0]/log_bounds(Y)[1])
                    assert upper <= rhs
                else:
                    assert upper == 0
    # Verify the coefficient of log(p) in both prime sums, for every p and r.
    for p in primes:
        lhs = [0]*len(groups)
        rhs_coprime = [0]*len(groups)
        for n in range(p,LIMIT+1,p):
            if ranks[n] != 255:
                lhs[ranks[n]] += 1
        for m in range(1,LIMIT//p+1):
            if ranks[m] != 255 and m % p != 0:
                rhs_coprime[1+ranks[m]] += 1
        assert lhs == rhs_coprime
        total_left = total_right = 0
        for r in range(1,len(groups)):
            total_left += lhs[r]
            total_right += bisect_right(groups[r-1], LIMIT//p)
            assert total_left <= total_right
    for r in range(len(groups)):
        summation_by_parts(64,4096,r,ranks)
        summation_by_parts(F(127,2),F(543,2),r,ranks)
    print("factorizations:", LIMIT, "powerful:", len(powerful), "primes:",len(primes),
          "squarefree:",sum(map(len,groups)))


def scale(T):
    log_lo,log_hi = log_bounds(T)
    assert floor(log_lo) == floor(log_hi)
    return floor(log_lo), log_lo, log_hi


def check_huge_scales(powerful):
    for k in (128,1024,16384,131072,1048576):
        X = 2**k
        M,log_lo,log_hi = scale(X)
        L = lcm(385,*powerful[:bisect_right(powerful,M)])
        assert M <= LIMIT and L**2*log_hi**2 <= X and L*log_lo > 1
        # log(X/Y) = log(L log X). Bound it directly by the upper side of (11) plus log log X.
        log_ratio_hi = log_bounds(L*log_hi)[1]
        sqrt_upper = isqrt(M)+1
        assert log_ratio_hi <= (log_bounds(385)[0] +
                    3*sqrt_upper*log_bounds(2*M)[0] + log_bounds(log_lo)[0])
        print("scale: log2(X), floor(log X), L.bit_length():",k,M,L.bit_length())


def mask_classes(classes, end, *, delayed):
    mask = bytearray(end+1)
    for q,a in classes:
        first = a % q + (q if delayed else 0)
        for n in range(first,end+1,q):
            mask[n] = 1
    return mask


def partition_q(q):
    m = prod(p**e for p,e in factors(q) if e >= 2)
    t = q//m
    return m,t,sum(e == 1 for p,e in factors(q))


def check_fibres(X,K,r,Q,powerful,groups):
    M,log_lo,log_hi = scale(X)
    L = lcm(K,*powerful[:bisect_right(powerful,M)])
    P = lcm(L,*(q for q,a in Q))
    eta_floor = floor(X/log_hi)
    y_floor = floor(X/(L*log_hi))
    assert eta_floor == floor(X/log_lo) and y_floor == floor(X/(L*log_lo))
    small,large = [],[]
    refined = bytearray(X+1)
    active_full = bytearray(P)
    quotient_mask = bytearray(P)
    late_budget = large_budget = F(0)
    for q,a in Q:
        a %= q
        m,t,rank = partition_q(q)
        assert rank <= r
        if m > M:
            large.append((q,a))
            if q <= X:
                large_budget += F(1,q)
            continue
        small.append((q,a))
        assert L % m == 0 and gcd(m,t) == 1
        g = gcd(q,L)
        u = t//gcd(t,L)
        D = lcm(L,q)
        assert D == L*u and u == q//g and q <= D <= L*t
        assert all(e == 1 for p,e in factors(u)) and len(factors(u)) <= r
        if q <= X and t > y_floor:
            late_budget += F(1,q)
        by_fibre = {n % L: n//L for n in range(a,D,q)}
        assert len(by_fibre) == D//q
        for b in range(L):
            assert (b in by_fibre) == ((a-b) % g == 0)
            if b not in by_fibre:
                continue
            c = (((a-b)//g)*pow(L//g,-1,u)) % u if u != 1 else 0
            assert c == by_fibre[b]
            for k in (0,u-1,u,u+1):
                assert (b+L*k >= D) == (k >= u)
            for k in range(c,P//L,u):
                quotient_mask[b+L*k] = 1
            if D <= X:
                for k in range(c,P//L,u):
                    active_full[b+L*k] = 1
        for n in range(a+q,min(X+1,D),q):
            assert q <= n < D <= L*t
            if n > eta_floor:
                assert y_floor < t <= X
        for n in range(D+a,X+1,q):
            refined[n] = 1
    full_small = mask_classes(small,P-1,delayed=False)
    full = mask_classes(Q,P-1,delayed=False)
    old = mask_classes(small,X,delayed=True)
    big = mask_classes(large,X,delayed=True)
    all_old = mask_classes(Q,X,delayed=True)
    assert quotient_mask == full_small
    assert active_full == mask_classes([(q,a) for q,a in small if lcm(L,q) <= X],
                                       P-1,delayed=False)
    assert all(a <= b for a,b in zip(active_full,full_small))
    assert all((s|b) == a and f <= s for s,b,a,f in zip(old,big,all_old,refined))
    wm = {b for b in range(K) if b == 0 or (5*b+1) % 7 < 3}
    w = [b % K in wm for b in range(L)]
    count_w = 0
    footprint = 0
    for b in range(L):
        count = sum(refined[b::L])
        conditional = sum(full_small[b::L])
        active_count = sum(active_full[b::L])
        expected = 0
        last = (X-b)//L
        assert last <= F(X,L)
        for k in range(1,last+1):
            n = b+L*k
            if active_full[n % P] and any(n >= lcm(q,L) and n % q == a
                                           for q,a in small):
                expected += 1
        assert count == expected
        assert count*P <= 2**r * X*active_count <= 2**r * X*conditional
        if w[b]:
            count_w += count
            footprint += conditional
    whole_w = sum(v for n,v in enumerate(full) if w[n%L])
    assert count_w*P <= 2**r * X*footprint <= 2**r * X*whole_w
    lost = sum(a-b for a,b in zip(old,refined))
    lost_late = sum(old[n]-refined[n] for n in range(eta_floor+1,X+1))
    assert sum(big) <= X*large_budget
    assert lost_late <= X*late_budget and lost <= eta_floor+X*late_budget
    rt_lower = late_lower = F(0)
    for group in groups[:r+1]:
        end = bisect_right(group,X)
        rt_lower += reciprocals(group[:end])[0]
        late_lower += reciprocals(group[bisect_right(group,y_floor):end])[0]
    ps = powerful[:bisect_right(powerful,X)]
    ps_tail = sum((F(1,m) for m in ps if m > M),F(0))
    ps_sum = sum((F(1,m) for m in ps),F(0))
    assert large_budget <= ps_tail*rt_lower and late_budget <= ps_sum*late_lower
    truth_w = sum(v for n,v in enumerate(all_old) if w[n%L])
    assert truth_w <= 2**r * F(X*whole_w,P) + X*large_budget + eta_floor + X*late_budget
    print("fibres: X,K,r,L, original, refined, lost, lost above eta*X:",
          X,K,r,L,sum(all_old),sum(refined),lost,lost_late)


def check_approximation(Q, prefix):
    P = lcm(*(q for q,a in Q))
    start = max((q for q,a in Q),default=1)
    end = start+2*P-1
    full = mask_classes(Q,P-1,delayed=False)
    small = mask_classes(prefix,P-1,delayed=False)
    actual = mask_classes(Q,end,delayed=True)
    old = mask_classes(prefix,end,delayed=True)
    candidates = {a%q for q,a in prefix if a%q}
    exceptions = []
    for n in range(1,end+1):
        if (actual[n] and not old[n]) != (actual[n] and not small[n%P]):
            assert n in candidates
            exceptions.append(n)
        if n >= start:
            assert actual[n] == full[n%P] and old[n] == small[n%P]
    assert sum(actual[start:start+P]) == sum(full)
    assert sum(old[start:start+P]) == sum(small)
    assert sum(actual[start:start+P])-sum(old[start:start+P]) == sum(
        b and not a for b,a in zip(full,small))
    return exceptions


def check_systems(powerful,groups):
    Q = []
    for i,q in enumerate(divisors(55440)):
        if q >= 4 and partition_q(q)[2] <= 3:
            a = {4:1,5:0,20:4}.get(q,(q//2+11*i-5) % q)
            Q.append((q,a-2*q))
    for X,K,r in ((100,1,2),(997,35,3),(65537,77,3),(1000003,55,3),
                  (65537,385,0),(65537,385,1)):
        subset = [qa for qa in Q if partition_q(qa[0])[2] <= r]
        check_fibres(X,K,r,subset,powerful,groups)
    # At X=100 the fibre b=0 mod 4 carries 0 and 1 mod 5 at the same quotient modulus.
    assert [{k for k in range(5) if 4*k % q == a} for q,a in ((5,0),(20,4))] == [{0},{1}]
    for prefix in ([],Q[::5],Q):
        check_approximation(Q,prefix)
    assert check_approximation([(2,0),(5,2)],[(5,2)]) == [2]
    assert check_approximation([],[]) == []
    assert check_approximation([(1,-19)],[]) == []
    cover = [(2,0),(3,0),(4,1),(6,1),(12,11)]
    assert all(mask_classes(cover,11,delayed=False))
    survivors = [n for n,v in enumerate(mask_classes(cover,10000,delayed=True)) if n and not v]
    assert survivors == [1,11] and sum(F(1,n) for n in survivors) == F(12,11)
    # Exact discrete partial summation also for survivor counts at positive density.
    for family in ([],[(1,12)],cover,Q[::3]):
        N = 4096
        killed = mask_classes(family,N,delayed=True)
        count = 0
        direct = integral = F(0)
        for n in range(1,N+1):
            if not killed[n]:
                count += 1
                direct += F(1,n)
            if n < N:
                integral += F(count,n*(n+1))
        assert direct == F(count,N)+integral


def check_infinite_examples(primes):
    # Exactly the active part of Q = {2p: p odd prime}, a_(2p) = 2.
    data = []
    for X in (257,4096,1000003,2**21):
        N = X//2
        Q = [(2*p,2) for p in primes if 2 < p <= N]
        removed = mask_classes(Q,X,delayed=True)
        assert sum(removed) == N-1-(N-1).bit_length()
        for m in range(1,N+1):
            survivor = m == 1 or ((m-1) & (m-2)) == 0
            assert bool(removed[2*m]) != survivor
        assert not any(removed[1::2])
        data.append(sum(removed))
    # Each positive n lies in its own full class [n]_(2^(n+2)).
    # A finite truncation already demonstrates the difference in a chosen window.
    X = 4096
    Q = [(2**(n+2),n) for n in range(1,X+1)]
    raw = mask_classes(Q,X,delayed=False)
    delayed = mask_classes(Q,X,delayed=True)
    assert all(raw[1:]) and sum(delayed) <= X//4
    print("infinite 2p family: counts for 257,4096,1000003,2^21:",data)


if __name__ == "__main__":
    check_finite_lemma()
    primes,powerful,ranks,groups = arithmetic_tables()
    check_estimates(primes,powerful,ranks,groups)
    check_huge_scales(powerful)
    check_systems(powerful,groups)
    check_infinite_examples(primes)
    print("All checks passed.")
