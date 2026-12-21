---
name: set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set
title: A set mapping with small intersections and no large free set
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a counterexample to the free-set
  question at the successor of each uncountable cardinal $\mu$ of countable
  cofinality with $2^\mu=\mu^+$. Their Lean development takes GCH and
  $\mu=\aleph_\omega$.
license: reserved
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# A set mapping with small intersections and no large free set

[[set_theory/_index|..]]

[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/corollary_3_1|corollary_3_1]]: Under GCH the authors claim a self-avoiding set mapping on
$\omega_{\omega+1}$ meeting the size and intersection bounds with no free
set of full size.

[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1|theorem_1_1]]: A claimed counterexample at $\mu^+$ when $\mu$ is uncountable of countable
cofinality and $2^\mu=\mu^+$.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *A set mapping with
small intersections and no large free set*, manuscript dated 10 November
2026, 3 pp. The edition read is the
[repository PDF](https://github.com/Ghuffy1/erdos-1173/blob/7c7a362c0f426ddb3e55e9e43a5a51f859a4e0ca/paper/A_Set_Mapping_With_No_Large_Free_Set.pdf)
at the revision cited in
[the prize submission](https://github.com/TheJustinSunPrize/awards/pull/5555).
The repository's authorship statement credits the same four authors for
the mathematics and the Lean development, and OpenAI ChatGPT/Codex for
assisting with the construction and generating the formalization.

[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1|Theorem 1.1]]
uses the space of sequences in $\mu$. The map chooses points near each
sequence so that two values have few points in common, yet every subset of
full size contains a point and one of its chosen neighbors.
[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/corollary_3_1|Corollary 3.1]]
specializes this to
[[../wiki/problems/set_theory/E1173/_index|Problem 1173]].

**License.** The repository's
[license notice](https://github.com/Ghuffy1/erdos-1173/blob/7c7a362c0f426ddb3e55e9e43a5a51f859a4e0ca/LICENSE-NOTICE.md)
reserves rights in the manuscript and original proof. Apache-2.0 covers
the borrowed definition of GCH. The separate
[Hexagon posting](https://hexagonmath.org/2611.00784v1) of 21 November
2026 lists CC BY 4.0 for that edition. Both notices were read on 20 December
2026. No file of this source is held.

**Read status.** Claims checked on 20 December 2026. The two statements were
read against the print, the argument in §2 for its construction, and the
Lean declarations for the GCH instance. Only the record was read at
Hexagon. No proof was verified or rebuilt.
