---
name: problems/divisors/E0886
title: Problem 886
desc: |
  For each fixed $\epsilon>0$, every sufficiently large $n$ has
  $O_\epsilon(1)$ divisors in $(n^{1/2},n^{1/2}+n^{1/2-\epsilon})$.
tags:
- Number theory
- Divisors
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:14:29Z
---

# Problem 886

[[problems/divisors/_index|..]]

[[problems/divisors/E0886/claims/_index|claims/]]: The 5 claim pages of Problem 886, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $\epsilon>0$. Is it true that, for all large $n$, the number
of divisors of $n$ in $(n^{1/2},n^{1/2}+n^{1/2-\epsilon})$ is $O_\epsilon(1)$?

**Status.** Yes.
[[problems/divisors/E0886/claims/2026_12_12_guillabert|Max Guillabert]]
proves Ruzsa's conjecture in Lean for every fixed $\epsilon>0$.
[[problems/divisors/E0886/claims/2026_12_12_liu|Peilin Liu's earlier note]]
claims a bound uniform in the starting point of the interval.

**Source.** [erdosproblems.com/886](https://www.erdosproblems.com/886), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #886,
https://www.erdosproblems.com/886.

**References.**

- [ErRo97] Erdős, Paul and Rosenfeld, Moshe, The factor-difference set of
  integers. Acta Arith. (1997), 353-359.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/886.lean).
Guillabert proves `Erdos886.erdos_886` in `Solution.lean`. Liu gives
a separate Lean development. Conjectures.io records a third submission
under the handle kahlio.

## Current assessment

The bound of
[[problems/divisors/E0886/claims/1997_01_01_erdos_rosenfeld|Erdős and Rosenfeld]]
covers $\epsilon\ge1/4$.
[[../library/divisors/guillabert_2026_crx_erdos_886/erdos_886|Guillabert]]
also covers $0<\epsilon<1/4$. When the interval contains divisors,
divide each by the least one and discard the ratio $1$. In each reduced
ratio $a/b$, both $a$ and $b$ divide $n$ and $a-b<b n^{-\epsilon}$.
OpenAI's joint radical bound counts each prime dividing $n$ at most
once across a tuple of ratios. For all large $n$ it forces every
$k$-tuple of these ratios, with $k=\lceil4/\epsilon\rceil+1$, to be a
zero of a fixed nonzero polynomial $P$. If there were more than
$\deg P$ ratios, interpolation in each variable would give $P=0$.
Including the least divisor gives the bound $\deg P+1$.

Even one fixed exponent $0<\epsilon<1/4$ suffices for
[[problems/divisors/E0887/_index|Problem 887]]. For each fixed $C>0$
one eventually has $Cn^{1/4}\le n^{1/2-\epsilon}$, so the same bound
works for all $C$ with a cutoff depending on $C$.

[[../library/number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|Liu's Theorem 1]]
claims a bound depending only on $\epsilon$ for the closed interval
$[X,X(1+n^{-\epsilon})]$ for all $X>0$ and $n\ge1$.
[[problems/divisors/E0886/claims/2026_12_16_radomskii|Artyom Radomskii]]
claims the same for $X\ge1$ in
[[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2|Theorem 1.2]].
Both arguments also use ratios of divisors and OpenAI's work on
Vojta's conjecture. The
[[../library/divisors/kahlio_2026_erdos_problem_886/target|Lean target]]
of [[problems/divisors/E0886/claims/2026_12_15_kahlio|kahlio]] states
the eventual bound for the open interval at $X=\sqrt n$.

## Known results

For every $\epsilon\ge1/4$ the answer is yes. The window lies within
$n^{1/4}$ of $\sqrt n$, where the bound of Erdős and Rosenfeld allows at
most two divisors for every $n$
([[problems/divisors/E0886/claims/1997_01_01_erdos_rosenfeld|claim page]]).
Their Proposition 4.2 gives infinitely many $n$ with four divisors within
about $8n^{1/4}$ of $\sqrt n$
(erdosproblems.com prints $16n^{1/4}$, the paper's bound on the factor
differences), which settles no instance. Letendre's preprint
([[../library/divisors/letendre_2025_divisors_integer_short_interval/_index|card]]),
cited in the erdosproblems.com thread, gives $O(1/(\epsilon-1/4))$ divisors for
every $\epsilon>1/4$ (its Proposition 1 at $\theta=1/2$). That range is already
settled with a stronger bound, and the preprint is not refereed, so it has no
claim page.

## Finite reductions and uniformity requirements

For an upper divisor $d=\sqrt N+t$, $0<t<H$,

$$
d+N/d-2\sqrt N=\frac{t^2}{\sqrt N+t}\in(0,H^2/\sqrt N).
$$

The integer $d+N/d$ increases strictly with $d>\sqrt N$. Hence the interval
contains at most $\lceil H^2/\sqrt N\rceil$ divisors. At $H=N^{1/2-\epsilon}$
this gives at most one for $\epsilon\ge1/4$, but an increasing bound below that
threshold. Complementary divisors give a lower interval of width $H\sqrt
N/(\sqrt N+H)$ and do not improve the exponent.

[[../library/divisors/letendre_2025_divisors_integer_short_interval/_index|Letendre's
Proposition 1]], inspected through its proof, requires width $N^{1/4-\delta}$
at $\theta=1/2$. Matching this problem requires $\delta=\epsilon-1/4>0$,
already in the elementary range. Theorem 1 in the remaining range retains the
$N$-dependent factor $\tau(N)^{1-4\epsilon}V(N)\log\tau(N)$. This does not
give a bound independent of $N$. The elementary argument is author-recorded,
not independently reviewed.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/chan_2015_factors_almost_squares_lattice_points_circles/_index|chan_2015_factors_almost_squares_lattice_points_circles]]
- [[../library/divisors/chan_2015_factors_almost_squares_lattice_points_circles/theorem_2|chan_2015_factors_almost_squares_lattice_points_circles / theorem_2]]
- [[../library/divisors/erdos_1997_factor_difference_set_integers/_index|erdos_1997_factor_difference_set_integers]]
- [[../library/divisors/guillabert_2026_crx_erdos_886/_index|guillabert_2026_crx_erdos_886]]
- [[../library/divisors/guillabert_2026_crx_erdos_886/erdos_886|guillabert_2026_crx_erdos_886 / erdos_886]]
- [[../library/divisors/kahlio_2026_erdos_problem_886/_index|kahlio_2026_erdos_problem_886]]
- [[../library/divisors/kahlio_2026_erdos_problem_886/target|kahlio_2026_erdos_problem_886 / target]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/_index|letendre_2025_divisors_integer_short_interval]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/conjecture_1|letendre_2025_divisors_integer_short_interval / conjecture_1]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/proposition_1|letendre_2025_divisors_integer_short_interval / proposition_1]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/theorem_1|letendre_2025_divisors_integer_short_interval / theorem_1]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/theorem_2|letendre_2025_divisors_integer_short_interval / theorem_2]]
- [[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/_index|radomskii_2026_lattice_points_short_arcs_divisors_short_intervals]]
- [[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|radomskii_2026_lattice_points_short_arcs_divisors_short_intervals / corollary_1_3]]
- [[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2|radomskii_2026_lattice_points_short_arcs_divisors_short_intervals / theorem_1_2]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_886|liu_2026_number_theory_notes / erdos_886]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|liu_2026_number_theory_notes / erdos_886_theorem_1]]

<!-- END problem library links -->
