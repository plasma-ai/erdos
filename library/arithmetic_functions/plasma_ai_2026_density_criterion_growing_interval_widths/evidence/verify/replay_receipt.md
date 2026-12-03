---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 122 formalization"
desc: |
  Successful pinned build, Comparator, axiom checks and empty-environment
  kernel replay of the eight Problem 122 targets.
created: 2026-12-02T23:26:00Z
updated: 2026-12-03T00:08:46Z
---

***

**Examination date:** 2026-12-02 UTC. **Subject:** the external
[plasma-ai/erdos-122](https://github.com/plasma-ai/erdos-122) repository at
`42262e6487c1194663435bba37e844311d397395`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json`, and the complete dependency closures of the
eight declarations listed below. This receipt records mechanical checks; the
separate
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|graded statement review]]
checks their mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a fresh
scratch folder. It extracted the held
`../assets/erdos_122_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository; the two trees
matched. The tree's `lean-toolchain` specifies
`leanprover/lean4:v4.35.0-rc4`, and the running compiler reported Lean
4.35.0-rc4. Lake fetched the nine dependencies at the revisions in
`lake-manifest.json`, Mathlib at `1f414401f69059aa7eead47b53ee40bd38455eeb`,
and Mathlib's prebuilt cache supplied its compiled modules. The formalization
itself and its two vendored libraries, 806 Lean files, were compiled from
source.

Comparator and lean4export were built from the toolchain-matching
`v4.35.0-rc4` tags, respectively at tool revisions
`ca04cfc72b550331658ec314bf47685281bfd4bf` and
`05d43a2bc773b40ecfdebb32294192a5ef756951`. The build, comparison and replay
ran on macOS under the retained [build sandbox](../util/build.sb): network
access was denied, and writes were restricted to scratch, temporary and
tool-cache locations. Comparator used its `fake-landrun.sh` adapter inside that
outer sandbox; no Linux landrun isolation is claimed. The whole run, the
fetching included, took 18 minutes 55 seconds.

## Executed checks

Comparator ran against the source's `comparator.json`, selecting all eight
targets and permitting only `propext`, `Classical.choice`, and `Quot.sound`.
It ran before anything else built `Solution`: it built `Challenge`, then
`Solution`, and ran its Lean default-kernel check. It exited zero and
reported `Your solution is okay!`. The eight intentional proof holes in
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
All eight invocations exited zero with `RESULT: PASS`:

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos122.width_classification` | 8,729 | 1,201 | Pass |
| `Erdos122.omega_not_clustering` | 42,657 | 1,251 | Pass |
| `Erdos122.big_omega_not_clustering` | 42,915 | 1,255 | Pass |
| `Erdos122.totient_not_clustering` | 18,432 | 1,200 | Pass |
| `Erdos122.sigma_not_clustering` | 13,655 | 1,258 | Pass |
| `Erdos122.tau_not_clustering` | 83,687 | 1,206 | Pass |
| `Erdos122.exists_clustering_below` | 9,315 | 1,201 | Pass |
| `Erdos122.monotone_not_clustering` | 8,400 | 1,200 | Pass |

Every closure had exactly the three permitted axioms above, no unsafe or
partial constants, and no `sorryAx`, compiler-trust axiom, or custom axiom.
Each target type matched its Challenge type, and every declaration in the
reached statement closure was identical between Challenge and Solution. The
closures include the vendored libraries' declarations that the proofs use; the
closure of the $\tau$ theorem, which uses the vendored short exponential-sum
estimates, is the largest. A separate `#print axioms` check of all eight
targets also reported precisely `propext`, `Classical.choice`, and
`Quot.sound`.

## Scope

These checks establish that the eight proof terms are accepted by the Lean
kernel and prove the statements that `Challenge.lean` writes. They do not
establish that those statements say what the result pages say: the separate
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the written proofs
in the source's `blueprint/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the eight kernel replays and
the axiom check.
