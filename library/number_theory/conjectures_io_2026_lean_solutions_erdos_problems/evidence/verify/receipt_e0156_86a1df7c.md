---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0156_86a1df7c
title: "Replay receipt: Conjectures.io record 86a1df7c (Problem 156)"
desc: |
  Kernel replay of Conjectures.io record 86a1df7c on Lean v4.34.1 from an
  empty environment, on 2026-11-17: passed, with the axioms propext,
  Classical.choice and Quot.sound and the task's statement unchanged.
created: 2026-11-17T15:19:12Z
updated: 2026-11-17T15:19:12Z
---

***

**Subject.** The Conjectures.io record `86a1df7c-3b48-45e9-b28c-1690a27a8570`
(Problem 156): its solution file
<https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/solution/download>,
174,653 bytes, SHA-256
`ff5a14b368a5e46931808a48883ae0a4ec4546d032c3c4576818a45399b8bdb2`. The file is
not held here; the
[source record](../../conjectures_io_2026_lean_solutions_erdos_problems.md) says
why.

**Task.** `fc-v2-erdos156-erdos-156-ded514f3dc7e8cfd2f803855-formalized`, with
target `Bounty.target : Erdos156.erdos_156` in mode `formalized`. The bundle is
`versions/fc-v2-erdos156-erdos-156-ded514f3dc7e8cfd2f803855-formalized` in the
conjectures-tasks repository at commit
`1f5282f09bc0c0b732b7fa93742371fdffe613b6`; its files match the manifest's
hashes.

**Environment.** The toolchain the repository pins in `lean/lean-toolchain`
(`leanprover/lean4:v4.34.1`), with Mathlib at the revision
`lean/lake-manifest.json` pins. formal-conjectures at
`4b69a7dca3e731dd1f28cb523b9ebd2ea32527f4`, one of the two commits the task
admits, reproduced from `7d1a8c9912747679d0093f6d1216420c33ee5ffa` and the audit
patch of conjectures-tasks commit `78b724408bb5d5a0600441bcc4851273447e7d3c`,
then ported to the toolchain with
[ports/fc_4b69a7dc.diff](../assets/ports/fc_4b69a7dc.diff). The task's index in
conjectures-tasks gives both admitted commits the same dependency identity for
the statement. `TaskSupport.lean` comes from conjectures-validator commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.

**Port.** One proof-side change for Mathlib's simp set at v4.34.1, made by the
diff `solution_86a1df7c/port.diff` under `evidence/assets/` (SHA-256
`c20968e2d1bde98619e21f9cfc735f0f6951218a620908899c2279f2958cbc26`): in two
steps of one lemma, `simp at h` on v4.34.1 already removes the term that
vanishes in `ZMod p`, so the following `exact h.trans (sub_zero _)` becomes
`simpa using h`. The target's statement is unchanged, and no `sorry` was
introduced. The diff quotes the reserved solution file, so it is held privately
beside that file; a reader rebuilds the port from the held diff, which the
driver applies.

**Command.** [replay.sh](../util/replay.sh)
`WORKDIR 86a1df7c-3b48-45e9-b28c-1690a27a8570`, which builds `Challenge` and
`Solution`, runs [Replay.lean](Replay.lean) and prints the target's axioms.

**Result (2026-11-17T15:15:40Z).** The build succeeded. The kernel replayed the
38,234 declarations `Bounty.target` depends on into an empty environment and
accepted them (17.3 s). The target's type equals the challenge's, and the 1,949
declarations its statement reaches are identical in both: PASS.
`#print axioms Bounty.target`: `propext`, `Classical.choice`, `Quot.sound`. The
source-type hash that Conjectures.io's inspector computes matches the task
manifest.

**Statement check.** The target is `Erdos156.erdos_156` with answer true: the
least size of a maximal Sidon set in $\{1,\ldots,N\}$, diagonal sums included,
is $O(N^{1/3})$ as $N\to\infty$, which is the Statement. The replayed closure
contains `target_iff_small_maximal_sets`, which shows that the infimum is
attained, so the set of sizes is never empty and the target is not met by the
infimum's default value.
