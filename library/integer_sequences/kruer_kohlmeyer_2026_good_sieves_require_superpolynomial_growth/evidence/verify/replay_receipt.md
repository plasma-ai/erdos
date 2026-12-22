---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/replay_receipt
title: "Linux replay for Problem 1101, first question"
desc: |
  Comparator, kernel replay and axiom checks for the two growth statements of
  Problem 1101 on 22 December 2026.
created: 2026-12-22T03:22:07Z
updated: 2026-12-22T03:22:07Z
---

# Linux replay for Problem 1101, first question

***

On 22 December 2026 UTC, Plasma AI rebuilt JenW1N's submission for
Problem 1101 and replayed both selected declarations in the Lean kernel.

## Inputs

The [Conjectures.io record](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d)
identifies the [solution file](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution/download).
The check used `Main.lean` retrieved on 20 December 2026, with 13,439
lines and 592,275 bytes. A fresh request on 22 December returned HTTP
522. The file has reserved terms and is not included here.

The task is `fc-v2-parts-i-ce5f715cbdd820595e48bd98-counterexample`.
The catalog revision printed by the site could not be retrieved from
conjectures-tasks. The eight files in the
[task bundle](https://github.com/conjectures-io/conjectures-tasks/tree/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/versions/fc-v2-parts-i-ce5f715cbdd820595e48bd98-counterexample)
at `f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8` reproduced the bundle
digest on the record. The six trusted files matched the manifest.
These checks identify the task. The submission is a separate input.

The [assembler](../util/assemble.py) put the unchanged submission
between the task's header and footer to make `Solution.lean`. The header
opens `Bounty`. The declarations on lines 13417 and 13435 of `Main.lean`
are on lines 13422 and 13440 of the assembled module.

## Comparison and build differences

The project uses only the task modules needed here. The assembler
applied the task repository's audit patch for
`FormalConjectures/ErdosProblems/1101.lean` to
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/7d1a8c9912747679d0093f6d1216420c33ee5ffa)
at `7d1a8c9912747679d0093f6d1216420c33ee5ffa`. It omitted the two
category attributes and replaced the utility package import with
Mathlib and `FormalConjecturesUtil.Answer`. The answer elaborator and
its syntax came from that same revision. `TaskSupport.lean` from
[conjectures-validator](https://github.com/conjectures-io/conjectures-validator/blob/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2/lean/TaskSupport.lean)
at `ed73f229f81fb42ed1c3a4a8682fd73b381f57e2` matched the task's
recorded digest. The [Lake configuration](../assets/comparator/lakefile.toml)
retains the verifier's `always_true` answer mode and serial elaboration
of `Solution`. The full site validator was not run.

The audit patch leaves the sieve definitions intact and asks the first
question as an equivalence. In this mode its left side reduces to
`True`. The counterexample target negates the equivalence. The site's
configuration selects only `Bounty.target`. The
[local configuration](../assets/comparator/comparator.json) also selects
`Bounty.Sieve1101.Finish.superpolynomial`. The independent
[challenge](../assets/comparator/Challenge.lean) states both propositions
explicitly and imports only Mathlib. Its two proof placeholders account
for the two challenge warnings. No placeholder entered either replayed
proof closure.

## Environment

The check used the [task toolchain](../assets/comparator/lean-toolchain),
Lean `4.35.0-rc2` at `11acb17ec6b07a8f9e9173e6845197929540936b`,
and Lake `5.0.0-src+11acb17`. All nine package checkouts matched the
[manifest](../assets/comparator/lake-manifest.json) and the task versions.
The manifest pins Mathlib at `065356127b1dc0016f66b7283ce0ce2c4055aa55`.
Comparator and lean4export were built from the `v4.35.0-rc2` tag.

| Tool | Revision |
| --- | --- |
| Comparator | `32bd61da1d68fbaa310234964e9b820b03a0f82f` |
| lean4export | `6cea97789dc088ea47fcea15692db85685aedac5` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Build and isolation

The check ran in a Modal virtual machine on Linux 7.3.4, x86-64, with
network access disabled at creation. The machine could not resolve
`github.com`. The unprivileged build user ran with `LEAN_NUM_THREADS=4`.
Comparator ran under a user systemd manager with landrun. A separate
test confirmed the Unix socket restriction. On macOS the script uses
an outer sandbox with `fake-landrun.sh`. Only Linux provides landrun
isolation.

The run skipped the network phase of the [script](../util/replay.sh).
It used the saved inputs and a snapshot of the dependency fetch for
Problem 60. That fetch had built no project module. The launcher
compared the toolchains and each package's name, URL, subdirectory and
revision before reusing the cache. It assembled a fresh project with
an empty build directory. It checked the inputs and all 11 project
files before and after the offline check. The script also compared the
project with a fresh assembly at both steps.

Lake reported 16 jobs for Comparator and 6 for lean4export. Comparator
built the challenge first, then the solution, with 8,932 and 8,936
jobs respectively.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The task and local configurations both disable NanoDa. Comparator
started at 03:12:15 UTC. The check finished at 03:18:41 UTC.
Each row gives the replay start in UTC, the number of constants in the
proof and statement closures and the kernel replay time in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Bounty.Sieve1101.Finish.superpolynomial` | 03:16:30 | 58,321 | 1,834 | 44,576 |
| `Bounty.target` | 03:17:33 | 58,327 | 1,843 | 45,395 |

For each target the shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
reported `RESULT: PASS`. Lean replayed the entire proof closure into an
empty kernel environment. No unsafe or partial declaration was skipped.
Both the replay and `#print axioms` gave exactly `propext`,
`Classical.choice` and `Quot.sound`. Both target types matched the
challenge. All constants in each statement closure passed comparison
of types, universe parameters and the values of definitions and opaque
constants. The comparison omits theorem proofs and checks the number
of recursor rules without comparing their bodies.

## Scope

The checks establish the two formal statements in the challenge. The
[review](statement_fidelity/report.md) and [grade](statement_fidelity/grade.md)
address their meaning for positive integer sieves. The target answers
the polynomial question in the negative. The growth theorem gives the
stronger conclusion that every good sequence eventually exceeds each
fixed power of the index. Neither declaration settles the subexponential
question.
