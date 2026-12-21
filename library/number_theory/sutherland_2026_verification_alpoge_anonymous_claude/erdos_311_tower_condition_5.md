---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5
title: Arithmetic.V.SharpForm.towerCondition_5
desc: |
  The Lean theorem gives a logarithmic determinant inequality outside a bounded
  polynomial exceptional set. Astra uses the rational case for Problem 311.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** Levent Alpöge, an anonymous collaborator and Claude,
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|Sutherland's readable edition]]
of 16 December 2026, project `06-vojta` (Apache-2.0 per the edition's
license). The theorem is in
[AdjoinRange.lean, line 44](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/VojtaSharpForm/GermDepthBounds/AdjoinRange.lean#L44).
Its type is specified in
[TowerCondition.lean, lines 12–29](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/VojtaSharpForm/GermDepthBounds/TowerCondition.lean#L12-L29).
The following uses the notation of the source.

**Statement.** Take $n,\beta\in\mathbb N$, finite index sets $I,J$ with
$|I|\le n$, $|J|\le 2^\beta$, and a number field $F$ of degree $d$.
For each $j\in J$ impose an integer polynomial equation in the base
variables indexed by $I$ and the single auxiliary variable indexed by
$j$. Each polynomial is bounded at $2^\beta$, where
[bounded at $g$](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/EffectiveFaltingsCosets/EffectiveSpecialisation/Bounded.lean#L19-L26)
means total degree at most $g$ and sum of absolute coefficients at most
$2^g$.

Let $x\in F^{I\sqcup J}$ solve these equations with nonsingular Jacobian
in the auxiliary variables, and let $v_s$ for $s\in I$ be tangent
vectors whose base components form the identity matrix. Put

$$
E=T_4\big(2^{10^4(n+d+1)^3}(\beta+1)\big),\qquad
T_0(u)=u,\quad T_{k+1}(u)=2^{T_k(u)}.
$$

These are the source's
[tower functions](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/AbcPolynomialMethod/AbcStatements/Tower.lean#L8-L10).
Either a nonzero integer polynomial bounded at $E$ vanishes on the base
coordinates, or the following holds. At each infinite and finite place
$w$ choose a list $A_w:I\to I\sqcup J$ for which the
[logarithmic determinant](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/EffectiveVojtaInequality/VojtaBoundAssembly/Tangent.lean#L12-L18)
$D_w=\det(v_s(A_w(t))/x_{A_w(t)})_{s,t\in I}$ is nonzero. For all such
choices the source's `infinitePlaceMult` of these determinants and
selected coordinates is at most

$$
2^{-\beta}\sum_{i\in I}h(x_i)+\log|\operatorname{disc}F|+E,
$$

where $h$ is `logHeight₁`. For the specialization to $\mathbb Q$ used
here, the left side adds the logarithms of the local absolute values of
the determinants, subtracting $\log p$ once at each prime where any
selected coordinate has $p$-adic absolute value different from one.

**Proof.** The declaration applies `towerCondition_2` to
`hGGIndepHspanHsize`, `boundedParameters` and `parametersRegUnfoldHJdef`.
The rational specialization in the application is in `Solution.lean`,
`height_of_sharp` and `height_of_tower`.

**Read status.** Claims checked. The declaration and the definitions
of the tower bound, tangent condition, determinants and exceptional set
were read on 2026-12-20. The rational local terms were read in the
application. Neither the upstream proof nor the general normalization of
the local sum was audited.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0311/_index|Problem 311]] uses the rational
  case through
  [[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|the height inequality for labeled primes]].
