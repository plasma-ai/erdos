---
name: discrete_geometry/tokengrinder_2026_erdos_588/erdos_588
title: Erdos588.erdos_588 for every fixed k at least four
desc: |
  Tokengrinder claims that the maximum count of lines with exactly $k$
  points is $o(n^2)$ if $k\ge4$ is fixed and no $k+1$ points are collinear.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Tokengrinder, *Erdős problem 588 in Lean*,
[`Submission/E101/Official.lean`](https://github.com/tokengr1nder/Erdos588/blob/aebd8ab627eee5789942ed4939baf9f8d441126b/Submission/E101/Official.lean),
revision dated 15 December 2026 archived by
[Palomar, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000143&version=1).
The [[discrete_geometry/tokengrinder_2026_erdos_588/_index|source card]] gives
the terms. The LICENSE and README, read on 2026-12-20, give Apache 2.0
for original work and identify reused Epoch material as CC BY 4.0.

**Statement.** For each integer $k\ge4$, consider all finite sets $S$ of
$n$ points of the Euclidean plane with no $k+1$ collinear. The theorem
claims that the maximum number of distinct lines meeting $S$ in exactly
$k$ points is $o(n^2)$ as $n\to\infty$. The
[definitions](https://github.com/tokengr1nder/Erdos588/blob/aebd8ab627eee5789942ed4939baf9f8d441126b/Submission/E101/OfficialDefs.lean)
count lines spanned by two distinct members of $S$. Every line meeting
$S$ in at least $k$ points is such a line and has exactly $k$ points.
This gives [[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]] and
at $k=4$ gives [[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].

**Proof pointer.** `official_of_product` transfers `erdos_588_proved`
from pairs of real coordinates. The
[reduction in `From588.lean`](https://github.com/tokengr1nder/Erdos588/blob/aebd8ab627eee5789942ed4939baf9f8d441126b/Submission/E101/From588.lean)
selects four witnesses on each rich line after dualizing. All concurrent
dual lines still count toward the fixed cap. The README describes how
weighting each crossing by its multiplicity allows the sweep argument
from Epoch AI's proof for $k=4$ to work with this cap.

**Read status.** Claims checked. On 2026-12-20 the declaration and
`OfficialDefs.lean` were compared with `Challenge.lean` and the
[Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/588.lean).
The README and the last steps of `From588.lean` and `Official.lean`
were read. The intervening proof and the coordinate transfer were not
verified here.
