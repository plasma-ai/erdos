---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt
title: "Replay receipt: Hartley's Lean tree for factorials near squares"
desc: |
  Pinned build, Comparator check with Lean's kernel and NanoDa,
  empty-environment kernel replay and axiom check of the 18 theorems of the
  tree's Challenge.lean on 2026-12-20, with the first start of that day and
  why it stopped.
created: 2026-12-20T03:05:32Z
updated: 2026-12-20T07:10:09Z
---

***

**Examination date:** 2026-12-20 UTC. **Subject:** the external repository
[jon-hartley/brocard-ramanujan-erdos393](https://github.com/jon-hartley/brocard-ramanujan-erdos393)
at commit `d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`: the 18 theorems that its
`palomar/Challenge.lean` states, each with the complete dependency closure of
the proof that `palomar/Solution.lean` gives it. This receipt records mechanical
checks. It does not say what the 18 statements mean; the statement reviews filed
beside it do, for 13 of them.

## Source and environment

The run was [the reproduction script](../util/replay.sh), in a fresh scratch
folder. Its `fetch` phase, which began at 01:05:43 UTC, extracted the held
`../assets/erdos_393_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository. Its line:

```
the extracted tree matches git archive d2b5a0b45561d0caf55f986a0fe3ad4dd3765498
```

The Lean project is the tree's folder `palomar/`. Its `lean-toolchain` is
`leanprover/lean4:v4.35.0-rc2`, and the running compiler reported
`4.35.0-rc2 (11acb17ec6b07a8f9e9173e6845197929540936b)`. Its `lakefile.toml`
is declarative: one requirement, Mathlib, and four libraries. Lake fetched the
nine packages at the revisions of `lake-manifest.json`, and Mathlib's cache
tool unpacked 8,723 prebuilt files, none downloaded anew.
On the same day, after the fetch, each pinned revision was checked against the
repository the manifest names, through GitHub's API: each is a commit on that
repository's default branch, and the revision of lean4-cli is also what its
tag `v4.35.0-rc2` points to.

| Package | Revision | Found as |
| --- | --- | --- |
| mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` | on `master` of `leanprover-community/mathlib4` |
| plausible | `e50948299c4dc4a4c21b1c34b6a6a4fddc19f912` | on `main` of `leanprover-community/plausible` |
| LeanSearchClient | `95e037bfdc31d3916ac615446847fb01960e2719` | on `main` of `leanprover-community/LeanSearchClient` |
| importGraph | `10930f8138f0462dbd744a91fc03a16fae0e046f` | on `main` of `leanprover-community/import-graph` |
| proofwidgets | `4c70ac059693669e5756e32a7a94b57ee1e99dc5` | on `main` of `leanprover-community/ProofWidgets4` |
| aesop | `75d936c7af167cc93fac0d31237682fc2204591d` | on `master` of `leanprover-community/aesop` |
| Qq | `786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334` | on `master` of `leanprover-community/quote4` |
| batteries | `ed9b316aabe389fec1ef43c3326ab48c7e59be42` | on `main` of `leanprover-community/batteries` |
| Cli | `2842b9871b04862f944c032e34052cb9448ccb71` | the tag `v4.35.0-rc2` of `leanprover/lean4-cli` |

The `fetch` phase built Mathlib's cache tool and nothing of the tree; its line:

```
the fetch phase built no module of the tree
```

Comparator, the exporter and NanoDa were not fetched or built. In this the
run departs from the corpus's route for a separate Lean formalization, which
fetches Comparator and lean4export at the toolchain's tag and builds them.
The run used the toolchain's own command `lake comparator`. The first start,
below, shows that `PATH` held no `nanoda_bin` before the toolchain's folder
was added to it. The log does not name the exporter binary that Comparator
invoked. The versions were read from the installed toolchain on the same
day, outside the run: its Lake reports `5.0.0-src+11acb17`, its `leanexport`
reports lean4export `3.1.0` at the compiler's commit, and its `nanoda_bin`
prints no version.

The `check` phase ran offline on macOS under the retained
[build sandbox](../util/build.sb). The script sets no thread count and no
scheduling priority. The sandbox denies the network and every write outside
the scratch folder, where the script also points `TMPDIR`, apart from the
devices `/dev/null`, `/dev/zero`, `/dev/tty` and `/dev/fd`. During the run, a
probe under the same profile wrote inside the scratch folder and was refused
a write outside it ("Operation not permitted"), and its `curl` could not
resolve a host name. No step failed for want of a write. Comparator's own
sandbox runs only on Linux. Here the script passed
`--inadvisably-no-sandbox`, so no stand-in for that sandbox ran either, and
Comparator's own line says so:

```
WARNING: Sandbox disabled, this run is not trustworthy.
```

This receipt therefore claims no isolation of the checkers from the code they
checked. The tree's modules were elaborated, exported and checked under the
one profile, each step with the same right to write inside the scratch
folder. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
records a text search of the held files for commands that run a program
during elaboration. It found no `#eval`, `run_cmd` or `initialize` command
and no use of `IO` in the tree, and six vendored files that declare tactics
of their own, each identical to the file of OpenAI's release it was taken
from. Those tactics are code of the tree that runs while its modules are
elaborated. A text search is not a check.

## The challenge

The challenge, the solution and the configuration are the tree's own:
`palomar/Challenge.lean`, `palomar/Solution.lean` and
`palomar/comparator.json`. The script adds no file to the tree and edits
none. Before Comparator, each start of the `check` phase compared every file
of the extracted source with the archive, and the configuration with the
targets, definitions and axioms named below, and found no difference. It
made no such comparison after the build.
`Challenge.lean` imports Mathlib alone, defines `SpreadProduct`, `IsWindow`
and `f393` in the namespace `BrocardErdos`, and states the 18 theorems, each
with `sorry` for its proof.

## Executed checks

Comparator ran as
`lake comparator --config comparator.json --inadvisably-no-sandbox`. The
configuration names the 18 targets of the table below and the definitions
`BrocardErdos.SpreadProduct`, `BrocardErdos.IsWindow` and
`BrocardErdos.f393`; it permits `propext`, `Quot.sound` and
`Classical.choice` alone; and it sets `enable_nanoda`, so Comparator checked
with NanoDa and with Lean's own kernel. It built `Challenge` (8,932 jobs; its
18 warnings are the challenge's own `declaration uses sorry`, one for each
target), exported it, built `Solution` (9,934 jobs), exported it and checked
it. Beside the modules `Challenge` and `Solution`, the build compiled from
source 1,002 modules of the tree's libraries `OAI` (806, the vendored files)
and `BrocardErdos` (196), without an error. Three Lean files of the tree lie
outside the imports of `Solution.lean` and were not compiled: `OAI.lean`,
`BrocardErdos/Mertens.lean` and `BrocardErdos/PaperLemmas.lean`. Beside the
challenge's 18, the build printed 81 warnings, all on modules of
`BrocardErdos`: 65 on deprecated names and tactics (eight of them on the
tactic `push_neg`), six that suggest another tactic (`Try this`), four on
tactics that do nothing, two on tactics that are never executed, two on
unused simp arguments and two on a needless `<;>`. None reports `sorry`.
Comparator's lines, without the line that lists the exported constants:

