"""Checks of the E0030 lower bound h(N) >= sqrt(N+1) - (11/25)(N+1)^(1/4) log(N+1).

Run with: python3 -I check_small.py

1. The constants of step 2 of the derivation, in 60-digit decimal arithmetic.
2. The least N with x(N) >= 4, where x(N) is the right side of the bound.
3. Exact h(N) for small N by exhaustive search.
4. Bose's sets Bose_2(p, theta, 1) built in GF(p^2) for small primes p, with
   their size and Sidon property checked as integers and modulo p^2 - 1.
5. For every N from 0 to N_MAX, the best of the exact value (small N) and the
   Bose bound (largest prime p with p^2 - 1 <= N) against the right side.
"""

import math
from decimal import Decimal, getcontext

getcontext().prec = 60

C = Decimal(11) / Decimal(25)  # the constant 11/25 of the statement
N_MAX = 2_000_000  # per-N check range
H_EXACT_MAX = 60  # exact h(N) for N up to this


def rhs(N):
    """Right side of the statement at N, as a 60-digit Decimal."""
    M = Decimal(N + 1)
    return M.sqrt() - C * M.sqrt().sqrt() * M.ln()


def x_of_y(y):
    """x = y - (22/25) sqrt(y) log y, as a 60-digit Decimal."""
    y = Decimal(y)
    return y - Decimal(22) / Decimal(25) * y.sqrt() * y.ln()


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


# ---------------------------------------------------------------- 1. constants


def report_constants():
    print("== step 2 constants ==")
    x11 = x_of_y(11)
    print("x at N=120 (y=11):            ", x11)
    print("x at N=119 (y=sqrt 120):      ", x_of_y(Decimal(120).sqrt()))
    print("rhs(120) - x(11) (must be 0): ", rhs(120) - x11)
    frac = (Decimal(11).ln() + 2) / (2 * Decimal(11).sqrt())
    print("(log 11 + 2)/(2 sqrt 11):     ", frac)
    print("(22/25) * that:               ", Decimal(22) / Decimal(25) * frac)
    # (log y + 2)/(2 sqrt y) at y = 1: the value bounding the fraction on y >= 1
    print("(22/25)*(log 1 + 2)/(2 sqrt 1):", Decimal(22) / Decimal(25))
    least = next(N for N in range(0, 1000) if rhs(N) >= 4)
    print("least N with x(N) >= 4:       ", least)
    print()


# ------------------------------------------------------------- 2. exact h(N)


def exact_h(limit):
    """Exact h(N) for 0 <= N <= limit.

    h(N) = h(N-1) + 1 exactly when some Sidon set of size h(N-1) + 1 lies in
    {1..N} and uses both 1 and N (a set that misses N lies in {1..N-1}, and a
    set that misses 1 translates down into {1..N-1}). Otherwise h(N) = h(N-1).
    """
    h = [0, 1]
    for N in range(2, limit + 1):
        m = h[-1] + 1
        h.append(m if sidon_with_ends(N, m) else m - 1)
    return h


def sidon_with_ends(N, m):
    """Is there a Sidon set of size m in {1..N} containing 1 and N?

    Works with differences: a set is Sidon exactly when its positive
    differences are distinct. Elements are chosen in increasing order.
    """
    if m <= 2:
        return N >= m
    first, last = 1, N
    if last - first == 0:
        return False
    diffs = {last - first}
    chosen = [first]

    def extend(start):
        if len(chosen) == m - 1:
            return True
        need = m - 1 - len(chosen)  # interior elements still to place
        for a in range(start, last - need + 1):
            new = [a - b for b in chosen] + [last - a]
            if len(set(new)) != len(new) or any(d in diffs for d in new):
                continue
            diffs.update(new)
            chosen.append(a)
            if extend(a + 1):
                return True
            chosen.pop()
            diffs.difference_update(new)
        return False

    return extend(first + 1)


# ----------------------------------------------------------- 3. Bose's sets


