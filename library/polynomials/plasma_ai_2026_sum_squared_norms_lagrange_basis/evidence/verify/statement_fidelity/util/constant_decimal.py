"""Decimal value of the Problem 1131 constant Gamma(1/4)^4 / (16 pi^2).

Three routes, compared:

1. Double precision with the standard library's `math.gamma`.
2. Exact-decimal Stirling series: Gamma(1/4) = Gamma(1/4 + N) / prod_{k<N} (1/4 + k)
   with the Stirling series for log Gamma(1/4 + N) to ten Bernoulli terms, and pi by
   Machin's formula, all at 60 significant digits.
3. The arithmetic-geometric mean: Gamma(1/4)^4 / (16 pi^2) = pi / (2 M^2) with
   M = AGM(1, sqrt 2) (Gauss's lemniscate identity), at 60 significant digits.

The program exits with status 1 unless the two 60-digit routes agree to 30
decimal places (the Stirling series truncated after ten terms at 1/4 + 60 is
accurate to about 35), the double-precision route agrees with them to 14, and
the value begins 1.0942198076.
"""

import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

# Bernoulli numbers B_2, B_4, ..., B_20.
BERNOULLI = [
    Fraction(1, 6),
    Fraction(-1, 30),
    Fraction(1, 42),
    Fraction(-1, 30),
    Fraction(5, 66),
    Fraction(-691, 2730),
    Fraction(7, 6),
    Fraction(-3617, 510),
    Fraction(43867, 798),
    Fraction(-174611, 330),
]


def to_decimal(q: Fraction) -> Decimal:
    """Return the decimal value of a fraction at the working precision."""
    return Decimal(q.numerator) / Decimal(q.denominator)


def arctan_inverse(m: int) -> Decimal:
    """Return arctan(1/m) by its alternating Taylor series."""
    x = Decimal(1) / m
    x2 = x * x
    term = x
    total = Decimal(0)
    k = 0
    while True:
        piece = term / (2 * k + 1)
        if piece == 0 or abs(piece) < Decimal(10) ** -(getcontext().prec + 5):
            break
        total += piece if k % 2 == 0 else -piece
        term *= x2
        k += 1
    return total


def machin_pi() -> Decimal:
    """Return pi by Machin's formula."""
    return 16 * arctan_inverse(5) - 4 * arctan_inverse(239)


def gamma_quarter_stirling() -> Decimal:
    """Return Gamma(1/4) by the shifted Stirling series."""
    shift = 60
    z = Decimal(1) / 4 + shift
    log_gamma = (z - Decimal(1) / 2) * z.ln() - z + (2 * machin_pi()).ln() / 2
    for k, b in enumerate(BERNOULLI, start=1):
        log_gamma += to_decimal(b) / (Decimal(2 * k * (2 * k - 1)) * z ** (2 * k - 1))
    product = Decimal(1)
    for k in range(shift):
        product *= Decimal(1) / 4 + k
    return log_gamma.exp() / product


def agm(a: Decimal, b: Decimal) -> Decimal:
    """Return the arithmetic-geometric mean of a and b."""
    for _ in range(200):
        a, b = (a + b) / 2, (a * b).sqrt()
        if abs(a - b) < Decimal(10) ** -(getcontext().prec - 2):
            break
    return a


def main() -> int:
    """Print the three values and check that they agree."""
    pi = machin_pi()
    route_double = math.gamma(0.25) ** 4 / (16 * math.pi**2)
    gamma_quarter = gamma_quarter_stirling()
    route_stirling = gamma_quarter**4 / (16 * pi * pi)
    m = agm(Decimal(1), Decimal(2).sqrt())
    route_agm = pi / (2 * m * m)
    print(f"pi (Machin)               = {pi}")
    print(f"Gamma(1/4) (Stirling)     = {gamma_quarter}")
    print(f"c* double precision       = {route_double!r}")
    print(f"c* Stirling, 60 digits    = {route_stirling}")
    print(f"c* AGM, 60 digits         = {route_agm}")
    agree = (
        abs(route_stirling - route_agm) < Decimal(10) ** -30
        and abs(Decimal(route_double) - route_agm) < Decimal(10) ** -14
    )
    prefix = str(route_agm).startswith("1.0942198076")
    print(f"routes agree: {agree}; value begins 1.0942198076: {prefix}")
    return 0 if agree and prefix else 1


if __name__ == "__main__":
    sys.exit(main())
