"""Independent checks for the L298 review.

Part 1 checks, in exact rational arithmetic, the numerical inequalities that
the proof's constants rest on (Sections 2, 7 and 9 of the proof).

Part 2 is a sanity check of the main term, not a certificate. It counts
N(x, k) = #{m : x < m <= x + k, P(m) > k} by trial-division sieving of the
block (x, x + k] with the primes up to sqrt(x + k), a route that does not use
the proof's cofactor representation, and prints the normalized error
(N - k log(log x / log k)) * log x / k. The proved bound is |.| < 2 only for
x >= (8/delta)^(8/delta), far beyond these x, so the printed values test the
shape of the main term, not the constant. The script exits nonzero if any
Part 1 inequality fails or a Part 2 normalized error reaches 2 in absolute
value, that is, if the count misses the main term by the claimed error
2k/log x or more at some sampled (x, k); such a miss would not refute the
claim below x_0, but it would call for a closer look at the main term.

Part 3 checks the counting step of part (b) at n = 10^7: the number of primes
p > k dividing binom(n, k), found by Legendre's formula over all primes up to
n, must equal N(n - k, k) from the Part 2 sieve (Section 9's bijection); it
exits nonzero on any mismatch. It also prints omega(binom(n, k)) against
k * sum_{k < p < n} 1/p, as information only.

Standard library only. Rerun: python3 -I l298_sanity.py
"""

import math
import sys
from fractions import Fraction as F


def part1():
    failures = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)

    # Section 2: e < 2.72 and e > 2.7 give e^3 < 20.2, e^3 > 19.683 > 18, e^8 > 2824.
    check("e < 2.72 (e = 2.71828...)", math.e < 2.72)
    check("2.72^3 < 20.2", F(272, 100) ** 3 < F(202, 10))
    check("2.7^3 = 19.683 > 18", F(27, 10) ** 3 == F(19683, 1000) and F(19683, 1000) > 18)
    check("2.7^8 > 2824", F(27, 10) ** 8 > 2824)
    check("2824 > 2657", 2824 > 2657)
    check("8/delta > 48 > e^3 for delta < 1/6", 48 > F(202, 10))
    # phi(u_1) >= 4w + 2 - log 18 > 14 - 3 with w > 3 and log 18 < 3.
    check("4*3 + 2 - 3 > 0", 4 * 3 + 2 - 3 > 0)
    # Section 7: boundary, integrals, prime counts, cofactor range, each < k/(4L) at L >= 12.
    L = F(12)
    check("1/(18 L^2) <= 1/(216 L) at L = 12", F(1, 18) / L ** 2 <= F(1, 216) / L)
    check("(9/4)(13/12) = 39/16", F(9, 4) * F(13, 12) == F(39, 16))
    check("39/(16*18) / L^3 < 1/(4L) at L = 12", F(39, 16 * 18) / L ** 3 < F(1, 4) / L)
    check("1.415^2 > 2 (so sqrt 2 < 1.415)", F(1415, 1000) ** 2 > 2)
    check("13 * 1.415 < 18.4", 13 * F(1415, 1000) < F(184, 10))
    check("24 * 3.1415 > 75.3 (pi > 3.1415)", 24 * F(31415, 10000) > F(753, 10) and math.pi > 3.1415)
    check("75.3 > 4 * 18.4", F(753, 10) > 4 * F(184, 10))
    check("(1/4) * 1/18 < 1/4  (prime counts)", F(1, 4) * F(1, 18) < F(1, 4))
    check("3/(18 L^3) < 1/(4L) at L = 12", F(3, 18) / L ** 3 < F(1, 4) / L)
    check("4 * (1/4) + 1 = 2  (C = 2)", 4 * F(1, 4) + 1 == 2)
    check("Buthe reading: 5 * (1/4) + 1 = 9/4", 5 * F(1, 4) + 1 == F(9, 4))
    # Section 9.
    check("(12/11) * 2 + 6/11 = 30/11 < 3  (9.2)", F(12, 11) * 2 + F(6, 11) < 3)
    check("Buthe reading of (9.2): (12/11)(9/4) + 6/11 = 3 (strict via (7.2))", F(12, 11) * F(9, 4) + F(6, 11) == 3)
    check("12/11 + 3/2 < 3  (9.4)", F(12, 11) + F(3, 2) < 3)
    check("log(4/3) < log 2 < 1", math.log(4 / 3) < math.log(2) < 1)
    # Section 8: for sampled alpha in (1, 3/2), delta = min(1/alpha - 2/3, 1 - 1/alpha)/2
    # lies in (0, 1/12] and 2/3 + 2 delta <= 1/alpha <= 1 - 2 delta.
    ok = True
    for num in range(1, 50):
        alpha = 1 + F(num, 100)
        d = min(1 / alpha - F(2, 3), 1 - 1 / alpha) / 2
        ok = ok and 0 < d <= F(1, 12) and F(2, 3) + 2 * d <= 1 / alpha <= 1 - 2 * d
    check("Section 8 delta in (0, 1/12] and window for alpha = 1.01..1.49", ok)
    return failures


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(n + 1) if s[i]]


