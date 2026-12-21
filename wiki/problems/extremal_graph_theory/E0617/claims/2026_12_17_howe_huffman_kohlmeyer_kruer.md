---
name: problems/extremal_graph_theory/E0617/claims/2026_12_17_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on every number of colors
desc: |
  The authors claim a proof for every $r\ge3$ of the balanced coloring
  conjecture of Erdős and Gyárfás, with a Lean formalization.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: full
published: 2026-12-17
submitted: null
links:
- url: https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Erdos-617-complete.pdf
  kind: preprint
  date: 2026-12-17
- url: https://hexagonmath.org/abs/2612.03219v1
  kind: preprint
  date: 2026-12-17
- url: https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617.lean#L30-L52
  kind: formalization
  date: 2026-12-17
- url: https://github.com/TheJustinSunPrize/awards/pull/5847
  kind: discussion
  date: 2026-12-17
- url: https://papex.org/ai-claims/14c7d895/proposed-proof-of-erdos-617-for-every-r-3-with-a-lean-proof
  kind: record
  date: 2026-12-17
- url: https://github.com/teorth/optimizationproblems/pull/1103
  kind: discussion
  date: 2026-12-17
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer claim
that for every integer $r\ge3$, every coloring of the edges of $K_{r^2+1}$
with $r$ colors has $r+1$ vertices whose induced edges miss a color.
This is [[problems/extremal_graph_theory/E0617/_index|Problem 617]].
The repository credits OpenAI Codex with the argument, manuscript,
computations and Lean proof under Howe's direction.

**Depends on.**
[[../library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1|Theorem 1]]
(p. 1), read for its statement, outline and final assembly. The paper uses
computer-assisted inequalities. The authors say that the Lean proof
does not use the external calculations.

**Formalization.** `Erdos617.erdos_617` quantifies over all colorings
of unordered pairs, testing only distinct endpoints. On 17 December 2026
[Papex Labs](https://papex.org/ai-claims/14c7d895/proposed-proof-of-erdos-617-for-every-r-3-with-a-lean-proof)
reported a build with Lean 4.35.0-rc2 and only `propext`, `Quot.sound`
and `Classical.choice` for that theorem. It reports acceptance by the Lean
4.36.0 kernel, nanoda and leanchecker-paranoid. The lean4lean check timed
out. Papex did not compare the statement. In the
[discussion of the cutoff](https://github.com/teorth/optimizationproblems/pull/1103),
`willk30` reported on 18 December that all 21 modules rebuilt and
`leanchecker --fresh Erdos617` passed.

**Dating.** Hexagon version 1 is dated 17 December 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5847)
opened on the same UTC day.

**Standing.** Claimed. The authors report no human check of the argument
on Hexagon. Neither the paper nor the computations were verified here,
and the Lean proof was not rebuilt or replayed here.
