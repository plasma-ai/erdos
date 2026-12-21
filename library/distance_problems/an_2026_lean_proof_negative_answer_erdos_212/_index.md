---
name: distance_problems/an_2026_lean_proof_negative_answer_erdos_212
title: "An: Lean proof of the negative answer to Erdős 212"
desc: |
  An Xiru claims a Lean proof that a planar rational-distance set cannot
  be dense, using six fixed points and OpenAI's strong Bombieri–Lang
  theorem.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# An: Lean proof of the negative answer to Erdős 212

[[distance_problems/_index|..]]

[[distance_problems/an_2026_lean_proof_negative_answer_erdos_212/erdos_212_neg|erdos_212_neg]]: An Xiru's Lean theorem denies the existence of a dense subset of the
complex plane with all pairwise distances rational.

***

An Xiru,
[JSP-000196](https://github.com/dawncx0825/jsp-000196-erdos-212-lean/tree/fb16a5ccc159faad1444191414e7dc13c8e8871a),
Lean 4.34.1 development of 13 December 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5802)
credits An Xiru with the formalization, Claude with assistance and
Peilin Liu with the six-point reduction.

**Argument.** The
[[distance_problems/an_2026_lean_proof_negative_answer_erdos_212/erdos_212_neg|main theorem]]
uses a double cover as in §1 of
[[number_theory/liu_2026_number_theory_notes/erdos_212|Liu's note]].
An describes a proof of general type via resolution and a logarithmic
ramification formula. The arithmetic input is `strong_bombieri_lang`
from the unrefereed
[OpenAI Lean library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI).

**License.** The repository's `LICENSE` gives Apache-2.0, read
2026-12-20. No file of this source is held.

**Read status.** Claims checked against `JSP196/Main.lean` on
2026-12-20. The submission was read for the proof outline and checks.
The underlying proof modules were not examined or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] is
  the existence statement negated by `JSP196.erdos_212_neg`.
