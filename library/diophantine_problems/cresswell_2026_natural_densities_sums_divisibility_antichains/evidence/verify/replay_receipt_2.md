---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt_2
title: "Linux replay of ErdosLewin.full_problem"
desc: |
  Comparator, kernel replay and axiom checks for Problem 1110 against the
  corpus statement.
created: 2026-12-22T01:08:32Z
updated: 2026-12-22T01:08:32Z
---

# Linux replay of ErdosLewin.full_problem

***

On 22 December 2026 UTC, Plasma AI checked `ErdosLewin.full_problem` in
[ben-cresswell4-crypto/erdos-1110](https://github.com/ben-cresswell4-crypto/erdos-1110)
at `25c1ef556d896db530e0aec65791ab985abbfff1`.

## Inputs

The [held archive](../assets/erdos_1110_formalization.tar.gz) contains
the full project at this commit. The solution is unchanged. The
[corpus statement](../assets/comparator/Challenge.lean) imports only
Mathlib modules. The [configuration](../assets/comparator/comparator.json)
selects this target against that statement.

The registered challenge covers [density alone](replay_receipt.md).
The corpus statement gives the complete type from `Companion.lean`
with its definitions of representation and local representation.
This run used a fresh extraction without compiled project modules.

Lean `4.36.0` at
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and Lake `5.0.0-src+611c117`
used the following revisions. All nine checkouts matched the manifest
of each project checked.

| Package | Revision |
| --- | --- |
| mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| plausible | `054b228ce0ac61d767c6e71ba73a24728f191b72` |
| LeanSearchClient | `4fb58e749ef3fc0395fe274f6cab70c2ea85f1c9` |
| importGraph | `8370c640afcd1cc3fb1cb9bf1560cc66eafee5e0` |
| proofwidgets | `2f0f3520daeac2d9310ff25b7a877a0e5cdaa203` |
| aesop | `66ff77cf0c4c898799e4b94d14db55f7a02d0c5a` |
| Qq | `ff055a2fcc835935e0ae607339b455a5f5896b4b` |
| batteries | `b4b25a3886a16daacaf6615c2eea7170a6e8f458` |
| Cli | `50810f72af7618bee62fe9800dc26e806c188703` |

The toolchain provides Comparator and the exporter. The Linux run used
the built-in sandbox with bubblewrap 0.12.0.

## Build and isolation

The check ran in an offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

The [script](../util/replay_2.sh) can fetch all inputs independently.
This run reused the package cache from the fetch for Problem 624.
The launcher compared the toolchain and all package names, sources
and revisions before moving the cache into the fresh extraction.
The script checked the source against the archive, then installed the
corpus statement and configuration in the scratch project. Comparator
built the challenge and the solution before the separate kernel replay.
The hashes of the comparison inputs and the solution matched before
and after the check. The original files were restored and checked
against the archive.

Lake reported 3,322 jobs for the challenge and 6,974 for the solution.

## Verdicts

Comparator reported the following for each solution.

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The configuration also requested NanoDa. Comparator reported
`nanoda kernel accepts the solution`.

The times run from the Comparator invocation to the end of the axiom
check, in UTC. Counts are numbers of constants. Milliseconds measure
the kernel replay alone.

| Target | Start | End | Proof | Statement | ms |
| --- | --- | --- | ---: | ---: | ---: |
| `ErdosLewin.full_problem` | 01:03:53 | 01:08:03 | 42,188 | 1,523 | 56,487 |

For each target the shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
reported `RESULT: PASS`. The kernel replayed the complete dependency
closure into an empty environment. No unsafe or partial constant was
skipped. Both the replay and `#print axioms` gave exactly `propext`,
`Classical.choice` and `Quot.sound`. The target type matched the
challenge. All constants in the statement closure passed the comparison
of types, universe parameters and the values of definitions and opaque
constants. The comparison does not compare theorem proofs. For recursors
it compares the number of rules, without comparing rule bodies.

## Scope

The check certifies the statement in the corpus comparison file.
The [graded statement review](statement_fidelity_2/_index.md) addresses
their relation to the question and the limits of the conclusions.
