"""Independent exact checks for the two row restrictions in Erdős problem 699."""

import json
from collections import Counter
from math import gcd, prod
from pathlib import Path


CERTIFICATE = Path(".") / (
    "wiki/research/erdos_699/computations/erdos_699_indices_4_5_row_zero.json"
)
ROW_LIMIT = 2048
LOCAL_LIMIT = 256


def reduce_fraction(num, den):
    common = gcd(num, den)
    return num // common, den // common


def fixed_product(a, q, t):
    value = 1
    factor = a * t
    for _ in range(t + 1):
        value *= factor
        factor -= q
    return value


def choose(n, k):
    if k > n:
        return 0
    value = 1
    for r in range(1, min(k, n - k) + 1):
        value, rem = divmod(value * (n + 1 - r), r)
        assert rem == 0
    return value


def valuation(value, p):
    assert value > 0
    exponent = 0
    while value % p == 0:
        exponent += 1
        value //= p
    return exponent


def factorial_exponent(n, p):
    exponent = 0
    power = p
    while power <= n:
        exponent += n // power
        power *= p
    return exponent


def binomial_exponent(n, k, p):
    return factorial_exponent(n, p) - factorial_exponent(k, p) - factorial_exponent(n - k, p)


def digit_product(n, k, p):
    value = 1
    while n or k:
        n, top = divmod(n, p)
        k, bottom = divmod(k, p)
        value = value * choose(top, bottom) % p
    return value


def rough(n):
    assert n > 0
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def factorize(n):
    assert n > 0
    factors = {}
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = valuation(n, d)
            factors[d] = e
            n //= d ** e
        d += 1
    if n > 1:
        factors[n] = 1
    return factors


def positive_divisors(n):
    divisors = [1]
    for p, e in factorize(n).items():
        divisors = [d * p ** k for d in divisors for k in range(e + 1)]
    return divisors


