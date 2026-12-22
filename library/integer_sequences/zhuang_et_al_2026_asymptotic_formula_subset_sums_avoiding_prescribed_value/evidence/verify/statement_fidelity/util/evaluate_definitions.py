"""Exact-arithmetic checks for the statement-fidelity review of the Problem 361
asymptotic formula.

The program mirrors the Lean definitions of the reviewed statement file with the
conventions of Lean and Mathlib written out (division by zero is zero, natural
subtraction is truncated, a finite supremum over an empty family is zero), and
compares them with the formulas of the claim's sentences, evaluated by a
different route (closed forms derived by hand, or a different search). All
arithmetic is exact (`fractions.Fraction` and integers). It reads no input.

Run: python3 -I evaluate_definitions.py
Exit status 0 when every check passes, 1 otherwise.
"""

from fractions import Fraction as Fr
from itertools import combinations
from math import ceil
import sys

FAILURES = []


def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + ("  [" + detail + "]" if detail else ""))
    if not ok:
        FAILURES.append(name)


# ---------------------------------------------------------------------------
# Lean-side mirrors: each function follows the Lean definition term by term.
# ---------------------------------------------------------------------------


def lean_div(x, y):
    """Real division with Mathlib's convention x / 0 = 0."""
    return Fr(0) if y == 0 else Fr(x) / Fr(y)


def lean_dvd(a, b):
    """a ∣ b on naturals: there is c with b = a * c (so 0 ∣ b only for b = 0)."""
    return b == 0 if a == 0 else b % a == 0


def lean_stair(p, d):
    """stair p d = (∑ j ∈ range (p - 1), max 0 (d - j / ↑(p - 1))) / p."""
    m = max(p - 1, 0)  # natural subtraction
    return lean_div(sum(max(Fr(0), d - lean_div(j, m)) for j in range(m)), p)


def lean_snd(n):
    """snd n = if 0 < n then Nat.find (least q with 0 < q ∧ ¬ q ∣ n) else 0."""
    if n > 0:
        q = 0
        while not (0 < q and not lean_dvd(q, n)):
            q += 1
        return q
    return 0


def lean_interval_mass_gamma(k, d):
    """(volume (gamma k ∩ Icc 0 d)).toReal for the Lean index k = 0, 1, 2, ...

    gamma k is the union over j = 0, 1, 2, ... of the open intervals from
    (j+1)/(k+2) to (j+1)/(k+1). Only the j with (j+1)/(k+2) < d meet [0, d].
    Overlapping pieces are merged before lengths are added.
    """
    if d <= 0:
        return Fr(0)
    total, right = Fr(0), Fr(0)  # right: right end of the part already counted
    j = 0
    while Fr(j + 1, k + 2) < d:
        a, b = max(Fr(j + 1, k + 2), right), min(Fr(j + 1, k + 1), d)
        if b > a:
            total += b - a
            right = b
        j += 1
    return total


def lean_avoids(n, A):
    """AvoidsSubsetSum n A: for every subset B of A, n ≠ ∑ a ∈ B, a."""
    return all(n != sum(B) for r in range(len(A) + 1) for B in combinations(A, r))


def lean_max_card_literal(N, n):
    """maxSubsetSumAvoidingCard N n, literally: Finset.sup of card over the filter."""
    best = 0  # ⊥ of ℕ: the value of Finset.sup on an empty family
    ground = list(range(1, N + 1))  # Finset.Icc 1 N
    for r in range(len(ground) + 1):
        for A in combinations(ground, r):
            if lean_avoids(n, A):
                best = max(best, len(A))
    return best


# ---------------------------------------------------------------------------
# Claim-side formulas, by a different route.
# ---------------------------------------------------------------------------


def claim_q(n):
    """Least positive integer that does not divide n (n ≥ 1)."""
    q = 1
    while n % q == 0:
        q += 1
    return q


def claim_P_literal(p, d):
    """P_p(d) = (1/p) Σ_{j=0}^{p-2} max(0, d - j/(p-1)), summed as written."""
    return sum(max(Fr(0), d - Fr(j, p - 1)) for j in range(0, p - 2 + 1)) / p


def claim_P_closed(p, d):
    """P_p(d) in closed form for 0 < d ≤ 1.

    With m = p - 1 the positive terms are j = 0, ..., J - 1, J = ceil(d m) ≤ m,
    and their sum is J d - J (J - 1) / (2 m).
    """
    m = p - 1
    J = min(m, ceil(d * m))
    return (J * d - Fr(J * (J - 1), 2 * m)) / p


