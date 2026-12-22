---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/replay_receipt
title: "Linux replay for Problem 517"
desc: |
  Comparator, kernel replay and axiom checks for Jordan's Fabry gap statement
  on 22 December 2026.
created: 2026-12-22T03:41:23Z
updated: 2026-12-22T03:41:23Z
---

# Linux replay for Problem 517

***

On 22 December 2026 UTC, Plasma AI rebuilt Jordan's submission for
Problem 517 and replayed the selected declaration in the Lean kernel.

## Inputs

The [Conjectures.io record](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c)
identifies the [solution file](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c/solution/download).
The check used `Main.lean` retrieved on 20 December 2026, with 9,043
lines and 464,600 bytes. A fresh request on 22 December timed out
before receiving any bytes. The file has reserved terms and is absent
from this repository.

The task is `fc-v2-erdos517-erdos-517-5b7e704464aa1fe19e91041d-formalized`.
The eight files in the
[task bundle](https://github.com/conjectures-io/conjectures-tasks/tree/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/versions/fc-v2-erdos517-erdos-517-5b7e704464aa1fe19e91041d-formalized)
at `f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8` reproduced the bundle
digest on the record. They also matched the version at
`eab6d807916924af32ff4f15e0433a381a318f5f` in the
[validator lock](https://github.com/conjectures-io/conjectures-validator/blob/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2/pins.lock.json).
The six trusted files matched the manifest. These checks identify the
task. The submission is a separate input.

The [assembler](../util/assemble.py) put the unchanged submission
between the task's header and footer to make `Solution.lean`. The header
opens `Bounty`. The declaration on line 9040 of `Main.lean` is on line
9045 of the assembled module. The submission kept its original line
endings.

## Comparison and build differences

The validator lock identifies the site's catalog revision
`6adcbe13652f4e7c69ad02a783465ae2a99d5cb3` by its
[formal-conjectures base](https://github.com/google-deepmind/formal-conjectures/tree/7d1a8c9912747679d0093f6d1216420c33ee5ffa)
at `7d1a8c9912747679d0093f6d1216420c33ee5ffa` and the task repository's
[audit patch](https://github.com/conjectures-io/conjectures-tasks/blob/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/tiers/tier-1/formal-conjectures-audit-fixes.patch).
The patch matched the lock and had no changes to the files used here.
The assembler omitted two category attributes in
`FormalConjectures/ErdosProblems/517.lean` and replaced the utility
package import with Mathlib, `FormalConjecturesUtil.Answer` and
`FormalConjecturesForMathlib.Analysis.HasGaps`. In the gap module
it used Mathlib directly and kept the Fabry and Fejér definitions.
It omitted the unused theorem deriving Fabry gaps from Fejér gaps.
The separate Fejér question is outside the comparison.

The answer elaborator and its syntax came from the same base revision.
`TaskSupport.lean` from
[conjectures-validator](https://github.com/conjectures-io/conjectures-validator/blob/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2/lean/TaskSupport.lean)
at `ed73f229f81fb42ed1c3a4a8682fd73b381f57e2` matched the task's
recorded digest. The [Lake configuration](../assets/comparator/lakefile.toml)
retains the verifier's `always_true` answer mode and serial elaboration
of `Solution`. The full site validator was not run.

The site's formalized task selects `Bounty.target`. It uses the type of
`Erdos517.erdos_517` with `True` on the left of the equivalence.
The [local configuration](../assets/comparator/comparator.json) selects
the same target. The independent
[challenge](../assets/comparator/Challenge.lean) imports only Mathlib.
It gives the Fabry predicate and the explicit affirmative statement.
The challenge warning concerns its proof placeholder. The replayed
proof closure used no placeholder.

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
an empty build directory. It checked the inputs and all 12 project
files before and after the offline check. The script also compared the
project with a fresh assembly at both steps.

Lake reported 16 jobs for Comparator and 6 for lean4export. Comparator
built the challenge first, then the solution, with 8,932 and 8,937
jobs respectively.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The task and local configurations both disable NanoDa. Comparator
started at 03:35:30 UTC. The check finished at 03:39:22 UTC.
The row gives the replay start in UTC, the number of constants in the
proof and statement closures and the kernel replay time in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Bounty.target` | 03:38:23 | 63,223 | 2,416 | 45,318 |

The shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
reported `RESULT: PASS`. Lean replayed the entire proof closure into an
empty kernel environment. No unsafe or partial declaration was skipped.
Both the replay and `#print axioms` gave exactly `propext`,
`Classical.choice` and `Quot.sound`. The target type matched the
challenge. All constants in the statement closure passed comparison
of types, universe parameters and the values of definitions and opaque
constants. The comparison omits theorem proofs and checks the number
of recursor rules without comparing their bodies.

## Scope

The [review](statement_fidelity/report.md) and [grade](statement_fidelity/grade.md)
cover the affirmative answer when the powers enumerate the nonzero
Taylor coefficients in increasing order. Under the stated Fabry gap
condition and convergence throughout the complex plane, every complex
value has infinitely many distinct preimages. The result imposes no
finite-order or reciprocal summability condition. The review gives a
counterexample if arbitrary repeated powers may cancel.
