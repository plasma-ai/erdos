---
name: distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/replay_receipt
title: "Replay receipt: OpenAI's weak pinned distance formalization"
desc: |
  Pinned build with the Steinitz–Bergström card's declarative configuration,
  Comparator checks, empty-environment kernel replays and axiom checks of
  OAI.WeakPinned.main against the release's challenge and of
  OAI.WeakPinned.pins and OAI.WeakPinned.exists_pin_eventually against the
  card's own, on 2026-12-04, passed at the first run.
created: 2026-12-04T05:25:00Z
updated: 2026-12-04T05:25:00Z
---

***

**Examination date:** 2026-12-04 UTC. **Subject:** the `lean/` folder of the
external repository [openai/math](https://github.com/openai/math) at commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, in the part held with the card of
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/_index|The Euclidean Steinitz–Bergström theorem]]:
its theorems `OAI.WeakPinned.main`, `OAI.WeakPinned.pins` and
`OAI.WeakPinned.exists_pin_eventually` with the complete dependency closure of
each, the first checked against the release's own challenge
`ComparatorChallenges/PinnedDistances.lean`, the other two against this card's
own challenge `PinsChallenge.lean`. This receipt records mechanical checks;
they do not check what the statements mean.

## Source and environment

The archive, the script, the sandbox profile, the build configuration and the
programs named here, apart from this card's challenge and its program, are
held on that card, under the folder its
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/_index|evidence page]]
describes. The run was
[the reproduction script](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh),
in a scratch folder; after the run, one line of it was rewritten for the shell
linter, the line that prints the names of the package folders, which now takes
them from a glob instead of from `ls` through `tr`, with the same output, and
its comments, which said that the script had not been run, were brought up to
date; no other line changed. The script's `fetch` phase (04:43:23 to 04:45:25
UTC, exit 0), run once for this card's development and the two others the
archive holds, extracted the held `openai_math_formalization.tar.gz` and
compared it with the same files of a `git archive` of the pinned commit's
`lean/` folder, taken from a fresh clone of the source repository. Its line:

```
the extracted tree matches git archive adc7f1241b42e322a6451854ab7e4b4c146bf78a:lean for its files
```

The release's own `lakefile.lean` was not used, and Lake did not load it at
any point, in or out of the sandbox. It is a program, which Lake runs whenever
it loads the workspace, and it fetches and patches 41 further packages, which
these developments do not import. The `fetch` phase set it and the release's
`lake-manifest.json` aside, in a folder where Lake does not look, and put in
their place the Steinitz–Bergström card's own declarative configuration,
[lakefile.toml](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/assets/build_configuration/lakefile.toml)
and
[lake-manifest.json](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/assets/build_configuration/lake-manifest.json):
one requirement, Mathlib, at the release's revision
`d13f23b723b8a846827a245b89c10fc7d3f11612`; the release's one package option,
`autoImplicit` set to `false`; and the libraries `OAI`, `ComparatorChallenges`
and `PinsChallenge`, the last this card's challenge, which the `fetch` phase
copied into the tree with its configuration. No package and no configuration
code but Mathlib's and its dependencies' was fetched or run.

The tree's `lean-toolchain` is `leanprover/lean4:v4.34.1`, and the running
compiler reported `4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52)`. Lake
cloned Mathlib and the eight packages Mathlib itself requires, each at the
revision of the card's manifest, and the `fetch` phase's list of the package
folders names those nine and no other:

```
packages: aesop batteries Cli importGraph LeanSearchClient mathlib plausible proofwidgets Qq
```

Mathlib's prebuilt cache supplied Mathlib's compiled modules (8,907 files, none
downloaded anew). The nine revisions of the card's manifest were checked against
the repositories it names, by a check of the maintainer's that reads each
repository on its host. It ran twice. Its first run, before the `fetch` phase,
confirmed eight revisions and not Mathlib's: that commit is not on Mathlib's
default branch, being the commit of its release tag `v4.34.1`, and the check
then looked for a tag only where a manifest names one. A direct reading of that
tag on Mathlib's host gave the same commit, and the `fetch` phase was started on
it. The check was then extended to look for a tag at the commit, ran again
during the `fetch` phase (04:44:45 UTC), printed these lines and exited 0:

