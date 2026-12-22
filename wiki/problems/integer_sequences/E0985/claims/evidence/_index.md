---
name: problems/integer_sequences/E0985/claims/evidence
title: Evidence for the claim on Problem 985
desc: |
  The finite check that every odd prime through 2791 has a prime primitive
  root below it, the range the published bound leaves to a direct check.
created: 2026-11-29T04:08:45Z
updated: 2026-12-22T00:40:59Z
---

# Evidence for the claim on Problem 985

[[problems/integer_sequences/E0985/claims/_index|..]]

[[problems/integer_sequences/E0985/claims/evidence/verify/_index|verify/]]: Independent review and grade of the deduction for Problem 985.

***

Run `uv run --no-sync python
wiki/problems/integer_sequences/E0985/claims/evidence/main.py` from the
repository root. The entry point lists the primes through $2791$ by trial
division and, for each of the 405 odd primes $p$ among them, finds a prime
$q<p$ of order $p-1$ modulo $p$. It is the finite check that
[[problems/integer_sequences/E0985/claims/2015_08_21_mcgown_trevino_trudgian|the claim page]]
uses for $3\le p\le2791$; the published bound covers the primes above. The
arithmetic is exact integer arithmetic, there are no inputs, and the run takes
under a second.
