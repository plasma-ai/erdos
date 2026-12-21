---
name: factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/erdos_727
title: Dai's Lean theorem Erdos727.erdos_727
desc: |
  The Lean statement gives infinitely many factorial witnesses for each
  fixed shift of at least two.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/_index|Dai]],
release v1.0.0, `lean/Theorem727.lean`, `Erdos727.erdos_727`.

**Statement.** For every natural $k\ge2$ the set of natural numbers $n$
with $((n+k)!)^2\mid(2n)!$ is infinite.

**Proof pointer.** The theorem applies `FactorialBridge.solution` to
`Erdos727.supplied`. For each $K$ the latter obtains an $x\ge K$ with
$p^{K+v_p(K!)}\mid x+1$ for primes $p\le2K$. For primes $p>2K$ the
valuation of each descending product of length $j\le K$ starting at $2x$
is bounded by that of $\binom{2x}{x}$. It invokes `exists_rowGood_block`
and `large_prime_descFactorial_le` from the external `Elias396` module.
The argument in `lean/Bridge727.lean` takes extra factor one and block
length one in its block construction.

**Read status.** Claims checked against the declarations and proof steps
in both files on 2026-12-20. The imported source was not read in full and
the development was not built here.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]],
the exact infinitude statement.
