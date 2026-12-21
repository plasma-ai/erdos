---
name: integer_sequences/dumbjack_2026_erdos_145_lean
desc: |
  The Lean repository posted by dumbjack states convergence of every
  nonnegative squarefree gap moment by combining Granville's implication
  with OpenAI's Lean abc theorem.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/dumbjack_2026_erdos_145_lean

[[integer_sequences/_index|..]]

[[integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge|moments_converge]]: The registered Lean statement asserts a finite limit for every
normalized power sum of gaps between consecutive squarefree integers.

***

*Erdős problem 145: convergence of all squarefree-gap moments*,
[`dumbjack/erdos-145-lean`](https://github.com/dumbjack/erdos-145-lean/tree/65ad828feba8a608a4b52246bbf9522f1d7b827f),
the Lean 4.36.0 edition dated 13 December 2026 and identified by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000067&version=1)
on 15 December. The metadata names `dumbjack`. The
[README of 18 December](https://github.com/dumbjack/erdos-145-lean/blob/9a439256dcbdf33095e7cbb6b03cb7fb77f5ce71/README.md)
identifies Hong Haomiao as maintainer and credits AI systems with the
mathematical reasoning and ChatGPT with the Lean proofs. Hong disclaims
personal authorship of both.

**Result.**
[[integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge|Erdos145Registry.moments_converge]]
uses `erdos145_unconditional` from `Analysis/OpenAIABCBridge.lean`.
The metadata reports changes for Lean 4.36.0 in 34 of 507 imported
OpenAI modules, and lists `propext`, `Classical.choice` and `Quot.sound`
as the axioms.

**License.** The registered edition's `LICENSE` and `formalization.yaml`
give Apache-2.0 for the project, read 2026-12-20. The README leaves the
terms of imported code in force. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in `Solution.lean` and the
abc bridge. Neither the development nor its inputs were built or verified.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] asks
  for the asserted limit for every nonnegative real exponent.