def claim_mass_closed(k, d):
    """Length of [0,d] ∩ ⋃_{j≥1} (j/(k+1), j/k) for an integer k ≥ 1, 0 < d ≤ 1/2.

    For d ≤ 1/2 the intervals that meet [0, d] have j ≤ k and are disjoint; they
    are j = 1, ..., J with J = ceil(d (k+1)) - 1.
    """
    J = ceil(d * (k + 1)) - 1
    return sum(min(d, Fr(j, k)) - Fr(j, k + 1) for j in range(1, J + 1))


def f_search(N, n):
    """Largest |A|, A ⊆ {1..N}, with n not a subset sum (n ≥ 1).

    Branch and bound on the set of reachable sums, kept as a bit mask. Elements
    above n never lie in a subset of sum n, so all of them are taken.
    """
    full = (1 << (n + 1)) - 1
    best = 0

    def rec(a, mask, count):
        nonlocal best
        if count + a <= best:
            return
        if a == 0:
            best = count
            return
        new = (mask | (mask << a)) & full
        if not (new >> n) & 1:
            rec(a - 1, new, count + 1)
        rec(a - 1, mask, count)

    rec(min(N, n), 1, 0)
    return best + max(0, N - n)


# ---------------------------------------------------------------------------
# The main term, evaluated exactly with certified cutoffs.
# ---------------------------------------------------------------------------

PRIME_CUT = 1000  # primes p ≤ PRIME_CUT are evaluated; larger ones are bounded
K_CUT = 600  # indices k ≤ K_CUT are evaluated; larger ones are bounded
PRIMES = [p for p in range(2, PRIME_CUT + 1) if all(p % r for r in range(2, int(p**0.5) + 1))]
_S_CACHE = {}
_P_CACHE = {}


def interval_score(d):
    """S(d) = sup over k ≥ 1 of the mass, with the bound that certifies the cutoff.

    For every k, mass_k(d) ≤ J (J+1) / (2 k (k+1)) with J < d (k+1), hence
    mass_k(d) ≤ d²/2 + d (d+1) / (2 k). Returns (max over k ≤ K_CUT, tail bound).
    """
    if d not in _S_CACHE:
        head = max(claim_mass_closed(k, d) for k in range(1, K_CUT + 1))
        _S_CACHE[d] = (head, d * d / 2 + d * (d + 1) / (2 * (K_CUT + 1)))
    return _S_CACHE[d]


def main_term_M(n, d):
    """M_n(d) for n ≥ 1 and 0 < d ≤ 1/2, exactly; raises if a cutoff is not certified.

    For p - 1 = m: P_p(d) = (d² m/2 + d/2 + t (1-t)/(2m)) / (m+1) with 0 ≤ t < 1,
    hence P_p(d) ≤ d²/2 + (d/2 + 1/8) / (m+1), which decreases in m.
    """
    if d not in _P_CACHE:
        _P_CACHE[d] = {p: claim_P_closed(p, d) for p in PRIMES}
    score_p = max((v for p, v in _P_CACHE[d].items() if n % p), default=None)
    if score_p is None:
        raise RuntimeError("no evaluated prime is coprime to n: raise PRIME_CUT")
    score_s, tail_s = interval_score(d)
    value = max(d / claim_q(n), score_p, score_s)
    tail_p = d * d / 2 + (d / 2 + Fr(1, 8)) / (PRIME_CUT + 1)
    if tail_p > value or tail_s > value:
        raise RuntimeError(f"cutoff not certified at n={n}, d={d}")
    return value


def main_term(c, n):
    """Γ_n(c) with the three ranges of the claim."""
    half = Fr(1, 2)
    if c <= half:
        return main_term_M(n, c)
    if c < 1:
        return c - half + main_term_M(n, 1 - c)
    return c - half


# ---------------------------------------------------------------------------
# Checks.
# ---------------------------------------------------------------------------


def grid(max_den, upper):
    """The fractions a/b in (0, upper] with b ≤ max_den."""
    return sorted(
        {Fr(a, b) for b in range(1, max_den + 1) for a in range(1, 4 * b + 1) if Fr(a, b) <= upper}
    )


