"""Sampled exact checks for the whole-claim review of L293.

These checks are attacks, not a proof: the claim's upper bound is asymptotic,
so no finite range can confirm or refute it. The script checks, in exact
integer arithmetic, for every integer n with 2 <= n <= N:

  1. the finite clause of the statement, P(n) <= h(n), which a single n can
     refute, together with h(n) <= n + 1 (proof page, Section 3);
  2. the problem page's sample values h(2) = 3, h(3) = 3, P(3) = 2,
     h(86) = 5 and P(86) = 3, which fix the reading used in the consequence;
  3. how often h(n) exceeds max{P(n), floor(A (log n)^2)} for A just above 4
     (A = 4 + 10^-6), reported for information only.

h(n) is computed from its definition: g starts at 2^n - 1 and is replaced by
gcd(g, M^n - 1) for M = 3, 4, ...; since gcd(g, M^n - 1) = gcd(g, (M^n - 1)
mod g), each step uses pow(M, n, g). floor(A (log n)^2) is computed with
50-digit decimal logarithms and is checked to be at least 10^-20 away from an
integer, so the floor is certified; the script stops with an error otherwise.

Usage: python3 -I sampled_checks.py [N]   (default N = 3000)
Exit status 0 when checks 1 and 2 pass, 1 otherwise.
"""

import sys
from decimal import Decimal, getcontext
from math import gcd

getcontext().prec = 50


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            return False
        d += 2
    return True


def h_of(n):
    g = 2**n - 1
    m = 2
    while g != 1:
        m += 1
        g = gcd(g, (pow(m, n, g) - 1) % g)
    return m


def p_of(n):
    best = 2
    for d in range(1, n + 1):
        if n % d == 0 and is_prime(d + 1):
            best = max(best, d + 1)
    return best


def floor_bound(a, n):
    x = a * Decimal(n).ln() ** 2
    f = int(x)
    if x - f < Decimal("1e-20") or (f + 1) - x < Decimal("1e-20"):
        raise RuntimeError(f"floor of A (log n)^2 not certified at n = {n}")
    return f


def main():
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    a = Decimal(4) + Decimal("1e-6")
    failures = []
    exceed = []
    equal_count = 0
    worst = (0.0, None, None, None)
    for n in range(2, n_max + 1):
        h, p = h_of(n), p_of(n)
        if not p <= h <= n + 1:
            failures.append(f"n={n}: P(n)={p}, h(n)={h} violates P(n) <= h(n) <= n+1")
        if h == p:
            equal_count += 1
        elif n >= 3:
            ratio = h / float(Decimal(n).ln() ** 2)
            if ratio > worst[0]:
                worst = (ratio, n, h, p)
        b = floor_bound(a, n)
        if h > max(p, b):
            exceed.append((n, h, p, b))
    for n, h_exp in {2: 3, 3: 3, 86: 5}.items():
        if h_of(n) != h_exp:
            failures.append(f"n={n}: got h={h_of(n)}; expected h={h_exp}")
    for n, p_exp in {3: 2, 86: 3}.items():
        if p_of(n) != p_exp:
            failures.append(f"n={n}: got P={p_of(n)}; expected P={p_exp}")
    print(f"range: 2 <= n <= {n_max}")
    print(f"check 1 (P(n) <= h(n) <= n+1): {'pass' if not any('violates' in f for f in failures) else 'FAIL'}")
    print(f"check 2 (problem page values h(2)=3, h(3)=3, P(3)=2, h(86)=5, P(86)=3): "
          f"{'pass' if not any('expected' in f for f in failures) else 'FAIL'}")
    print(f"n with h(n) = P(n): {equal_count} of {n_max - 1}")
    print(f"info: largest h(n)/(log n)^2 over 3 <= n with h(n) > P(n): "
          f"{worst[0]:.4f} at n={worst[1]} (h={worst[2]}, P={worst[3]})")
    print(f"info: n with h(n) > max(P(n), floor(A (log n)^2)), A = 4 + 1e-6: {len(exceed)}")
    for n, h, p, b in exceed[:20]:
        print(f"  n={n}: h={h}, P={p}, floor(A (log n)^2)={b}")
    for f in failures:
        print("FAILURE:", f)
    sys.exit(1 if failures else 0)


main()