```
Build completed successfully (9934 jobs).
Running nanoda kernel on solution
nanoda kernel accepts the solution
Running Lean default kernel on solution
Lean default kernel accepts the solution
Your solution is okay!
```

The corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run in the extracted tree, once for each target:

```sh
lake env lean --run PATH_TO_REPLAY Solution Challenge TARGET
```

It imports the solution, collects the target's transitive dependency closure,
replays it into an empty Lean environment, and compares the target's type and
the definitions its statement reaches with the challenge. Each of the 18 runs
imported `Solution` with 816,153 constants, found no unsafe or partial constant
in the closure and exactly the axioms `propext`, `Classical.choice` and
`Quot.sound`, and ended `RESULT: PASS`. Four closures hold from 5,578 to 9,060
constants and the other 14 from 119,054 to 119,797. The shortest replay took 681
ms and the longest 949,869 ms. The lines of the first and of the last run, and
the axiom check that followed:

```
== 2026-12-20T01:58:57Z kernel replay of BrocardErdos.brocard_ramanujan
lean_version: 4.35.0-rc2 (11acb17ec6b07a8f9e9173e6845197929540936b)
imported Solution with 816153 constants in 20077 ms
closure of BrocardErdos.brocard_ramanujan: 119568 constants [(inductive, 1852), (opaque, 56), (axiom, 3), (ctor, 2012), (def, 21988), (theorem, 93309), (rec, 344), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 266125 ms
challenge BrocardErdos.brocard_ramanujan type == solution BrocardErdos.brocard_ramanujan type: true
statement closure: 275 constants, identical in challenge and solution: true #[]
RESULT: PASS
```

