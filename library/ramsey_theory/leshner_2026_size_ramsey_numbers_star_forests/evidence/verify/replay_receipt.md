---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/replay_receipt
title: "Replay receipt: Leshner's Problem 561 formalization"
desc: |
  Successful pinned build, Comparator check, empty-environment kernel replay
  and axiom check of Erdos561.erdos_561 on 2026-12-04, with the two earlier
  attempts of that day and why each stopped.
created: 2026-12-04T04:30:00Z
updated: 2026-12-04T04:30:00Z
---

***

**Examination date:** 2026-12-04 UTC. **Subject:** the external repository
[rleshner/erdos-561](https://github.com/rleshner/erdos-561) at commit
`e295aeb88d59b15a0eeb2036712ea7d074a001fc`: its theorem `Erdos561.erdos_561`
with the complete dependency closure of that declaration, checked against the
challenge this card holds. This receipt records mechanical checks; the separate
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/grade|graded statement review]]
checks what the statement means.

## Source and environment

The run was [the reproduction script](../util/replay.sh), in a fresh scratch
folder. Its `fetch` phase (03:03:04 to 03:04:57 UTC) extracted the held
`../assets/erdos_561_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository. Its line:

```
the extracted tree matches git archive e295aeb88d59b15a0eeb2036712ea7d074a001fc
```

The tree's `lean-toolchain` is `leanprover/lean4:v4.33.1`, and the running
compiler reported `4.33.1 (819816b2e0a3bf405af45ae5c7af2491d8f5bee6)`. Its
`lakefile.toml` is declarative: one requirement and one library. Lake fetched
the ten packages at the revisions of `lake-manifest.json`, and Mathlib's
prebuilt cache supplied Mathlib's compiled modules (8,689 files, none
downloaded anew). Before the fetch, each pinned revision was checked against
the repository the manifest names, through GitHub's API: a revision the
manifest takes from a tag is what that tag points to, and every other one is a
commit on the repository's default branch.

| Package | Revision | Found as |
| --- | --- | --- |
| formal_conjectures | `9097e2f90e66d2f6244209cb1c07f7120d17ec53` | on `main` of `google-deepmind/formal-conjectures` |
| mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` | the tag `v4.33.1` of `leanprover-community/mathlib4` |
| plausible | `b7eb3304aeae834b12dda98993a37f6a41f6f0bb` | on `main` of `leanprover-community/plausible` |
| LeanSearchClient | `5f4d51b81cbd3f6b32b156bfad9056621a040404` | on `main` of `leanprover-community/LeanSearchClient` |
| importGraph | `16f02aa7642864af59f1ff0e384a015994db9118` | on `main` of `leanprover-community/import-graph` |
| proofwidgets | `4be2e3d5087eeb272cf5a8853b8f9dd025ef5957` | on `main` of `leanprover-community/ProofWidgets4` |
| aesop | `3448c0bcc5ce01b2d1546e483ec3620e32df3d0e` | on `master` of `leanprover-community/aesop` |
| Qq | `92c15be17b7caf78c2ad767ec40f89052d908d81` | on `master` of `leanprover-community/quote4` |
| batteries | `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` | on `main` of `leanprover-community/batteries` |
| Cli | `6130a47896ce867c6a4a55373441e59e565bad0f` | the tag `v4.33.0` of `leanprover/lean4-cli` |

The `fetch` phase built Mathlib's cache tool and nothing of the tree; its line:

```
the fetch phase built no module of the tree, the challenge or the solution
```

Comparator and lean4export have no tag for `v4.33.1`. The script took their
`v4.33.0` tags, at revisions `3927ad383f208ae977c340a91c48ac9b497d2097` and
`15f6055e299ad5b89345e533cc2192f4cc00f659`, and built both with the tree's
toolchain, `v4.33.1`.

The `check` phase ran offline on macOS under the retained
[build sandbox](../util/build.sb), with four Lean threads at the lowest
scheduling priority. The sandbox denies the network and every write outside the
scratch folder, where the script also points `TMPDIR`. Before the run, a probe
under the same profile wrote inside the scratch folder, was refused a write
outside it ("Operation not permitted") and was refused the network. No step of
any attempt failed for want of a write. Comparator's own sandbox, landrun, runs
only on Linux: here its `fake-landrun.sh` stood in, as its own line says
(`WARNING: THIS IS NOT REAL LANDRUN!`), and this receipt claims no landrun
isolation.

## The challenge

The tree has no challenge of its own. The challenge is
`../assets/comparator/Challenge.lean`, made from Formal Conjectures'
`FormalConjectures/ErdosProblems/561.lean` at the pinned revision above. A
verbatim copy of that file is held beside it as `FormalConjectures_561.lean`;
it is byte for byte the file in the package Lake fetched.
[The diff program](../util/challenge_diff.py) prints every line on which the
two differ. Its last lines, on the held files and again on the files of the
built tree:

```
upstream 69 lines, challenge 110 lines, 67 lines the same
differing lines: 1 attribute, 4 blank, 15 header, 25 import
RESULT: PASS (only the header comment, the imports and the attribute line differ)
```

