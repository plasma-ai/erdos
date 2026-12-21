---
name: problems/distance_problems/E0212/claims/2026_12_13_an
title: An Xiru's Lean formalization of the six-point argument
desc: |
  An Xiru claims a Lean proof of the negative answer to the Erdős–Ulam
  problem from OpenAI's strong Bombieri–Lang theorem.
authors:
- An Xiru
status: claimed
claim: disproved
scope: full
published: 2026-12-13
submitted: null
links:
- url: https://github.com/dawncx0825/jsp-000196-erdos-212-lean/tree/fb16a5ccc159faad1444191414e7dc13c8e8871a
  kind: formalization
  date: 2026-12-13
- url: https://github.com/TheJustinSunPrize/awards/pull/5802
  kind: discussion
  date: 2026-12-13
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** An Xiru claims a Lean formalization of the negative answer to
[[problems/distance_problems/E0212/_index|Problem 212]]. In the complex
plane there is no dense set whose distinct points are pairwise at
rational distance.

**Depends on.**
[[../library/distance_problems/an_2026_lean_proof_negative_answer_erdos_212/erdos_212_neg|JSP196.erdos_212_neg]]
follows the six-point argument of
[[../library/number_theory/liu_2026_number_theory_notes/erdos_212|Liu's §1]]
and uses `strong_bombieri_lang` from OpenAI's unrefereed Lean library.
The theorem takes no hypothesis. An credits Claude with assistance and
claims only the formalization.

**Dating.** The commit adding the Lean argument is dated 13 December
2026 at 07:28 UTC. Justin Sun Prize submission #5802 publicly links the
development that day at 07:38 UTC.

**Standing.** Claimed. In that submission An reports a build and kernel
replay of the 17 project modules on 13 December, and only `propext`,
`Classical.choice` and `Quot.sound` in the axiom check. The statement
was compared with Formal Conjectures here. No proof was verified or
replayed here.
