---
name: polynomials/erdos_1958_metric_properties_polynomials/problem_5
title: "Problem 5: a path of length below 2 inside E joining two zeros, for zeros in the open unit disk"
desc: |
  For a monic polynomial with all zeros in the open unit disk, asks whether
  some path of length less than 2 inside the set where |f| < 1 joins two of
  the zeros; the source of Problem 1041.
created: 2026-10-08T14:17:40Z
updated: 2026-12-22T06:06:37Z
---

***

## Statement

Notation (p. 125): $f$ is a monic polynomial (1), $E$ the set where $|f|<1$
and $D$ the open unit disk.

**Problem 5** (p. 139). "If all the $z_\nu$ lie in $D$, does there exist a
path of length less than 2 which lies in $E$ and joins two of the $z_\nu$?"

Just before it the paper notes (p. 139) that the remarks opening Section 5
(p. 136, where Szegő's bound of $n-1$ components of $\bar E$ is cited) show
that when all zeros lie in $D$ some component of $E$ contains at least two
zeros.

**Source.** P. Erdős, F. Herzog, G. Piranian, *Metric properties of
polynomials*, J. Analyse Math. 6 (1958), 125--148, doi:10.1007/BF02790232;
Problem 5 on p. 139. The copy read is identified on the
[[polynomials/erdos_1958_metric_properties_polynomials/_index|source card]].

**Read depth.** Claims checked. The problem and the sentence before it
were read on the page image of p. 139. The later
[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/report|statement review]]
compares the question with the counterexample below. It does not
check the 1958 proof of the component bound.

## Dependencies

None.

## Bears on

- [[../wiki/problems/polynomials/E1041/_index|#1041]]: the problem is
  Problem 5, with the zeros in the open disk $|z_i|<1$ as in the paper.

**Later answer.** The
[[polynomials/cook_2026_erdos_1041_lean/erdos_1041|degree-seven example]]
of ani, formalized by Will Cook at $s=10^{-6}$, answers Problem 5
negatively. Its seven roots are simple. Any path in $E$ joining two
of them has length greater than $2$, both in total variation and in
one-dimensional Hausdorff measure of its image. The
[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/replay_receipt|kernel replay]]
checks the three Lean proofs. The
[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/grade|graded comparison]]
confirms that their statements together answer the question on p. 139.
