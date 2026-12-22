---
name: theory/discrete_geometry/L28_cube_refinement_threshold
title: An explicit threshold for cube refinements
desc: A residue-path argument and an elementary odd-dimensional gcd bound give an explicit threshold for every larger cube count.
id: L28
statement: |
  Let d>=2 and M>=2 be integers with gcd(j^d-1:2<=j<=M)=1.
  Every integer k>=1+(2^d-2)(M^d-1) is the number of positive-side-length
  homothetic cubes in a dissection of the unit d-cube. For every odd d>=3
  this gcd condition holds with M=floor(sqrt(3d))+1. Consequently, if c(d)
  is the least threshold for all larger cube counts, then c(d)/d^d tends
  to zero as d tends to infinity through odd integers.
status: proved
tier: 1
depends_on: []
created: 2026-10-14T15:30:27Z
updated: 2026-12-22T02:57:02Z
---

# An explicit threshold for cube refinements

[[theory/discrete_geometry/_index|..]]

[[theory/discrete_geometry/L28_cube_refinement_threshold/_proof|_proof]]: Complete geometric refinement, finite-group reachability and coprime-pair arguments for the cube-count threshold.

[[theory/discrete_geometry/L28_cube_refinement_threshold/evidence/_index|evidence/]]: The independent review and grade cover the whole cube-dissection
threshold and its application to Problem 769.

***

Plasma AI's [complete proof](_proof.md) combines an elementary
numerical-semigroup estimate with the subgroup and reduced-fraction strategy
recorded in
[[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/partial_threshold_theorem|Zeng's gcd-threshold argument]].
The proof supplies every arithmetic step it needs. This page cites Zeng
for comparison and attribution and makes no claim of priority.

For [[problems/discrete_geometry/E0769/_index|Problem 769]], this gives a
negative answer only to the proposed uniform lower bound $c(d)\gg d^d$.
It does not determine the growth order or its logarithmic limit. The
[[research/geometric_configuration_interfaces/cube_dissections|research account]]
explains the obstruction to using small grid sizes when $d+1$ is prime.
No mathematical gap remains in this partial bound. Verification consists of
checking the residue-path threshold, the two prime ranges and the asymptotic;
no computational certificate is needed.

## Current standing

Tier 1. On 22 December 2026 UTC an independent mathematical reviewer
(GPT-6) charged to refute the entire statement and proof reported
**refutation-failed** in the
[review](evidence/verify/whole_statement/review.md).
A distinct mathematical grader (GPT-6) gave the report a
[PASS](evidence/verify/whole_statement/grade.md). Both worked in fresh
contexts. The statement and proof are the reviewed text. The proof uses
no other native claim or literature premise. There is no Lean proof.

The [record](evidence/verify/whole_statement/_index.md) covers L28 first
and then its application to the uniform lower bound in Problem 769. The
gcd condition is a hypothesis for general $d,M$ and is proved for
$M=\lfloor\sqrt{3d}\rfloor+1$ when $d\ge3$ is odd.
