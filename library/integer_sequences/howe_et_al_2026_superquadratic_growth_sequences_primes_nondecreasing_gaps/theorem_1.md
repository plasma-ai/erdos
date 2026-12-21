---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1
title: Theorem 1 on finite prime sequences with nondecreasing gaps
desc: |
  Claims a uniform lower bound for the last prime in a convex sequence,
  exceeding the square of its index by a growing factor.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.**
[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1 and the sentence after it, `Erdos455.tex`, lines 63–70. There
is an absolute $N_0$ such that for every $N\ge N_0$ and all primes
$q_0<\cdots<q_N$ with $q_{i+2}-q_{i+1}\ge q_{i+1}-q_i$ for $0\le i\le N-2$,
$$
q_N>N^2(\log\log N)^{1/16}.
$$
Applying this to each prefix gives $q_n/n^2\to\infty$, unchanged by
shifting the initial index to $1$ as in
[[../wiki/problems/integer_sequences/E0455/_index|Problem 455]].

**Proof pointer.** Long strings of equal gaps force many small prime
divisors of the gap. If the last prime is too small, the second differences
have small mean and hence small entropy. To contradict this, the proof
counts possible pairs of prime and gap residues by sampling affine lines
at two scales. It uses determinants to treat concentration on curves and
a sieve for quadratic graphs. The root count in that sieve invokes the
Dirichlet case of
[[primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|OpenAI's Theorem 1.1]].

**Lean.** `Bounty.uniform_sixteenth` in `Lean/SharpResult.lean` uses only
the hypotheses through $N$. The infinite statement is `Bounty.target` in
`Lean/Theorem455.lean`. Both use `Bounty.inputs`, which supplies the
nonvanishing theorem and three complex analysis estimates.

**Read status.** Claims checked on 2026-12-20 in the TeX source and both
Lean statements, with the proof outline and analytic inputs read. No
rebuild, replay or independent verification.