def leg_prime_score():
    ds = grid(24, Fr(1, 2))
    primes = [p for p in PRIMES if p < 200]
    cases = [(p, d) for p in primes for d in ds]
    check(
        "prime score: Lean stair equals the claim's P_p(d), primes < 200, 0 < d ≤ 1/2",
        all(lean_stair(p, d) == claim_P_closed(p, d) for p, d in cases),
        f"{len(cases)} cases",
    )
    check(
        "prime score: Lean stair equals the literal sum j = 0..p-2",
        all(lean_stair(p, d) == claim_P_literal(p, d) for p in primes[:15] for d in ds),
    )

    # Mutants: each must be told apart somewhere on the grid, or the leg checks nothing.
    def mutant_denominator(p, d):
        return sum(max(Fr(0), d - Fr(j, p)) for j in range(p - 1)) / p

    def mutant_start(p, d):
        return sum(max(Fr(0), d - Fr(j, p - 1)) for j in range(1, p - 1)) / p

    def mutant_normalization(p, d):
        return sum(max(Fr(0), d - Fr(j, p - 1)) for j in range(p - 1)) / (p - 1)

    check(
        "prime score: mutants (j/p, j from 1, division by p-1) are detected",
        all(
            any(lean_stair(p, d) != mutant(p, d) for p, d in cases)
            for mutant in (mutant_denominator, mutant_start, mutant_normalization)
        ),
    )
    check(
        "prime score: 0 < P_p(d) ≤ d/2 on the grid (set bounded, the added 0 is idle)",
        all(0 < lean_stair(p, d) <= d / 2 for p, d in cases),
    )
    check("prime score: P_2(d) = d/2", all(lean_stair(2, d) == d / 2 for d in ds))
    check(
        "prime score: stair at p = 0 and p = 1 is 0 (junk indices, never prime)",
        lean_stair(0, Fr(1, 3)) == 0 and lean_stair(1, Fr(1, 3)) == 0,
    )


def leg_interval_score():
    ds = grid(24, Fr(1, 2))
    check(
        "interval score: Lean mass at index k equals the claim's at k+1, k < 60, 0 < d ≤ 1/2",
        all(
            lean_interval_mass_gamma(k, d) == claim_mass_closed(k + 1, d)
            for k in range(0, 60)
            for d in ds
        ),
        f"{60 * len(ds)} cases",
    )
    check(
        "interval score: the unshifted index is detected as different",
        any(
            lean_interval_mass_gamma(k, d) != claim_mass_closed(k, d)
            for k in range(1, 60)
            for d in ds
        ),
    )
    check(
        "interval score: 0 ≤ mass ≤ d for d up to 4 (range bounded, toReal finite)",
        all(
            0 <= lean_interval_mass_gamma(k, d) <= d
            for k in range(0, 60)
            for d in grid(12, Fr(4))
        ),
    )
    # Hand instances at d = 1/2: claim index 2 is (1/3, 1/2); claim index 4 is
    # (1/5, 1/4) ∪ (2/5, 1/2); claim index 1 is (1/2, 1) ∪ ..., which misses [0, 1/2].
    check(
        "interval score: hand instances",
        claim_mass_closed(2, Fr(1, 2)) == Fr(1, 6)
        and claim_mass_closed(4, Fr(1, 2)) == Fr(3, 20)
        and lean_interval_mass_gamma(0, Fr(1, 2)) == 0,
    )
    # Beyond 1 the pieces overlap: for the Lean index 1 they are (1/3, 1/2),
    # (2/3, 1) and a cover of (1, 3) up to finitely many points.
    check(
        "interval score: merged measure on [0, 3] at the Lean index 1",
        lean_interval_mass_gamma(1, Fr(3)) == Fr(1, 6) + Fr(1, 3) + 2,
    )
    head, tail = interval_score(Fr(1, 2))
    check(
        "interval score: S(1/2) = 1/6, cutoff certified",
        head == Fr(1, 6) and tail <= head,
        f"tail bound {float(tail):.6f}",
    )


def leg_nondivisor():
    check(
        "least nondivisor: Lean snd equals q(n), 1 ≤ n ≤ 20000",
        all(lean_snd(n) == claim_q(n) for n in range(1, 20001)),
    )
    check("least nondivisor: snd 0 = 0 (junk value)", lean_snd(0) == 0)
    check(
        "least nondivisor: q(n) ≥ 2, and q(n) = 2 exactly for odd n",
        all(claim_q(n) >= 2 and ((claim_q(n) == 2) == (n % 2 == 1)) for n in range(1, 2001)),
    )


