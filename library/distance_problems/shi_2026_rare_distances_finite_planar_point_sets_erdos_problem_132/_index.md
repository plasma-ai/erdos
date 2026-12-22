---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132
desc: |
  Shi proves in Lean that every planar set of $n\ge5$ points has at least
  two rare distances and that the minimum number tends to infinity with $n$.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

# distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132

[[distance_problems/_index|..]]

[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 132.

[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/main|main]]: Shi's Lean theorem combines the lower bound of two at every size
from five onward with divergence of the minimum rare distance count.

[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_1|theorem_1_1]]: Shi proves that every $n$-point planar set with $n\ge5$ determines a
distance below its diameter attained by at most $n$ pairs.

[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_2|theorem_1_2]]: Shi proves that any prescribed number of rare distances must occur in
every sufficiently large planar point set.

***

**Source.** Jiacheng Shi, *Rare Distances in Finite Planar Point Sets and
Erdős Problem #132*,
[version 1.0.0](https://github.com/shijc25/erdos-132/tree/v1.0.0),
13 December 2026, and the
[modular Lean development](https://github.com/shijc25/erdos-132/tree/519fddb2469c379ae39587757c440c29cdd1ee7a)
of the same day, registered on 16 December as
[PALOMAR-2026-12-16-000044, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-16-000044&version=1).

**Held source.** The
[archive](evidence/assets/erdos_132_formalization.tar.gz) holds the complete
tree of `shijc25/erdos-132` at `519fddb2469c379ae39587757c440c29cdd1ee7a`.
The [replay script](evidence/util/replay.sh) fetches the dependencies and
checks the modular proof offline.

**Digest.**
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_1|Theorem 1.1]]
uses the three largest distances to find a second rare distance.
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_2|Theorem 1.2]]
gives a separate argument for divergence using incidences on convex
chains. The manuscript credits Rohan Gupta for the use of ordered blocks
and rotations about a common center. The author credits OpenAI ChatGPT
and Codex with assistance in the research, formalization and writing.

**Formalization.** The
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/main|conjunction in Lean]]
appears in both the single-file release with Lean 4.33.1 and the modular
version with Lean 4.36.0. In
[the author's check of 13 December 2026](https://github.com/shijc25/erdos-132/blob/v1.0.0/audit/clean-verification.json)
the build and both replays of the single-file version report success.
The report lists only `propext`, `Quot.sound` and `Classical.choice` for
each theorem and their conjunction.

**License.** The registered tree's LICENSE and NOTICE, read on 2026-12-22,
give Apache 2.0 for the code. The paper on p. 1 and the release NOTICE,
read on 2026-12-20, give CC BY 4.0 for the paper. The paper and single-file
release are not held here.

**Read status.** Claims checked against the statements on p. 2, Section 14
on p. 37 and the corresponding Lean declarations. The introduction and
selected proof passages were read for structure. The
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/replay_receipt|kernel replay]]
and
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish both conclusions for the modular version.
The paper's arguments and the single-file proof were not verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks both questions with the same
  multiplicity convention.
