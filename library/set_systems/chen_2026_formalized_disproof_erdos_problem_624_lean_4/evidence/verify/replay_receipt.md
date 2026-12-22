---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/replay_receipt
title: Linux replay for Problem 624
desc: |
  Comparator, kernel replay and axiom checks for Problem 624
  on 21 December 2026.
created: 2026-12-21T22:18:40Z
updated: 2026-12-21T22:18:40Z
---

***

On 21 December 2026 UTC, Plasma AI rebuilt and checked the target
for Problem 624. The source is
[yingchen066/erdos-624-lean](https://github.com/yingchen066/erdos-624-lean).

## Inputs

- [624](../assets/erdos_624_formalization.tar.gz) at
  `01b50e4fd89b72f59d0fbd5755a04b02a225f564`.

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
The reproduction script discards the output of `lean --print-prefix`.
The run retained it in an unused shell variable. Both require the
command to succeed.

## Build and isolation

The check ran in an offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

The [script](../util/replay.sh) compared the extracted tree with a
fresh archive of the commit. Fetch built no module of the project.
An initial attempt stopped in dependency resolution because bubblewrap
could not mount its temporary filesystem at the absent `/run/user`.
Creating the empty mount point in a fresh VM allowed the same check
to run with the sandbox enabled.

Before the build the script compared the source outside the project's
`.lake` directory with the archive, including executable bits. It
checked the modules, target, definition list and allowed axioms against
`comparator.json`. Comparator built the challenge and then the solution.
The challenge uses `sorry` for the statement to be proved. The proof
closure below comes from the solution. After replay the launcher checked
the inputs, challenge, solution, manifest and configuration again.

## Verdicts

Comparator reported the following for each solution.

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The times run from the Comparator invocation to the end of the axiom
check, in UTC. Counts are numbers of constants. Milliseconds measure
the kernel replay alone.

| Target | Start | End | Proof | Statement | ms |
| --- | --- | --- | ---: | ---: | ---: |
| `Erdos624Challenge.erdos_624` | 22:13:32 | 22:14:42 | 29,967 | 1,855 | 11,553 |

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
