---
name: discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a positive leading constant
  for the logarithm of the minimum number of convex subsets of a planar
  point set in general position.
license: unstated
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set

[[discrete_geometry/_index|..]]

[[discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|theorem_1]]: The authors claim that the normalized logarithm of the minimum convex
subset count converges to a positive constant, with a one-sided bound
on the error.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[*The minimum number of convex subsets of a planar point set*](https://github.com/Ghuffy1/erdos-838),
version 1, 12 December 2026. The acknowledgment credits OpenAI's ChatGPT
and Codex with assistance on the argument, review and writing.

**Digest.**
[[discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Theorem 1]]
claims convergence after dividing the logarithm by the square of the
logarithm of the set size. The proof compares convex subsets with pairs of
chains, then passes from a sequence approaching the lower limit to sets
of all sufficiently large sizes. Section 8 gives a formula for the constant
in terms of finite tests. Qin Zhao's
[[discrete_geometry/zhao_2026_jsp_000694_formalization/_index|Lean development]]
follows the argument for convergence.

**License.** The version 1 repository has no license file and its README
gives no terms, as read on 2026-12-20. No file of this source is held.

**Read status.** Claims checked for Theorem 1 against the PDF. The
introduction, outline and portions of Sections 2, 7 and 8 were read for
the argument. The restriction argument was not verified.

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  asks whether this limit exists.
