---
name: problems/primes/E0462
title: Problem 462
desc: |
  Asks whether there is a constant $C>0$ with
  $\sum_{x\le n\le x+Cx^{1/2}(\log x)^2}p(n)/n\gg1$ for all large $x$, where
  $p(n)$ is the least prime factor of $n$.
tags:
- Number theory
- Primes
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 462

[[problems/primes/_index|..]]

[[problems/primes/E0462/claims/_index|claims/]]: The 5 claim pages of Problem 462, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $p(n)$ denote the least prime factor of $n$. There is a
constant $c>0$ such that

$$
\sum_{\substack{n<x\\ n\textrm{ not prime}}}\frac{p(n)}{n}\sim c\frac{x^{1/2}}{(\log x)^2}.
$$

Is it true that there exists a constant $C>0$ such that

$$
\sum_{x\leq n\leq x+Cx^{1/2}(\log x)^2}\frac{p(n)}{n} \gg 1
$$

for all large $x$?

**Formulation.** erdosproblems.com's second sum, unlike its first, does not
exclude primes. The [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/462.lean),
at its commit of 18 September 2026, sums $p(n)/n$ over every $n$ in the
window. Terence Tao's comment of 28 September 2025 in the erdosproblems.com
discussion thread says that the source is ambiguous on whether primes are
excluded: with primes included the question is essentially a weaker form of
Legendre's conjecture, and with primes excluded it concerns the semiprimes $pq$
with $p,q=x^{1/2}(\log x)^{O(1)}$ in intervals of length $O(x^{1/2}(\log x)^2)$.
This page's standing concerns the erdosproblems.com wording, which includes
primes. A prime $n$ contributes $p(n)/n=1$, so an affirmative answer for
composites alone gives an affirmative answer as worded.

