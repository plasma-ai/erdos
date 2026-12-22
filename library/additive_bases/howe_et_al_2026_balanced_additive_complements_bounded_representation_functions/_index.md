---
name: additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions
desc: |
  Howe, Huffman, Kohlmeyer and Kruer construct two additive complements
  whose increasing enumerations have ratio tending to one and whose
  ordered representation counts are bounded by 47005.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T04:48:32Z
---

# additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions

[[additive_bases/_index|..]]

[[additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1|theorem_1_1]]: Two positive sequences with $|a_i-b_i|\le5\sqrt{b_i}$ represent
each integer from 16384 onward between one and 47005 times.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Balanced additive
complements with bounded representation functions*, November 2026.
[Hexagon 2611.00758v1](https://hexagonmath.org/abs/2611.00758v1), published
21 November. The authors posted the manuscript and their
[Lean development](https://github.com/Ghuffy1/erdos-1145/tree/9caddccde51364623c3c985c9fddd0b52a023e6b)
in [submission 5560](https://github.com/TheJustinSunPrize/awards/pull/5560)
on 11 November. Their authorship record credits OpenAI systems with assistance
on the mathematics, formal proof and exposition.

**Result.**
[[additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1|Theorem 1.1]]
answers [[../wiki/problems/additive_bases/E1145/_index|Problem 1145]]
in the negative. The construction matches points within each block
and bounds the number of elements from all earlier blocks together
in each relevant residue class. This controls the number of pairs
whose summands come from different blocks.

The introduction attributes the question to Erdős and Sárközy.
It cites Plasma AI's
[[../wiki/theory/additive_bases/L3_square_complement_nine_halves/_proof|annular square complement]]
and [[../wiki/research/erdos_1145/monotone_path_shells|monotone path shells]]
for related constructions. The proof uses neither as a premise.

**License.** The Hexagon record gives CC BY 4.0 for the paper. The repository's
`THIRD_PARTY_NOTICES.md` gives Apache 2.0 for the definitions taken from
formal-conjectures. No license for the rest of the proof was found in the
material read on 2026-12-20. No file of this source is held.

**Read depth.** Proof verified for Theorem 1.1 and its application
to the ordered count on 22 December 2026 UTC. The
[[../wiki/problems/additive_bases/E1145/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the [November 2026 source](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.tex)
used for the written review. Section 7 lies outside that verdict.
The [Hexagon theorem](https://hexagonmath.org/pdf/2611.00758v1)
and the Lean conclusions were checked at statement depth on
20 December 2026. The proof outline and §5 of the Hexagon edition
were read without verification. No Lean build or replay was made here.
