---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt
title: Linux replay for Problem 1110
desc: |
  Comparator, kernel replay and axiom checks for Problem 1110
  on 22 December 2026.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T01:01:36Z
---

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the target
for Problem 1110. The source is
[ben-cresswell4-crypto/erdos-1110](https://github.com/ben-cresswell4-crypto/erdos-1110).

## Inputs

- [1110](../assets/erdos_1110_formalization.tar.gz) at
  `25c1ef556d896db530e0aec65791ab985abbfff1`.

The held archive contains the complete source tree. It was made
with `git archive` and `gzip -n` from the pinned public repository.
The challenge and solution source files matched the registered versions.

The project uses `Challenge.lean` and `Solution.lean`.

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

The [script](../util/replay.sh) can fetch all inputs independently.
This check used a fresh extraction and a filesystem snapshot of the
fetch for Problem 624. The launcher compared the toolchain file and
all package names, sources and revisions before moving the package
cache to the new extraction. The Mathlib remote spelling follows the
project's manifest at the same revision. No module of the project
had been built.

Before the build the script compared the source outside the project's
`.lake` directory with the archive, including executable bits. It
checked the modules, target, definition list and allowed axioms against
`comparator.json`. Comparator built the challenge and then the solution.
The challenge uses `sorry` for the statement to be proved. The proof
closure below comes from the solution. After replay the launcher checked
the inputs, challenge, solution, manifest and configuration again.

The first attempt could not locate `nanoda_bin`. The replay script
adds the pinned Lean toolchain's `bin` directory to `PATH`. The fresh
run kept the registered configuration and enabled NanoDa.

Lake reported 3,252 jobs for the challenge and 6,972 for the solution.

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
| `ErdosLewin.densities` | 00:53:11 | 00:58:37 | 41,826 | 1,511 | 75,117 |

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
