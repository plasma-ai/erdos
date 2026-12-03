---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e1068_d5e35e41
title: "Replay receipt: Conjectures.io record d5e35e41 (Problem 1068)"
desc: |
  Kernel replay of Conjectures.io record d5e35e41 on Lean v4.34.1 from an
  empty environment, on 2026-11-17: passed, with the axioms propext,
  Classical.choice and Quot.sound and the task's statement unchanged.
created: 2026-11-17T16:28:02Z
updated: 2026-11-29T03:14:53Z
---

***

**Subject.** The Conjectures.io record `d5e35e41-6e20-43fa-8e9a-acead5e2bd48`
(Problem 1068): its solution file
<https://conjectures.io/results/d5e35e41-6e20-43fa-8e9a-acead5e2bd48/solution/download>,
29,075 bytes, SHA-256
`78b5b36a5d4a2ecd75b7eaf38e4997f4895c565133f7abc2dcbcb5a61ed3bbcc`. The file is
not held here; the
[source record](../../conjectures_io_2026_lean_solutions_erdos_problems.md) says
why.

**Task.** `fc-v2-erdos1068-erdos-1068-00124f567f171d576b85e4fe-counterexample`,
with target `Bounty.target : ¬ Erdos1068.erdos_1068` in mode `counterexample`.
The bundle is
`versions/fc-v2-erdos1068-erdos-1068-00124f567f171d576b85e4fe-counterexample`
in the conjectures-tasks repository at commit
`c175c9dea1a3348adeb16ee6cbc29f11e8541e2b`; its files match the manifest's
hashes.

**Environment.** The toolchain the repository pins in `lean/lean-toolchain`
(`leanprover/lean4:v4.34.1`), with Mathlib at the revision
`lean/lake-manifest.json` pins. formal-conjectures at
`17acb8768de75e168a43c7c828e933071aee63cf`, the commit Conjectures.io's verifier
built the record against and one of those the task admits, reproduced from
`7d1a8c9912747679d0093f6d1216420c33ee5ffa` and the audit patch of
conjectures-tasks commit `c175c9dea1a3348adeb16ee6cbc29f11e8541e2b`, then ported
to the toolchain with
[ports/fc_17acb876.diff](../assets/ports/fc_17acb876.diff). That port is the
port of `4b69a7dc` with one addition: it drops from the
`FormalConjecturesForMathlib` umbrella module the imports of two modules that
import `Mathlib.RepresentationTheory.Homological.ContCohomology.Sha`, a Mathlib
file newer than the pinned Mathlib. The two modules concern elliptic curves and
continuous cohomology, and the statement reaches neither. `TaskSupport.lean`
comes from conjectures-validator commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`, byte-identical to the
`TaskSupport.lean` the task's environment names.

**Port.** None: the file built unchanged.

**Command.** [replay.sh](../util/replay.sh)
`WORKDIR d5e35e41-6e20-43fa-8e9a-acead5e2bd48`, which builds `Challenge` and
`Solution`, runs [Replay.lean](Replay.lean) and prints the target's axioms.

**Result (2026-11-17T16:30:33Z).** The build succeeded. The kernel replayed
the 8,597 declarations `Bounty.target` depends on into an empty environment and
accepted them (2.7 s). The target's type equals the challenge's, and the 1,032
declarations its statement reaches are identical in both: PASS.
`#print axioms Bounty.target`: `propext`, `Classical.choice`, `Quot.sound`.
Conjectures.io's source-type hash was not recomputed for this record.

**Statement check.** The target is the negation of `Erdos1068.erdos_1068` with
answer true: some graph on a type whose chromatic cardinal is $\aleph_1$ has no
countable set of vertices inducing an infinitely connected subgraph.
`chromaticCardinal` is the least cardinality of a type of colors admitting a
proper coloring, and `InfinitelyConnected` asks for at least two vertices and,
between any two distinct vertices, infinitely many paths with pairwise disjoint
interiors, so a countable witness is countably infinite. The target is the
negative answer to the Statement as the problem page's Formulation reads it.
