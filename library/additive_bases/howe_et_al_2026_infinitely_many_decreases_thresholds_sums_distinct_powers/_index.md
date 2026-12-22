---
name: additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers
title: Infinitely many decreases in the thresholds for sums of distinct powers
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove infinitely many strict decreases
  in the least threshold for sums of distinct positive powers as the degree
  increases by one. Their Lean argument uses a weaker estimate on primes
  than their written proof.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

# Infinitely many decreases in the thresholds for sums of distinct powers

[[additive_bases/_index|..]]

[[additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|theorem_1_1]]: The authors prove that for infinitely many positive degrees the completeness
threshold for distinct powers decreases strictly at the next degree.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Infinitely many
decreases in the thresholds for sums of distinct powers*, manuscript dated
8 November 2026. The [10 November posting](https://github.com/TheJustinSunPrize/awards/pull/5556)
links the [written proof](https://github.com/Ghuffy1/erdos345/blob/78012848fd02d20ffd2d2dec70fdc7408483f201/paper/erdos345-proof.pdf)
examined here. The paper is also listed as
[Hexagon 2611.00764v1](https://hexagonmath.org/abs/2611.00764v1),
21 November 2026. The authors credit OpenAI tools with assistance.

**Provenance.** The Hexagon record gives CC BY 4.0 for the
[paper](https://hexagonmath.org/pdf/2611.00764v1). In the
[companion repository](https://github.com/Ghuffy1/erdos345/tree/78012848fd02d20ffd2d2dec70fdc7408483f201),
`AUTHORS.md` grants no open license to the original Lean additions.
`THIRD_PARTY.md` identifies the Kneser and prime distribution modules as
Apache 2.0. Records read 20 December 2026. No file is held.

**Digest.** The proof compares upper bounds from polynomial recurrences and
intervals of subset sums with lower bounds from congruences modulo a product
of primes. The degree giving the upper bound need only lie a bounded factor
above the degree giving the lower bound. This gives
[[additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|Theorem 1.1]],
an affirmative answer to
[[../wiki/problems/additive_bases/E0345/_index|Problem 345]].

**Read status.** Proof verified for Theorem 1.1 of the 8 November
manuscript, pp. 1–14, with the correction in the
[[../wiki/problems/additive_bases/E0345/claims/evidence/verify/whole_claim/report|independent review]]
upheld in the
[[../wiki/problems/additive_bases/E0345/claims/evidence/verify/whole_claim/grade|grade]].
The proof uses the series bound in Lemma 2.1 with a different product
on the left. The printed radial identity is false. The numerical
prefactor in (2.1) is outside scope. The five outside results were
checked at statement and application depth. The Lean statement and
conclusion were read separately, without proof verification or replay.
The written verdict concerns the pinned posting only.
