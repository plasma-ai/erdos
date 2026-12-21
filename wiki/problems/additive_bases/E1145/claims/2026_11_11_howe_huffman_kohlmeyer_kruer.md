---
name: problems/additive_bases/E1145/claims/2026_11_11_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's bounded representation function
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim that two balanced sequences can
  represent every integer from 16384 onward with at most 47005 ordered pairs
  per integer, answering Problem 1145 in the negative.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: disproved
scope: full
published: 2026-11-11
submitted: null
links:
- url: https://github.com/TheJustinSunPrize/awards/pull/5560
  kind: discussion
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.pdf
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
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** The authors claim infinite sets of positive integers $A$ and $B$
whose increasing enumerations satisfy $|a_i-b_i|\le5\sqrt{b_i}$ for all
$i\ge1$. Every $n\ge16384$ lies in $A+B$, and at most $47005$ ordered
pairs in $A\times B$ sum to any given integer. Thus $a_i/b_i\to1$ while
the limsup of the ordered representation count is finite, a counterexample
to [[problems/additive_bases/E1145/_index|Problem 1145]].

**Depends on.**
[[../library/additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1|Theorem 1.1]]
gives the construction. Its Lean counterpart `Erdos1145.full_counterexample`
requires both sets to be positive even though the general proposition
negated by `Erdos1145.erdos_1145_false` allows zero.

**Dating.** The Justin Sun Prize submission of 11 November 2026 states the
bounds and links both the paper and the Lean proof. The Hexagon record gives
21 November for version 1.

**Standing.** The authors report a successful build, axiom audit and kernel
replay on 11 November 2026. Their submission credits OpenAI systems with
assistance on both proofs. Only the statements were checked here, with no
independent proof review or Lean replay.
