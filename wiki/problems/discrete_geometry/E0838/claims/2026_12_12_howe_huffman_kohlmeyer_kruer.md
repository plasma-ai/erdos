---
name: problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's claim on convex subsets
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a positive limit for the
  normalized logarithm of the minimum number of convex subsets. Qin Zhao
  gives a Lean formalization of the limit.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-838
  kind: preprint
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5771
  kind: discussion
  date: 2026-12-12
- url: https://github.com/Drag0ndddd1118/jsp-000694-formalization/tree/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb
  kind: formalization
  date: 2026-12-14
- url: https://github.com/TheJustinSunPrize/awards/pull/5817
  kind: discussion
  date: 2026-12-14
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** For $f(n)$ in
[[problems/discrete_geometry/E0838/_index|Problem 838]],
Howe, Huffman, Kohlmeyer and Kruer claim a positive limit $c_*$ for
$\log_2 f(n)/(\log_2 n)^2$. They also claim an upper bound
$c_*(\log_2 n)^2+O((\log_2 n)^{19/10})$ for $\log_2 f(n)$. This answers the
limit question and gives a logarithmic asymptotic without evaluating the
constant. The authors credit ChatGPT and Codex with assistance.

**Depends on.**
[[../library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Theorem 1]]
of version 1. The paper compares the convex count with the product of two
chain counts and restricts large configurations to sets of prescribed size.

**Formalization.** Qin Zhao's Lean development follows the manuscript.
It states
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|existence]]
and
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|positive bounds]]
for the natural-log limit $c=c_*/\ln 2$. The formalization concerns the
limit and its bounds. No formal proof of the one-sided error estimate is
claimed here.

**Dating.** Version 1 is dated 12 December 2026. The Justin Sun Prize
submission 5771 was posted at 19:13 UTC that day. Zhao's submission 5817
followed on 14 December.

**Standing.** Claimed. The manuscript and Lean statements were checked.
Zhao's build reports success on 14 December 2026. The proof has not been
independently verified here, and the Lean development has not been replayed.
