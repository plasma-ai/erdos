---
name: problems/discrepancy/E0995
title: Problem 995
desc: |
  Asks for the growth, for almost every $\alpha$, of
  $\sum_{k\le N}f(\{\alpha n_k\})$, where $f\in L^2([0,1])$ and $n_k$ is a
  lacunary integer sequence.
tags:
- Analysis
- Discrepancy
status: solved
claim: disproved
parts:
- example
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:40:59Z
---

# Problem 995

[[problems/discrepancy/_index|..]]

[[problems/discrepancy/E0995/claims/_index|claims/]]: The 4 claim pages of Problem 995, one per claimant's result.
The problem's standing derives from them.

***

**Statement.** Let $n_1<n_2<\cdots$ be a lacunary sequence of integers and $f\in
L^2([0,1])$. Estimate the growth of, for almost all $\alpha$,

$$
\sum_{1\leq k\leq N}f(\{ \alpha n_k\}).
$$

For example, is it true that, for almost all $\alpha$,

$$
\sum_{1\leq k\leq N}f(\{ \alpha n_k\})=o(N\sqrt{\log\log N})?
$$

**Formulation.** The estimate of growth has no prescribed target. The
example is the sole definite question, labeled `example`.

**Status.** The example has a negative answer. Boon Suan Ho constructs a
mean-zero $L^2$ function and a lacunary sequence for which the sums divided
by $N\sqrt{\log\log N}$ have infinite positive limsup almost everywhere.
Quas and Wierdl's 2004 preprint states results that give the universal
bound $o(N\sqrt{\log N})$ and counterexamples to every prescribed
smaller scale. Mira Leung and Sigurd Høystad claim Lean disproofs.

**Source.** [erdosproblems.com/995](https://www.erdosproblems.com/995), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #995,
https://www.erdosproblems.com/995.

**References.**

- [Er49d] Erdős, P., On the strong law of large numbers. Trans. Amer. Math. Soc.
  (1949), 51-56.
- [Er64b] Erdős, P., Problems and results on diophantine approximations.
  Compositio Math. (1964), 52-65.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/995.lean)
