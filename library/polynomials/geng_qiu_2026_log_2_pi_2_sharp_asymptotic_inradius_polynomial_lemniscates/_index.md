---
name: polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates
title: "From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates"
desc: |
  Geng and Qiu obtain the sharp asymptotic inradius guaranteed by a
  monic degree $n$ polynomial with all zeros in the closed unit disk.
  The coefficient of $1/n$ is $\pi/2$ with unrestricted centers and
  $\log 2$ when a zero must be the center.
license: reserved
created: 2026-12-22T04:58:33Z
updated: 2026-12-22T05:02:36Z
---

# From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates

[[polynomials/_index|..]]

[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4|corollary_2_4]]: Every admissible polynomial of degree $n$ has a zero centering
an open disk of radius $2^{1/n}-1$ inside its strict sublevel
set, and the roots of unity show sharpness.

[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/proposition_2_3|proposition_2_3]]: For points $w_i$ within $t$ of the corresponding zeros $z_i$,
the product of the absolute polynomial values at the $w_i$ is
at most $((1+t)^n-1)^n$.

[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1|theorem_1_1]]: The infimum $R_n$ of the inradius of $\{|p|<1\}$ for monic
degree $n$ polynomials with zeros in the closed unit disk
satisfies $nR_n\to\pi/2$, with $z^n-1$ asymptotically extremal.

[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_6_2|theorem_6_2]]: Under a strip bound, uniform exponential decay on the left and
a modulus reflection identity, the strict sublevel set of an
entire function contains closed disks of every radius below $\pi/2$.

***

YuJian Geng and Dong Qiu, *From log 2 to π/2: the sharp asymptotic
inradius of polynomial lemniscates*,
[arXiv:2609.06461v1](https://arxiv.org/abs/2609.06461v1),
6 September 2026, [17 pages](https://arxiv.org/pdf/2609.06461v1).
The PDF metadata gives YuJian. The declaration on p. 16 and the
[forum submission](https://www.erdosproblems.com/forum/thread/1039/proof-claims#proof-claim-288)
of 9 September 2026 give Yujian.

**Terms.** The PDF metadata read on 22 December 2026 identifies
[arXiv's nonexclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/).
No copy is held here.

**Digest.** Consider open disks contained in the set where a monic
polynomial with all zeros in the closed unit disk has modulus less
than one. The best universal radius depends on the allowed centers.

- [[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/proposition_2_3|Proposition 2.3]]
  bounds the product of the polynomial values in modulus at one
  point near each zero. It gives the exact guarantee $2^{1/n}-1$
  at a zero in
  [[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4|Corollary 2.4]].
- [[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1|Theorem 1.1]]
  answers [[../wiki/problems/polynomials/E1039/_index|Problem 1039]]
  by giving $(\pi/2+o(1))/n$ for unrestricted centers. The proof
  rescales near the unit circle and applies
  [[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_6_2|Theorem 6.2]]
  to an entire limit. For each $r<\pi/2$ a disk of radius $r$ in
  the limit gives a disk of radius $r/n$ in the original plane.

**Credit.** [[polynomials/erdos_1958_metric_properties_polynomials/problem_3|Problem 3]]
of Erdős, Herzog and Piranian gives the upper obstruction from
$z^n-1$. Geng and Qiu prove the matching asymptotic lower bound.
They credit Price's earlier announcement, Sothanaphan's explanation,
Bloom's formulation of the product bound and Kitamura's formalization
of that argument (pp. 1–2, references [4]–[7]). The authors credit
ChatGPT with assistance on the proof, exposition and Lean code.
They describe Geng's role in directing the project and developing
the proof and Qiu's mathematical review and guidance on p. 16.

**Read status.** Proof verified for the results above in the
[[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/_index|graded written review]]
of §§1–7, the conclusion and references. The review checked six
classical analytic inputs at statement and application level.
The declaration, public posts, historical priority and the reported
Lean and Canto Prover checks are outside that assessment.
