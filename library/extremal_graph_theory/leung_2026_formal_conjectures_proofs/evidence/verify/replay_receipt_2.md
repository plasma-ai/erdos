---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2
title: "Linux replay for Problems 566, 569, 643, 706 and 1199"
desc: |
  Comparator, kernel replay and axiom checks for Problems 566, 569, 643, 706
  and 1199 on 22 December 2026.
created: 2026-12-22T00:48:42Z
updated: 2026-12-22T00:48:42Z
---

# Linux replay for Problems 566, 569, 643, 706 and 1199

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked five targets
from [miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs).

## Inputs

- [566](../assets/erdos_566_formalization.tar.gz), `erdos-566/` at
  `8408bf583121c0af9081233c56d573ab5d8e6ca0`.
- [569](../assets/erdos_569_formalization.tar.gz), `erdos-569/` at
  `7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee`.
- [643](../assets/erdos_996_formalization.tar.gz), `erdos-643-parts-i/` at
  `e9d5fe02a609187db84fd7e2d27c0199b09d4fd0`.
- [706](../assets/erdos_60_formalization.tar.gz), `erdos-706/` at
  `1c0bc1e398939d7f6bb512efbb0c844a60a33041`.
- [1199](../assets/erdos_1199_formalization.tar.gz), `erdos-1199/` at
  `fe89b6601e7a779f9a0a9832644ef2b1dbdcad17`.

Each held archive is the full repository produced by `git archive` and
`gzip -n`. Both `Challenge.lean` and `Solution.lean` in each project
matched the registered hashes.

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

Each check ran in its own offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

All five checks used the toolchain and package cache prepared for
[Problem 60](replay_receipt.md). The fetch built no module from the
submitted project. Each offline VM extracted a fresh copy of its own
archive. The launcher checked the toolchain and compared the package
names, sources and revisions before reusing the cache. The
[reproduction script](../util/replay.sh) selects the same project,
archive, theorem and definitions as the individual run scripts.
Its `fetch` phase prepares each project separately.

Before the build the script compared the source outside the project's
`.lake` directory with the archive, including executable bits. It
checked the modules, target, definition list and allowed axioms against
`comparator.json`. Comparator built the challenge and then the solution.
The challenge uses `sorry` for the statement to be proved. The proof
closure below comes from the solution. After replay the launcher checked
the inputs, challenge, solution, manifest and configuration again.

## Verdicts

Problem 706 also asks Comparator to compare `SimpleGraph.DistancePlaneGraph`.
The other four projects specify no additional definition.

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
| `Erdos566.erdos_566` | 00:35:39 | 00:38:06 | 39,951 | 1,626 | 27,719 |
| `Erdos569.erdos_569` | 00:35:39 | 00:37:05 | 14,233 | 1,817 | 8,224 |
| `Erdos643.erdos_643.parts.i` | 00:35:45 | 00:41:02 | 62,792 | 2,224 | 64,082 |
| `Erdos706.erdos_706` | 00:35:38 | 00:41:59 | 68,987 | 2,878 | 87,474 |
| `Erdos1199.erdos_1199` | 00:35:38 | 00:36:54 | 20,004 | 259 | 7,368 |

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
