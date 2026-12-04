---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence
desc: |
  The held Lean formalization of the Problem 561 formula, as its repository's
  tree at the pinned commit, with the challenge, solution and Comparator
  configuration it lacks, the script that rebuilds and replays it, and the
  records of its replay and statement review of 2026-12-04.
created: 2026-12-04T02:48:29Z
updated: 2026-12-04T04:56:36Z
---

# ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/_index|..]]

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for Leshner's Lean theorem on Problem 561.

***

The formalization is held as
[assets/erdos_561_formalization.tar.gz](assets/erdos_561_formalization.tar.gz):
the tree of [rleshner/erdos-561](https://github.com/rleshner/erdos-561) at
commit e295aeb88d59b15a0eeb2036712ea7d074a001fc, made by
`git archive e295aeb88d59b15a0eeb2036712ea7d074a001fc | gzip -n`: its 421
files, 400 of them Lean files. The archive leaves out nothing of that commit's
tree. The tree vendors no library; its dependencies, Formal Conjectures,
Mathlib and Mathlib's own, are fetched at the revisions of its
`lake-manifest.json`. The tree is under the MIT License, as its `LICENSE`
states, which permits this copy.

The tree's `lakefile.toml` is declarative: one requirement, Formal Conjectures,
and one library. On 2026-12-04 each of the ten revisions that
`lake-manifest.json` pins was checked against the repository the manifest
names: Mathlib's is its tag `v4.33.1` and lean4-cli's its tag `v4.33.0`, and
the other eight, those of Formal Conjectures, plausible, LeanSearchClient,
import-graph, ProofWidgets4, aesop, quote4 and batteries, are commits on the
default branches of `google-deepmind/formal-conjectures` and of the
`leanprover-community` repositories. No revision is one that only a fork
holds.

The tree has no challenge, solution or Comparator configuration of its own.
`assets/comparator/` holds the three that the rebuild adds to it:

- `Challenge.lean`: Formal Conjectures'
  `FormalConjectures/ErdosProblems/561.lean` at commit
  9097e2f90e66d2f6244209cb1c07f7120d17ec53, under its Apache License 2.0, with
  its import of `FormalConjecturesUtil` replaced by the formal-conjectures
  module that defines `SimpleGraph.sizeRamsey` and the 23 Mathlib modules that
  the author's `Erdos561.lean` reaches through `public import`, and with
  formal-conjectures' own `category` and `AMS` attributes left out; the
  statement is that file's text, its proof `sorry`. The file's header says
  why.
- `Solution.lean`: it imports the author's library and declares nothing, so
  the constant Comparator checks under the name `Erdos561.erdos_561` is the
  author's theorem itself.
- `comparator.json`: it names `Erdos561.erdos_561`, permits only the axioms
  `propext`, `Quot.sound` and `Classical.choice`, and sets `enable_nanoda` to
  `false`, so Comparator checks with Lean's own kernel only.
- `FormalConjectures_561.lean`: a verbatim copy of the Formal Conjectures
  file the challenge was made from, at the same commit and under the same
  license. [util/challenge_diff.py](util/challenge_diff.py) prints every line
  on which the challenge differs from it and fails if one is outside the
  opening comment, the imports and the attribute line.

The reproduction script is [util/replay.sh](util/replay.sh), with the sandbox
profile [util/build.sb](util/build.sb). From the corpus root, give it a fresh
scratch directory:

```sh
bash library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source
repository when that is reachable, adds the files of `assets/comparator/`, and
fetches the toolchain the tree pins, Lean `v4.33.1`, its dependencies with
Mathlib's prebuilt cache, and Comparator and lean4export. It builds Mathlib's
cache tool and no module of the tree, the challenge or the solution, so the
tree's Lean files are first elaborated in the `check` phase. The `check` phase
runs offline under the sandbox, which allows no network and no write outside
the scratch directory, where the script also points `TMPDIR`: it runs
Comparator, replays the theorem's full
dependency closure in an empty kernel environment with the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean),
in a copy that changes one line for Lean `v4.33.1`, where the replay function
has another name and returns an environment wrapped around the replayed kernel
environment: the copy keeps that kernel environment, so that the lookups after
the replay are the kernel's own, and prints the axioms. The build compiles
the 396 modules of the author's library and one module of Formal Conjectures.
On a machine with four Lean threads the build and Comparator's check took
about 20 minutes and the kernel replay about seven, in a scratch directory of
about 10 GB. A successful run checks the formal proof term; it does not by
itself check that its statement expresses the intended mathematics.

The run of 2026-12-04 is recorded in the
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/replay_receipt|replay receipt]]:
Comparator accepted `Erdos561.erdos_561`, the kernel replay of its closure
passed, and its axioms are `propext`, `Classical.choice` and `Quot.sound`.
The graded statement review of the challenge is filed under
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/_index|verify/statement_fidelity/]],
on the subject and the assignment frozen under `assets/statement_fidelity/`.
