---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/replay_receipt
title: "Linux replay for Problem 774"
desc: |
  Comparator, kernel replay and axiom checks for both statements of Problem
  774 on 22 December 2026.
created: 2026-12-22T03:41:23Z
updated: 2026-12-22T03:41:23Z
---

# Linux replay for Problem 774

***

On 22 December 2026 UTC, Plasma AI rebuilt JenW1N's submission for
Problem 774 and replayed both selected declarations in the Lean kernel.

## Inputs

The [Conjectures.io record](https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738)
identifies the [solution file](https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution/download).
The check used `Main.lean` retrieved on 20 December 2026, with 5,435
lines and 219,866 bytes. A fresh request on 22 December timed out
before receiving any bytes. The file has reserved terms and is absent
from this repository.

The task is `fc-v2-erdos774-erdos-774-5800b4fb66835797923f8daf-formalized`.
The eight files in the
[task bundle](https://github.com/conjectures-io/conjectures-tasks/tree/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/versions/fc-v2-erdos774-erdos-774-5800b4fb66835797923f8daf-formalized)
at `f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8` reproduced the bundle
digest on the record. They also matched the version at
`eab6d807916924af32ff4f15e0433a381a318f5f` in the
[validator lock](https://github.com/conjectures-io/conjectures-validator/blob/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2/pins.lock.json).
The six trusted files matched the manifest. These checks identify the
task. The submission is a separate input.

The [assembler](../util/assemble.py) put the unchanged submission
between the task's header and footer to make `Solution.lean`. The header
opens `Bounty`. The declarations on lines 5424 and 5434 of `Main.lean`
are on lines 5429 and 5439 of the assembled module.

## Comparison and build differences

The validator lock identifies the site's catalog revision
`6adcbe13652f4e7c69ad02a783465ae2a99d5cb3` by its
[formal-conjectures base](https://github.com/google-deepmind/formal-conjectures/tree/7d1a8c9912747679d0093f6d1216420c33ee5ffa)
at `7d1a8c9912747679d0093f6d1216420c33ee5ffa` and the task repository's
[audit patch](https://github.com/conjectures-io/conjectures-tasks/blob/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/tiers/tier-1/formal-conjectures-audit-fixes.patch).
The patch matched the lock and had no changes to the files used here.
The assembler omitted the category attribute in
`FormalConjectures/ErdosProblems/774.lean` and replaced the utility
package import with Mathlib and `FormalConjecturesUtil.Answer`.

The answer elaborator and its syntax came from the same base revision.
`TaskSupport.lean` from
[conjectures-validator](https://github.com/conjectures-io/conjectures-validator/blob/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2/lean/TaskSupport.lean)
at `ed73f229f81fb42ed1c3a4a8682fd73b381f57e2` matched the task's
recorded digest. The [Lake configuration](../assets/comparator/lakefile.toml)
retains the verifier's `always_true` answer mode and serial elaboration
of `Solution`. The full site validator was not run.

The site's formalized task selects `Bounty.target`. It uses the type of
`Erdos774.erdos_774` with `True` on the left of the equivalence.
The [local configuration](../assets/comparator/comparator.json) also
selects `Bounty.Erdos774.erdos774_uniform`. The independent
[challenge](../assets/comparator/Challenge.lean) imports only Mathlib.
It states both propositions and defines the four local predicates of
the uniform result. Its two proof placeholders account for the two
challenge warnings. Neither replayed proof closure used a placeholder.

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
started at 03:35:33 UTC. The check finished at 03:38:48 UTC.
Each row gives the replay start in UTC, the number of constants in the
proof and statement closures and the kernel replay time in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Bounty.Erdos774.erdos774_uniform` | 03:37:28 | 41,127 | 1,087 | 20,116 |
| `Bounty.target` | 03:38:06 | 41,136 | 1,102 | 20,699 |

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

The [review](statement_fidelity/report.md) and [grade](statement_fidelity/grade.md)
cover both statements. The target gives the finite union for every
infinite proportionately dissociated set of natural numbers. The
uniform theorem gives one finite bound on the number of colors for
each positive extraction fraction, valid for all eligible sets, finite
or infinite. Each color class within the set is dissociated. The
target alone leaves the number of pieces free to depend on the set.