def count_large(x, k):
    """N(x, k) for integer x by sieving (x, x + k] with primes up to sqrt(x + k)."""
    lo, hi = x + 1, x + k
    r = list(range(lo, hi + 1))
    small = [1] * k
    for p in primes_upto(math.isqrt(hi)):
        start = (-lo) % p
        for i in range(start, k, p):
            v = r[i] // p
            while v % p == 0:
                v //= p
            r[i] = v
            small[i] = p
    # After removing primes <= sqrt(x+k), r is 1 or the single prime factor
    # above sqrt(x+k); otherwise P(m) is the largest small prime removed.
    return sum(1 for v, s in zip(r, small) if (v if v > 1 else s) > k)


def part2():
    bad = []
    cases = [(10 ** 6, 0.95), (10 ** 7, 0.85), (10 ** 8, 0.70), (10 ** 8, 0.75),
             (10 ** 9, 0.68), (10 ** 9, 0.70), (3 * 10 ** 9, 0.68)]
    print("x, k, N, main = k log(log x / log k), (N - main) log x / k")
    for x, e in cases:
        k = int(x ** e)
        n = count_large(x, k)
        main = k * math.log(math.log(x) / math.log(k))
        err = (n - main) * math.log(x) / k
        print(x, k, n, round(main, 1), round(err, 4))
        if abs(err) >= 2:
            bad.append((x, k))
    return bad


def divides_binomial(n, k, p):
    """Legendre: p divides binom(n, k) exactly when some floor difference is 1."""
    q = p
    while q <= n:
        if n // q - k // q - (n - k) // q:
            return True
        q *= p
    return False


def part3():
    """Part (b): omega(binom(n, k)) by Legendre's formula over all primes up to n,
    against N(n - k, k) from the block sieve (the bijection of Section 9) and
    against k * sum_{k < p < n} 1/p (the asymptotic)."""
    bad = []
    n = 10 ** 7
    ps = primes_upto(n)
    print("n, k, #{p > k : p | C(n,k)}, N(n-k,k), omega, k*sum, omega/(k*sum)")
    for e in (0.75, 0.80, 0.85):
        k = int(n ** e)
        large = sum(1 for p in ps if p > k and divides_binomial(n, k, p))
        small = sum(1 for p in ps if p <= k and divides_binomial(n, k, p))
        blk = count_large(n - k, k)
        ksum = k * sum(1 / p for p in ps if k < p < n)
        omega = large + small
        print(n, k, large, blk, omega, round(ksum, 1), round(omega / ksum, 4))
        if large != blk:
            bad.append((n, k))
    return bad


def main():
    f1 = part1()
    f2 = part2()
    f3 = part3()
    if f1 or f2 or f3:
        print("FAILURES", f1, f2, f3)
        sys.exit(1)
    print("all checks pass")


main()
