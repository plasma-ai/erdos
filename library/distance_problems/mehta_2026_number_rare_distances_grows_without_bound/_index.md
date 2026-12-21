---
name: distance_problems/mehta_2026_number_rare_distances_grows_without_bound
desc: |
  Mehta claims that the minimum number of rare distances in a planar
  set of $n$ points tends to infinity. The preprint gives no rate.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# distance_problems/mehta_2026_number_rare_distances_grows_without_bound

[[distance_problems/_index|..]]

[[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/erdos_132_parts_ii|erdos_132_parts_ii]]: Mehta's Lean theorem states divergence of the infimum of the count
of rare distances over planar sets of size $n$.

[[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/theorem_1|theorem_1]]: Mehta claims that for each fixed $K$, all sufficiently large planar
point sets have more than $K$ rare distances.

***

**Source.** Dwij Mehta,
[*The number of rare distances grows without bound*](https://doi.org/10.5281/zenodo.24765427),
Zenodo 24765427, dated 2 December 2026, and
[the Lean development](https://github.com/dwijm12/erdos-132/tree/83ad87b6d1ca47cb606b9518ca75f7042833d17f/part-2/lean)
registered on 6 December 2026.

**Digest.**
[[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/theorem_1|Theorem 1]]
claims a uniform lower bound tending to infinity. Under the contrary
assumption the proof counts long pairs supported by a fixed number of
outer convex layers. The paper credits Plasma AI's research notes on
[[../wiki/research/erdos_132/circle_incidence|circle incidences]],
[[../wiki/research/erdos_132/short_incident_inverse|short incident edges]]
and [[../wiki/research/erdos_132/diameter_activity|activity near the diameter]]
as sources for several lemmas. The
[[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/erdos_132_parts_ii|Lean statement]]
expresses the claim using the minimum over sets of each cardinality.

**License.** Zenodo lists CC BY 4.0 for the paper. The Lean project's
`formalization.yaml` gives Apache 2.0 for the development. Both were read
on 2026-12-20. No file of this source is held.

**Read status.** Claims checked against the printed statement and the
Lean definitions and theorem. The proof outline and Section 6 were read
for structure. No proof was verified or Lean file built here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks for this divergence and also for
  two rare distances at every size from five onward.
