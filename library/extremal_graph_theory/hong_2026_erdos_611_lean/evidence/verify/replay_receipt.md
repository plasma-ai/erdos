---
name: extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 611"
desc: |
  Comparator, kernel replay and axiom checks for Problem 611 on 22 December
  2026.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Linux replay for Problem 611

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 611.

## Inputs

The [archive](../assets/erdos_611_formalization.tar.gz) holds
[dumbjack/erdos-611-lean](https://github.com/dumbjack/erdos-611-lean)
at `563c80cd4ec330899ac49ba37cbb9074377b61e9`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-12-19-000234-v1`.

- Challenge `src/JSP496/Challenge.lean`
- Solution `src/JSP496/R03_Closure.lean`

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

Lake reported 2,889 jobs for the challenge and 4,919 for the solution.
Lake warned about the spelling of the Mathlib URL. The checkout
matched the manifest revision.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

Comparator started at 02:24:06 UTC. The axiom check finished at
02:27:54 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `JSP496.R01_neg` | 02:26:03 | 29,760 | 1,090 | 19,899 |
| `JSP496.R01_strong` | 02:26:33 | 29,755 | 1,092 | 20,068 |
| `JSP496.R02_theta` | 02:26:59 | 29,980 | 1,179 | 20,441 |
| `JSP496.erdos_611_all_targets` | 02:27:26 | 29,989 | 1,182 | 20,846 |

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
