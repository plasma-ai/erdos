---
name: problems/extremal_graph_theory/E0617/claims/2026_12_17_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on every number of colors
desc: |
  The Lean proof establishes the balanced coloring conjecture of
  Erdős and Gyárfás for every $r\ge3$.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: full
evidence:
- formalized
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
updated: 2026-12-22T06:05:09Z
---

***

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer prove
that for every integer $r\ge3$, every coloring of the edges of $K_{r^2+1}$
with $r$ colors has $r+1$ vertices whose induced edges miss a color.
This is [[problems/extremal_graph_theory/E0617/_index|Problem 617]].
The repository credits OpenAI Codex with the argument, manuscript,
computations and Lean proof under Howe's direction.

**Depends on.**
[[../library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1|Theorem 1]]
(p. 1), proved in Lean as `Erdos617.erdos_617`. The formal proof
establishes its inequalities internally. The earlier proposed
fixed-case proofs are not premises.

**Formalization.** `Erdos617.erdos_617` quantifies over all assignments
of $r$ colors to unordered pairs, including repeated vertices. Any edge
coloring extends by arbitrary diagonal values. The conclusion tests
only distinct endpoints, so restriction gives a witness to the ordinary
problem. Conversely a witness on ordinary edges works for any choice
of diagonal values. The same color is absent from every edge of the
chosen set. Relabeling the vertices and colors preserves both exact
cardinalities and the missing color.

**Outside checks.** The authors report no human check of the argument
on [Hexagon](https://hexagonmath.org/abs/2612.03219v1). On 17 December 2026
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

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt the
Lean proof offline on Linux with Lean `v4.35.0-rc2`. The authors'
`Check.lean` imports the solution, so Plasma AI supplied a standalone
statement importing only Mathlib. Comparator checked the solution
against that statement. Both Lean's default kernel and NanoDa
accepted the solution. The
[[../library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/replay_receipt|replay receipt]]
records the replay of all 78,186 proof constants into an empty kernel
environment. No unsafe or partial constant occurred. The only axioms
were `propext`, `Classical.choice` and `Quot.sound`. The theorem types
matched and all 338 statement constants passed comparison.

An independent GPT-6 reviewer in a fresh context found
[[../library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/report|full statement equivalence]]
with the claim, Theorem 1 and Problem 617. A separate GPT-6 grader
in a fresh context
[[../library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/grade|passed that review]]
on 22 December 2026. Only `Erdos617.erdos_617` was selected. The
acceptance excludes the manuscript's written proof and external
calculations, the other declarations as separate results and the
earlier fixed-case approaches.
