---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt
title: Linux replay for Problems 60, 573, 911 and 996
desc: |
  Comparator, kernel replay and axiom checks for Problems 60, 573, 911 and 996
  on 21 December 2026.
created: 2026-12-21T22:21:57Z
updated: 2026-12-21T22:21:57Z
---

***

On 21 December 2026 UTC, Plasma AI rebuilt and checked the four targets
for Problems 60, 573, 911 and 996. The source is
[miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs).

## Inputs

- [60, 573 and 911](../assets/erdos_60_formalization.tar.gz) at
  `1c0bc1e398939d7f6bb512efbb0c844a60a33041`.
- [996](../assets/erdos_996_formalization.tar.gz) at
  `e9d5fe02a609187db84fd7e2d27c0199b09d4fd0`.

The held archives reproduce the complete source trees. Each was made
with `git archive` and `gzip -n` from the pinned public repository.
The challenge and solution source files matched the registered versions.

For each number `N` the project was `erdos-N/` in its respective tree.
The first three problems share a commit. The scripts
used separate copies of that archive, one per run.

The project uses `Challenge.lean` and `Solution.lean`.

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

The fetch for Problem 60 compared the extracted archive with a fresh
checkout and built no module of the submitted project. The other three
VMs reused its toolchain and package cache from a filesystem snapshot.
Each used a new extraction of its own archive. The launcher compared
the toolchain files and all package names, sources and revisions before
reusing the packages. The [script](../util/replay.sh) combines the four
run scripts by selecting the project, archive, theorem and definitions
from the problem number. Its `fetch` reproduces each run independently.

Before the build the script compared the source outside the project's
`.lake` directory with the archive, including executable bits. It
checked the modules, target, definition list and allowed axioms against
`comparator.json`. Comparator built the challenge and then the solution.
The challenge uses `sorry` for the statement to be proved. The proof
closure below comes from the solution. After replay the launcher checked
the inputs, challenge, solution, manifest and configuration again.

## Verdicts

Problem 911 also asks Comparator to compare `SimpleGraph.sizeRamsey`.
The other projects name no additional definition.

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
| `Erdos60.erdos_60` | 22:13:33 | 22:19:27 | 42,847 | 2,189 | 62,181 |
| `Erdos573.erdos_573` | 22:13:53 | 22:15:18 | 28,515 | 2,570 | 14,917 |
| `Erdos911.erdos_911` | 22:13:53 | 22:18:52 | 42,507 | 1,798 | 54,582 |
| `Erdos996.erdos_996` | 22:14:08 | 22:17:16 | 47,148 | 4,228 | 33,834 |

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
