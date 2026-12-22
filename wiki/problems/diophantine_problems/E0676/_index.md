---
name: problems/diophantine_problems/E0676
title: Problem 676
desc: |
  Asks whether every sufficiently large integer has the form $ap^2+b$ with $p$
  prime, $a\ge1$ and $0\le b<p$.
tags:
- Number theory
status: open
claim: none
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:37:09Z
---

# Problem 676

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0676/claims/_index|claims/]]: The 2 claim pages of Problem 676, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is every sufficiently large integer of the form

$$
ap^2+b
$$

for some prime $p$ and integer $a\geq 1$ and $0\leq b<p$?

**Status.** Open. The
[[problems/diophantine_problems/E0676/claims/2025_09_19_zeraoulia|2025 claim by Rafik Zeraoulia]]
was rejected. Its deduction from the generalized Riemann hypothesis for
Dirichlet $L$-functions uses an estimate for the distribution of residues
that contradicts an exact count. Even summable proportions of exceptions
would allow infinitely many of them. The
[[problems/diophantine_problems/E0676/claims/2026_07_25_zeraoulia|separate 2026 submission]]
describes partial progress and is recorded as withdrawn below a proof.

**Source.** [erdosproblems.com/676](https://www.erdosproblems.com/676), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #676,
https://www.erdosproblems.com/676.

**References.**

- [Er79] [[../library/number_theory/erdos_1979_unconventional_problems_number_theory_math_mag/_index|Erdős, Paul, Some unconventional problems in number theory]]. Math. Mag.
  (1979), 67-70.
- [Er79d] [[../library/arithmetic_functions/erdos_1979_unconventional_problems_number_theory/_index|Erdős, P., Some unconventional problems in number theory]]. Acta Math.
  Acad. Sci. Hungar. (1979), 71-80.
- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.

**Formalization.** None recorded.

## Current assessment

Almost all integers have the required form. Erdős [Er79] and
erdosproblems.com record that the sieve of Eratosthenes gives this
density result and that the Brun–Selberg sieve bounds the number of
exceptions up to $x$ by $\ll x/(\log x)^c$ for some $c>0$. Erdős thought
it unlikely that every large integer has the form. In [Er79d, p. 77]
he suggested that $\min_{p\le\sqrt n}(n\bmod p^2)/p$ is unbounded
as $n$ varies, with the minimum over primes.

The [[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/report|written review]]
and [[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/grade|independent check]]
of 22 December 2026 granted the
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|generalized Riemann hypothesis for Dirichlet $L$-functions]]
in Zeraoulia's 2025 Theorems 9.14 and 12.2.
Even with that premise the argument does not prove finiteness.
For instance, the powers of two have summable proportions through
$2^k$ but form an infinite set. This tests the inference alone.
Neither reader established infinitely many actual exceptions.
The Elliott–Halberstam alternative was outside the review.

The 2026 write-up reports a density criterion for pairwise coprime
moduli, a correlation inequality and computations in the variant
allowing any integer modulus $m\ge2$. A reported exception such as
$10000005783830$ for all these moduli is also an exception for prime
moduli. A finite list cannot answer the question.

The erdosproblems.com page carried the label OPEN (last edit 2026-04-07,
accessed 2026-09-04). The recorded status search covered that site and
its forum, including the proof-claims tab on 2026-10-06. The written
review checked the specified argument and cited extracts without a
broader literature search.

## Route analysis

The
[[research/diophantine_representation_interfaces/local_congruences|Congruence
coverage and lifting obstructions]] account records the following scope. The
factorial-tail identity makes each individual prime test finite. A fixed
collection of congruence classes cannot cover every offset, and a density-zero
exceptional set need not be finite.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/erdos_1979_unconventional_problems_number_theory/_index|erdos_1979_unconventional_problems_number_theory]]
- [[../library/number_theory/erdos_1979_unconventional_problems_number_theory_math_mag/_index|erdos_1979_unconventional_problems_number_theory_math_mag]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / l_function_eq_zero_re]]

<!-- END problem library links -->
