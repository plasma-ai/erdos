---
name: problems/additive_combinatorics/E0875/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: "Howe, Huffman, Kohlmeyer and Kruer on optimal gap and term exponents"
desc: |
  Claims that $\Delta_n\le n^c$ is possible exactly for
  $c\ge(5+\sqrt{17})/2$, both eventually and at every positive index.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: answered
scope: full
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/abs/2611.00581v1
  kind: preprint
  date: 2026-11-18
- url: https://github.com/ChanTinPing/Erdos_875_Lean/blob/efeb2bbcef57ae089828784bdc5700d366cc72f5/upstream/Jsp000726Verified.lean
  kind: formalization
  date: 2026-11-19
- url: https://github.com/TheJustinSunPrize/awards/pull/5606
  kind: record
  date: 2026-11-19
- url: https://github.com/ChanTinPing/Erdos_875_Lean/actions/runs/44484956551
  kind: record
  date: 2026-11-19
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For an infinite admissible sequence of positive integers let
$\Delta_n=a_{n+1}-a_n$. Howe, Huffman, Kohlmeyer and Kruer claim that
$\Delta_n\le n^c$ is attainable for all $n\ge1$ exactly when
$c\ge(5+\sqrt{17})/2$. They claim necessity even for $\Delta_n=O(n^c)$,
so this answers both readings of
[[problems/additive_combinatorics/E0875/_index|Problem 875]].
They also claim $2+2\sqrt2$ as the least $p$ permitting $a_n=O(n^p)$,
give the tradeoff for simultaneous bounds, and exclude $a_{n+1}/a_n\to1$.

**Depends on.**
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|Theorem 1.1 on simultaneous bounds]]
and
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|Lemma 2.1 on large gaps]].

**Formalization.** Chan Tin Ping, with AI assistance, submitted
`Jsp000726.erdos_875` and `Jsp000726.erdos_875_eventual` for the two
gap conventions. Both give the same closed half-line with no additional
hypothesis. The file uses zero-based enumeration, so index $n\ge1$
compares terms numbered $n+1$ and $n$ here. The proof adapts
`Erdos587.CFP.exists_delta_dyadic_full_width` from
[plby/lean-proofs](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos587/HooleyDyadicModel.lean)
for the progression step. The submitted conclusions do not include the
joint term bounds. Chan reports a successful replay on 19 November with
only `propext`, `Classical.choice` and `Quot.sound`.

**Dating.** Hexagon published v1 on 18 November 2026 at 06:41 UTC. The
manuscript bears the preceding day's date. The Justin Sun Prize submission
for the Lean proof opened on 19 November.

**Standing.** Claimed. The authors acknowledge AI assistance. The
Hexagon record reports no part understood by a human. No independent
proof review or Lean replay is recorded here.