def enumerate_cases():
    cases = {}
    multiple_count = divisor_count = 0
    for h in range(1, 31):
        a, q = reduce_fraction(h, 60)
        residues = {q * m % 6 for m in range(6)}
        assert residues == {s for s in range(6) if s % gcd(q, 6) == 0}
        products = {t: fixed_product(a, q, t) for t in range(1, 5)}
        for t, value in products.items():
            assert (value == 0) == (t % q == 0)
        for s in residues:
            possible = [t for t in products if (s - t) % 6 in (1, 5) and t % q]
            assert possible, (a, q, s)
            t = min(possible, key=lambda u: (abs(products[u]), u))
            constant = 5 * abs(products[t])
            pairs = []
            # Sweep n = m*q. The upper limit follows from 1 <= n-t <= constant.
            for m in range(1, (constant + t) // q + 1):
                multiple_count += 1
                n, j = m * q, m * a
                if n % 6 != s or n % 8 == 0 or n % 9 == 0 or j < 6 or 2 * j > n:
                    continue
                assert n - t > 0 and gcd(n - t, 6) == 1
                if constant % (n - t) == 0:
                    assert reduce_fraction(j, n) == (a, q)
                    pairs.append([n, j])
            # Second enumeration by factorization, including square divisors only once.
            divisors = positive_divisors(constant)
            divisor_count += len(divisors)
            factor_pairs = []
            for d in divisors:
                n = d + t
                j, rem = divmod(a * n, q)
                if (rem == 0 and n % 6 == s and n % 8 and n % 9
                        and 5 < j <= n // 2):
                    factor_pairs.append([n, j])
            assert pairs == sorted(factor_pairs)
            assert (a, q, s) not in cases
            cases[a, q, s] = t, products[t], pairs
    print("Row multiples tested before filters:", multiple_count)
    print("Positive divisors across the cases, counting cases separately:", divisor_count)
    return cases


def check_certificate(cases):
    counts = Counter(q for a, q, s in cases)
    maximum = max(5 * abs(f) for t, f, pairs in cases.values())
    print("Case counts by q:", sorted(counts.items()))
    print("Minimizing offsets by s:", [sorted({v[0] for k, v in cases.items() if k[2] == s})
                                       for s in range(6)])
    print("q, numerators, chosen products at t = 1, 2, 3, 4 (numerator order):")
    for q in sorted(counts):
        numerators = sorted({a for a, den, s in cases if den == q})
        chosen = {(a, t): f for (a, den, s), (t, f, _) in cases.items() if den == q}
        products = [[chosen[a, t] for a in numerators if (a, t) in chosen] for t in range(1, 5)]
        assert all(len(values) in (0, len(numerators)) for values in products)
        print(q, numerators, products)
    print("Maximal cases (a,q,s), t, F, 5|F|:",
          [(k, t, f, maximum) for k, (t, f, _) in cases.items() if 5 * abs(f) == maximum])
    witnesses = []
    for (a, q, s), (t, f, pairs) in sorted(cases.items(), key=lambda item: item[0][1]):
        for n, j in pairs:
            left, right = choose(n, 5), choose(n, j)
            common = gcd(left, right)
            p = min(factorize(rough(common)))
            exponents = [valuation(b, p) for b in (left, right)]
            factorials = [factorial_exponent(k, p) for k in (n, 5, n - 5, j, n - j)]
            assert exponents == [binomial_exponent(n, k, p) for k in (5, j)]
            witnesses.append((n, j, p, exponents))
            print("Survivor (a,q,s,t,F,n,j,p), factorial valuations, residues mod p^2, gcd:",
                  (a, q, s, t, f, n, j, p), factorials,
                  (left % (p*p), right % (p*p)), common)
    # The retained file supplies no input to either enumeration or witness selection.
    saved = json.loads(CERTIFICATE.read_text())
    rows = saved["cases"]
    saved_cases = {(r["a"], r["q"], r["n_mod_6"]):
                   (r["t"], r["farey_product"], r["candidates"]) for r in rows}
    assert len(rows) == len(saved_cases) == len(cases) == saved["case_count"]
    assert saved_cases == cases and saved["largest_fixed_divisor_constant"] == maximum
    assert sorted(witnesses) == sorted((r["n"], r["j"], r["common_prime"], r["binomial_valuations"])
                                       for r in saved["surviving_candidates_and_common_primes"])
    print("Case records and witnesses matched:", len(cases), len(witnesses))


def elementary_checks():
    assert {reduce_fraction(h, 6) for h in range(1, 4)} == {(1, 6), (1, 3), (1, 2)}
    assert [fixed_product(1, q, t) for q, t in ((6, 1), (3, 1), (3, 2), (2, 1), (2, 3))] == [
        -5, -2, 8, -1, 9]
    ends = {6: [], 3: [], 2: []}
    for n in range(3, 100001):
        if n % 6 == 0 and 5 % (n - 1) == 0:
            ends[6].append(n)
        if n % 3 == 0 and rough(n - 1) == rough(n - 2) == 1:
            ends[3].append(n)
        if n % 2 == 0 and rough(n - 1) == rough(n - 3) == 1:
            ends[2].append(n)
    assert ends == {6: [6], 3: [3], 2: [4]}
    densities = [sum(1 for s in range(9*m) if s % 9 and s % m) for m in (4, 8)]
    assert densities == [24, 56]
    assert [gcd(choose(n, i), choose(n, j)) for n, i, j in ((10, 4, 5), (12, 5, 6))] == [42, 132]
    for n, i, p in ((12, 4, 11), (16, 5, 13)):
        assert all(choose(n, k) % p == 0 for k in range(i, n // 2 + 1))
    assert gcd(choose(28, 5), choose(28, 7)) == 4680
    assert gcd(choose(28, 5), choose(28, 14)) == 1080


def check_local_column(n, j, b, by_offset, index_coefficients):
    a, q = reduce_fraction(j, n)
    assert q * j == a * n
    for t, factors in enumerate(by_offset):
        f = fixed_product(a, q, t)
        for p, e in factors.items():
            if p < 5:
                continue
            assert digit_product(n, j, p) == b % p
            assert binomial_exponent(n, j, p) == valuation(b, p)
            if b % p:
                power = p ** e
                r = j % power
                assert 0 <= r <= t and (a * t - q * r) % power == 0 and f % power == 0
        for i, left in index_coefficients.items():
            if t >= i or any(p >= 5 and left % p == b % p == 0 for p in factors):
                continue
            modulus = rough(n - t)
            small_limit, slope_limit, row_modulus = 6, 6, 4
            if i == 5:
                modulus //= gcd(modulus, 5)
                small_limit, slope_limit, row_modulus = 12, 60, 8
                if gcd(n - t, 6) == 1:
                    assert (5 * f) % (n - t) == 0
            assert f % modulus == 0
            if t == 0:
                assert j % modulus == 0
                if n % row_modulus and n % 9:
                    assert small_limit % (n // rough(n)) == 0 and slope_limit % q == 0


def check_rows():
    checked = Counter()
    for n in range(10, ROW_LIMIT + 1):
        by_offset = [factorize(n - t) for t in range(5)]
        left = {i: choose(n, i) for i in (4, 5) if n >= 2*(i + 1)}
        covered = []
        for i, b in left.items():
            row_modulus = 4 if i == 4 else 8
            if n % row_modulus and n % 9:
                covered.append(i)
                assert (6 if i == 4 else 12) % (n // rough(n)) == 0
            for p, modulus in ((2, row_modulus), (3, 9)):
                largest = max(valuation(n - t, p) for t in range(1, i))
                assert (valuation(n, p) > largest) == (n % modulus == 0)
            assert b * prod(range(1, i + 1)) == prod(n - t for t in range(i))
            for t in range(i):
                factors = by_offset[t]
                assert rough(n - t) == prod(p**e for p, e in factors.items() if p >= 5)
                for p, e in factors.items():
                    if p >= 5:
                        assert valuation(b, p) == e - int(i == p == 5)
        b = 1
        for j in range(n // 2 + 1):
            if j:
                b, rem = divmod(b * (n - j + 1), j)
                assert rem == 0
            for i in covered:
                if j > i:
                    assert rough(gcd(left[i], b)) > 1, (n, i, j)
                    checked[i] += 1
            if n <= LOCAL_LIMIT:
                check_local_column(n, j, b, by_offset, left)
    print("Direct covered columns through row", ROW_LIMIT, sorted(checked.items()))
    print("Prime-power, digit, valuation and product checks through row", LOCAL_LIMIT)


def check_large_powers():
    largest = local_tests = direct_tests = 0
    for p in (5, 7, 11, 13):
        for e in (1, 2, 8, 40):
            power = p ** e
            for t in range(5):
                n = 6 * power + t
                largest = max(largest, n)
                left = {i: choose(n, i) for i in (4, 5) if t < i}
                for i, b in left.items():
                    assert valuation(b, p) == e - int(i == p == 5)
                columns = {h * power + d for h in range(4) for d in range(-1, t + 2)}
                columns.update((5, 6, 7, 31, 97, 247, n // 2))
                for j in sorted(k for k in columns if 0 <= k <= n // 2):
                    local_tests += 1
                    v = binomial_exponent(n, j, p)
                    digits = digit_product(n, j, p)
                    assert (v == 0) == (digits != 0)
                    if v == 0:
                        r = j % power
                        a, q = reduce_fraction(j, n)
                        assert r <= t and (a*t - q*r) % power == fixed_product(a, q, t) % power == 0
                    if j <= 247:
                        b = choose(n, j)
                        assert digits == b % p and v == valuation(b, p)
                        for i, ci in left.items():
                            m = 4 if i == 4 else 8
                            if n % m and n % 9 and j > i:
                                assert rough(gcd(b, ci)) > 1
                                direct_tests += 1
    print("Large-power tests: largest n, local columns, direct covered triples:",
          largest, local_tests, direct_tests)


def check_large_row():
    n = 1_000_002
    assert n % 4 and n % 8 and n % 9
    for i in (4, 5):
        left = choose(n, i)
        primes = {p for t in range(i) for p in factorize(n - t) if p >= i and left % p == 0}
        primes = sorted(primes, reverse=True)
        uses = Counter()
        for j in range(i + 1, n // 2 + 1):
            witness = next((p for p in primes if binomial_exponent(n, j, p) > 0), None)
            assert witness is not None, (n, i, j)
            uses[witness] += 1
        print("Full row, index, covered columns, witness counts:", n, i, sum(uses.values()), sorted(uses.items()))


if __name__ == "__main__":
    elementary_checks()
    check_certificate(enumerate_cases())
    check_rows()
    check_large_powers()
    check_large_row()
