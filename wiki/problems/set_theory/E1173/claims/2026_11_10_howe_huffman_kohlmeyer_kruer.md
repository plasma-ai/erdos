---
name: problems/set_theory/E1173/claims/2026_11_10_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on small intersections
desc: |
  The authors claim a negative answer under GCH by enumerating subsets of a
  sequence space and concentrating each value near its argument.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: disproved
scope: full
published: 2026-11-10
submitted: null
links:
- url: https://github.com/TheJustinSunPrize/awards/pull/5555
  kind: discussion
  date: 2026-11-10
- url: https://github.com/Ghuffy1/erdos-1173
  kind: formalization
- url: https://github.com/Ghuffy1/erdos-1173/blob/7c7a362c0f426ddb3e55e9e43a5a51f859a4e0ca/paper/A_Set_Mapping_With_No_Large_Free_Set.pdf
  kind: preprint
- url: https://hexagonmath.org/2611.00784v1
  kind: preprint
  date: 2026-11-21
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim a negative answer to
[[problems/set_theory/E1173/_index|Problem 1173]].
For uncountable $\mu$ of countable cofinality with $2^\mu=\mu^+$ they
claim a self-avoiding map on $\mu^+$ with values of size at most $\mu$,
each two at distinct arguments meeting in fewer than $\mu$ points, and no
free set of size $\mu^+$. GCH supplies the hypothesis for $\mu=\aleph_\omega$.

**Depends on.** The manuscript's
[[../library/set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1|Theorem 1.1]]
and
[[../library/set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/corollary_3_1|Corollary 3.1]].
The construction schedules choices from earlier sets in a sequence space.

**Dating.** The prize submission opened on 10 November 2026 at 06:52 UTC
under a title identifying a GCH counterexample. The post shows an edit.
The manuscript bears the same date and the README records authorization to
publish that day. Hexagon dates version 1 to 21 November. The authors'
`RELATED_WORK.md` leaves the comparison with
[Muthuvel (2015)](https://doi.org/10.1016/j.topol.2015.01.001)
open. That paper was not read here.

**Formalization.** `Erdos1173.erdos_1173_negative` states the GCH case.
The authors credit ChatGPT/Codex with assistance on the construction and
generation of the Lean development. Their
[2 December 2026 report](https://github.com/Ghuffy1/erdos-1173/blob/734817050f934a711be9c16b9e2af29a32e6fd77/verification/2026-12-02-recheck/README.md)
reports a build and replay with Lean 4.34.1 and only `propext`,
`Classical.choice` and `Quot.sound` on the five targets.

**Standing.** Claimed. The manuscript is unrefereed. The statements were
checked here, without independent proof verification or a Lean rebuild.
