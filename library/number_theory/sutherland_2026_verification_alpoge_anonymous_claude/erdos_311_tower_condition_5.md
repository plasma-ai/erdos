---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5
title: Arithmetic.V.SharpForm.towerCondition_5
desc: |
  The Lean theorem gives a logarithmic determinant inequality outside a bounded
  polynomial exceptional set. Astra uses the rational case for Problem 311.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T05:43:51Z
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

**Read status.** Claims checked for this declaration. The
[[../wiki/problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/report|focused review]]
of 22 December 2026 verified the mathematical restatement and the
deduction of Astra's Lemma 1, with a passing
[[../wiki/problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/grade|grade]].
It checked the type through `ArithmeticCondition_599` and
`MvPolynomialCardCondition_34`, including the external bindings, at
statement depth. The nonvanishing conditions apply separately at every
place. All tangent directions annihilate the equations. The exceptional
polynomial involves only base coordinates, and only base heights enter
the upper bound.

Over $\mathbb Q$ the field degree, discriminant and multiplicity of the
unique real place are one. The finite places correspond to the prime
ideals $(p)$ of $\mathbb Z$, with norm $p$ and
$|q|_p=p^{-\operatorname{ord}_p q}$ for $q\ne0$. A nonzero integer $z$
has height $\log|z|$. The single charge $\log p$ is triggered by any
selected nonunit. The possible nonzero determinants and selected values
form finite sets for fixed input, hence only finitely many primes
contribute. The
[[../wiki/problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/_index|record]]
identifies the checked Mathlib and Lean excerpts and the reading limits.

**Basis for reliance.** The unrefereed source declares the theorem with
a proof. The source and the edition's declaration graph trace
`VojtaConjectureProof.theoremProved`
([target, lines 4–5](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/Statements/VojtaConjectureProved.lean#L4-L5))
through
[`Arithmetic.TowerBounds.vojtaExplicit`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums/VojtaConjecture.lean#L310-L315)
to `Arithmetic.V.SharpForm.adjoinRange`
([line 50](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/VojtaSharpForm/GermDepthBounds/AdjoinRange.lean#L50)),
which uses `towerCondition_5` in the call to `transferReg`. The imports
also reach this file through `LogGt`, `LogCondition` and
`ValueHNSupportIdentity`. The unsuffixed `towerCondition` on line 46
has a different type.

Andrew Sutherland's
[project 06 report](https://math.mit.edu/~drew/alpoge-anon-claude/projects/06-vojta/index.html)
of 16 December 2026 at 05:37 UTC credits Claude Code for assistance.
It reports a network-isolated Lean 4.34.1 build, comparison with a
pristine Mathlib and only `propext`, `Classical.choice` and `Quot.sound`
for the targets. For `VojtaConjectureProved` it reports passing
`con-leche` and `con-ron` challenge comparisons, five kernel checks on
the solution export and `lake comparator`. It also reports two successful
replays of every declaration of that proof file and its imports,
including Mathlib, by `leanchecker --fresh` and `lean4lean --fresh`
with Lean 4.34.1. The source paths above place the cited declaration
inside those imports. It has no separate comparison target there.

This reliance is specific to the readable edition. The
[editor's notes](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/edits/EDITS.md)
describe splitting the proof of `oneDim` and rewriting a step of
`hboundLam` to address checker resource limits. Sutherland's
[overview](https://math.mit.edu/~drew/alpoge-anon-claude/) of
16 December 2026 at 16:08 UTC leaves the intended meaning of formal
statements open. This corpus did not replay the proof of the external
theorem or audit its full dependency closure or the checkers. Sutherland's
checks do not verify Astra's solution or establish the informal meaning
of the full Vojta target.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0311/_index|Problem 311]] uses the rational
  case through
  [[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|the height inequality for labeled primes]].
