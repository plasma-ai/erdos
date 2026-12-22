---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/replay_receipt
title: "Linux replay for Problem 617"
desc: |
  Comparator, kernel replay and axiom checks for Problem 617 on 22 December
  2026.
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T05:39:21Z
---

# Linux replay for Problem 617

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the selected
target for Problem 617.

## Inputs

The [archive](../assets/erdos_617_formalization.tar.gz) holds
[H0W4RD-dev/erdos-617-proof](https://github.com/H0W4RD-dev/erdos-617-proof)
at `609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf`.
The proof is `Erdos617.erdos_617` in `Lean/Erdos617.lean`.
The upstream check imports the solution. The separate
[challenge](../assets/comparator/Challenge.lean) imports only Mathlib
and copies the header at lines 30–34. The [configuration](../assets/comparator/comparator.json)
selects that declaration.

Lean `4.35.0-rc2` at
`11acb17ec6b07a8f9e9173e6845197929540936b` and Lake `5.0.0-src+11acb17`
used the following revisions. All checkouts matched the manifest.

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

The [script](../util/replay.sh) can fetch all inputs independently.
The check used a fresh extraction and a snapshot of the dependency
fetch for Problem 60. No project module was built in that fetch.
The launcher compared the toolchain and the names, sources and
revisions of all packages before using the cache.

The [validator](../util/validate.py) compared the extracted Lean tree
with the archive outside `.lake`, including executable bits. In the
scratch project it added the two comparison files and a Lake target
for the challenge. It compared the result again after the check.
The challenge has a placeholder for the proof. The solution is
unchanged. The launcher rechecked the source, manifest and
comparison files after replay.

Lake reported 8,932 jobs for the challenge and 8,952 for the solution.
The two tool builds reported 16 and 6 jobs.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The configuration also requested NanoDa. Comparator reported
`nanoda kernel accepts the solution`.

Comparator started at 03:07:05 UTC. The axiom check finished at
05:38:31 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos617.erdos_617` | 05:02:43 | 78,186 | 338 | 2,126,296 |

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
