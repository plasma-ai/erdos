---
name: integer_sequences/dumbjack_2026_erdos_145_lean
desc: |
  The Lean proof posted by dumbjack establishes convergence of every
  nonnegative squarefree gap moment by combining Granville's implication
  with OpenAI's Lean abc theorem.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T02:30:42Z
---

# integer_sequences/dumbjack_2026_erdos_145_lean

[[integer_sequences/_index|..]]

[[integer_sequences/dumbjack_2026_erdos_145_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 145.

[[integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge|moments_converge]]: The normalized sum of powers of consecutive squarefree gaps has a
finite limit for each nonnegative real exponent.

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
The development formalizes Granville's implication from abc and uses
the abc bound of OpenAI and its contributors. The metadata report
changes for Lean 4.36.0 in 34 of the 507 imported OpenAI modules.

**Held source.** The
[archive](evidence/assets/erdos_145_formalization.tar.gz) contains the
entire registered tree, including the imported modules. The registered
edition's `LICENSE` and `formalization.yaml` give Apache-2.0 for the
project, read 2026-12-20. The README leaves the terms of imported code
in force. The [replay script](evidence/util/replay.sh) fetches the
pinned dependencies and checks the proof offline.

**Read status.** Proof verified for the registered theorem. The
[[integer_sequences/dumbjack_2026_erdos_145_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[integer_sequences/dumbjack_2026_erdos_145_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish convergence for every nonnegative real exponent
without an abc hypothesis.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] asks
  for exactly this convergence.
