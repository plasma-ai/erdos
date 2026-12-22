---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_3
title: "Linux replay of Erdos620.erdos_620"
desc: |
  Comparator, kernel replay and axiom checks for Problem 620 against the
  corpus statement.
created: 2026-12-22T01:08:32Z
updated: 2026-12-22T01:08:32Z
---

# Linux replay of Erdos620.erdos_620

***

On 22 December 2026 UTC, Plasma AI checked `Erdos620.erdos_620` in
[miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs)
at `685fd7877cffea5a0bbdba88015276fabf0b84c0`.

## Inputs

The [held archive](../assets/erdos_620_formalization.tar.gz) contains
the full project at this commit. The solution is unchanged. The
[corpus statement](../assets/comparator/Challenge.lean) imports only
Mathlib modules. The [configuration](../assets/comparator/comparator.json)
selects this target against that statement.

The registered `erdos-620/Challenge.lean` leaves
`Erdos620.erdos_620.answer` undefined. With that file, Comparator
accepted the solution and the kernel replayed the proof, but one of
1,242 statement constants differed. The comparison failed on the
answer definition. In the run below the corpus statement sets the
answer to `fun n => Real.sqrt ((n : ℝ) * Real.log n)`. The declaration
in `erdos-620/Solution.lean` is checked against that specific rate.

Lean `4.35.0-rc2` at
`11acb17ec6b07a8f9e9173e6845197929540936b` and Lake `5.0.0-src+11acb17`
used the following revisions. All nine checkouts matched the manifest
of each project checked.

| Package | Revision |
| --- | --- |
| mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` |
| plausible | `e50948299c4dc4a4c21b1c34b6a6a4fddc19f912` |
| LeanSearchClient | `95e037bfdc31d3916ac615446847fb01960e2719` |
| importGraph | `10930f8138f0462dbd744a91fc03a16fae0e046f` |
| proofwidgets | `4c70ac059693669e5756e32a7a94b57ee1e99dc5` |
| aesop | `75d936c7af167cc93fac0d31237682fc2204591d` |
| Qq | `786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334` |
| batteries | `ed9b316aabe389fec1ef43c3326ab48c7e59be42` |
| Cli | `2842b9871b04862f944c032e34052cb9448ccb71` |

Comparator and lean4export were built from the toolchain tag
`v4.35.0-rc2`. Comparator used landrun under a user systemd manager.
A separate test confirmed the restriction on Unix sockets.

| Tool | Revision |
| --- | --- |
| Comparator | `32bd61da1d68fbaa310234964e9b820b03a0f82f` |
| lean4export | `6cea97789dc088ea47fcea15692db85685aedac5` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Build and isolation

The check ran in an offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

The [script](../util/replay_3.sh) can fetch all inputs independently.
This run reused the package cache from the fetch for Problem 60.
The launcher compared the toolchain and all package names, sources
and revisions before moving the cache into the fresh extraction.
The script checked the source against the archive, then installed the
corpus statement and configuration in the scratch project. Comparator
built the challenge and the solution before the separate kernel replay.
The hashes of the comparison inputs and the solution matched before
and after the check. The original files were restored and checked
against the archive.

Lake reported 8,932 jobs for the challenge and 8,945 for the solution.
The tool builds used 16 jobs for Comparator and 6 for lean4export.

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
| `Erdos620.erdos_620` | 01:04:02 | 01:06:33 | 22,356 | 1,888 | 12,501 |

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
The [graded statement review](statement_fidelity_3/_index.md) addresses
their relation to the question and the limits of the conclusions.
