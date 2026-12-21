---
name: distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets
title: Repeated distances in planar four-point sets
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim $n^{3+o(1)}$ for the largest
  number of four-point subsets of $n$ planar points having a repeated
  distance, via a bound on isosceles triples with a marked apex.
license: unstated
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Repeated distances in planar four-point sets

[[distance_problems/_index|..]]

[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1|lemma_2_1]]: The paper bounds the maximum repeated-distance count from both sides
using the maximum number of isosceles triples and gives a grid lower
bound for the latter.

[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_1|theorem_1]]: The authors claim that the maximum $f(n)$ is strictly less than
$n^{3+\varepsilon}$ for all sufficiently large $n$ for each positive
$\varepsilon$, and that its logarithmic exponent tends to three.

[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2|theorem_2]]: The paper claims $O_\varepsilon(n^{2+\varepsilon})$ triples with an
apex equidistant from two other points, for every $\varepsilon>0$.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[Repeated distances in planar four-point sets](https://github.com/Ghuffy1/erdos-1087/blob/f71c1c7f6772d55f3c9d67a0206aa3445d3d70fc/paper/Proof.pdf),
12 December 2026, 17 pages, with a
[Lean development](https://github.com/Ghuffy1/erdos-1087/tree/f71c1c7f6772d55f3c9d67a0206aa3445d3d70fc).
The authors share credit for the proof and formalization. `AUTHORS.md`
credits OpenAI Codex with assistance in developing the argument, writing
and checking the paper and Lean code.

**License.** No terms for the paper were found on its title page or in
the repository's README. The repository's `LICENSE` gives Apache License
2.0, which `NOTICE.md` applies to the identified upstream material. These
notices were read on 20 December 2026. No file of this source is held.

**Results.** For
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]],
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_1|Theorem 1]]
claims the upper bound with exponent arbitrarily close to three.
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1|Lemma 2.1]]
reduces it to
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2|Theorem 2]],
an estimate for triples of points. The proof compares sampling by distance
circles with sampling by perpendicular bisectors.

**Read status.** Claims checked on 20 December 2026. Read the printed
statements, the reduction and proof outline on pp. 1–3, the formal
targets, concluding Lean steps and parts of the proof guide. The analytic
argument was not verified. No Lean replay was made here.
