---
name: problems/analysis/E1117
title: Problem 1117
desc: |
  For a nonmonomial entire function the number of maximum modulus
  points on circles can have infinite upper limit, but its lower
  limit is always finite.
tags:
- Analysis
status: solved
claim: answered
parts: [limsup, liminf]
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 1117

[[problems/analysis/_index|..]]

[[problems/analysis/E1117/claims/_index|claims/]]: The 3 claim pages of Problem 1117, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(z)$ be an entire function which is not a monomial. Let
$\nu(r)$ count the number of $z$ with $\lvert z\rvert=r$ such that $\lvert
f(z)\rvert=\max_{\lvert z\rvert=r}\lvert f(z)\rvert$. (This is a finite quantity
if $f$ is not a monomial.)

Is it possible for

$$
\limsup \nu(r)=\infty?
$$

Is it possible for

$$
\liminf \nu(r)=\infty?
$$

**Status.** Yes for the upper limit and no for the lower limit,
both taken as $r\to\infty$ for a single fixed function.
[[problems/analysis/E1117/claims/1968_01_01_herzog_piranian|Herzog and Piranian]]
are credited with the first answer in 1968. The later construction
of [[problems/analysis/E1117/claims/2026_07_10_pardo_simon_sixsmith|Pardo-Simón and Sixsmith]]
gives $\nu(r_n)\ge2n+1$ along radii $r_n\to\infty$.
The [[problems/analysis/E1117/claims/2026_09_05_gu|result submitted by Qiyuan Gu]]
gives $\nu(r)\le2k$ outside a countable set of radii for each
nonzero nonmonomial entire $f$, where $k$ is the gap between the
exponents of its first two nonzero Taylor terms.

**Source.** [erdosproblems.com/1117](https://www.erdosproblems.com/1117),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1117,
https://www.erdosproblems.com/1117.

**References.**

- [GlPa24] Glücksam, Adi and Pardo-Simón, Leticia, An approximate solution to
  Erdős' maximum modulus points problem. J. Math. Anal. Appl. 531 (2024), no. 1,
  Paper No. 127768, 20.
- [Ha74] Hayman, W. K., Research problems in function theory: new problems.
  (1974), 155-180.
- [HePi68] Herzog, F. and Piranian, G., The counting function for points of
  maximum modulus. (1968), 240-243.

**Formalization.** The manuscript submitted by Gu reports a partial
Lean formalization. The lower-limit deduction assumes an analytic
fiber bound. The two answers here rest on written proofs.

## Current assessment

**Upper limit.** The erdosproblems.com commentary and Hayman and
Lingham's [[../library/polynomials/hayman_lingham_2018_research_problems_function_theory/problem_2_16|Update 2.16]]
credit Herzog and Piranian [HePi68] with the first answer.
Glücksam and Pardo-Simón [GlPa24] report that the 1968 example
has $\nu(n)=n$ at every positive integer. This leaves the behavior
between these radii undetermined.

In a different [[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_1_1|construction]],
Pardo-Simón and Sixsmith use logarithmic coordinates, so each
vertical line corresponds to a circle. They adjust openings in
a domain until the maxima on a central interval and $n$ pairs of
side intervals are equal. Compactness gives a single function
realizing the equalities at every selected radius. The general
approximation estimate in their Theorem 2.2 fails, but the
[[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_2_2|restricted estimate]]
holds for the domains used here.

**Lower limit.** The
[[../library/analysis/anonymous_2026_bound_number_maximum_modulus_points/theorem_1_1|countable-exception theorem]]
uses $A(z)=zf'(z)/f(z)$. At every radius where $\log M(r,f)$
is differentiable in $\log r$, all maximizing points have the
same real value of $A$. A degree bound for the corresponding
analytic curve limits their number to $2k$ after at most countably
many further radii are excluded. Every interval $(R,R+1)$ with
$R>0$ contains a remaining radius. Thus
$\liminf_{r\to\infty}\nu(r)\le2k$, even though there can be
arbitrarily many maxima at selected exceptional radii.

Glücksam and Pardo-Simón's
[[../library/analysis/glucksam_2024_approximate_solution_erdos_maximum_modulus_points/theorem_1_2|approximate analogue]]
gives a function for which, for each $\varepsilon>0$, the number
of connected components of
$\{|z|=r,\ |f(z)|>M(r,f)-\varepsilon\}$ tends to infinity.
These arcs need not each contain an exact maximum.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/anonymous_2026_bound_number_maximum_modulus_points/_index|anonymous_2026_bound_number_maximum_modulus_points]]
- [[../library/analysis/anonymous_2026_bound_number_maximum_modulus_points/lemma_3_1|anonymous_2026_bound_number_maximum_modulus_points / lemma_3_1]]
- [[../library/analysis/anonymous_2026_bound_number_maximum_modulus_points/proposition_4_2|anonymous_2026_bound_number_maximum_modulus_points / proposition_4_2]]
- [[../library/analysis/anonymous_2026_bound_number_maximum_modulus_points/theorem_1_1|anonymous_2026_bound_number_maximum_modulus_points / theorem_1_1]]
- [[../library/analysis/glucksam_2024_approximate_solution_erdos_maximum_modulus_points/_index|glucksam_2024_approximate_solution_erdos_maximum_modulus_points]]
- [[../library/analysis/glucksam_2024_approximate_solution_erdos_maximum_modulus_points/question_1_1|glucksam_2024_approximate_solution_erdos_maximum_modulus_points / question_1_1]]
- [[../library/analysis/glucksam_2024_approximate_solution_erdos_maximum_modulus_points/theorem_1_2|glucksam_2024_approximate_solution_erdos_maximum_modulus_points / theorem_1_2]]
- [[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/_index|pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points]]
- [[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_1_1|pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points / theorem_1_1]]
- [[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_2_2|pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points / theorem_2_2]]
- [[../library/polynomials/hayman_lingham_2018_research_problems_function_theory/_index|hayman_lingham_2018_research_problems_function_theory]]
- [[../library/polynomials/hayman_lingham_2018_research_problems_function_theory/problem_2_16|hayman_lingham_2018_research_problems_function_theory / problem_2_16]]

<!-- END problem library links -->
