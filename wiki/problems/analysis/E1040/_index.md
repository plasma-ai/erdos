---
name: problems/analysis/E1040
title: Problem 1040
desc: |
  Asks whether the infimum $\mu(F)$ of areas of $\{z:\lvert f(z)\rvert<1\}$ over
  monic $f$ with roots in a closed infinite $F\subseteq\mathbb{C}$, is
  determined by the transfinite diameter of $F$, and whether $\mu(F)=0$ when
  that diameter is $\geq 1$.
tags:
- Analysis
parts:
- determined_by_diameter
- vanishes_at_diameter_one
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:57:02Z
---

# Problem 1040

[[problems/analysis/_index|..]]

[[problems/analysis/E1040/claims/_index|claims/]]: The 9 claim pages of Problem 1040, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $F\subseteq \mathbb{C}$ be a closed infinite set, and let
$\mu(F)$ be the infimum of

$$
\lvert \{ z: \lvert f(z)\rvert < 1\}\rvert,
$$

as $f$ ranges over all polynomials of the shape $\prod (z-z_i)$ with $z_i\in F$.

Is $\mu(F)$ determined by the transfinite diameter of $F$? In particular, is
$\mu(F)=0$ whenever the transfinite diameter of $F$ is $\geq 1$?

**Status.** No to the first question, yes to the second.
[[problems/analysis/E1040/claims/2026_04_03_ghosh_ramachandran|Ghosh and Ramachandran]]
give sets of the same transfinite diameter with different values of $\mu$.
For every closed infinite $F$ of transfinite diameter at least $1$,
$\mu(F)=0$, even at equality. The
[[problems/analysis/E1040/claims/2026_09_06_gessel|written proof]]
reconstructs Gessel's argument. Gessel credits
[[problems/analysis/E1040/claims/2026_09_06_shlummi|shlummi]]
with an earlier public proof of the same implication.

**Source.** [erdosproblems.com/1040](https://www.erdosproblems.com/1040),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1040,
https://www.erdosproblems.com/1040.

**References.**

- [EHP58] Erdős, P. and Herzog, F. and Piranian, G., Metric properties of
  polynomials. J. Analyse Math. (1958), 125-148.
- [ErNe73] Erdős, P. and Netanyahu, E., A remark on polynomials and the
  transfinite diameter. Israel J. Math. (1973), 23-25.
- [Fe26] T. Feng et al, Semi-Autonomous Mathematics Discovery with Gemini: A
  Case Study on the Erdős Problems. arXiv:2601.22401 (2026).

**Formalization.** On 2026-10-07 formal-conjectures had no statement; a pull
request proposing one (number 5300), marked research solved and pointing to
Gessel's Lean proof, was opened on 6 September 2026 and was still open that day.
The claimant-run Lean developments are described on the claim pages.

## Current assessment

For the erdosproblems.com formulation, the products have positive degree
and may have repeated roots. The infimum ranges over all degrees.

**Dependence on the diameter.** At every transfinite diameter $0<t<1$,
[[problems/analysis/E1040/claims/2026_04_03_ghosh_ramachandran|Ghosh and Ramachandran]]
(arXiv:2604.03036v3, Example 2.1) compare a closed disk of radius $t$
with a union of two short intervals far apart. In the disk case every
admissible product has modulus below $1$ on the concentric open disk of
radius $1-t$. For $[j,b]\cup[-b,-j]$ with $j\ge2$ and $b=\sqrt{j^2+4t^2}$,
the transfinite diameter remains $t$ while $(z-j)(z+j)$ gives area at
most $2\pi/j^2$.
The erdosproblems.com commentary (last edited 1 February 2026) credits
[[problems/analysis/E1040/claims/2026_01_29_feng|Aletheia]] [Fe26] with
the negative answer. Feng and coauthors describe a different construction
using two countable compact sets of transfinite diameter zero.

**Vanishing at and above one.** The difficulty at diameter $1$ is that
a limiting logarithmic potential can vanish on a set of positive area.
In Plasma AI's
[[problems/analysis/E1040/claims/2026_09_06_gessel|reconstruction]]
of Gessel's argument, maximizing Vandermonde products give a probability
measure on a compact $F$ with potential nonnegative almost everywhere.
Planar $L^2$ duality and a comparison of Cauchy transforms on thin strips
give a perturbation with strictly positive potential except on a set of
arbitrarily small area in a fixed disk. Approximation by equal masses on
$F$ then gives the required polynomials. For unbounded $F$ a quadratic
with widely separated roots suffices. This proves an infimum of zero
without giving a rate in the degree.

[[problems/analysis/E1040/claims/2026_09_05_tzachristas|Tzachristas]]
states the implication in Corollary 7.3 of a preprint submitted to arXiv
on 5 September 2026. On 6 September
[[problems/analysis/E1040/claims/2026_09_06_shlummi|shlummi]] and Gessel
each posted a manuscript and Lean source. Gessel withdrew any claim of
first public resolution in favor of shlummi.
[[problems/analysis/E1040/claims/2026_09_06_kitamura|Kitamura]]
also reports a Lean proof using the infimum of finite Fekete diameters.
The identification with the classical limit is absent from that development.

**Earlier results.**
[[problems/analysis/E1040/claims/1958_12_01_erdos_herzog_piranian|Erdős, Herzog and Piranian]]
[EHP58] noted vanishing for a segment or closed disk of transfinite
diameter at least $1$. They showed that below transfinite diameter $1$
the sublevel set contains a disk of radius bounded below in terms of $F$.
[[../library/analysis/erdos_1973_remark_polynomials_transfinite_diameter/_index|Erdős and Netanyahu]]
[ErNe73] made the radius depend only on the diameter for bounded connected
$F$. Above capacity $1$, Ghosh and Ramachandran give the sharp exponential
decay rate of the degree-$n$ minimal area for every compact set.
[[problems/analysis/E1040/claims/2024_02_03_krishnapur_lundberg_ramachandran|Krishnapur, Lundberg and Ramachandran]]
had proved vanishing there under a Frostman-type bound on the equilibrium
measure. Their
[[problems/analysis/E1040/claims/2025_03_24_krishnapur_lundberg_ramachandran|March 2025 preprint]]
states the result at capacity $1$ for closures of bounded open sets with
$C^2$ boundary.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/erdos_1973_remark_polynomials_transfinite_diameter/_index|erdos_1973_remark_polynomials_transfinite_diameter]]
- [[../library/analysis/erdos_1973_remark_polynomials_transfinite_diameter/lemma_p23|erdos_1973_remark_polynomials_transfinite_diameter / lemma_p23]]
- [[../library/analysis/erdos_1973_remark_polynomials_transfinite_diameter/theorem_p23|erdos_1973_remark_polynomials_transfinite_diameter / theorem_p23]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/_index|feng_2026_semi_autonomous_mathematics_discovery_gemini_case]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p18|feng_2026_semi_autonomous_mathematics_discovery_gemini_case / solution_p18]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/_index|erdos_1958_metric_properties_polynomials]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_4|erdos_1958_metric_properties_polynomials / problem_4]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_4|erdos_1958_metric_properties_polynomials / theorem_4]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_6|erdos_1958_metric_properties_polynomials / theorem_6]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_8|erdos_1958_metric_properties_polynomials / theorem_8]]
- [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/_index|krishnapur_2025_area_polynomial_lemniscates]]
- [[../library/polynomials/krishnapur_2025_area_polynomial_lemniscates/theorem_6|krishnapur_2025_area_polynomial_lemniscates / theorem_6]]

<!-- END problem library links -->
