---
name: distance_problems/thanh_2026_multiplicities_interpoint_distances_planar_point_sets/theorem_17
title: "Theorem 17 on two rare distances"
desc: |
  Thanh claims two distances of positive multiplicity at most $n$ for
  every $n$-point set in the plane with $n\ge5$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/thanh_2026_multiplicities_interpoint_distances_planar_point_sets/_index|Nguyễn Nhật Thanh]],
[September 2026 manuscript](https://github.com/DeckardShaw31/erdos-132-proof/blob/bbe8e6ed0a0d5b468de19a6b17bf96a84bf1c50c/main.pdf),
Section 6, pp. 7–8, Theorem 17.

**Statement.** Every set of $n\ge5$ distinct points in the Euclidean
plane is claimed to determine at least two distinct distances that each
occur between one and $n$ unordered pairs, inclusive.

**Proof.** The author separates cases by the number of interior points.
For intermediate numbers of interior points the proof invokes the known
cases $n=5,6$, numerical minimization for $7\le n\le16$, and an energy
comparison for $n\ge16$. The latter uses the disputed
[[distance_problems/thanh_2026_multiplicities_interpoint_distances_planar_point_sets/theorem_15|bound on the contribution of hull-to-interior pairs]].
The author also cites an argument counting the pairs required to raise
the multiplicities of hull chords.

**Read status.** Claims checked for the statement and the cases of its
proof. The other lemmas and numerical computations were not verified.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks this for every $n\ge5$.
  The theorem makes no assertion about growth.