**Status.** Yes for the sum as printed. With $C=1$ the sum is at least
one for every real $x\ge4$.
[[problems/primes/E0462/claims/1920_01_01_cramer|Cramér's prime-gap bound]]
gives the result for large $x$. The explicit threshold follows from
[[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Carneiro, Milinovich and Soundararajan's Theorem 5]].
Both bounds use the
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|Riemann hypothesis proved by Alpöge]].

In §9 of their
[[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|1980 monograph]],
Erdős and Graham explicitly sum over "all integers" in the window.
Tao raises the possibility that they meant to exclude primes as in the
first sum. The prime-gap argument gives no positive lower bound for that
reading. For the sum over composites alone,
[[problems/primes/E0462/claims/2026_11_14_mori|Ryota Mori]] and
[[problems/primes/E0462/claims/2026_11_20_lixiang90|lixiang90]] claim a
positive lower bound for a suitable fixed $C$.
[[problems/primes/E0462/claims/2026_11_21_henriksson|Adam Henriksson]] and
[[problems/primes/E0462/claims/2026_11_22_martins|Pedro Martins]] claim a
positive lower bound for every fixed $C>0$.

**Source.** [erdosproblems.com/462](https://www.erdosproblems.com/462), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #462,
https://www.erdosproblems.com/462.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/462.lean).
[[../library/primes/lixiang90_2026_jsp_375_selberg_semiprimes/erdos_462|lixiang90]]
and
[[../library/primes/henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462/composite_sum_384|Henriksson]]
supply the Riemann hypothesis in Lean for their composite bounds.
[[../library/primes/guillabert_2026_erdos_problem_462_riemann_hypothesis/erdos_462_of_riemann_hypothesis|Max Guillabert]]
takes it as a premise for the sum including primes.

## Current assessment

**The sum including primes.** For $x\ge4$, Theorem 5 gives a prime $q$
in $[x,x+(22/25)\sqrt x\log x]$. Since $\log x\ge\log 4>22/25$, this
interval lies in the window with $C=1$. Even if $q=x$, the sum counts
its term $p(q)/q=1$. The other terms are nonnegative. This argument
gives no positive lower bound for the contribution from composites.

**Composite bounds for every large start.** Let $\mu_C(x)$ be the sum
in the question restricted to composites. The following bounds are
claimed under the Riemann hypothesis. Each argument counts products of
two primes of size comparable to $\sqrt x$.

- [[../library/primes/mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices/theorem_1|Mori]]
  uses the explicit formula in both prime variables and claims
  $\mu_C(x)\ge cC$ for absolute $c>0$ and every fixed $C\ge C_0$.
- The development by lixiang90 uses a Selberg mean-square estimate to
  control the number of pairs of intervals with too few primes.
- [[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_1|Henriksson]]
  claims $\mu_{384}(x)\ge14/9$ for $x\ge9.6\cdot10^{37}$. He pairs
  intervals starting at $t$ and $x/t$ and bounds how long a given pair of
  primes can contribute. His
  [[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_2|second theorem]]
  claims $\mu_C(x)\ge c_C>0$ for every fixed $C>0$ and sufficiently
  large $x$.
- [[../library/primes/martins_2026_least_prime_factors_short_intervals_riemann_hypothesis/theorem_1_3|Martins]]
  uses a sieve for prime pairs and a mean-square estimate to claim
  $\mu_C(x)\ge\min\{C/54,C^2/K\}$ for some absolute $K\ge1$, every
  fixed $C>0$ and all $x\ge x_0(C)$.

**Average results.** X. Zhang's *On the sum of least prime factors
in short intervals*, arXiv:2608.24930, was submitted 22 August
2026 and linked from the erdosproblems.com discussion thread on 18
September 2026. No journal publication or outside review of it is recorded, and
the preprint treats composite $n$ only. Unconditionally, it claims $c=8$ in the
premise's asymptotic (Theorem 1.1). For each fixed $C>0$, the composite window
sums $\mu_C(x)$ over $x\le n\le x+Cx^{1/2}(\log x)^2$ average $4C+O_C(1/\log X)$
over $x\le X$ (Theorem 1.3), with mean-square deviation from $4C$ of
$O_C((\log X)^{-2})$ (Theorem 1.4); hence $|\mu_C(x)-4C|\le\varepsilon$ for
all but $o(X)$ of the $x\le X$ (Corollary 1.5). These estimates allow
exceptional windows.

Theorem 1.8 gives $\mu_C(x)=4C+O_C(1/\log x)$ for all large $x$, an
affirmative answer, under the preprint's Hypothesis 1.6: for every $C_0>0$
and $A\ge1$ there is a constant $C_A$ with
$|\pi(y+h)-\pi(y)-h/\log y|\le C_Ah/(\log y)^A$ for all $y\ge2$ and all $h$
with $C_0(\log y)^2\le h\le y$. The proof (Section 5) applies it with $A=2$
at $h$ down to about $C(\log x)^2$. The hypothesis is false. At $C_0=1$,
$A=2$ and $h=(\log y)^3$ it bounds $|\pi(y+(\log y)^3)-\pi(y)-(\log y)^2|$ by
$C_2\log y$, while Maier's theorem (H. Maier, Primes in short intervals,
Michigan Math. J. 32 (1985), 221--225, stated for every fixed $N>2$ in
[[../library/primes/granville_1995_harald_cramer_distribution_prime_numbers/_index|Granville's survey]])
gives, for $N=3$, a $\delta_3>0$ and arbitrarily large $y$ with
$\pi(y+(\log y)^3)-\pi(y)>(1+\delta_3)(\log y)^2$. Restricting the hypothesis to
the $A=2$ instance the proof uses does not avoid this. So Theorem 1.8 decides
nothing about the composite-only variant, and the preprint has no claim page.

The search for Zhang's result covered the erdosproblems.com page and its
discussion thread (two comments by 2026-10-07, of 2025-09-28 and 2026-09-18),
the formal-conjectures statement file at its 2026-09-18 commit (no formal proof
recorded) and the arXiv record of the preprint. The later Zenodo papers,
the Lean statements, the erdosproblems.ai claim and Henriksson's Palomar
record were read on 20 December 2026. No Lean proof was replayed here.

## Exact local reduction for prime-free windows

A prime contributes one to the sum as worded. In a prime-free window of length
$H=C\sqrt x(\log x)^2$, set $y=\sqrt x/(\log x)^3$. The contribution from least
prime factors at most $y$ is bounded by

$$
\frac{H\pi(y)+\sum_{p\le y}p}{x}
 \le\frac C{\log x}+\frac1{(\log x)^6}=o(1),
$$

since a prime $p$ divides at most $H/p+1$ integers in the window. For large
$x$, $y^3>x+H$, so every remaining composite is a semiprime $pq$ with $y<p\le
q$. Its weight is $1/q\le1/y$. A fixed lower mass $\delta>0$ therefore requires
at least $(\delta/2)y$ such semiprimes eventually. One rough witness is far too
little.

This is a complete author quantitative reduction. The source-reported
almost-every-window estimate does not remove exceptional windows. Zhang's
preprint was read at its theorem statements and at the use of its Hypothesis
1.6 in Section 5, as the Current assessment records. The held
[[../library/primes/granville_1995_harald_cramer_distribution_prime_numbers/_index|statement
of Maier's irregularity theorem]] supports the already-recorded objection to
the quoted uniform prime-count hypothesis. The four composite arguments
above claim a uniform lower bound for this weighted semiprime mass
without assuming Zhang's pointwise estimate.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]
- [[../library/primes/guillabert_2026_erdos_problem_462_riemann_hypothesis/_index|guillabert_2026_erdos_problem_462_riemann_hypothesis]]
- [[../library/primes/guillabert_2026_erdos_problem_462_riemann_hypothesis/erdos_462_of_riemann_hypothesis|guillabert_2026_erdos_problem_462_riemann_hypothesis / erdos_462_of_riemann_hypothesis]]
- [[../library/primes/henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462/_index|henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462]]
- [[../library/primes/henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462/composite_sum_384|henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462 / composite_sum_384]]
- [[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/_index|henriksson_2026_solution_composite_form_erdos_problem_462]]
- [[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_1|henriksson_2026_solution_composite_form_erdos_problem_462 / theorem_1_1]]
- [[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_2|henriksson_2026_solution_composite_form_erdos_problem_462 / theorem_1_2]]
- [[../library/primes/lixiang90_2026_jsp_375_selberg_semiprimes/_index|lixiang90_2026_jsp_375_selberg_semiprimes]]
- [[../library/primes/lixiang90_2026_jsp_375_selberg_semiprimes/erdos_462|lixiang90_2026_jsp_375_selberg_semiprimes / erdos_462]]
- [[../library/primes/martins_2026_least_prime_factors_short_intervals_riemann_hypothesis/_index|martins_2026_least_prime_factors_short_intervals_riemann_hypothesis]]
- [[../library/primes/martins_2026_least_prime_factors_short_intervals_riemann_hypothesis/theorem_1_3|martins_2026_least_prime_factors_short_intervals_riemann_hypothesis / theorem_1_3]]
- [[../library/primes/mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices/_index|mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices]]
- [[../library/primes/mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices/theorem_1|mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices / theorem_1]]

<!-- END problem library links -->
