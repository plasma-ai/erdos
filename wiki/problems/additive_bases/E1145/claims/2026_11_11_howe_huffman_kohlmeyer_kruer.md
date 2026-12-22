---
name: problems/additive_bases/E1145/claims/2026_11_11_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's bounded representation function
desc: |
  Howe, Huffman, Kohlmeyer and Kruer construct balanced sequences
  representing every integer from 16384 onward with at most 47005
  ordered pairs per integer. This disproves the proposed implication.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: disproved
scope: full
evidence:
- reviewed
published: 2026-11-11
submitted: null
links:
- url: https://github.com/TheJustinSunPrize/awards/pull/5560
  kind: discussion
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.pdf
  kind: preprint
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.tex
  kind: preprint
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos-1145/tree/9caddccde51364623c3c985c9fddd0b52a023e6b
  kind: formalization
  date: 2026-11-11
- url: https://hexagonmath.org/abs/2611.00758v1
  kind: preprint
  date: 2026-11-21
- url: https://hexagonmath.org/pdf/2611.00758v1
  kind: preprint
  date: 2026-11-21
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T04:46:47Z
---

***

**Claim.** The authors construct infinite sets $A$ and $B$ of positive
integers whose increasing enumerations satisfy $|a_i-b_i|\le5\sqrt{b_i}$
for every $i\ge1$. Every integer $n\ge16384$ belongs to $A+B$. At
most $47005$ ordered pairs in $A\times B$ sum to any given integer.
Thus $a_i/b_i\to1$ while the upper limit of the representation count
is finite. This disproves the implication in
[[problems/additive_bases/E1145/_index|Problem 1145]].

**Depends on.**
[[../library/additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1|Theorem 1.1]]
gives all three estimates for one pair of sets. The construction
and counting argument are self-contained. The related constructions
cited in the introduction supply background only.

**Acceptance.** Plasma AI accepted the written proof on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) reported
**refutation-failed** in the
[[problems/additive_bases/E1145/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct mathematical grader (GPT-6) upheld that verdict and
[[problems/additive_bases/E1145/claims/evidence/verify/whole_claim/grade|graded the report]] **PASS**.
Both worked in fresh contexts that day. The
[[problems/additive_bases/E1145/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the [November 2026 source](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.tex).
The review covers Theorem 1.1, §§2–6 and the negative answer under
the ordered-pair convention, including both endpoints of each interval
of coverage and the passage to the sorted enumerations.

Section 7 allows zero and requires coverage of every nonnegative
integer. That variant is outside the verdict. The acceptance makes
no claim of optimal constants or historical priority.

**Formalization.** The authors report a successful build, axiom audit
and kernel replay with Lean 4.34.0 on 11 November 2026 in their
[verification report](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/verification/REPORT.md).
`Erdos1145.full_counterexample` states positivity of both sets, the
ratio limit, coverage and the bound on the convolution. The general
proposition negated by `Erdos1145.erdos_1145_false` allows zero.
Only the Lean statements were checked here. No independent replay
or acceptance as a formalized proof is recorded.

**Authorship.** The [authors' record](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/AUTHORS.md)
requests equal credit for all four authors for the mathematics
and formalization. It credits OpenAI systems with assistance on
the construction, formal proof and exposition.

**Dating.** The Justin Sun Prize submission of 11 November 2026 states the
bounds and links both the paper and the Lean proof. The Hexagon record gives
21 November for version 1.
