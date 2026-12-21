---
name: problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on convex prime sequences
desc: |
  Claims that every increasing prime sequence with nondecreasing gaps
  grows superquadratically, with a uniform finite bound.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: full
published: 2026-12-17
submitted: null
links:
- url: https://hexagonmath.org/abs/2612.03252v1
  kind: preprint
  date: 2026-12-17
- url: https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf
  kind: paper
  date: 2026-12-17
- url: https://github.com/H0W4RD-dev/erdos-455-proof
  kind: formalization
  date: 2026-12-17
- url: https://github.com/TheJustinSunPrize/awards/pull/5848
  kind: record
  date: 2026-12-17
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
claim that $q_N>N^2(\log\log N)^{1/16}$ for all sufficiently large $N$,
uniformly over all primes $q_0<\cdots<q_N$ with nondecreasing gaps.
Taking prefixes and shifting the index gives $q_n/n^2\to\infty$ in
[[problems/integer_sequences/E0455/_index|Problem 455]].

**Depends on.**
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|Theorem 1]]
uses the assertion of
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|OpenAI's Theorem 1.1]]
that Dirichlet $L$-functions have no zeros in $\Re s>7/8$. That work is
unrefereed. The Lean statement has no such hypothesis. The development
imports the nonvanishing theorem and supplies it to the proof.

**Formalization.** `Bounty.target` gives the limit and
`Bounty.uniform_sixteenth` the finite bound. Hexagon records extensive
use of OpenAI Codex for the argument, text and formalization, with Howe
directing the formalization.

**Dating.** Hexagon v1 and the prize filing are both dated 17 December
2026. The prize filing opened at 03:35:27 UTC that day and links the
repository.

**Standing.** Claimed. Hexagon reports no confirmed human review of either
proof. The statements were checked here without verifying the argument
or replaying the Lean files.
