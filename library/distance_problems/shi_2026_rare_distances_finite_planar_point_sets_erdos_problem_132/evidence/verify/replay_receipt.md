---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/replay_receipt
title: "Linux replay for Problem 132"
desc: |
  Comparator, kernel replay and axiom checks for Problem 132 on 22 December
  2026.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:35:23Z
---

# Linux replay for Problem 132

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 132.

## Inputs

The [archive](../assets/erdos_132_formalization.tar.gz) holds
[shijc25/erdos-132](https://github.com/shijc25/erdos-132)
at `519fddb2469c379ae39587757c440c29cdd1ee7a`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-12-16-000044-v1`.

- Challenge `Challenge.lean`
- Solution `Solution.lean`

Lean `4.36.0` at
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and Lake `5.0.0-src+611c117`
used the following revisions. All checkouts matched the manifest.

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

The [script](../util/replay.sh) can fetch all inputs independently.
The check used a fresh extraction and a snapshot of the dependency
fetch for Problem 624. No project module was built in that fetch.
The launcher compared the toolchain and the names, sources and
revisions of all packages before using the cache.

The script compared the source outside the project's `.lake` directory
with the archive, including executable bits. The modules, targets,
definitions and permitted axioms matched `comparator.json`.
Comparator built the challenge and solution. The challenge contains
placeholders for the requested proofs. Only the solution supplies the
proofs checked here. The launcher rechecked the sources, manifest
and configuration after replay.

Lake reported 18,252 jobs for the challenge and 18,292 for the solution.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

Comparator started at 02:24:12 UTC. The axiom check finished at
02:35:15 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos132.First.erdos132_first` | 02:31:32 | 50,546 | 2,399 | 74,184 |
| `OMA.S_erdos_132.tendsto_minRareCount_atTop` | 02:33:02 | 33,576 | 2,431 | 19,719 |
| `OMA.S_erdos_132.main` | 02:33:35 | 55,110 | 2,431 | 81,253 |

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

The checks certify the formal statements at the source revisions above.
The [graded statement review](statement_fidelity/_index.md) addresses
their relation to the question and the limits of the conclusions.
