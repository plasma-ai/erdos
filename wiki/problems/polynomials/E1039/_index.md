---
name: problems/polynomials/E1039
title: Problem 1039
desc: |
  Among monic degree $n$ polynomials with all zeros in the closed
  unit disk, the infimum of the inradius of $\{|f|<1\}$ is
  $(\pi/2+o(1))/n$. With a zero as center the largest guaranteed
  radius is $2^{1/n}-1$.
tags:
- Analysis
- Polynomials
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 1039

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1039/claims/_index|claims/]]: The 5 claim pages of Problem 1039, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(z)=\prod_{i=1}^n(z-z_i)\in \mathbb{C}[z]$ with $\lvert
z_i\rvert \leq 1$ for all $i$. Let $\rho(f)$ be the radius of the largest disc
which is contained in $\{z: \lvert f(z)\rvert< 1\}$.

Determine the behaviour of $\rho(f)$. In particular, is it always true that
$\rho(f)\gg 1/n$?

**Formulation.** Erdős, Herzog and Piranian ask in
[[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_3|Problem 3]]
[EHP58, p. 134] for the asymptotic behavior of the radius guaranteed
in degree $n$. They write $\rho_n$ for this quantity. In the notation
of Geng and Qiu it is

$$
R_n=\inf_f \rho(f),
$$

over the stated polynomials of degree $n\ge1$, counting zeros with
multiplicity. Centers of open disks are unrestricted. For each $f$,
distance to the complement of $\{|f|<1\}$ is continuous, positive
at a zero and zero outside $|z|\le2$. It therefore has a positive
maximum, so a largest open disk exists.
Individual radii can be much larger than $R_n$, as $\rho(z^n)=1$.

**Status.** Yes.
[[problems/polynomials/E1039/claims/2026_09_06_geng_qiu|Geng and Qiu]]
prove $R_n\ge2^{1/n}-1>(\log 2)/n$ for every $n\ge1$ and
$R_n=(\pi/2+o(1))/n$ [GQ26]. This answers both questions.
The model $z^n-1$ is asymptotically extremal. The result does
not identify minimizers at each degree or give $R_n\ge\pi/(2n)$
for every $n$. In fact $R_1=1$.

**Source.** [erdosproblems.com/1039](https://www.erdosproblems.com/1039),
accessed 2026-09-04. The page last edited 27 December 2025 labeled
the problem OPEN. Cite as T. F. Bloom, Erdős Problem #1039,
https://www.erdosproblems.com/1039.

**References.**

- [EHP58] P. Erdős, F. Herzog and G. Piranian,
  [[../library/polynomials/erdos_1958_metric_properties_polynomials/_index|Metric properties of polynomials]].
  J. Analyse Math. 6 (1958), 125–148, Problem 3, p. 134.
- [GQ26] YuJian Geng and Dong Qiu,
  [[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/_index|From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates]].
  [arXiv:2609.06461v1](https://arxiv.org/abs/2609.06461v1),
  6 September 2026.
- [KLR25] M. Krishnapur, E. Lundberg and K. Ramachandran,
  [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/_index|On the area of polynomial lemniscates]].
  arXiv:2503.18270 (2025).
- [Po61] Ch. Pommerenke,
  [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/_index|On metric properties of complex polynomials]].
  Michigan Math. J. 8 (1961), no. 2, 97–115,
  [doi:10.1307/mmj/1028998561](https://doi.org/10.1307/mmj/1028998561).

**Formalization.** Houi's Lean development uses axiomatized inputs.
Geng and Qiu credit Kenta Kitamura with formalizing Price's argument
and report a Lean companion checked with Canto Prover. The solution
here rests on the written argument alone.

## Current assessment

For disks centered at zeros the finite answer follows from a product
bound. If every such disk of radius $2^{1/n}-1$ failed, one could
choose a point with $|f|\ge1$ inside each disk. The product of these
values in modulus would be less than one by
[[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/proposition_2_3|Proposition 2.3]]
of [GQ26].
For $z^n-1$ each zero has a point with $|f|=1$ at this distance.
Thus the best guaranteed radius at a zero is asymptotic to
$(\log 2)/n$ by
[[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4|Corollary 2.4]].

Allowing the center to move improves the constant to $\pi/2$.
For every $0<\varepsilon<\pi/2$ all sufficiently large degrees admit
radius $(\pi/2-\varepsilon)/n$ uniformly over $f$ by
[[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1|Theorem 1.1]].
Indeed, as $n\to\infty$, any sequence with bounded $n\rho(f)$ has
a subsequence converging after rescaling to an entire function.
Its strict sublevel set contains closed disks of every radius
$0<r<\pi/2$. Fixing such a disk before returning to the polynomials
gives radius $r/n$. The lobes of $\{|z^n-1|<1\}$ give the matching
upper bound. Erdős, Herzog and Piranian already noted that this
example rules out any constant larger than $\pi/2$ [EHP58].

## Known Results

- [[problems/polynomials/E1039/claims/1961_01_01_pommerenke|Pommerenke]]
  proved $\rho(f)\ge1/(2en^2)$ in
  [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/theorem_4|Theorem 4]]
  of [Po61].
- The problem commentary credits
  [[problems/polynomials/E1039/claims/2025_03_24_krishnapur_lundberg_ramachandran|Krishnapur, Lundberg and Ramachandran]]
  with $\rho(f)\gg1/(n\sqrt{\log n})$ in
  [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/theorem_8|Theorem 8]]
  of [KLR25].
- [[problems/polynomials/E1039/claims/2026_03_06_houi|Houi]]
  proposed $\rho(f)\ge1/(4n)$ when all critical values have modulus
  at least one. Lundberg pointed to the proof of [KLR25,
  Proposition 18(b)] for the same ideas.
- On 7 May 2026 [[problems/polynomials/E1039/claims/2026_05_07_price|Liam Price]]
  announced the $(\log 2)/n$ bound at a zero with GPT-5.5 Pro.
  Nat Sothanaphan explained the proof and Thomas Bloom stated the
  product inequality. Section 2 of [GQ26] proves the inequality
  and gives the exact guarantee at a zero.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/_index|pommerenke_1961_metric_properties_complex_polynomials]]
- [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/theorem_4|pommerenke_1961_metric_properties_complex_polynomials / theorem_4]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/_index|erdos_1958_metric_properties_polynomials]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_3|erdos_1958_metric_properties_polynomials / problem_3]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_6|erdos_1958_metric_properties_polynomials / theorem_6]]
- [[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/_index|geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates]]
- [[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4|geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates / corollary_2_4]]
- [[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/proposition_2_3|geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates / proposition_2_3]]
- [[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1|geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates / theorem_1_1]]
- [[../library/polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_6_2|geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates / theorem_6_2]]
- [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/_index|krishnapur_2025_area_polynomial_lemniscates]]
- [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/lemma_9|krishnapur_2025_area_polynomial_lemniscates / lemma_9]]
- [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/theorem_8|krishnapur_2025_area_polynomial_lemniscates / theorem_8]]

<!-- END problem library links -->
