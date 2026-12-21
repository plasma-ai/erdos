---
name: additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences
desc: |
  Claims sharp joint bounds for the growth and gaps of infinite admissible
  sequences, including the least gap exponent $(5+\sqrt{17})/2$.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|lemma_2_1]]: Claims infinitely many gaps exceeding one quarter of an earlier partial
sum and excludes convergence of consecutive ratios to one.

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|theorem_1_1]]: States the region of attainable polynomial exponents for the terms and
gaps, including both boundaries.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[*Sharp growth and gap exponents for admissible sequences*](https://hexagonmath.org/abs/2611.00581v1),
Hexagon 2611.00581v1, posted 18 November 2026. The paper is dated
17 November. The authors credit AI assistance with the arguments and
writing. The Hexagon record gives CC BY 4.0 (read 2026-12-20). No file
of this source is held.

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|Theorem 1.1]]
claims a complete answer to the exponent question in
[[../wiki/problems/additive_combinatorics/E0875/_index|Problem 875]],
with the same endpoint whether the inequality is required eventually or
at every index. The lower bound uses
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|Lemma 2.1 on large gaps]],
which also addresses the question about consecutive ratios.

[Chan Tin Ping's Lean formalization](https://github.com/ChanTinPing/Erdos_875_Lean/blob/efeb2bbcef57ae089828784bdc5700d366cc72f5/upstream/Jsp000726Verified.lean),
submitted on
[19 November](https://github.com/TheJustinSunPrize/awards/pull/5606),
addresses the gap exponent. No top-level license for the Lean repository
was found on 2026-12-20.

**Read status.** Claims checked against the printed statements and the
Lean conclusions. Selected steps in the proofs were read. No independent
proof review or Lean replay.
