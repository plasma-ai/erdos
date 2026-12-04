---
name: distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence
desc: |
  Where the release's Lean formalization of the weak pinned planar distance
  theorem is held and how it is rebuilt and replayed, with the card's own
  challenge for its pinned form and the records of its replay and of the
  review of that form's statement on 2026-12-04.
created: 2026-12-04T04:24:23Z
updated: 2026-12-04T05:53:04Z
---

# distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence

[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/_index|..]]

[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for OpenAI's three Lean theorems on the weak pinned planar distance theorem.

***

The formalization of the weak pinned planar distance theorem is held with the
card of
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
besides Mathlib, and this development imports nothing outside the held files
but Mathlib. The rebuild uses that card's declarative configuration instead,
with Mathlib alone, at the release's revision, and the release's package
option, `autoImplicit` set to `false`.

The release's Comparator configuration
`lean/ComparatorChallenges/PinnedDistances.json`, used unchanged, checks the
target `OAI.WeakPinned.main` of the solution module
`OAI.Geometry.PinnedDistances.Main` (a closure of 47 files, 15,657 lines)
against the challenge `PinnedDistances.lean`. That challenge states nothing
else. The two other targets, `OAI.WeakPinned.pins` and
`OAI.WeakPinned.exists_pin_eventually`, are declared in
`OAI/Geometry/PinnedDistances/Pins.lean`, which imports that solution module,
and the claim on
[[../wiki/problems/distance_problems/E0604/_index|Problem 604]] rests on
`exists_pin_eventually`. A challenge for them was therefore needed, and none of
the release's states them, so this card holds its own:
[assets/comparator/PinsChallenge.lean](assets/comparator/PinsChallenge.lean),
with the configuration
[assets/comparator/PinsChallenge.json](assets/comparator/PinsChallenge.json),
in the form of the release's: the solution module
`OAI.Geometry.PinnedDistances.Pins` (48 files, 15,879 lines), the two targets,
only the axioms `propext`, `Quot.sound` and `Classical.choice` permitted, and
`enable_nanoda` set to `false`. The challenge is this card's, not the
release's. It follows the release's own pattern, in which a challenge restates
the definitions its statements use and the solution declares them again under
the same names, for Comparator to compare. It is the release's
`PinnedDistances.lean` without its theorem `OAI.WeakPinned.main`, then the four
definitions the two statements also use, `distances`, `badPins`,
`badPinFraction` and `B`, word for word from
`OAI/Geometry/PinnedDistances/Model.lean`, where the release's solution
declares them, then the two statements as `Pins.lean` writes them, with the
proof `sorry`. The program
[util/pins_challenge_check.py](util/pins_challenge_check.py) reads those three
files of the release at the pinned commit and compares each definition and
each statement up to `:=` with the challenge's text; on 2026-12-04 it found all
of them the same.

From the corpus root, with a fresh scratch directory, the `fetch` phase runs
once for the three developments and the `check` phase takes this one:

```sh
bash library/discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh WORKDIR fetch
bash library/discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh WORKDIR check pinned
```

The `check` phase runs Comparator with the release's configuration, the kernel
replay of `OAI.WeakPinned.main` and its axioms, then Comparator with the card's
configuration before anything else builds `OAI.Geometry.PinnedDistances.Pins`,
the kernel replays of the two other targets against the card's challenge and
their axioms. A successful run checks the formal proof terms; it does not by
itself check that their statements express the intended mathematics.

The run of 2026-12-04 is recorded in the
[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/replay_receipt|replay receipt]]:
Comparator accepted `OAI.WeakPinned.main` against the release's challenge and
`OAI.WeakPinned.pins` and `OAI.WeakPinned.exists_pin_eventually` against the
card's, the kernel replays of the three closures passed, and the axioms of
each are `propext`, `Classical.choice` and `Quot.sound`.

A graded statement review of the same day, under
[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/statement_fidelity/_index|statement_fidelity]],
compares the statement of `OAI.WeakPinned.exists_pin_eventually` with the
Statement of Problem 604, the claim page's Claim and Covers paragraphs and
this card's Corollary 1.2 page. Its verdict is refutation-failed and its
grade a pass: the statement answers the problem's first question in full and
says nothing of the second. The statements of `main` and `pins` were not
reviewed.