uses a mean-zero function. The account peilinliu66-dev claims
[[../library/analysis/peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization/full_resolution|a formalization of Ho's example]].
[[problems/discrepancy/E0995/claims/2026_12_05_leung|Leung]] claims
the negation of the universal estimate.
[[problems/discrepancy/E0995/claims/2026_12_08_hoystad|Høystad]] also
claims the sharp upper and lower estimates. Skyler Niedzielski's
[Palomar abstract](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000008&version=1)
of 15 December 2026 lists a formalization of Erdős's 1949 lower estimate.

## Current assessment

[[problems/discrepancy/E0995/claims/2026_04_20_ho|Ho's construction]]
(arXiv:2604.18535v2, Theorem 1.6 at $p=2$) uses a single mean-zero
function and a sequence with successive ratios at least two. On one set
of full measure the sums divided by $N(\log N)^{1/2-\varepsilon}$ have
limsup $+\infty$ for every $\varepsilon>0$.
Taking $\varepsilon=1/4$ answers the displayed question since
$(\log N)^{1/4}/\sqrt{\log\log N}\to\infty$.

[[problems/discrepancy/E0995/claims/2004_08_31_quas_wierdl|Quas and Wierdl's Theorem B(2)]]
allows any aperiodic measure-preserving map at times $2^j$. For the
doubling map, those iterates give the lacunary dilates $2^{2^j}$.
For every positive $M_N=o(N\sqrt{\log N})$ the theorem supplies an
$f\in L^2$ whose sums divided by $M_N$ have infinite positive limsup
almost everywhere. In particular $M_N=N\sqrt{\log\log N}$ for large
$N$ gives a counterexample, even after subtracting the mean of $f$.

For the universal upper bound apply their
[[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_2_3|Theorem 2.3]]
to $|f|$ and the first $2^t$ positive integer dilates with weight
$t^{-1/2}$. The sum of the absolute values is $o(2^t\sqrt t)$ almost
everywhere. For $2^{t-1}<N\le2^t$ this gives $o(N\sqrt{\log N})$
by monotonicity. The lower example can depend on the smaller scale.

The [independent examination](claims/evidence/verify/ho_theorem_1_6/report.md)
and [passing grade](claims/evidence/verify/ho_theorem_1_6/grading.md)
cover only Ho's $p=2$ construction and its disproof of the example.
The grader found that processing full PDF text layers to locate the
reviewed passages did not affect independence. The reviewer saw no
neighboring mathematical passages.
The reading on 2026-12-20 covered the Quas--Wierdl preprint statements,
Koch's Theorem 1, the Lean statements above and Niedzielski's abstract.
It included no journal comparison or Lean replay.

## Known Results

Erdős [Er49d] constructed a lacunary sequence and $f\in L^2([0,1])$ such that,
for every $\epsilon>0$ and almost all $\alpha$, the sums
$\sum_{k\le N}f(\{\alpha n_k\})$ exceed $N(\log\log N)^{1/2-\epsilon}$
infinitely often, and proved that for every lacunary sequence and every
$f\in L^2$ the sums are $o(N(\log N)^{1/2+\epsilon})$ for almost all
$\alpha$; in [Er64b] he thought the lower bound closer to the truth.

Quas and Wierdl's
[[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/_index|preprint]]
of 31 August 2004 gives the sharp scale by the specialization above.
The journal article appeared online in 2009.

Ho's
[[../library/analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/_index|preprint]],
arXiv:2604.18535v2, Theorem 1.6, states the lower construction for all
$2\le p<\infty$ with exponent $1/p-\varepsilon$. Remark 7.1 states the
upper bound $O(N(\log N)^{1/p+\varepsilon})$ for increasing sequences.
The
[[research/graph_ramsey_interfaces/probability_and_growth_interfaces|growth comparison]]
details the consequence for the example at $p=2$.

Bennet Luis Koch's
[[../library/analysis/koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995/theorem_1|Theorem 1]]
of 30 November 2026 claims a refinement. Even with every ratio
$n_{j+1}/n_j$ confined to any prescribed interval
$[\lambda,\Lambda]$ with $1<\lambda<\Lambda<\infty$, each positive
$M_N=o(N\sqrt{\log N})$ admits a centered $L^2$ example whose sums
divided by $M_N$ have limsup $+\infty$ and liminf $-\infty$ almost
everywhere.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/erdos_1949_strong_law_large_numbers/_index|erdos_1949_strong_law_large_numbers]]
- [[../library/analysis/erdos_1949_strong_law_large_numbers/remark_p52|erdos_1949_strong_law_large_numbers / remark_p52]]
- [[../library/analysis/erdos_1949_strong_law_large_numbers/theorem_1|erdos_1949_strong_law_large_numbers / theorem_1]]
- [[../library/analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/_index|ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike]]
- [[../library/analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/_index|hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale]]
- [[../library/analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_disproof|hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale / erdos995_disproof]]
- [[../library/analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_erdos_lower_bound|hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale / erdos995_erdos_lower_bound]]
- [[../library/analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_general_lower|hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale / erdos995_general_lower]]
- [[../library/analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_sharp_upper|hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale / erdos995_sharp_upper]]
- [[../library/analysis/koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995/_index|koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995]]
- [[../library/analysis/koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995/theorem_1|koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995 / theorem_1]]
- [[../library/analysis/peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization/_index|peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization]]
- [[../library/analysis/peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization/full_resolution|peilinliu66_dev_2026_jsp_000828_erdos_995_complete_lean_formalization / full_resolution]]
- [[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/_index|quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages]]
- [[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_2_3|quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages / theorem_2_3]]
- [[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_b|quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages / theorem_b]]
- [[../library/discrepancy/erdos_1964_problems_results_diophantine_approximations/_index|erdos_1964_problems_results_diophantine_approximations]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_995|leung_2026_formal_conjectures_proofs / erdos_995]]

<!-- END problem library links -->
