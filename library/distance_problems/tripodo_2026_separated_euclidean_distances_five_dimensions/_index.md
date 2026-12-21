---
name: distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions
title: Separated Euclidean distances in five dimensions
desc: |
  John Tripodo claims $n$ points in five dimensions with distances more
  than one apart and diameter below $0.85182n^2$ for all large $n$. Two
  fixed-grid versions with larger coefficients come with Lean proofs.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Separated Euclidean distances in five dimensions

[[distance_problems/_index|..]]

[[distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_1|theorem_1]]: For all sufficiently large $n$, Tripodo claims a separated set of $n$
points in $\mathbb R^5$ with diameter strictly below $0.85182n^2$.

[[distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_2|theorem_2]]: Tripodo claims diameter at most $0.85369n^2$ on a grid of mesh $10^{-6}$
and at most $0.996n^2$ at mesh $1/27$ in five dimensions.

***

John Tripodo, *Separated Euclidean distances in five dimensions*,
[Hexagon 2612.00034v1](https://hexagonmath.org/2612.00034v1),
1 December 2026, with a
[Lean companion](https://github.com/jjtripodo-lgtm/erdos-670-r5/tree/0bb758e62c6270580d38c6f962ca35543565e166).
The author credits OpenAI ChatGPT and Codex with assistance on the
mathematics, formalization, checks and writing, and Anthropic Claude
with an earlier Lean replay.

**License.** The [paper](https://hexagonmath.org/pdf/2612.00034v1), p. 1,
prints “© 2026 John Tripodo CC BY 4.0”. The repository's `LICENSE` gives
the MIT license for the original software. Its README identifies the MIT
license on Ho's Singer construction and Apache-2.0 on material from
PrimeNumberTheoremAnd and Formal Conjectures. Read on 20 December 2026.
No file of this source is held.

**Results.** For
[[../wiki/problems/distance_problems/E0670/_index|Problem 670]],
[[distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_1|Theorem 1]]
claims a counterexample for all sufficiently large cardinalities in fixed
dimension five.
[[distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_2|Theorem 2]]
puts the points on either of two fixed grids. The construction perturbs
two arcs in orthogonal planes to control the lengths joining one arc to
the other.

**Read status.** Claims checked. Read the printed statements, selected
proof steps and the grid and fixed-dimension Lean statements on 20 December
2026. Neither the numerical certificates nor the Lean proofs were replayed.
