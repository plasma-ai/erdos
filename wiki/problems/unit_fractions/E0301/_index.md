---
name: problems/unit_fractions/E0301
title: Problem 301
desc: |
  Della Pietra proves $f(N)\ge(1/2+\varepsilon)N$ for a fixed
  $\varepsilon>0$ and every sufficiently large $N$. The sets
  exclude reciprocal relations of all lengths among distinct
  members. The sharp asymptotic remains open.
tags:
- Number theory
- Unit fractions
status: solved
claim: disproved
parts: [one_half]
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-10-08T02:16:54Z
---

# Problem 301

[[problems/unit_fractions/_index|..]]

[[problems/unit_fractions/E0301/claims/_index|claims/]]: The 4 claim pages of Problem 301, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(N)$ be the size of the largest $A\subseteq \{1,\ldots,N\}$
such that there are no solutions to

$$
\frac{1}{a}= \frac{1}{b_1}+\cdots+\frac{1}{b_k}
$$

with distinct $a,b_1,\ldots,b_k\in A$?

Estimate $f(N)$. In particular, is it true that $f(N)=(\tfrac{1}{2}+o(1))N$?

**Formulation.** The relation is an equality. Its length $k$ can
be any integer at least two, since equality at length one would
force repeated denominators. The two-term restriction alone defines
[[problems/unit_fractions/E0302/_index|Problem 302]],
so $f_{301}(N)\le f_{302}(N)$. The divisibility condition in
[[problems/unit_fractions/E0327/_index|Problem 327]]
is a different question. Erdős and Graham discuss all three in
[ErGr80, pp. 36–37].

**Status.** No.
[[problems/unit_fractions/E0301/claims/2026_07_30_della_pietra|Donald Della Pietra]]
proves that $f(N)\ge(1/2+\varepsilon)N$ for some absolute
$\varepsilon>0$ and every sufficiently large $N$ [DP26, Theorem 1.1].
This settles the particular question. The request for an estimate has
no specified target. The sharp asymptotic remains open.

**Source.** [erdosproblems.com/301](https://www.erdosproblems.com/301),
accessed 2026-09-17 and 2026-10-07. The page last edited 16 January
2026 labeled the problem OPEN. It credits Kevin Barreto, Stijn Cambie,
Zach Hunter and Wouter van Doorn. Cite as T. F. Bloom, Erdős Problem
#301, https://www.erdosproblems.com/301.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève (1980), p. 37 (erdosproblems.com gives no page).
  Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Wa26] Wang, Xinjun, A 667/806 Upper Bound for Erdős Problem #301 on
  Unit-Fraction-Free Sets. Unpublished manuscript dated 27 May 2026,
  posted on ResearchGate; not refereed, not cited by erdosproblems.com,
  described in the erdosproblems.com thread as AI-generated without a
  disclaimer. Theorem 1, p. 2. Library home:
  [[../library/unit_fractions/wang_2026_667_806_upper_bound_erdos_problem/_index|wang_2026_667_806_upper_bound_erdos_problem]].
- [DP26] Donald Della Pietra,
  [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/_index|A positive-density improvement for all-length unit-fraction-free sets]].
  Draft of 30 July 2026, ten pages.
- [OEIS] Raza, H., Sequence A390394, The On-Line Encyclopedia of Integer
  Sequences (2025; entry last modified 10 August 2026, server time): $f(n)$
  for $n\le60$, computed by integer linear programming; read 2026-09-17.
- The erdosproblems.com commentary attributes the $25/28$ argument to Wouter van
  Doorn and the non-distinct remark to Stijn Cambie and Wouter van Doorn;
  neither has a written source beyond erdosproblems.com. The argument's claim
  page is
  [[problems/unit_fractions/E0301/claims/2025_09_16_van_doorn|2025_09_16_van_doorn]].

**Formalization.** Section 8 of [DP26] describes a separate Lean
development. The accepted lower bound rests on the written proof.
The [[problems/unit_fractions/E0301/claims/2026_07_30_della_pietra|claim page]]
distinguishes the two arguments.

## Current assessment

**The half interval.** The interval $(N/2,N]\cap\mathbb N$ has
$\lceil N/2\rceil$ members. Each reciprocal is smaller than $2/N$,
whereas two or more reciprocals sum to at least $2/N$. On p. 37
Erdős and Graham ask whether some fixed proportion above one half
is possible. The answer to that formulation is yes. Della Pietra's
gain over this interval is at least $\varepsilon N-1/2$ for all
large $N$. This is a positive proportion of $N$ and rules out the
half-density asymptotic in the Statement.