```
mathlib: d13f23b723b8a846827a245b89c10fc7d3f11612 is the tag v4.34.1 of leanprover-community/mathlib4 (not on master)
plausible: 118aa17ee84656b8bd727fef7c458ee8c833385c is on main of leanprover-community/plausible (behind)
LeanSearchClient: ddf04cf3949fa556442341e87d47f9f6e6074707 is on main of leanprover-community/LeanSearchClient (behind)
importGraph: e928b72544873815af278d38681b31c0293588e3 is on main of leanprover-community/import-graph (behind)
proofwidgets: 106ff4fafc74ef4ac99d81dbf3ab399118f497a5 is on main of leanprover-community/ProofWidgets4 (behind)
aesop: 355695d523e41d0554926416cba2a2b3544fbbc9 is on master of leanprover-community/aesop (behind)
Qq: 6a489d9af5d0c47e5b259e2e8bcdfc1811b5a259 is on master of leanprover-community/quote4 (behind)
batteries: f2effa3d803fda822b1f97b806c47cf2adfbcbc2 is on main of leanprover-community/batteries (behind)
Cli: e92c9f15fdfacc8536f31cfb3b7ad26c3c8cd204 is the tag v4.34.0 of leanprover/lean4-cli
```

The `fetch` phase built Mathlib's cache tool (42 jobs) and nothing of the tree;
its line:

```
the fetch phase built no module of the tree
```

Comparator and lean4export have no tag for `v4.34.1`. The script took their
`v4.34.0` tags, at revisions `d03acab154d269c06e60e4de7e4cc85deebff94b` and
`076e8e57707e813375e8f9da8bf989799ace9680`, and built both with the tree's
toolchain, `v4.34.1`, where each pins `v4.34.0`. Comparator's own workspace
fetched lean4export at that same revision.

The `check` phase ran offline on macOS under the retained
[build sandbox](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/build.sb),
with four Lean threads at the lowest scheduling priority, one check at a time.
The sandbox denies the network and every write outside the scratch folder,
where the script also points `TMPDIR`. No step of the run failed. Comparator's
own sandbox, landrun, runs only on Linux: here its `fake-landrun.sh` stood in,
as its own line says (`WARNING: THIS IS NOT REAL LANDRUN!`), and this receipt
claims no landrun isolation.

## The held files

[The held-files program](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/held_files_check.py)
compares each file of the archive, byte for byte, with the same file of the
release at the pinned commit. Run on 2026-12-04 against a clone of the source
repository, it printed:

```
compared 168 files of openai_math_formalization.tar.gz with lean/ at adc7f1241b42e322a6451854ab7e4b4c146bf78a: 168 identical byte for byte, 0 not
RESULT: PASS
```

[The closure program](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/closure_check.py)
follows the `import` lines of each challenge and solution module of the
Comparator configurations, this card's among them, through the held files and
this card's challenge, and fails on any import that is neither one of those
files nor Mathlib. Run on 2026-12-04, it printed, for this development and as
its last line:

```
ComparatorChallenges/PinnedDistances.json challenge_module ComparatorChallenges.PinnedDistances: 1 held files, 36 lines; outside them: Mathlib
ComparatorChallenges/PinnedDistances.json solution_module OAI.Geometry.PinnedDistances.Main: 47 held files, 15657 lines; outside them: Mathlib
PinsChallenge.json challenge_module PinsChallenge: 1 held files, 84 lines; outside them: Mathlib
PinsChallenge.json solution_module OAI.Geometry.PinnedDistances.Pins: 48 held files, 15879 lines; outside them: Mathlib
RESULT: PASS (0 imports outside the held files and Mathlib)
```

The card's configuration supplies nothing but the tree, Mathlib and Mathlib's
dependencies, so an import of any other module would have stopped the build.
The builds did not stop: they completed, as Comparator's lines below show.

## The challenges

`OAI.WeakPinned.main` is checked against the release's own challenge,
`ComparatorChallenges/PinnedDistances.lean`, with its configuration
`ComparatorChallenges/PinnedDistances.json`, both among the held files above.
The configuration names that one target and the solution module
`OAI.Geometry.PinnedDistances.Main`, lists no definition hole, permits only
the axioms `propext`, `Quot.sound` and `Classical.choice`, and sets
`enable_nanoda` to `false`, so Comparator checks with Lean's own kernel only.
That challenge states nothing else.

The two other targets, `OAI.WeakPinned.pins` and
`OAI.WeakPinned.exists_pin_eventually`, are declared in the release's
`OAI/Geometry/PinnedDistances/Pins.lean`, and no challenge of the release
states them. One was needed: the claim on Problem 604 rests on
`exists_pin_eventually`, and without a challenge that states it neither
Comparator nor the replay can compare its statement with anything. The
challenge for the two is therefore this card's own, not the release's:
[PinsChallenge.lean](../assets/comparator/PinsChallenge.lean), with the
configuration [PinsChallenge.json](../assets/comparator/PinsChallenge.json) in
the form of the release's: the solution module
`OAI.Geometry.PinnedDistances.Pins`, the two targets, no definition hole, the
same three axioms and `enable_nanoda` set to `false`. The challenge is the
release's `PinnedDistances.lean` without its theorem `main`, then the four
definitions the two statements also use, `distances`, `badPins`,
`badPinFraction` and `B`, from the release's
`OAI/Geometry/PinnedDistances/Model.lean`, then the two statements as
`Pins.lean` writes them, each with the proof `sorry`. The script says so before
it runs Comparator with it:

