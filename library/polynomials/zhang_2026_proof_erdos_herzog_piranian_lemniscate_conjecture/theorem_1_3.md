---
name: polynomials/zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture/theorem_1_3
title: Theorem 1.3 on the longest unit lemniscate
desc: |
  For every positive degree, the monic polynomial $z^n-1$
  maximizes unit lemniscate length. All maximizers arise from
  it by translation and rotation.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:04:13Z
---

***

**Theorem 1.3.** On p. 2 of
[[polynomials/zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture/_index|Zhang's preprint]],
let $p$ be a monic complex polynomial of degree $n\ge1$ and
write $L(p)$ for the Euclidean arclength of $\{z:|p(z)|=1\}$
without multiplicity. Then $L(p)\le L(z^n-1)$, with equality
exactly when
$$
p(z)=(z-z_0)^n-e^{i\theta},\qquad z_0\in\mathbb C,\quad\theta\in\mathbb R.
$$

**Read status.** Proof verified on 22 December 2026 for the
written deduction with local mathematical replacements. The
[[../wiki/problems/polynomials/E0114/claims/evidence/verify/whole_claim/report|report]]
and [[../wiki/problems/polynomials/E0114/claims/evidence/verify/whole_claim/grade|grade]]
include all degrees and the equality assertion. The grade
gives two wording corrections, to a quotient in the numerical
notes and an angular frequency in the report. The arithmetic
uses the correct values.

## Proof and degree ranges

Every monic affine polynomial has a unit circle for its
lemniscate. For $n\ge2$, a maximizer exists. The second
variation in §16, Lemma 16.1, forces every finite critical
value of any maximizer onto the unit circle. A critical point
off the level would give a pole in the deformation velocity
and a strictly positive mixed second derivative of length.
This step applies to every maximizer, which is essential for
the equality assertion.

For distinct critical values on the circle the Möbius variation
of §3 connects the length comparison to a deficit for the
inverse image of a line. Counting distinct real intersections
on source lines gives the deficit in (3.2). The estimates
exclude such a maximizer. The assembly on p. 60 uses the
following ranges.

- Degree two has only one critical point. In degree three,
  Lemma 2.2 uses B. E. Dahlke,
  [*The cubic Erdős–Herzog–Piranian lemniscate inequality*](https://doi.org/10.5281/zenodo.20318611),
  20 May 2026. The review verifies the cubic comparison,
  including Propositions 3.1 and 5.3 and the strict inequality
  for two distinct unit critical values. Dahlke's Theorem 1.1
  states the inequality alone.
- Proposition 15.1 treats quartics. Sections 13–14 combine the
  [[../wiki/problems/polynomials/E0114/claims/evidence/verify/quintic/_index|quintic line bound]]
  with a shape estimate and the circle comparison.
- Sections 11–12 handle degrees six through eight. In degrees
  six and seven the
  [[../wiki/problems/polynomials/E0114/claims/evidence/verify/terminal/_index|128 bounds in Lemma 12.1]]
  enter [[../wiki/problems/polynomials/E0114/claims/evidence/verify/descent/_index|Proposition 12.2]].
  The strict deficits at critical-value diameter two exceed
  $73/100$ and $367/500$, respectively. Proposition 3.18
  transfers the bounds to the circle. Section 10 treats
  $9\le n\le27$.
- Proposition 6.2 uses Proposition 8.1 for $28\le n\le255$
  and Theorem 5.1 for $n\ge256$. This last range uses uniform
  bounds. The numerical checks include the required constants.

If all critical values equal $v$, then every zero of $p'$ is a
zero of $p-v$. With $r$ distinct zeros of $p-v$, the total
derivative multiplicity there is $n-r=n-1$. Thus $r=1$.
Conversely translation and a unit rotation with $\lambda^n=-v$
give the model, of length $2^{1/n}B(1/(2n),1/2)$.

## Premises and replacements

The following literature statements are at claims checked depth.

- [[polynomials/eremenko_1999_length_lemniscates/lemma_4|Eremenko–Hayman Lemma 4]],
  [[polynomials/eremenko_1999_length_lemniscates/lemma_5|Lemma 5]]
  and the [[polynomials/eremenko_1999_length_lemniscates/remark_p5|remark]]
  give existence and a choice of extremal. The review also
  checks existence and the reduction for every extremal directly.
- [[polynomials/fryntov_2009_new_estimates_length_erdos_herzog/local_maximum_p4|Fryntov–Nazarov]],
  [arXiv:0808.0717v1](https://arxiv.org/pdf/0808.0717v1), p. 4,
  give a local maximum at the model in each fixed degree.
  The radius may depend on $n$ and no strictness is needed.
- E. B. Saff, [*Logarithmic potential theory with applications to approximation theory*](https://pages.cs.wisc.edu/~deboor/sat/papers/14/14.pdf),
  *Surveys in Approximation Theory* **5** (2010), 165–200,
  Theorems 1.9 and 3.5 and (3.2)–(3.3), gives the limiting
  pair-product and exterior-map descriptions of capacity. The
  reviewer also checked the normalizations. The inverse map
  from the exterior disk starts with $\operatorname{cap}(E)w$.
- The boundary calculation uses
  [DLMF 5.5.5](https://dlmf.nist.gov/5.5.E5), the gamma
  duplication formula. The reviewer derives the limit without
  assuming a choice of basis for DLMF 15.10.21.

The [[../wiki/problems/polynomials/E0114/claims/evidence/verify/whole_claim/_index|local proof record]]
supplies substitutes for the uses of Lemmas 2.7, 2.8, 2.13
and 9.4 and the numerical dependencies of Appendix A.
The three narrower reviews cover only their stated estimates.

## Bears on

- [[../wiki/problems/polynomials/E0114/_index|Problem 114]] asks whether the
  model maximizes length. This theorem answers yes in every
  positive degree and identifies all equality cases.
