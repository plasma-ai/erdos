---
name: problems/set_theory/E1171/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's finite-color partition relation
desc: |
  The authors claim the partition relation for every finite $k$ in ZFC.
  Chan Tin Ping gives a Lean development using a direct argument.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: full
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/2611.00584v1
  kind: preprint
  date: 2026-11-18
- url: https://hexagonmath.org/pdf/2611.00584v1
  kind: preprint
  date: 2026-11-18
- url: https://github.com/ChanTinPing/Erdos_1171_Lean/tree/db35413e3dea5a090affda65308ed557552db420
  kind: formalization
  date: 2026-11-19
- url: https://github.com/TheJustinSunPrize/awards/pull/5605
  kind: discussion
  date: 2026-11-19
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim that for every finite
$k$ each coloring of pairs from $\omega_1^2$ with colors $0,\ldots,k$
gives a color-$0$ homogeneous set of inherited type $\omega_1\cdot\omega$
or a monochromatic triangle in a nonzero color. This would answer
[[problems/set_theory/E1171/_index|Problem 1171]]
in ZFC, including $k\ge3$.

**Depends on.**
[[../library/set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1|Theorem 1.1]]
of the preprint. The category hypothesis used for the induction in §4
is supplied in a Cohen extension in §5. The conclusion is transferred to
the ground model.

**Formalization.** Chan Tin Ping's Lean 4.34.1
[development](https://github.com/ChanTinPing/Erdos_1171_Lean/tree/db35413e3dea5a090affda65308ed557552db420)
credits the theorem to the four authors. In
`formalization/jsp-000976/Jsp000976/`, `Theorem.lean` gives
`Jsp000976.erdos_1171` without hypotheses. In `Statement.lean`,
`Statement` quantifies over all natural $k$. Homogeneity ignores the
diagonal in `Sym2`, `typeLT` measures inherited order type, and a positive
color requires a set of cardinality three. The README describes a
different induction, using separate chains for finite sets of requirements
and avoiding forcing. The prize submission credits OpenAI Codex with
assistance on the direct argument and its implementation. The tree has no
license file. No file is held.

**Dating.** Hexagon records the first deposit on 18 November 2026. The
manuscript's date of 11 November does not establish an earlier public
posting. The prize submission for Chan's Lean proof opened on 19 November.

**Standing.** Claimed. The Hexagon entry says no part was checked and
understood by a human. On 20 December 2026 the printed statement, Lean
statement and final theorem were read. Neither proof was independently
verified here and the development was not built or replayed.