def leg_extremal_number():
    check(
        "extremal number: literal Finset.sup equals the search, N ≤ 8, 1 ≤ n ≤ 12",
        all(
            lean_max_card_literal(N, n) == f_search(N, n)
            for N in range(0, 9)
            for n in range(1, 13)
        ),
    )
    check(
        "extremal number: value 0 at n = 0 (no set avoids the empty sum)",
        all(lean_max_card_literal(N, 0) == 0 for N in range(0, 7)),
    )
    check(
        "extremal number: a set containing n never avoids (singleton sums count)",
        not lean_avoids(5, (2, 5)) and lean_avoids(5, (2, 4)) and not lean_avoids(5, (1, 4)),
    )
    check(
        "extremal number: hand values f(N=4,n=4) = 2, f(N=6,n=3) = 4",
        lean_max_card_literal(4, 4) == 2 and lean_max_card_literal(6, 3) == 4,
    )


def leg_main_term():
    half = Fr(1, 2)
    check(
        "main term: Γ_n(1/2) = 1/4 for odd n and 1/6 for even n, n ≤ 2000",
        all(main_term(half, n) == Fr(1, 4) for n in range(1, 2000, 2))
        and all(main_term(half, n) == Fr(1, 6) for n in range(2, 2001, 2)),
    )
    for c in (Fr(1, 4), Fr(1, 3), Fr(2, 5), half, Fr(3, 5), Fr(3, 4), Fr(1), Fr(3, 2)):
        values = sorted({main_term(c, n) for n in range(1, 1001)})
        shown = ", ".join(str(v) for v in values)
        print(f"      c = {c}: Γ_n(c) takes {len(values)} value(s) for n ≤ 1000: {shown}")
    check(
        "main term: constant c - 1/2 for c ≥ 1",
        all(
            main_term(c, n) == c - half
            for c in (Fr(1), Fr(3, 2), Fr(7, 3))
            for n in range(1, 50)
        ),
    )
    check("main term: ranges meet at c = 1/2", main_term(half, 7) == main_term_M(7, half))
    # The reflection sentence of the Claim paragraph.
    check(
        "main term: Γ_n(c) = c - 1/2 + Γ_n(1 - c) for 1/2 < c < 1",
        all(
            main_term(c, n) == c - half + main_term(1 - c, n)
            for c in (Fr(3, 5), Fr(2, 3), Fr(3, 4), Fr(9, 10))
            for n in range(1, 200)
        ),
    )


def leg_small_n_probe():
    """A probe that f and Γ are in the same units; it is no evidence for the limit.

    A set of total sum below n avoids n, so f_c(n) is at least about sqrt(2n)
    whenever cn allows it. At these n that lower-order term exceeds n Γ_n(c) for
    small c, so only the lower side f_c(n) ≥ n Γ_n(c) - O(1) is tested for every
    c, and the upper side for c ≥ 1, where the main term is at least n/2.
    """
    low, high = Fr(0), Fr(0)
    ranges = ((Fr(1, 3), 48), (Fr(1, 2), 40), (Fr(3, 4), 28), (Fr(1), 24), (Fr(3, 2), 20))
    for c, n_max in ranges:
        # int() is the floor here, since c n ≥ 0
        gaps = [f_search(int(c * n), n) - n * main_term(c, n) for n in range(1, n_max + 1)]
        low = min(low, min(gaps))
        if c >= 1:
            high = max(high, max(gaps))
        print(
            f"      c = {c}: f_c(n) - n Γ_n(c) over 1 ≤ n ≤ {n_max} lies in "
            f"[{float(min(gaps)):.3f}, {float(max(gaps)):.3f}]"
        )
    check(
        "small-n probe: f_c(n) ≥ n Γ_n(c) - 1 for every tested c and n",
        low >= -1,
        f"least gap {float(low):.3f}",
    )
    check(
        "small-n probe: f_c(n) ≤ n Γ_n(c) + 1 for the tested c ≥ 1",
        high <= 1,
        f"largest gap {float(high):.3f}",
    )
    drift = max(n * Fr(1, 4) - f_search(n // 2, n) for n in range(2, 41, 2))
    check(
        "small-n probe: the wrong constant 1/4 at even n, c = 1/2, is detected",
        drift > 1,
        f"excess {float(drift):.3f}",
    )
    drift = max(abs(f_search(n, n) - n * Fr(1, 3)) for n in range(1, 25))
    check(
        "small-n probe: a wrong constant 1/3 at c = 1 is detected",
        drift > 1,
        f"gap {float(drift):.3f}",
    )


def main():
    leg_prime_score()
    leg_interval_score()
    leg_nondivisor()
    leg_extremal_number()
    leg_main_term()
    leg_small_n_probe()
    print("ALL CHECKS PASSED" if not FAILURES else "FAILED: " + "; ".join(FAILURES))
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
