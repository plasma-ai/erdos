---
name: problems/polynomials/E1041
title: Problem 1041
desc: |
  In ani's monic degree-seven example all roots lie in the open unit
  disk, yet every path in $\{|f|<1\}$ joining two distinct roots has
  length greater than $2$.
tags:
- Analysis
- Polynomials
status: solved
claim: disproved
erdosproblems_label: falsifiable
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:05:09Z
---

# Problem 1041

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1041/claims/_index|claims/]]: The 6 claim pages of Problem 1041, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(z)=\prod_{i=1}^n(z-z_i)\in \mathbb{C}[z]$ with $\lvert
z_i\rvert < 1$ for all $i$.

Must there always exist a path of length less than $2$ in

$$
\{z: \lvert f(z)\rvert < 1\}
$$

which connects two of the roots of $f$?

**Status.** No.
[[problems/polynomials/E1041/claims/2026_09_07_ani|ani's counterexample]]
has degree seven and simple roots. Will Cook's Lean proof for
$s=10^{-6}$ shows that every path joining two roots inside the strict
lemniscate has length greater than $2$, both in total variation and
in one-dimensional Hausdorff measure of its image.

**Source.** [erdosproblems.com/1041](https://www.erdosproblems.com/1041),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1041,
https://www.erdosproblems.com/1041.

**References.**

- [EHP58] Erdős, P. and Herzog, F. and Piranian, G., Metric properties of
  polynomials. J. Analyse Math. (1958), 125-148.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/a01ad23474c14781e4f16f48f6e5a430895e10a0/FormalConjectures/ErdosProblems/1041.lean)
on 23 September 2026, tagged `research solved` with answer false.
The entry links
[[../library/polynomials/cook_2026_erdos_1041_lean/_index|Cook's Plectis formalization]]
of 22 September. Its three selected theorems passed
[[../library/polynomials/cook_2026_erdos_1041_lean/evidence/verify/replay_receipt|kernel replay]]
and a
[[../library/polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/grade|graded statement comparison]].
The formal-conjectures statement measures a path's length by one-dimensional
Hausdorff measure and, following a remark made on the formal-conjectures project
in December 2025, counts a repeated root as joined by the zero-length path.

## Current assessment

Erdős, Herzog and Piranian [EHP58] observed that some component of
the strict lemniscate $\Omega=\{z:|f(z)|<1\}$ contains at least two
roots, counted with multiplicity. In
[[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_5|Problem 5 on p. 139]]
they ask whether two roots can always be joined in $\Omega$ by a
path of length less than $2$. Any two roots in the open unit disk
are less than $2$ apart, but the segment between them can leave
$\Omega$.

In the [[../library/polynomials/cook_2026_erdos_1041_lean/erdos_1041|explicit example]]
the seven roots lie on the circle of radius $1-10^{-96}$. Curves
where $|f|\ge1$ restrict which roots can be joined. To connect the
remaining pair, a path must enter a small region near a critical
point. The two distances traveled on the way in and out already
force the total variation above $2$.

Retracing part of a curve can increase variation without increasing
the length of its image. The formalization also proves that **every
connected subset** of $\Omega$ containing two distinct roots has
one-dimensional Hausdorff measure greater than $2$. The preimage of
a slit separates the two roots in their component. On the two
disjoint sides, distance from the critical point is $1$-Lipschitz.
The lengths of the intervals of distances covered on each side
therefore give lower bounds that add. A continuous path has a
connected image, so this rules out a short image as well.

The question allows two occurrences of a multiple root to be joined
by a constant path. All roots of this polynomial are simple, so two
occurrences must have different values. A single example suffices
for the negative answer. The proof concerns only $s=10^{-6}$.

## Known Results

- [[problems/polynomials/E1041/claims/2026_09_07_ani|ani]] found the
  degree-seven counterexample with assistance from GPT 6. Cook directed
  the formalization.
- [[problems/polynomials/E1041/claims/2026_09_18_borisov|Borisov]]
  claims a two-segment path through a critical point for cubics.
  [[problems/polynomials/E1041/claims/2026_06_23_pendyala|Pendyala]]
  claims an affirmative answer for quartics.
- [[problems/polynomials/E1041/claims/2026_09_11_cook|Cook]] claims
  that each root of a trinomial $z^n+az^m+b$ can be joined to the
  origin by a segment inside $\Omega$. He also claims an affirmative
  answer for squarefree polynomials with a critical value of modulus
  at most $13/25$.
- The earlier affirmative arguments by
  [[problems/polynomials/E1041/claims/2026_03_17_ani|ani]] and
  [[problems/polynomials/E1041/claims/2026_04_22_kasko37|kasko37]]
  fail at the gradient-flow tree and a subharmonicity inequality,
  respectively.
- Related: for a monic polynomial with all roots in the unit disk every
  critical point lies within distance $1$ of some root, noted on the thread
  (the converse is Sendov's conjecture); Mac Lane's lemniscates in Problem
  1215 can wind arbitrarily, which the thread raised as an obstacle to
  positive approaches.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/polynomials/cook_2026_erdos_1041_lean/_index|cook_2026_erdos_1041_lean]]
- [[../library/polynomials/cook_2026_erdos_1041_lean/erdos_1041|cook_2026_erdos_1041_lean / erdos_1041]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/_index|erdos_1958_metric_properties_polynomials]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_5|erdos_1958_metric_properties_polynomials / problem_5]]

<!-- END problem library links -->
