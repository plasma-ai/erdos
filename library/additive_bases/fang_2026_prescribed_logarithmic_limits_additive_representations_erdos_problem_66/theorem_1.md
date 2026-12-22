---
name: additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1
title: "Theorem 1: a prescribed positive logarithmic limit"
desc: |
  Fang proves that for any $c>0$ one infinite set of positive integers
  has ordered two-sum count asymptotic to $c\log n$ for all large $n$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.** Chengyi Fang,
[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/_index|Prescribed logarithmic limits]],
Zenodo edition, 12 December 2026, Theorem 1, p. 1.

**Statement.** For every real $c>0$ there exists a set $A$ of positive
integers such that, as $n$ tends to infinity through all integers,

$$
r_A(n)=\#\{(a,b)\in A^2:a+b=n\}=(c+o(1))\log n.
$$

The logarithm is natural. The order of the summands matters and a diagonal
pair contributes one. The asymptotic would force $A$ to be infinite.

**Proof pointer.** Section 8, pp. 16–17, uses (15) for sums within one
stage or between consecutive stages and (21) to bound all more distant
contributions. The main term comes from convolving the weight
$w(x)=\sqrt{c\log(2+x)/(\pi x)}$ with itself. Its leading coefficient uses
$\int_0^1(t(1-t))^{-1/2}\,dt=\pi$.

**Lean proof.** In the registered MathLab source, `Erdos66.lean` derives
`prescribed_ordered` from `grids`, `Experiment.limit` and `Experiment.far`.
The construction in Appendix A.4, p. 20, takes an ultrafilter limit of
finite choices. In `Compact.lean`, `prefix_compactness` passes each error
bound to the limit because it concerns only a finite prefix.

The six registered theorems belong to the namespace `Erdos66`.
In `Erdos66.lean`, `prescribed_ncard` gives the limit above with
infinitude explicit. In `FormalConjectures/ErdosProblems/66.lean`,
`sumRep_eq_ncard` identifies the indicator convolution with $r_A(n)$
for every set of naturals and every natural $n$, including zero.
Only $n+1$ ordered pairs can contribute. Thus `prescribed_sumRep`
gives the same prescribed limit for the convolution. Its specialization
at $c=1$ proves `erdos_66`, which asks only for some nonzero limit.

The remaining targets in `Erdos66.lean` give any prescribed positive
limit for unordered pairs. Write $D_A(n)=1$ if $n=2a$ for some $a\in A$
and $D_A(n)=0$ otherwise. The count in `prescribed_unordered`, for
$a\le b$, is $(r_A(n)+D_A(n))/2$. The count in `prescribed_strict`,
for $a<b$, is $(r_A(n)-D_A(n))/2$. Each assertion allows its own set of
positive integers. The ordered result at $2c$ gives either limit $c$.

**Read status.** Proof verified for all six Lean targets. On 2026-12-22
Plasma AI rebuilt the registered source on Lean `v4.35.0`. Comparator
accepted the solution against `Challenge.lean` and the
[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/replay_receipt|kernel replay]]
checked each theorem's full dependency closure. The
[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms that both prescribed ordered limits cover Theorem 1. The paper's
statement was checked against p. 1, with the outline, Section 8 and parts
of Appendix A read for the argument. The separate almost sure proof in
the main text was not verified.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]] asks only for
  one nonzero limit.
