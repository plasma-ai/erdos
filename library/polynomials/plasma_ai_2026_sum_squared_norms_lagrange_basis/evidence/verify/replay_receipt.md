---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 1131 formalization"
desc: |
  Successful pinned build, Comparator, axiom checks and empty-environment
  kernel replay of the five Problem 1131 targets.
created: 2026-12-02T22:59:00Z
updated: 2026-12-02T23:36:59Z
---

***

**Examination date:** 2026-12-02 UTC. **Subject:** the external
[plasma-ai/erdos-1131](https://github.com/plasma-ai/erdos-1131) repository at
`45f16ed254bd0fc300f94413458a817bf5aa706c`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json`, and the complete dependency closures of the
five declarations listed below. This receipt records mechanical checks; the
separate
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|graded statement review]]
checks their mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a fresh
scratch folder. It extracted the held
`../assets/erdos_1131_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository; the two trees
matched. The tree's `lean-toolchain` specifies
`leanprover/lean4:v4.35.0-rc4`, and the running compiler reported Lean
4.35.0-rc4. Lake fetched the nine dependencies at the revisions in
`lake-manifest.json`, Mathlib at `1f414401f69059aa7eead47b53ee40bd38455eeb`,
and Mathlib's prebuilt cache supplied its compiled modules. The formalization
itself was compiled from source; it vendors no library.

Comparator and lean4export were built from the toolchain-matching
`v4.35.0-rc4` tags, respectively at tool revisions
`ca04cfc72b550331658ec314bf47685281bfd4bf` and
`05d43a2bc773b40ecfdebb32294192a5ef756951`. The build, comparison and replay
ran on macOS under the retained [build sandbox](../util/build.sb): network
access was denied, and writes were restricted to scratch, temporary and
tool-cache locations. Comparator used its `fake-landrun.sh` adapter inside that
outer sandbox; no Linux landrun isolation is claimed. The whole run, the
fetching included, took 7 minutes 20 seconds.

## Executed checks

Comparator ran against the source's `comparator.json`, selecting all five
targets and permitting only `propext`, `Classical.choice`, and `Quot.sound`.
It ran before anything else built `Solution`: it built `Challenge`, then
`Solution`, and ran its Lean default-kernel check. It exited zero and
reported `Your solution is okay!`. The five intentional proof holes in
`Challenge.lean` serve only as statement placeholders; they are not accepted
proofs.

For each target the corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run as follows, in the extracted tree:

```sh
lake env lean --run PATH_TO_REPLAY Solution Challenge TARGET
```

The replay imports the solution, collects the target's transitive dependency
closure, and replays it into an empty Lean environment. It separately
compares the target type and reached statement definitions with the Challenge.
All five invocations exited zero with `RESULT: PASS`:

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos1131.erdos_1131` | 65,553 | 5,061 | Pass |
| `Erdos1131.minI_upper_bound` | 55,200 | 5,061 | Pass |
| `Erdos1131.minI_lower_bound` | 64,958 | 5,061 | Pass |
| `Erdos1131.not_tendsto_one` | 65,556 | 4,879 | Pass |
| `Erdos1131.lagrangeIntegral_explicit_lower_bound` | 49,856 | 4,878 | Pass |

Every closure had exactly the three permitted axioms above, no unsafe or
partial constants, and no `sorryAx`, compiler-trust axiom, or custom axiom.
Each target type matched its Challenge type, and every declaration in the
reached statement closure was identical between Challenge and Solution.
A separate `#print axioms` check of all five targets also reported precisely
`propext`, `Classical.choice`, and `Quot.sound`.

The script then compiled the tree's own `scripts/StatementCheck.lean`, which
restates the five theorems against fresh copies of the three definitions of
`Challenge.lean` and proves them from the theorems of `Solution.lean`. It
compiled without error, and its five theorems reported the same three axioms.
This is the source's own check, run here; it is not an independent review of
the statements.

## Scope

These checks establish that the five proof terms are accepted by the Lean kernel
and prove the statements that `Challenge.lean` writes. They do not establish
that those statements say what the result pages say: the separate
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the paper proofs
in the source's `blueprint/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the five kernel replays, the
axiom check and the source's statement check.
