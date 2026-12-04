---
name: discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence
desc: |
  The held part of the release's Lean formalizations that three developments
  need, this card's, the plane-coloring bounds and the weak pinned distance
  theorem, with the card's own build configuration, the script that rebuilds
  and replays them, and the record of the replay of this card's development
  on 2026-12-04.
created: 2026-12-04T04:24:23Z
updated: 2026-12-04T05:27:38Z
---

# discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence

[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/_index|..]]

[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/verify/_index|verify/]]: Kernel replay record for OpenAI's Lean theorem of the Euclidean Steinitz–Bergström bounds.

***

The formalization is held in part as
[assets/openai_math_formalization.tar.gz](assets/openai_math_formalization.tar.gz):
files of the `lean/` folder of [openai/math](https://github.com/openai/math) at
commit adc7f1241b42e322a6451854ab7e4b4c146bf78a, made by
[util/make_archive.py](util/make_archive.py) with `git archive` of that
commit's `lean/` folder, without a prefix, and `gzip -n`: 168 files, 161 of
them Lean files. The folder holds 122,812 files, 1.58 GB, nearly all of them
the release's other formalizations. The archive leaves those out and holds what
the three developments below need: the import closures, inside the folder, of
their four solution modules and of the module that declares the pinned form of
the weak pinned distance theorem (156 modules), the four challenge files with
their Comparator configurations, the toolchain file, `leanprover/lean4:v4.34.1`,
and the license. It also holds the release's `lakefile.lean` and
`lake-manifest.json`, which the rebuild does not use, as the record of what the
card's own configuration takes from them. The release is under the Apache
License 2.0, as its `LICENSE` states, which permits this copy.

The release's own `lakefile.lean` is not used. It is a program, not a
declarative file: whenever Lake loads the workspace, it clones packages and
applies patches to them from the release's `patches/` folder, and its manifest
pins 41 packages besides Mathlib. Eight of them are Mathlib's own dependencies;
the three developments import none of the other 33, nor anything outside the
held files but Mathlib. The rebuild therefore uses the card's own declarative
configuration,
[assets/build_configuration/lakefile.toml](assets/build_configuration/lakefile.toml):
the release's package name, `OAI`, its one package option, `autoImplicit` set
to `false`, Mathlib from `leanprover-community/mathlib4` at the release's
revision d13f23b723b8a846827a245b89c10fc7d3f11612, and the libraries `OAI` and
`ComparatorChallenges`, with the weak pinned distance card's own challenge
`PinsChallenge`. Its
[lake-manifest.json](assets/build_configuration/lake-manifest.json) pins Mathlib
and the eight packages Mathlib requires, each at the revision the release's
manifest gives it; these revisions are those of Mathlib's own manifest at that
revision. No other package is fetched, and no configuration code but Mathlib's
and its dependencies' runs. The release's `version` and `fixedToolchain`
settings are left out: the one is a version number and the other guides
`lake update` in choosing a toolchain, and neither bears on compiling a module.

Two programs under `util/` check what the held files are, and need a clone of
the release only for the first.
[util/held_files_check.py](util/held_files_check.py) compares each file of the
archive, byte for byte, with the same file of the release at the pinned
commit. [util/closure_check.py](util/closure_check.py) follows the `import`
lines from each challenge and solution module and confirms that every import is
a held file or Mathlib; the only import outside the held files that any of them
makes is `import Mathlib`. On 2026-12-04 the first found the 168 files
identical and the second found no other import.

The developments, each checked by Comparator with a configuration whose
targets permit only the axioms `propext`, `Quot.sound` and `Classical.choice`,
and which sets `enable_nanoda` to `false`:

- This card's: the release's `ComparatorChallenges/SteinitzBergstrom.json`,
  with the challenge `SteinitzBergstrom.lean`, the solution module
  `OAI.Analysis.Steinitz.Main` (a closure of 29 files, 15,082 lines) and the
  target `OAI.EuclideanSteinitzBergstrom.main`.
- [[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/_index|The plane-coloring bounds]]:
  the release's `EuclideanFiveColor.json`, with the solution module
  `OAI.Geometry.PlaneColoring.Five` (70 files, 30,336 lines) and the target
  `OAI.EuclideanFiveColor.no_proper_five_coloring`, and its
  `PlaneColoring.json`, with the solution module
  `OAI.Geometry.PlaneColoring.Main` (9 files, 519 lines) and the target
  `OAI.Problem160.properColoring_seven`.
- [[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/_index|The weak pinned distance theorem]]:
  the release's `PinnedDistances.json`, with the solution module
  `OAI.Geometry.PinnedDistances.Main` (47 files, 15,657 lines) and the target
  `OAI.WeakPinned.main`, and that card's own `PinsChallenge.json`, with the
  solution module `OAI.Geometry.PinnedDistances.Pins` (48 files, 15,879 lines)
  and the targets `OAI.WeakPinned.pins` and
  `OAI.WeakPinned.exists_pin_eventually`, which the release's challenge does
  not state.

The reproduction script is [util/replay.sh](util/replay.sh), with the sandbox
profile [util/build.sb](util/build.sb). From the corpus root, give it a fresh
scratch directory; `fetch` runs once for the three developments, and `check`
takes the development, here `steinitz`:

```sh
bash library/discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh WORKDIR fetch
bash library/discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh WORKDIR check steinitz
```

The `fetch` phase extracts the archive and compares it with the same files of
a fresh `git archive` of the pinned commit when the source repository is
reachable. It sets the release's `lakefile.lean` and `lake-manifest.json` aside
in a folder where Lake does not look, puts the card's configuration and the
weak pinned distance card's challenge in the tree, and fetches the toolchain the
tree pins, Mathlib with its dependencies and its prebuilt cache, and Comparator
and lean4export at the tag `v4.34.0`, since neither has a tag `v4.34.1`. It
builds Mathlib's cache tool and no module of the tree, so the held Lean files
are first elaborated in the `check` phase. That phase runs offline under the
sandbox, which allows no network and no write outside the scratch directory,
where the script also points `TMPDIR`. For each Comparator configuration of the
development it runs Comparator before anything else builds the solution module,
replays each target's full dependency closure in an empty kernel environment
with the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean),
unchanged, since Lean `v4.34.1` has the replay function it calls, and prints
the targets' axioms. The build compiles the closure of each solution module;
with Mathlib's prebuilt cache, each development's check took 8 to 10 minutes on
2026-12-04, and the scratch folder grew to about 10 GB. A successful run checks
the formal proof term; it does not by itself check that its statement expresses
the intended mathematics.

The run of 2026-12-04 is recorded in the
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/verify/replay_receipt|replay receipt]]:
Comparator accepted `OAI.EuclideanSteinitzBergstrom.main`, the kernel replay of
its closure passed, and its axioms are `propext`, `Classical.choice` and
`Quot.sound`. The same run checked the two other developments; their receipts
are filed on their cards.