```
== 2026-12-20T03:02:54Z kernel replay of BrocardErdos.large_prime_factorial_sub_one
lean_version: 4.35.0-rc2 (11acb17ec6b07a8f9e9173e6845197929540936b)
imported Solution with 816153 constants in 2942 ms
closure of BrocardErdos.large_prime_factorial_sub_one: 119114 constants [(inductive, 1847), (opaque, 56), (axiom, 3), (ctor, 2007), (def, 21926), (theorem, 92927), (rec, 344), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 91462 ms
challenge BrocardErdos.large_prime_factorial_sub_one type == solution BrocardErdos.large_prime_factorial_sub_one type: true
statement closure: 1741 constants, identical in challenge and solution: true #[]
RESULT: PASS
== axioms
'BrocardErdos.brocard_ramanujan' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.factorial_eq_two_consecutive' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.factorial_eq_three_consecutive' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.spread_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.spread_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.spread_eventually_false' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.f393_div_tendsto_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.f393_le_of_dvd' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.f393_gap_unbounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.f393_gap_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.two_adic_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.pow2_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.factorial_mul_factorial_near' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.factorial_mul_factorial_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.dabrowski_log' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.dabrowski_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.large_prime_factorial_add_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'BrocardErdos.large_prime_factorial_sub_one' depends on axioms: [propext, Classical.choice, Quot.sound]
== 2026-12-20T03:04:50Z done
```

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `BrocardErdos.brocard_ramanujan` | 119,568 | 275 | Pass |
| `BrocardErdos.factorial_eq_two_consecutive` | 119,436 | 68 | Pass |
| `BrocardErdos.factorial_eq_three_consecutive` | 119,122 | 68 | Pass |
| `BrocardErdos.spread_one` | 119,438 | 518 | Pass |
| `BrocardErdos.spread_two` | 119,797 | 518 | Pass |
| `BrocardErdos.spread_eventually_false` | 119,054 | 519 | Pass |
| `BrocardErdos.f393_div_tendsto_one` | 119,270 | 1,497 | Pass |
| `BrocardErdos.f393_le_of_dvd` | 5,578 | 382 | Pass |
| `BrocardErdos.f393_gap_unbounded` | 5,584 | 382 | Pass |
| `BrocardErdos.f393_gap_upper` | 119,300 | 1,769 | Pass |
| `BrocardErdos.two_adic_window` | 9,060 | 436 | Pass |
| `BrocardErdos.pow2_window` | 7,390 | 346 | Pass |
| `BrocardErdos.factorial_mul_factorial_near` | 119,787 | 55 | Pass |
| `BrocardErdos.factorial_mul_factorial_finite` | 119,327 | 269 | Pass |
| `BrocardErdos.dabrowski_log` | 119,118 | 1,728 | Pass |
| `BrocardErdos.dabrowski_le` | 119,119 | 274 | Pass |
| `BrocardErdos.large_prime_factorial_add_one` | 119,110 | 1,741 | Pass |
| `BrocardErdos.large_prime_factorial_sub_one` | 119,114 | 1,741 | Pass |

## The two starts

The script was started twice on 2026-12-20, in the same scratch folder.

1. **01:05:43 UTC, both phases.** The `fetch` phase ran as recorded above.
   The `check` phase reached Comparator at 01:06:46 UTC, and Comparator
   stopped before building anything:
   ``error: `nanoda` kernel `nanoda_bin` was not found``. With
   `enable_nanoda` set, Comparator runs the bare command `nanoda_bin`. The
   toolchain keeps that program in its own `bin` folder, which elan does not
   put on `PATH`. The script was changed to run Comparator with that folder,
   as `lean --print-prefix` gives it, added to the end of `PATH`. Nothing of
   the tree, its challenge, its solution or its configuration changed, and no
   other command of the script changed.
2. **To 03:04:50 UTC, the `check` phase alone.** Everything under
   "Executed checks" is from this start. It began from the tree as the first
   start had extracted and fetched it, with no module of the tree built, and
   it ended at the script's last line, which the script prints only when
   every step before it has succeeded. It reached Comparator at 01:10:31
   UTC; Comparator ran until 01:58:57 UTC and the 18 replays from then on.

The retained script differs from the script as the second start ran it. It
fetches Comparator and lean4export at the toolchain's tag, builds them and
runs that Comparator under landrun or its stand-in, where the second start
ran the command given under "Executed checks". No run of those steps is
recorded here. Its other commands are those of the second start. Comment
lines were also edited after the shell had parsed the whole script, during
the replays and after the run.

## Scope

The checks were made on macOS without Comparator's own sandbox, and nothing
separated the checkers from the tree's code, as recorded above. On the condition
that no code of the tree, run during its build with the right to write in the
scratch folder, altered what the checkers read there, these checks establish
that Lean's kernel and NanoDa accept the proof terms of the 18 theorems, that
the type of each is the type `Challenge.lean` writes, that every constant those
statements reach is identical in the challenge and the solution, and that each
proof uses `propext`, `Classical.choice` and `Quot.sound` alone. They do not
establish that the statements say what the paper's theorems, the card's result
pages or the problems say: that is the question of the graded statement reviews
filed beside this receipt, for the 13 targets they cover. The card's result
pages name 13 of the 18 targets and say, for their results, where a Lean
statement is narrower than the printed one and which parts have no Lean
statement. The other five, `pow2_window`, `dabrowski_log`, `dabrowski_le`,
`large_prime_factorial_add_one` and `large_prime_factorial_sub_one`, are on no
result page, and no page of the card reads their statements against the paper.
The checks give no numerical tier and are no review of the paper. No target
record is filed for a declaration of the vendored OpenAI files, so nothing here
accepts that development by itself. The earlier version of the proofs, the
folder `lean/` that the repository held until its commit of 18 December 2026
(17:18 UTC), was not built.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, the kernel replays and the axiom check. It
runs Comparator from the tools it fetches and builds, not as this run did.
