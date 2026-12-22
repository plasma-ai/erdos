---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/replay_receipt
title: "Linux replay for Problem 936"
desc: |
  Comparator, kernel replay and axiom checks for Problem 936 on 22 December
  2026.
created: 2026-12-22T02:39:24Z
updated: 2026-12-22T02:39:24Z
---

# Linux replay for Problem 936

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 936.

## Inputs

The [archive](../assets/erdos_936_formalization.tar.gz) holds
[max-otc/crx-erdos-936](https://github.com/max-otc/crx-erdos-936)
at `bc8f84e5f5aa38826af2c1759cad6a37704e4c2f`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-12-15-000038-v1`.

- Challenge `Challenge.lean`
- Solution `Solution.lean`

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

The script compared the source outside the project's `.lake` directory
with the archive, including executable bits. The modules, targets,
definitions and permitted axioms matched `comparator.json`.
Comparator built the challenge and solution. The challenge contains
placeholders for the requested proofs. Only the solution supplies the
proofs checked here. The launcher rechecked the sources, manifest
and configuration after replay.

Lake reported 8,932 jobs for the challenge and 9,440 for the solution.
The two tool builds reported 16 and 6 jobs.
Lake warned about the spelling of the Mathlib URL. The checkout
matched the manifest revision.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

Comparator started at 02:24:18 UTC. The axiom check finished at
02:39:16 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos936.erdos_936.variants.two_pow_add_one` | 02:29:43 | 100,674 | 492 | 123,205 |
| `Erdos936.erdos_936.variants.two_pow_sub_one` | 02:32:05 | 100,675 | 492 | 122,728 |
| `Erdos936.erdos_936.variants.factorial_add_one` | 02:34:27 | 100,752 | 495 | 123,107 |
| `Erdos936.erdos_936.variants.factorial_sub_one` | 02:36:49 | 100,753 | 495 | 122,907 |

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
