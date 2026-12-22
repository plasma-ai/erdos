---
name: discrete_geometry/wrona_2026_erdos_506_reviewer_artifact
desc: |
  Rafal Wrona proves the minimum number of circles determined by
  $n\ge4$ points that are neither collinear nor concyclic, with
  exceptional values at six, seven and eight points.
license: Apache-2.0
created: 2026-12-22T04:52:36Z
updated: 2026-12-22T05:33:55Z
---

# discrete_geometry/wrona_2026_erdos_506_reviewer_artifact

[[discrete_geometry/_index|..]]

[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506|erdos_506]]: Wrona gives the minimum for noncollinear, nonconcyclic configurations
of at least four points and expresses attainment by a least element.

[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 506.

***

**Source.** Rafal Wrona,
[*Erdos 506 Reviewer Artifact*](https://github.com/rafalwronapl/erdos506-review-package-2026-08-16/tree/f647646e77e48c10cf7928d5203214b520537506),
20 August 2026 edition, Lean 4.30.0. The README credits substantial AI
assistance with the mathematics, manuscript, checkers and formalization.

**Digest.** Wrona's
[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506|minimum theorem]]
gives $1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ for $n=4,5$ and
$n\ge9$. At $n=6,7,8$ the minima are $8,11,17$ respectively.
The README describes a circle and center
construction with paired points and separate constructions for six,
seven and eight points. The chosen theorem concerns the minimum.
The package treats the no-three-collinear and no-four-concyclic
variants separately.

**Read status.** Proof verified for the minimum and its attainment by
the [[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/replay_receipt|kernel replay]]
and
[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The theorem specifies no particular minimizers.
The manuscript proof and the separate variants remain unchecked.

**Held source.** The
[archive](evidence/assets/erdos_506_formalization.tar.gz) contains
452 files. The selected paths in
`rafalwronapl/erdos506-review-package-2026-08-16` at
`f647646e77e48c10cf7928d5203214b520537506` are `LICENSE` and
`formalization`. They include the complete Lean project and its LRAT
file. The selection omits the manuscript, notes, scripts, audits and
repository metadata outside these paths. Lake dependencies are separate.
The [reproduction script](evidence/util/replay.sh) checks
`Erdos506.erdos_506` against the
[standalone statement](evidence/assets/comparator/Challenge.lean)
that Plasma AI prepared for the comparison.

**License.** The [root license](https://github.com/rafalwronapl/erdos506-review-package-2026-08-16/blob/f647646e77e48c10cf7928d5203214b520537506/LICENSE)
and README, read 22 December 2026, give Apache 2.0. The file
`Erdos506/Canonical.lean` credits the
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/506.lean).
That reference identifies the statement's Apache 2.0 notice. Wrona does
not specify the upstream revision used. The
[adaptation notice](evidence/assets/comparator/NOTICE) identifies
Wrona and the Formal Conjectures Authors.

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0506/_index|#506]] asks, in its
  modified form, for a sharp bound with both degeneracies excluded.
  The original wording admits collinear sets determining no circles.