```
the release's challenge does not state OAI.WeakPinned.pins and OAI.WeakPinned.exists_pin_eventually: they are checked against the card's own challenge, PinsChallenge.lean
```

[The challenge program](../util/pins_challenge_check.py) reads those three
files of the release at the pinned commit and compares the card's challenge
with them: the release's challenge line for line, each definition with the
release's text of the same name, and each statement, up to `:=`, with
`Pins.lean`'s. Run on 2026-12-04 against a clone of the source repository, it
printed:

```
ComparatorChallenges/PinnedDistances.lean lines 1-28: same as the card's lines 25-52
ComparatorChallenges/PinnedDistances.lean lines 31-36: same as the card's last lines
abbrev Plane (card lines 34-34): same as ComparatorChallenges/PinnedDistances.lean lines 10-10
def distanceFiber (card lines 36-37): same as ComparatorChallenges/PinnedDistances.lean lines 12-13
def k (card lines 39-40): same as ComparatorChallenges/PinnedDistances.lean lines 15-16
def richPairs (card lines 42-44): same as ComparatorChallenges/PinnedDistances.lean lines 18-20
def pairFraction (card lines 46-47): same as ComparatorChallenges/PinnedDistances.lean lines 22-23
def F (card lines 49-51): same as ComparatorChallenges/PinnedDistances.lean lines 25-27
def distances (card lines 54-55): same as OAI/Geometry/PinnedDistances/Model.lean lines 29-30
def badPins (card lines 58-59): same as OAI/Geometry/PinnedDistances/Model.lean lines 32-33
def badPinFraction (card lines 62-63): same as OAI/Geometry/PinnedDistances/Model.lean lines 35-36
def B (card lines 66-68): same as OAI/Geometry/PinnedDistances/Model.lean lines 38-40
theorems of the card: same ['exists_pin_eventually', 'pins'], expected ['exists_pin_eventually', 'pins']
theorem pins up to := (card lines 71-72): same as OAI/Geometry/PinnedDistances/Pins.lean lines 166-166
theorem pins proof: same 'by\n  sorry'
theorem exists_pin_eventually up to := (card lines 75-78): same as OAI/Geometry/PinnedDistances/Pins.lean lines 199-201
theorem exists_pin_eventually proof: same 'by\n  sorry'
RESULT: PASS (0 differences)
```

## Executed checks

Comparator ran first with `PinnedDistances.json`. It built the challenge
module (8,924 jobs; the one warning is the challenge's own
`declaration uses sorry`), exported it, built the solution module
(`Build completed successfully (8970 jobs).`), exported it and checked it. The
second build compiled from source the 47 held files of the solution module's
closure, modules of `OAI.Geometry.PinnedDistances`, without a warning; neither
build compiled a module of Mathlib. Comparator's verdict, in
its own words:

```
Running Lean default kernel on solution.
Lean default kernel accepts the solution
Your solution is okay!
```

The corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run in the extracted tree, unchanged, since Lean `v4.34.1` has the
replay function it calls:

```sh
lake env lean --run PATH_TO_REPLAY OAI.Geometry.PinnedDistances.Main ComparatorChallenges.PinnedDistances OAI.WeakPinned.main
```

It imports the solution, collects the target's transitive dependency closure,
replays it into an empty Lean environment, and compares the target's type and
the definitions its statement reaches with the challenge. Its lines, and the
axiom check that followed:

```
== 2026-12-04T05:07:12Z kernel replay of OAI.WeakPinned.main
lean_version: 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52)
imported OAI.Geometry.PinnedDistances.Main with 785123 constants in 4238 ms
closure of OAI.WeakPinned.main: 68278 constants [(inductive, 1093), (opaque, 47), (axiom, 3), (ctor, 1199), (def, 12815), (theorem, 52806), (rec, 311), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 37854 ms
challenge OAI.WeakPinned.main type == solution OAI.WeakPinned.main type: true
statement closure: 2460 constants, identical in challenge and solution: true #[]
RESULT: PASS
== axioms
'OAI.WeakPinned.main' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Comparator then ran with `PinsChallenge.json`, before anything else had built
`OAI.Geometry.PinnedDistances.Pins`. It built the card's challenge (8,925
jobs; its two warnings are its own `declaration uses sorry`, at its lines 71
and 75, the two theorems), exported it, built the solution module
(`Build completed successfully (8971 jobs).`), exported it and checked it. That
build compiled one module from source, `OAI.Geometry.PinnedDistances.Pins`,
without a warning; the 47 other held files of its closure were those the first
configuration's build had compiled. Comparator's verdict:

```
Running Lean default kernel on solution.
Lean default kernel accepts the solution
Your solution is okay!
```

The replays, run in the same way with the solution module
`OAI.Geometry.PinnedDistances.Pins`, the challenge module `PinsChallenge` and
each target in turn, the axiom check that followed and the check's exit:

```
== 2026-12-04T05:09:48Z kernel replay of OAI.WeakPinned.pins
lean_version: 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52)
imported OAI.Geometry.PinnedDistances.Pins with 785159 constants in 3224 ms
closure of OAI.WeakPinned.pins: 68305 constants [(inductive, 1093), (opaque, 47), (axiom, 3), (ctor, 1199), (def, 12821), (theorem, 52827), (rec, 311), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 43936 ms
challenge OAI.WeakPinned.pins type == solution OAI.WeakPinned.pins type: true
statement closure: 2436 constants, identical in challenge and solution: true #[]
RESULT: PASS
== 2026-12-04T05:10:47Z kernel replay of OAI.WeakPinned.exists_pin_eventually
lean_version: 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52)
imported OAI.Geometry.PinnedDistances.Pins with 785159 constants in 3653 ms
closure of OAI.WeakPinned.exists_pin_eventually: 68307 constants [(inductive, 1093), (opaque, 47), (axiom, 3), (ctor, 1199), (def, 12821), (theorem, 52829), (rec, 311), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 43538 ms
challenge OAI.WeakPinned.exists_pin_eventually type == solution OAI.WeakPinned.exists_pin_eventually type: true
statement closure: 2425 constants, identical in challenge and solution: true #[]
RESULT: PASS
== axioms
'OAI.WeakPinned.pins' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.WeakPinned.exists_pin_eventually' depends on axioms: [propext, Classical.choice, Quot.sound]
== 2026-12-04T05:11:48Z done
check exit 0 at 2026-12-04T05:11:48Z
```

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `OAI.WeakPinned.main` | 68,278 | 2,460 | Pass |
| `OAI.WeakPinned.pins` | 68,305 | 2,436 | Pass |
| `OAI.WeakPinned.exists_pin_eventually` | 68,307 | 2,425 | Pass |

## The run

The `fetch` phase ran once, and the `check` phase once for each of the three
developments that the archive holds; each check passed at its first run, with
the same script, sandbox, thread count and priority. This card's check ran
last, from 05:02:08 to 05:11:48 UTC, exit 0, after those of
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/verify/replay_receipt|the Steinitz–Bergström theorem]]
(04:45:39 to 04:53:35 UTC), which had built Comparator and lean4export, and of
[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/replay_receipt|the plane-coloring bounds]]
(04:53:48 to 05:01:51 UTC): here the tools' builds compiled nothing
(`Build completed successfully (15 jobs).` and
`Build completed successfully (6 jobs).`). The two configurations of this card
ran one after the other, and no target was replayed at the same time as
another.

## Scope

These checks establish that the Lean kernel accepts the proof terms of
`OAI.WeakPinned.main`, `OAI.WeakPinned.pins` and
`OAI.WeakPinned.exists_pin_eventually`, that the type of the first is the type
the release's `PinnedDistances.lean` writes and the types of the other two are
those this card's `PinsChallenge.lean` writes, that every constant each
statement reaches is identical in its challenge and the solution, and that
each proof uses `propext`, `Classical.choice` and `Quot.sound` alone. The
programs establish that the definitions and statements of the card's challenge
are the release's text, and that the held files are byte for byte the
release's at the pinned commit, with the import closures of the challenges and
the solutions inside them, this card's challenge and Mathlib. These records do
not establish that the statements say what the card's result pages and the
problem say. They give no numerical tier and are no review of the manuscript's
proof.

Rerunning
[the reproduction script](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/replay.sh),
`fetch` and then `check pinned`, repeats the extraction and archive
comparison, the builds, Comparator, the kernel replays and the axiom checks;
[the challenge program](../util/pins_challenge_check.py) repeats the
comparison of the card's challenge with the release's text, and the
[held-files program](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/held_files_check.py)
and the
[closure program](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/util/closure_check.py)
those of the held files.