def bose_set(p):
    """Bose_2(p, theta, 1) = {a in [1, p^2-1] : theta^a - theta in GF(p)}.

    GF(p^2) is GF(p)[t]/(t^2 - c1 t - c0) for an irreducible quadratic; an
    element u + v t is the pair (u, v).
    """
    # an irreducible monic t^2 - c1 t - c0: no root in GF(p)
    for c1 in range(p):
        for c0 in range(1, p):
            if all((r * r - c1 * r - c0) % p for r in range(p)):
                break
        else:
            continue
        break

    def mul(x, y):
        (a, b), (c, d) = x, y
        # (a + b t)(c + d t) = ac + (ad + bc) t + bd t^2, t^2 = c1 t + c0
        return ((a * c + b * d * c0) % p, (a * d + b * c + b * d * c1) % p)

    def power(x, e):
        r = (1, 0)
        while e:
            if e & 1:
                r = mul(r, x)
            x = mul(x, x)
            e >>= 1
        return r

    order = p * p - 1
    ell = [q for q in primes_upto(order) if order % q == 0]
    for u in range(p):
        for v in range(1, p):
            theta = (u, v)
            if all(power(theta, order // q) != (1, 0) for q in ell):
                break
        else:
            continue
        break

    A = []
    z = (1, 0)
    for a in range(1, order + 1):
        z = mul(z, theta)
        if z[1] == theta[1]:  # theta^a - theta has no t component
            A.append(a)
    return A


def check_bose(pmax):
    print("== Bose's sets ==")
    bad = []
    for p in primes_upto(pmax):
        A = bose_set(p)
        m = p * p - 1
        sums = [a + b for i, a in enumerate(A) for b in A[i:]]
        ok_size = len(A) == p
        ok_range = all(1 <= a <= m for a in A)
        ok_int = len(set(sums)) == len(sums)
        ok_mod = len({s % m for s in sums}) == len(sums)
        if not (ok_size and ok_range and ok_int and ok_mod):
            bad.append(p)
        if p <= 7:
            print(f"p={p}: {A}")
    print(f"primes p <= {pmax}: size p, inside [1, p^2-1], Sidon as integers, "
          f"sums distinct mod p^2-1 -- failures: {bad if bad else 'none'}")
    print()


# --------------------------------------------------------- 4. per-N check


def per_n_check(h):
    print("== per-N check, N = 0 ..", N_MAX, "==")
    primes = primes_upto(int(math.isqrt(N_MAX + 1)) + 2)
    failures = []
    worst_abs = (math.inf, None)  # least LB(N) - rhs(N), N >= 2
    worst_abs_120 = (math.inf, None)  # same, N >= 120
    worst_bose_ratio = (-math.inf, None)  # largest (y - p)/((22/25) sqrt y log y)
    k = -1  # index of the largest prime p with p^2 - 1 <= N
    for N in range(0, N_MAX + 1):
        while k + 1 < len(primes) and primes[k + 1] ** 2 - 1 <= N:
            k += 1
        bose = primes[k] if k >= 0 else 0
        lb = max(bose, h[N] if N < len(h) else 0)
        M = N + 1
        r = math.sqrt(M) - 0.44 * M**0.25 * math.log(M)
        slack = lb - r
        if slack < 1e-6:
            # decide in 60-digit arithmetic
            if Decimal(lb) < rhs(N):
                failures.append((N, lb, float(rhs(N))))
                continue
        if N >= 2 and slack < worst_abs[0]:
            worst_abs = (slack, N)
        if N >= 120 and slack < worst_abs_120[0]:
            worst_abs_120 = (slack, N)
        if bose and N >= 3:
            y = math.sqrt(M)
            ratio = (y - bose) / (0.88 * math.sqrt(y) * math.log(y))
            if ratio > worst_bose_ratio[0]:
                worst_bose_ratio = (ratio, N)
    print("failures (N, lower bound used, rhs):", failures)
    print("least slack, N >= 2:   %.6f at N=%d" % worst_abs)
    print("least slack, N >= 120: %.6f at N=%d" % worst_abs_120)
    print("largest Bose ratio (y-p)/((22/25) sqrt(y) log y), N >= 3: "
          "%.6f at N=%d" % worst_bose_ratio)
    # the same slack measured against the Bose bound alone (the entry's check)
    worst_bose_abs = min(
        (primes[j] - float(rhs(primes[j + 1] ** 2 - 2)), primes[j + 1] ** 2 - 2)
        for j in range(len(primes) - 1)
        if primes[j + 1] ** 2 - 2 <= N_MAX
    )
    print("least slack of the Bose bound alone, N >= 3: %.6f at N=%d"
          % worst_bose_abs)
    print()


def main():
    report_constants()
    h = exact_h(H_EXACT_MAX)
    print("== exact h(N) ==")
    print("N, h(N), rhs(N):")
    for N in range(0, H_EXACT_MAX + 1):
        if N <= 12 or h[N] != h[N - 1]:
            print(f"  {N:3d} {h[N]:3d} {float(rhs(N)):9.5f}")
    print()
    check_bose(200)
    per_n_check(h)


if __name__ == "__main__":
    main()