The two upstream lines that the challenge lacks are
`public import FormalConjecturesUtil` and `@[category research open, AMS 5]`.
The challenge adds 19 lines to the opening comment, which say what it changed,
and 24 import lines: the Formal Conjectures module
`FormalConjecturesForMathlib.Combinatorics.SimpleGraph.SizeRamsey` and the 23
Mathlib modules that the author's `Erdos561.lean` reaches through
`public import`. The namespace, the local notation `F(s, n)`, the two
docstrings and the statement of `Erdos561.erdos_561` are the upstream text.
The statement's size Ramsey number, `SimpleGraph.sizeRamsey`, is imported from
the pinned Formal Conjectures package and not copied; `SimpleGraph.fromRel`,
`Antitone`, `Finset.sup` and the rest are Mathlib's. The solution module,
`../assets/comparator/Solution.lean`, declares nothing and imports the author's
library, so the constant checked is the author's own theorem.

## Executed checks

Comparator ran with `../assets/comparator/comparator.json`: the target
`Erdos561.erdos_561`; `propext`, `Quot.sound` and `Classical.choice` the only
permitted axioms; `enable_nanoda` false, so with Lean's own kernel only. It
built `Challenge` (1,525 jobs; the one warning is the challenge's own
`declaration uses sorry`), exported it, built `Solution` (1,921 jobs), exported
it and checked it. The 396 modules of the author's library and the one Formal
Conjectures module were compiled from source in the second attempt below,
without an error. That attempt printed 45 warnings: the challenge's
`declaration uses sorry`, and 44 linter warnings (26 on variable names that are
not referenced, 15 on unused simp arguments, two on tactics that do nothing,
one that suggests `simp` for `simpa`). Comparator's lines, the same in the
second and the third attempt:

```
Build completed successfully (1921 jobs).
Running Lean default kernel on solution.
Lean default kernel accepts the solution
Your solution is okay!
```

The corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run in the extracted tree, in the copy the script adapts for this
toolchain:

```sh
lake env lean --run PATH_TO_REPLAY Solution Challenge Erdos561.erdos_561
```

It imports the solution, collects the target's transitive dependency closure,
replays it into an empty Lean environment, and compares the target's type and
the definitions its statement reaches with the challenge. Its lines in the
third attempt, and the axiom check that followed:

```
== 2026-12-04T04:08:16Z kernel replay of Erdos561.erdos_561
lean_version: 4.33.1 (819816b2e0a3bf405af45ae5c7af2491d8f5bee6)
imported Solution with 333304 constants in 6196 ms
closure of Erdos561.erdos_561: 45087 constants [(inductive, 496), (opaque, 3), (axiom, 3), (ctor, 580), (def, 5924), (theorem, 37945), (rec, 132), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 379328 ms
challenge Erdos561.erdos_561 type == solution Erdos561.erdos_561 type: true
statement closure: 1295 constants, identical in challenge and solution: true #[]
RESULT: PASS
== axioms
'Erdos561.erdos_561' depends on axioms: [propext, Classical.choice, Quot.sound]
== 2026-12-04T04:15:02Z done
```

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos561.erdos_561` | 45,087 | 1,295 | Pass |

## The three attempts

The `check` phase was started three times on 2026-12-04. The script, the
sandbox, the thread count and the priority were the same each time.

1. **03:26:49 UTC, 16 seconds.** Comparator stopped before building anything:
   `uncaught exception: Comparator.Config.enable_nanoda: Bool expected`.
   Comparator at its tag `v4.33.0` requires that key, and the configuration
   lacked it. `"enable_nanoda": false`, the value in Comparator's own example,
   was added to `comparator.json`. Nothing else changed.
2. **03:27:40 to 03:55:37 UTC.** Comparator built the challenge and the
   solution, compiling the author's library from source, and accepted it with
   the lines above. The replay then checked the closure
   (`kernel replay into an empty environment: OK in 418674 ms`, with the same
   closure and axioms as in the third attempt) and stopped at its next line,
   `target Erdos561.erdos_561 missing after replay`, exit 1, before its
   comparisons; the axiom check did not run. The cause was the one line that
   the script adapts for Lean `v4.33.1`. The shared program replays into a
   kernel environment, with a function that Lean has from `v4.34.0`, and looks
   the target up there. At `v4.33.1` the function is
   `Lean.Environment.replay`, which returns an environment wrapped around the
   replayed kernel environment, and the adapted line kept the wrapper, whose
   lookup shows only imported constants and those the elaborator registered.
   The line of the shared program, the line as the second attempt ran it, and
   the line as the third ran it:

   ```
   let replayed ← empty.toKernelEnv.replay closure
   let replayed ← Lean.Environment.replay closure empty
   let replayed := (← Lean.Environment.replay closure empty).toKernelEnv
   ```

   No other line of the program, and nothing of the challenge, the solution or
   the configuration, changed between the second and the third attempt. The
   corrected copy was first tried on the core theorem `Nat.add_comm`, where it
   ended `RESULT: PASS`.
3. **03:57:57 to 04:15:02 UTC, exit 0.** Lake found the build products of the
   second attempt up to date and did not compile them again; Comparator's
   export and kernel check ran afresh and accepted, and the replay, its
   comparisons and the axiom check ran as recorded above.

The `fetch` phase had also been run twice: its first run stopped after the
cache step at a check then being added to the script, which counted the files
of a build folder that did not exist; the run recorded above is the second,
from its start.

## Scope

These checks establish that the Lean kernel accepts the proof term of
`Erdos561.erdos_561`, that its type is the type `Challenge.lean` writes, that
every constant that statement reaches is identical in the challenge and the
solution, and that the proof uses `propext`, `Classical.choice` and
`Quot.sound` alone. They do not establish that the statement says what the
result page and the problem say: the
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and are no review of the written
account of the proof in the source's README.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the kernel replay and the axiom
check; [the diff program](../util/challenge_diff.py) repeats the comparison of
the challenge with the Formal Conjectures file.
