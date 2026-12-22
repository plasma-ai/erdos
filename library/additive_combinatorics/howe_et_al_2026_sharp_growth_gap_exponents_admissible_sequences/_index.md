---
name: additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences
desc: |
  Determines the joint growth and gap exponents of infinite admissible
  sequences, including the least gap exponent $(5+\sqrt{17})/2$.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

# additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|lemma_2_1]]: Gives infinitely many gaps exceeding one quarter of an earlier partial
sum and excludes convergence of consecutive ratios to one.

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/pointwise_growth|pointwise_growth]]: Every infinite admissible sequence has $a_n/n^2$ and $\Delta_n$ tending
to infinity, with sharp lower logarithmic orders $2$ and $0$.

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|theorem_1_1]]: Determines which term and gap powers hold on one admissible sequence,
with both little-oh estimates and a unit coefficient for gaps.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[*Sharp growth and gap exponents for admissible sequences*](https://hexagonmath.org/abs/2611.00581v1),
Hexagon 2611.00581v1, posted 18 November 2026. The paper is dated
17 November. The authors credit AI assistance with the arguments and
writing. The Hexagon record gives CC BY 4.0 (read 2026-12-20). No file
of this source is held.

[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|Theorem 1.1]]
determines the exponents in
[[../wiki/problems/additive_combinatorics/E0875/_index|Problem 875]].
The gap threshold is the same whether imposed eventually or at every
index. The lower bound uses
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|Lemma 2.1 on large gaps]],
which also excludes convergence of consecutive ratios to one.
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/pointwise_growth|Section 7]]
gives the sharp lower logarithmic orders of terms and gaps.

[Chan Tin Ping's Lean formalization](https://github.com/ChanTinPing/Erdos_875_Lean/blob/efeb2bbcef57ae089828784bdc5700d366cc72f5/upstream/Jsp000726Verified.lean),
submitted on
[19 November](https://github.com/TheJustinSunPrize/awards/pull/5606),
addresses the gap exponent. No top-level license for the Lean repository
was found on 2026-12-20.

**Read status.** Proof verified for Theorem 1.1, its growth
consequences, Lemma 2.1 and §7. The independent
[[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/_index|review and grade]]
cover the definitions and constants on p. 1 and pp. 2–8 of
[Hexagon 2611.00581v1](https://hexagonmath.org/pdf/2611.00581v1).
The review omits the history and footnotes on p. 1. It verifies
the use of
[[integer_sequences/szemeredi_2005_long_arithmetic_progressions_sumsets_thresholds_bounds/theorem_7_1|Szemerédi and Vu's Theorem 7.1]]
in §4, with the external result checked at statement depth in arXiv
math/0507539v2. Chan's Lean conclusions were read at statement depth.
No independent replay was made here.
