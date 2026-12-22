"""Check Problem 985 through 2791 by sieving and listing residue orbits.

Run with nice -n 19 python3 -I check.py. Each output row lists the moduli
for which q is the least prime primitive root.
"""

BOUND = 2791


def generates(q: int, p: int) -> bool:
    """Test whether powers of q cover every nonzero residue modulo p."""
    orbit = set()
    residue = 1
    for _ in range(p - 1):
        orbit.add(residue)
        residue = residue * q % p
    return orbit == set(range(1, p))


def main() -> None:
    # Sieve by deleting proper multiples, including the upper endpoint.
    primes = set(range(2, BOUND + 1))
    for d in range(2, BOUND + 1):
        if d in primes:
            primes.difference_update(range(2 * d, BOUND + 1, d))

    pending = primes - {2}
    if len(pending) != 405 or min(pending) != 3 or max(pending) != BOUND:
        raise SystemExit('incorrect coverage of odd primes')
    if generates(2, 7) or not generates(3, 7):
        raise SystemExit('incorrect orbit modulo 7')

    # For each candidate prime, settle every remaining modulus it covers.
    for q in sorted(primes):
        covered = [p for p in sorted(pending) if q < p and generates(q, p)]
        if covered:
            print(f'q={q} count={len(covered)}:', *covered)
            pending.difference_update(covered)
        if not pending:
            return
    raise SystemExit(f'no prime primitive root below {sorted(pending)}')


if __name__ == '__main__':
    main()