**Construction.** The proof of
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/theorem_1_1|Theorem 1.1]]
places all denominators in $(N/3,N]$. Distinctness gives $ak<N$,
so only $k=2$ can occur, and then $a<N/2$. The construction
restricts the prime factors of the numbers it adds below $N/2$.
These numbers are odd, so any two-term relation must have both
$b_1,b_2$ even and in the upper interval. Estimates for the
number of such triples allow the deletion of every conflicting $a$
while retaining a positive gain. The
[[problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/report|written review]]
gives independent proofs of the two required analytic bounds.

**A variant with repetition.** If equal summands are allowed, a
pair $a,b=ma$ with $m\ge2$ gives $1/a=m/b$. Grouping integers by
their odd part partitions $[1,N]$ into $\lceil N/2\rceil$ chains
under divisibility. At most one element from each chain is allowed.
The half interval still works, so this variant has maximum
$\lceil N/2\rceil$. The site credits the divisibility observation
to Cambie and van Doorn.

## Progress and known results

The lower bound gives $\liminf f(N)/N>1/2$. It does not determine
whether $f(N)/N$ converges. The following upper bounds remain
separate pending claims.

- [[problems/unit_fractions/E0301/claims/2025_09_16_van_doorn|Wouter van Doorn]]
  gives $f(N)\le(25/28+o(1))N$ in the erdosproblems.com commentary.
  For $D=\{2,3,4,6,12\}$ each four-element subset contains a
  relation. Take $a=8^i9^jd$ with $i,j\ge0$ and $(d,6)=1$. The
  dilates $aD$ are disjoint because the valuations at $2$ and $3$
  modulo $3$ and $2$ respectively identify the multiplier in $D$.
  The admissible $a$ have density
  $\frac13\cdot\frac87\cdot\frac98=\frac37$.
  Each $a\le N/12$ forces two omissions and each
  $N/12<a\le N/6$ forces one, for at least $3N/28+o(N)$ in all.
- [[problems/unit_fractions/E0301/claims/2026_05_27_wang|Xinjun Wang]]
  claims $f(N)\le(667/806+o(1))N$ in
  [[../library/unit_fractions/wang_2026_667_806_upper_bound_erdos_problem/theorem_1|Theorem 1]]
  of [Wa26], using the nontrivial divisors of $720$ and a finite
  certificate.
- [[problems/unit_fractions/E0301/claims/2026_07_30_della_pietra_upper|Della Pietra's separate upper bound]]
  of $(15437/19344+o(1))N$ uses the $60$ divisors of $5040$.
  The lower-bound proof uses neither of these finite certificates.

The July 2026 discussion also reports a computational constant of
$319/390$. The finite values in [OEIS] begin $1,2,3,4,5,5,6$ and
were tabulated through $N=60$ in the cited entry.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
- [[../library/unit_fractions/bloom_2021_density_conjecture_about_unit_fractions/_index|bloom_2021_density_conjecture_about_unit_fractions]]
- [[../library/unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/_index|breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers]]
- [[../library/unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_1_1|breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers / theorem_1_1]]
- [[../library/unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_3_1|breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers / theorem_3_1]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/_index|della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/theorem_1_1|della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets / theorem_1_1]]
- [[../library/unit_fractions/liu_2024_further_questions_regarding_unit_fractions/_index|liu_2024_further_questions_regarding_unit_fractions]]
- [[../library/unit_fractions/wang_2026_667_806_upper_bound_erdos_problem/_index|wang_2026_667_806_upper_bound_erdos_problem]]
- [[../library/unit_fractions/wang_2026_667_806_upper_bound_erdos_problem/lemma_1|wang_2026_667_806_upper_bound_erdos_problem / lemma_1]]
- [[../library/unit_fractions/wang_2026_667_806_upper_bound_erdos_problem/proposition_1|wang_2026_667_806_upper_bound_erdos_problem / proposition_1]]
- [[../library/unit_fractions/wang_2026_667_806_upper_bound_erdos_problem/theorem_1|wang_2026_667_806_upper_bound_erdos_problem / theorem_1]]

<!-- END problem library links -->
