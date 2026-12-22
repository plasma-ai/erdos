---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/replay_receipt
title: "Linux replay for Problem 81"
desc: |
  Comparator, kernel replay and axiom checks for Problem 81 on 22 December
  2026.
created: 2026-12-22T03:16:34Z
updated: 2026-12-22T03:16:34Z
---

# Linux replay for Problem 81

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 81.

## Inputs

The [archive](../assets/erdos_81_formalization.tar.gz) holds
[jtraverso/erdos81-chordal-quantitative-stability](https://github.com/jtraverso/erdos81-chordal-quantitative-stability)
at `39104cffdbc26ee96eeb9091d9f75bfecf6d540e`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-11-01-000021-v2`.

- Challenge `PaperIVChallenge.lean`
- Solution `PaperIVSolution.lean`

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
| asymptotic_triangle_packing | `760e503972aad8ca9da7904ce72e5cce405f5991` |
| chordal_classes | `ed65dcdc7339767d3e8e412420abbf54eae65ddb` |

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

Lake reported 8,960 jobs for the challenge and 9,516 for the solution.
The two tool builds reported 16 and 6 jobs.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The configuration also requested NanoDa. Comparator reported
`nanoda kernel accepts the solution`.

Comparator started at 02:53:23 UTC. The axiom check finished at
03:16:28 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `ErdosPaperIV.theorem_A` | 03:02:13 | 42,823 | 877 | 29,051 |
| `ErdosPaperIV.theorem_B` | 03:02:58 | 43,100 | 877 | 29,555 |
| `ErdosPaperIV.quadratic_constant_isLeast` | 03:03:43 | 43,107 | 1,032 | 29,605 |
| `ErdosPaperIV.theorem_3_1` | 03:04:28 | 36,057 | 1,259 | 20,860 |
| `ErdosPaperIV.theorem_6_1` | 03:05:04 | 42,825 | 1,120 | 29,927 |
| `ErdosPaperIV.corollary_6_1a` | 03:05:49 | 43,005 | 1,122 | 28,969 |
| `ErdosPaperIV.identity_6_7b` | 03:06:33 | 8,908 | 1,052 | 2,261 |
| `ErdosPaperIV.corollary_6_2` | 03:06:49 | 43,058 | 906 | 29,718 |
| `ErdosPaperIV.theorem_C` | 03:07:34 | 45,323 | 881 | 34,908 |
| `ErdosPaperIV.theorem_C_prime` | 03:08:25 | 45,909 | 1,597 | 37,288 |
| `ErdosPaperIV.corollary_6_3` | 03:09:18 | 45,800 | 1,837 | 37,499 |
| `ErdosPaperIV.corollary_6_3_equality` | 03:10:11 | 46,084 | 1,038 | 38,794 |
| `ErdosPaperIV.proposition_6_3a` | 03:11:05 | 14,803 | 1,910 | 6,202 |
| `ErdosPaperIV.proposition_6_3a_deficit_one` | 03:11:24 | 10,961 | 1,051 | 4,510 |
| `ErdosPaperIV.proposition_6_4` | 03:11:42 | 15,554 | 1,253 | 5,662 |
| `ErdosPaperIV.proposition_6_4_integral` | 03:12:01 | 36,333 | 1,027 | 21,482 |
| `ErdosPaperIV.theorem_6_5_partition_bound` | 03:12:37 | 44,044 | 1,710 | 31,219 |
| `ErdosPaperIV.theorem_6_5_stability` | 03:13:23 | 44,290 | 1,758 | 31,494 |
| `ErdosPaperIV.corollary_6_6` | 03:14:10 | 49,563 | 914 | 42,235 |
| `ErdosPaperIV.corollary_6_6_sMax` | 03:15:07 | 49,569 | 918 | 42,638 |
| `ErdosPaperIV.chordal_gap_linear_cliqueFree` | 03:16:05 | 14,583 | 897 | 5,397 |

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
