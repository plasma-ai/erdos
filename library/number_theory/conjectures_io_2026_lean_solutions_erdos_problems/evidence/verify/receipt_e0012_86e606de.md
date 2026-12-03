---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0012_86e606de
title: "Replay receipt: Conjectures.io record 86e606de (Problem 12, third question)"
desc: |
  Kernel replay of Conjectures.io record 86e606de on Lean v4.34.1 from an
  empty environment, on 2026-11-17: passed, with the axioms propext,
  Classical.choice and Quot.sound and the task's statement unchanged.
created: 2026-11-17T16:24:30Z
updated: 2026-11-17T16:24:30Z
---

***

**Subject.** The Conjectures.io record `86e606de-af9d-4668-b5a8-ea0fed19a8ef`
(Problem 12, third question): its solution file
<https://conjectures.io/results/86e606de-af9d-4668-b5a8-ea0fed19a8ef/solution/download>,
867,527 bytes, SHA-256
`bbd3fdac58653f189bb4b1f5c30e219228998a150e564d2ce14f87279216847a`. The file is
not held here; the
[source record](../../conjectures_io_2026_lean_solutions_erdos_problems.md) says
why.

**Task.** `fc-v2-parts-iii-49f22ba83b357fef758bdcbd-formalized`, with target
`Bounty.target : Erdos12.erdos_12.parts.iii` in mode `formalized`. The bundle
is `versions/fc-v2-parts-iii-49f22ba83b357fef758bdcbd-formalized` in the
conjectures-tasks repository at commit
`c175c9dea1a3348adeb16ee6cbc29f11e8541e2b`; its files match the manifest's
hashes.

**Environment.** The toolchain the repository pins in `lean/lean-toolchain`
(`leanprover/lean4:v4.34.1`), with Mathlib at the revision
`lean/lake-manifest.json` pins. formal-conjectures at
`17acb8768de75e168a43c7c828e933071aee63cf`, the catalog commit the record
names and one of the commits the task admits, reproduced from
`7d1a8c9912747679d0093f6d1216420c33ee5ffa` and the audit patch of
conjectures-tasks commit `c175c9dea1a3348adeb16ee6cbc29f11e8541e2b`, then ported
to the toolchain with
[ports/fc_17acb876.diff](../assets/ports/fc_17acb876.diff). That port is the
port of `4b69a7dc` with two more lines: it drops from
`FormalConjecturesForMathlib.lean` the imports of the Tate–Shafarevich and
continuous-cohomology files the audit patch adds, which import a Mathlib module
the pinned Mathlib does not have; no file the statement reaches imports them. `TaskSupport.lean` comes from
conjectures-validator commit `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.

**Port.** None: the solution file built unchanged.

**Command.** [replay.sh](../util/replay.sh)
`WORKDIR 86e606de-af9d-4668-b5a8-ea0fed19a8ef`, which builds `Challenge` and
`Solution`, runs [Replay.lean](Replay.lean) and prints the target's axioms. Its
first run stopped at the two imports above; after the port was extended, the
build and the replay were rerun in the same workspace by the driver's last
steps, with Lean held to 12,000 MB and four threads (`-M12000 -j4`).

**Result (2026-11-17T16:32:38Z).** The build succeeded. The kernel replayed the
64,404 declarations `Bounty.target` depends on into an empty environment and
accepted them (53.0 s). The target's type equals the challenge's, and the
1,515 declarations its statement reaches are identical in both: PASS.
`#print axioms Bounty.target`: `propext`, `Classical.choice`, `Quot.sound`.
The source-type hash that Conjectures.io's inspector computes, recomputed here
from the statement printed as its inspector prints it, matches the task
manifest.

**Statement check.** The target is `Erdos12.erdos_12.parts.iii`: every set
$A\subseteq\mathbb N$ that is infinite and in which $a\mid b+c$, $a<b$, $a<c$
force $b=c$ has $\sum_{n\in A}1/n$ summable in $\mathbb R$. That is the third
question, in the reading of distinct larger elements, over a class of sets that
contains every set of positive integers the question asks about.

**Uniform form.** In the same workspace, a file importing `Solution` and
stating the uniform bound directly, without the file's own definitions,
compiled with `#print axioms uniformCheck` giving `propext`,
`Classical.choice` and `Quot.sound`:

```lean
theorem uniformCheck : ∃ C : ℝ, ∀ A : Set ℕ,
    (∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, a ∣ b + c → a < b → a < c → b = c) →
      Summable (fun n : A => (1 / n : ℝ)) ∧ (∑' n : A, (1 / n : ℝ)) ≤ C :=
  Erdos12Proof.uniform_bound_implies_strong_statement
    (Erdos12Proof.odd_primitive_bound_implies_uniform
      (Erdos12Proof.prefix_score_bound_implies_odd_primitive_bound
        Erdos12Proof.prefix_score_bound))
```

This compiles the uniform form against the replayed declarations; the kernel
replay from an empty environment covers `Bounty.target`'s closure, which
contains `Erdos12Proof.prefix_score_bound` and the reductions above.
