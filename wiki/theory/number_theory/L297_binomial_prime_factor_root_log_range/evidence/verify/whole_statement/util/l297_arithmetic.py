"""Exact and high-precision values for the hand arithmetic of L297's proof.

This program is a reviewer's check, not part of the proof. It prints the exact
rational values of the products and squares that the proof's Sections 2 and 6
use, 50-digit values of the constants the proof bounds (log 10, log 2, e,
e^2), the threshold 1 + (22/25) sqrt(n) log n at n = 52, ..., 56, the values
used in re-deriving the source's small-x step and closing inequality, and the
first k >= 9 with 8 (log k)^2 <= k. It then asserts every inequality the review
relies on and exits 1 if any fails.

Usage:
    python3 -I l297_arithmetic.py
"""

import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 50


def main():
    checks = []

    # Section 2 of the proof: psi(52) > 0
    square_721 = Fraction("7.21") ** 2
    log52_lower = 2 * Fraction("2.302") - Fraction("0.6932") + Fraction("0.0392")
    product_52 = Fraction("0.88") * Fraction("7.21") * Fraction("3.95")
    print("7.21^2 =", square_721, "=", float(square_721))
    print("2(2.302) - 0.6932 + 0.0392 =", log52_lower)
    print("0.04 - 0.04^2/2 =", Fraction("0.04") - Fraction("0.04") ** 2 / 2)
    print("0.88 * 7.21 * 3.95 =", product_52, "=", float(product_52))
    checks.append(("7.21^2 < 52", square_721 < 52))
    checks.append(("lower bound for log 52 equals 3.95", log52_lower == Fraction("3.95")))
    checks.append(("0.04 - 0.04^2/2 = 0.0392", Fraction("0.04") - Fraction("0.04") ** 2 / 2 == Fraction("0.0392")))
    checks.append(("0.88 * 7.21 * 3.95 > 25", product_52 > 25))

    # Section 6 of the proof: the first instance
    square_728 = Fraction("7.28") ** 2
    product_53 = Fraction("0.88") * Fraction("7.28") * Fraction("3.95")
    square_735 = Fraction("7.35") ** 2
    product_54 = Fraction("0.88") * Fraction("7.35") * 4
    square_e = Fraction("2.718") ** 2
    square_7387 = Fraction("7.387") ** 2
    print("7.28^2 =", float(square_728), " 0.88 * 7.28 * 3.95 =", float(product_53))
    print("7.35^2 =", float(square_735), " 0.88 * 7.35 * 4 =", float(product_54))
    print("2.718^2 =", float(square_e), " 7.387^2 =", float(square_7387))
    checks.append(("7.28^2 < 53", square_728 < 53))
    checks.append(("1 + 0.88 * 7.28 * 3.95 > 26", 1 + product_53 > 26))
    checks.append(("7.35^2 > 54", square_735 > 54))
    checks.append(("1 + 0.88 * 7.35 * 4 < 27", 1 + product_54 < 27))
    checks.append(("2.718^2 > 7.387", square_e > Fraction("7.387")))
    checks.append(("7.387^2 > 54.5", square_7387 > Fraction("54.5")))

    # The constants the proof bounds
    log10 = Decimal(10).ln()
    log2 = Decimal(2).ln()
    e = Decimal(1).exp()
    e2 = Decimal(2).exp()
    print("log 10 =", log10)
    print("log 2  =", log2)
    print("e      =", e)
    print("e^2    =", e2)
    checks.append(("log 10 > 2.302", log10 > Decimal("2.302")))
    checks.append(("log 2 < 0.6932", log2 < Decimal("0.6932")))
    checks.append(("e > 2.718", e > Decimal("2.718")))
    checks.append(("e^2 < 7.39", e2 < Decimal("7.39")))

    # The threshold 1 + (22/25) sqrt(n) log n near the start of the range
    for n in range(52, 57):
        d = Decimal(n)
        threshold = 1 + Decimal("0.88") * d.sqrt() * d.ln()
        print(f"n = {n}: threshold {threshold:.6f}, floor(n/2) = {n // 2}")
    t52 = 1 + Decimal("0.88") * Decimal(52).sqrt() * Decimal(52).ln()
    t53 = 1 + Decimal("0.88") * Decimal(53).sqrt() * Decimal(53).ln()
    t54 = 1 + Decimal("0.88") * Decimal(54).sqrt() * Decimal(54).ln()
    t55 = 1 + Decimal("0.88") * Decimal(55).sqrt() * Decimal(55).ln()
    checks.append(("no k at n = 52", t52 > 26))
    checks.append(("no k at n = 53", t53 > 26))
    checks.append(("k = 27 at n = 54", t54 <= 27))
    checks.append(("no k at n = 55", t55 > 27))

    # The source's small-x step: x + 0.88 sqrt(x) log x at x = 4, 5, 7
    for x, prime in ((4, 5), (5, 7), (7, 11)):
        d = Decimal(x)
        g = d + Decimal("0.88") * d.sqrt() * d.ln()
        print(f"x = {x}: x + 0.88 sqrt(x) log x = {g:.4f}, next prime {prime}")
        checks.append((f"window at x = {x} reaches {prime}", g >= prime))
    two_over_e = 2 / e
    print("max of log x / sqrt x = 2/e =", two_over_e)
    checks.append(("2/e < 0.88", two_over_e < Decimal("0.88")))

    # The source's closing inequality in its Section 6.3
    closing = ((log2 / 4) * (Decimal(4) * Decimal(10) ** 18).ln()).ln()
    inverse_j = 1 / Decimal("1.1405")
    print("log((log 2 / 4) log(4 * 10^18)) =", closing)
    print("1 / 1.1405 =", inverse_j)
    checks.append(("log((log 2 / 4) log(4e18)) >= 2", closing >= 2))
    checks.append(("1 / 1.1405 < 22/25", inverse_j < Decimal("0.88")))

    # The first k >= 9 with 8 (log k)^2 <= k
    first_k = next(k for k in range(9, 10_000) if 8 * Decimal(k).ln() ** 2 <= k)
    print("first k >= 9 with 8 (log k)^2 <= k:", first_k)
    print("8 (log 240)^2 =", 8 * Decimal(240).ln() ** 2, " 8 (log 241)^2 =", 8 * Decimal(241).ln() ** 2)
    checks.append(("first k with 8 (log k)^2 <= k is 241", first_k == 241))
    checks.append(("16 log 241 / 241 < 1", 16 * Decimal(241).ln() / 241 < 1))

    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(("ok    " if ok else "FAIL  ") + name)
    print("PASS" if not failed else "FAIL")
    sys.exit(0 if not failed else 1)


if __name__ == "__main__":
    main()
