---
name: discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence
desc: |
  Where the release's Lean formalization of the two plane-coloring bounds is
  held, how it is rebuilt and replayed, and the records of its replay and of
  the review of its two statements on 2026-12-04.
created: 2026-12-04T04:24:23Z
updated: 2026-12-04T05:53:04Z
---

# discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/_index|..]]

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for OpenAI's two Lean theorems on the plane-coloring bounds.

***

The formalization of the two plane-coloring bounds is held with the card of
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/_index|The Euclidean Steinitz–Bergström theorem]],
whose
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/_index|evidence page]]
describes the archive, the files of the `lean/` folder of
[openai/math](https://github.com/openai/math) at commit
adc7f1241b42e322a6451854ab7e4b4c146bf78a that three developments of the release
need, the programs that show those files to be the release's and their imports
to stay inside them and Mathlib, and the script that rebuilds and replays them.
One rebuild of that folder serves the three.

The release's own `lakefile.lean` is not used: it is a program that, whenever
Lake loads the workspace, clones and patches packages from a manifest of 41
besides Mathlib, and these developments import nothing outside the held files
but Mathlib. The rebuild uses that card's declarative configuration instead,
with Mathlib alone, at the release's revision, and the release's package
option, `autoImplicit` set to `false`.

This card's development has two Comparator configurations of the release,
under `lean/ComparatorChallenges/`, used unchanged:

- `EuclideanFiveColor.json`, with the challenge `EuclideanFiveColor.lean`, the
  solution module `OAI.Geometry.PlaneColoring.Five` (a closure of 70 files,
  30,336 lines) and the target
  `OAI.EuclideanFiveColor.no_proper_five_coloring`. It lists
  `OAI.EuclideanFiveColor.ProperColoring` as a definition hole, whose body
  Comparator does not compare with the challenge's; the kernel replay compares
  it.
- `PlaneColoring.json`, with the challenge `PlaneColoring.lean`, the solution
  module `OAI.Geometry.PlaneColoring.Main` (9 files, 519 lines) and the target
  `OAI.Problem160.properColoring_seven`.

Both permit only the axioms `propext`, `Quot.sound` and `Classical.choice`.
From the corpus root, with a fresh scratch directory, the `fetch` phase runs
once for the three developments and the `check` phase takes this one:

```sh
bash library/discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh WORKDIR fetch
bash library/discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh WORKDIR check five_color
```

For each configuration the `check` phase runs Comparator, then the kernel
replay of its target and the target's axioms. A successful run checks the
formal proof terms; it does not by itself check that their statements express
the intended mathematics.

The run of 2026-12-04 is recorded in the
[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/replay_receipt|replay receipt]]:
Comparator accepted `OAI.EuclideanFiveColor.no_proper_five_coloring` and
`OAI.Problem160.properColoring_seven`, the kernel replays of their closures
passed, finding every definition their statements reach identical in challenge
and solution, the body of `ProperColoring` included, and the axioms of each
are `propext`, `Classical.choice` and `Quot.sound`.

A graded statement review of the same day, under
[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/statement_fidelity/_index|statement_fidelity]],
compares the two statements with the Statement of Problem 508, the claim
page's Claim and Covers paragraphs and this card's Theorem 1.1 page. Its
verdict is refutation-failed and its grade a pass: the first statement says
that the plane has no proper coloring with at most five colors, the second
that it has a proper seven-coloring, and together they answer the problem in
part.
