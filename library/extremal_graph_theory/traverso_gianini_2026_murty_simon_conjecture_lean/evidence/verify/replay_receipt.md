---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 742"
desc: |
  Comparator, kernel replay and axiom checks for Problem 742 on 22 December
  2026.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Linux replay for Problem 742

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 742.

## Inputs

The [archive](../assets/erdos_742_formalization.tar.gz) holds
[jtraverso/murty-simon-conjecture](https://github.com/jtraverso/murty-simon-conjecture)
at `adadd2fbd0ba9e9c71faadd105f357f7b12a814f`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-11-01-000011-v1`.

- Challenge `Challenge.lean`
- Solution `Solution.lean`

Lean `4.35.0-rc3` at
`470d5ce1400764999581fd26d5d72b00d990b0f4` and Lake `5.0.0-src+470d5ce`
used the following revisions. All checkouts matched the manifest.

| Package | Revision |
| --- | --- |
| mathlib | `c55e6e786f49471c72fbddbec5415808896aec1e` |
| plausible | `fb13df72ecefd8ddbf9291021d7f33a8673eb57b` |
| LeanSearchClient | `29ff470276c725ae01505d55b17148c18fc7dfd3` |
| importGraph | `7e81a29bda33a6b257bd37557a6aa6aebe175d96` |
| proofwidgets | `c643bbb3c24f8a25f9c14e3a6b1ceb13d01f3de1` |
| aesop | `a90fbf7b02ff06a0deebf74088dff9e5fe02c9ea` |
| Qq | `37b0ba0b26109cf9f9c541f0f9557e50cfa1a3b9` |
| batteries | `3b7c8101932390d60e92a3f3d917901d5b5a773b` |
| Cli | `843844fa601dd56767b1eb22b7ada5b64d5e567a` |

Comparator and lean4export were built from the toolchain tag
`v4.35.0-rc3`. Comparator used landrun under a user systemd manager.
A separate test confirmed the restriction on Unix sockets.

| Tool | Revision |
| --- | --- |
| Comparator | `fd5d5bcf14177b187f66d4502071268d877887c3` |
| lean4export | `66f1fb4bc256072069767fce52d39480e4524869` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Build and isolation

The check ran in an offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

The [script](../util/replay.sh) compared the extracted tree against
a fresh archive of the commit. The fetch built no project modules.
The check started from a snapshot of that fetch.

The script compared the source outside the project's `.lake` directory
with the archive, including executable bits. The modules, targets,
definitions and permitted axioms matched `comparator.json`.
Comparator built the challenge and solution. The challenge contains
placeholders for the requested proofs. Only the solution supplies the
proofs checked here. The launcher rechecked the sources, manifest
and configuration after replay.

Lake reported 8,960 jobs for the challenge and 8,966 for the solution.
The two tool builds reported 16 and 6 jobs.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The configuration also requested NanoDa. Comparator reported
`nanoda kernel accepts the solution`.

Comparator started at 02:53:15 UTC. The axiom check finished at
02:55:05 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `MurtySimonConjecture.murty_simon` | 02:54:08 | 11,441 | 1,143 | 2,793 |
| `MurtySimonConjecture.murty_simon_equality` | 02:54:20 | 12,750 | 1,157 | 3,330 |
| `MurtySimonConjecture.murty_simon_sharp` | 02:54:31 | 9,433 | 1,444 | 2,087 |
| `MurtySimonConjecture.lemma_1_2` | 02:54:42 | 10,222 | 1,170 | 2,287 |
| `MurtySimonConjecture.lemma_1_3` | 02:54:52 | 10,699 | 1,175 | 2,484 |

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
