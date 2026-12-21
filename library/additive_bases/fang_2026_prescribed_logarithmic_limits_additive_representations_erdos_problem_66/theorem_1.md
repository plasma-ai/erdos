---
name: additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1
title: "Theorem 1: a prescribed positive logarithmic limit"
desc: |
  Fang claims that for any $c>0$ one infinite set of positive integers
  has ordered two-sum count asymptotic to $c\log n$ for all large $n$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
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

**Lean statement.** In the registered MathLab source, `Erdos66.lean` derives
`prescribed_ordered` from `grids`, `Experiment.limit` and `Experiment.far`.
The construction in Appendix A.4, p. 20, takes an ultrafilter limit of
finite choices. Each error bound concerns only a finite prefix. In
`FormalConjectures/ErdosProblems/66.lean`, `Erdos66.prescribed_sumRep`
states this same limit with infinitude and positivity explicit. The file
identifies the indicator convolution with the ordered count and takes $c=1$
to conclude `Erdos66.erdos_66`.

**Read status.** Claims checked on 2026-12-20. The statement was checked
against p. 1, with the outline, Section 8 and parts of Appendix A read for the
argument. The count definitions, final declarations and selected steps in
`Construction.lean` and `ExperimentLimit.lean` were read. The estimates
were not verified and the development was not built or replayed here.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]] asks only for
  one nonzero limit.
