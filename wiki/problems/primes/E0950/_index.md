---
name: problems/primes/E0950
title: Problem 950
desc: |
  Asks whether $f(n)=\sum_{p<n}1/(n-p)$, summed over primes $p<n$, has
  $\liminf f(n)=1$ and $\limsup f(n)=\infty$, and whether $f(n)=o(\log\log n)$.
tags:
- Number theory
- Primes
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-25T16:11:15Z
---

# Problem 950

[[problems/primes/_index|..]]

***

**Statement.** Let

$$
f(n) = \sum_{p<n}\frac{1}{n-p}.
$$

Is it true that

$$
\liminf f(n)=1
$$

and

$$
\limsup f(n)=\infty?
$$

Is it true that $f(n)=o(\log\log n)$ for all $n$?

**Status.** Open.

**Source.** [erdosproblems.com/950](https://www.erdosproblems.com/950), accessed
2026-09-04 (problem page last edited 15 April 2026; the remarks the Current
assessment cites were read in that copy). Cite as: T. F. Bloom, Erdős Problem
#950, https://www.erdosproblems.com/950.

**References.**

- [Er77c] [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|Erdős, Paul, Problems and results on combinatorial number theory. III]].
  Number theory day (Proc. Conf., Rockefeller Univ., New York, 1976) (1977),
  43-72.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/950.lean).

## Current assessment

The [[research/covering_prime_interfaces/prime_pattern_uniformity|summation-by-parts identity]]
expresses the reciprocal sum through counts of primes in short backward
intervals, with the largest weights on the shortest intervals. A global
prime-number-theorem asymptotic does not provide the required uniform
control for every $n$. The identity is author-recorded; no proof of the
three requested asymptotic assertions is supplied by this account.

Erdős
([[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|Er77c]],
pp. 62--63) writes that he, de Bruijn and Turán considered $f(n)$, and states
without proof, as "not difficult to show", that the means
$\frac1x\sum_{n<x}f(n)$ and $\frac1x\sum_{n<x}f(n)^2$ tend to $1$; the first
forces $\liminf f(n)\le1$. erdosproblems.com (problem page last edited 15
April 2026, read in its copy accessed 2026-09-04) reports both and links
Gorodetsky's later proof of the second on MathOverflow (question 508491),
which was not read here. Erdős also notes (p. 63) that Hoheisel's theorem
$\pi(n+n^\alpha)-\pi(n)>cn^\alpha/\log n$ gives $\liminf f(n)>0$, a remark
erdosproblems.com repeats; L296 below makes the same deduction, by partial
summation, with von Koch's bound in Schoenfeld's explicit form. Schoenfeld
proved under the Riemann hypothesis, as Corollary 1 of his paper (p. 339;
[[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|its result page]]),
that $|\pi(x)-\operatorname{li}(x)|<\sqrt x\log x/(8\pi)$ for $x\ge2657$, the
explicit form of von Koch's bound, and that hypothesis is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]). The bound gives the prime number
theorem in the intervals below $n$ of length at least $\sqrt n(\log n)^3$,
and with it the identity above gives $f(n)\ge1/2-O(\log\log n/\log n)$ for
every large $n$: Plasma AI's native claim
[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index|L296]],
at tier 1. It does not decide whether $\liminf f(n)=1$, and it settles no
instance of the three questions, so it has no claim page. The same partial
summation run with the unconditional prime number theorem in the intervals of
length $x^{\theta+\varepsilon}$ already gives $\liminf f(n)\ge1-\theta$:
$5/12$ from Huxley's $\theta=7/12$ (Invent. Math. 15 (1972), 164--170), and
$13/30$ from Guth and Maynard's $\theta=17/30$ (arXiv:2405.20552v2,
Corollary 1.3). This baseline is the page's own observation, not a statement
found in print, and it was not reviewed; what L296 adds is the constant $1/2$
in place of $13/30$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]
- [[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/_index|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii]]
- [[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii / corollary_1]]

<!-- END problem library links -->
