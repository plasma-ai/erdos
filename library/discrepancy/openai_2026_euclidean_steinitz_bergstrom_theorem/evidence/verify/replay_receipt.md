---
name: discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/verify/replay_receipt
title: "Replay receipt: OpenAI's Euclidean Steinitz–Bergström formalization"
desc: |
  Pinned build with the card's own declarative configuration, Comparator
  check, empty-environment kernel replay and axiom check of
  OAI.EuclideanSteinitzBergstrom.main on 2026-12-04, passed at the first run,
  with the program outputs that show the held files to be the release's.
created: 2026-12-04T05:25:00Z
updated: 2026-12-04T05:25:00Z
---

***

**Examination date:** 2026-12-04 UTC. **Subject:** the `lean/` folder of the
external repository [openai/math](https://github.com/openai/math) at commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, in the part this card holds: its
theorem `OAI.EuclideanSteinitzBergstrom.main` with the complete dependency
closure of that declaration, checked against the release's own challenge
`ComparatorChallenges/SteinitzBergstrom.lean`. This receipt records mechanical
checks; they do not check what the statement means.

## Source and environment

The run was [the reproduction script](../util/replay.sh), in a scratch folder;
after the run, one line of it was rewritten for the shell linter, the line
that prints the names of the package folders, which now takes them from a glob
instead of from `ls` through `tr`, with the same output, and its comments, which
said that the script had not been run, were brought up to date; no other line
changed. The script's `fetch` phase (04:43:23 to 04:45:25 UTC, exit 0), run once
for this card's development and the two others the archive holds, extracted the
held `../assets/openai_math_formalization.tar.gz` and compared it with the same
files of a `git archive` of the pinned commit's `lean/` folder, taken from a
fresh clone of the source repository. Its line:

```
the extracted tree matches git archive adc7f1241b42e322a6451854ab7e4b4c146bf78a:lean for its files
```

The release's own `lakefile.lean` was not used, and Lake did not load it at
any point, in or out of the sandbox. It is a program, which Lake runs whenever
it loads the workspace, and it fetches and patches 41 further packages, which
these developments do not import. The `fetch` phase set it and the release's
`lake-manifest.json` aside, in a folder where Lake does not look, and put in
their place the card's own declarative configuration,
[lakefile.toml](../assets/build_configuration/lakefile.toml) and
[lake-manifest.json](../assets/build_configuration/lake-manifest.json): one
requirement, Mathlib, at the release's revision
`d13f23b723b8a846827a245b89c10fc7d3f11612`; the release's one package option,
`autoImplicit` set to `false`; and the libraries `OAI`, `ComparatorChallenges`
and `PinsChallenge`. No package and no configuration code but Mathlib's and
its dependencies' was fetched or run.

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
[build sandbox](../util/build.sb), with four Lean threads at the lowest
scheduling priority, one check at a time. The sandbox denies the network and
every write outside the scratch folder, where the script also points `TMPDIR`.
No step of the run failed. Comparator's own sandbox, landrun, runs only on
Linux: here its `fake-landrun.sh` stood in, as its own line says
(`WARNING: THIS IS NOT REAL LANDRUN!`), and this receipt claims no landrun
isolation.

## The held files

[The held-files program](../util/held_files_check.py) compares each file of the
archive, byte for byte, with the same file of the release at the pinned commit.
Run on 2026-12-04 against a clone of the source repository, it printed:

```
compared 168 files of openai_math_formalization.tar.gz with lean/ at adc7f1241b42e322a6451854ab7e4b4c146bf78a: 168 identical byte for byte, 0 not
RESULT: PASS
```

[The closure program](../util/closure_check.py) follows the `import` lines of
each challenge and solution module of the Comparator configurations through the
held files and fails on any import that is neither a held file nor Mathlib. Run
on 2026-12-04, it printed, for this development and as its last line:

```
ComparatorChallenges/SteinitzBergstrom.json challenge_module ComparatorChallenges.SteinitzBergstrom: 1 held files, 29 lines; outside them: Mathlib
ComparatorChallenges/SteinitzBergstrom.json solution_module OAI.Analysis.Steinitz.Main: 29 held files, 15082 lines; outside them: Mathlib
RESULT: PASS (0 imports outside the held files and Mathlib)
```

The card's configuration supplies nothing but the tree, Mathlib and Mathlib's
dependencies, so an import of any other module would have stopped the build.
The build did not stop: it completed, as Comparator's lines below show.

## The challenge

The challenge is the release's own,
`ComparatorChallenges/SteinitzBergstrom.lean`, with its configuration
`ComparatorChallenges/SteinitzBergstrom.json`; both are among the held files
above. The configuration names the target
`OAI.EuclideanSteinitzBergstrom.main` and the solution module
`OAI.Analysis.Steinitz.Main`, lists no definition hole, permits only the axioms
`propext`, `Quot.sound` and `Classical.choice`, and sets `enable_nanoda` to
`false`, so Comparator checks with Lean's own kernel only. The challenge
declares the abbreviation `Vector` and the definitions `SignedPrefixBound` and
`OrderingPrefixBound`, and states `main` with the proof `sorry`.

## Executed checks

Comparator ran with that configuration. It built the challenge module (8,924
jobs; the one warning is the challenge's own `declaration uses sorry`),
exported it, built the solution module
(`Build completed successfully (8952 jobs).`), exported it and checked it. The
second build compiled from source the 29 held files of the solution module's
closure, the modules of `OAI.Analysis.Steinitz`, without a warning; neither
build compiled a module of Mathlib. Comparator's verdict, in its own words:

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
lake env lean --run PATH_TO_REPLAY OAI.Analysis.Steinitz.Main ComparatorChallenges.SteinitzBergstrom OAI.EuclideanSteinitzBergstrom.main
```

It imports the solution, collects the target's transitive dependency closure,
replays it into an empty Lean environment, and compares the target's type and
the definitions its statement reaches with the challenge. Its lines, the axiom
check that followed and the check's exit:

```
== 2026-12-04T04:52:04Z kernel replay of OAI.EuclideanSteinitzBergstrom.main
lean_version: 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52)
imported OAI.Analysis.Steinitz.Main with 785168 constants in 3414 ms
closure of OAI.EuclideanSteinitzBergstrom.main: 72244 constants [(inductive, 1133), (opaque, 55), (axiom, 3), (ctor, 1241), (def, 13182), (theorem, 56294), (rec, 332), (quot, 4)]
unsafe or partial constants in closure (not replayed by Environment.replay): []
axioms in closure: #[propext, Classical.choice, Quot.sound]
kernel replay into an empty environment: OK in 66660 ms
challenge OAI.EuclideanSteinitzBergstrom.main type == solution OAI.EuclideanSteinitzBergstrom.main type: true
statement closure: 2251 constants, identical in challenge and solution: true #[]
RESULT: PASS
== axioms
'OAI.EuclideanSteinitzBergstrom.main' depends on axioms: [propext, Classical.choice, Quot.sound]
== 2026-12-04T04:53:35Z done
check exit 0 at 2026-12-04T04:53:35Z
```

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `OAI.EuclideanSteinitzBergstrom.main` | 72,244 | 2,251 | Pass |

## The run

The `fetch` phase ran once, and the `check` phase once for each of the three
developments that the archive holds; each check passed at its first run, with
the same script, sandbox, thread count and priority. This card's check ran
first, from 04:45:39 to 04:53:35 UTC, exit 0, and built Comparator (16 jobs)
and lean4export (6 jobs) under the sandbox. The checks of
[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/replay_receipt|the plane-coloring bounds]]
(04:53:48 to 05:01:51 UTC) and of
[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/replay_receipt|the weak pinned distance theorem]]
(05:02:08 to 05:11:48 UTC) followed, each recorded on its own card. No target
was replayed at the same time as another.

## Scope

These checks establish that the Lean kernel accepts the proof term of
`OAI.EuclideanSteinitzBergstrom.main`, that its type is the type the release's
`SteinitzBergstrom.lean` writes, that every constant that statement reaches is
identical in the challenge and the solution, and that the proof uses
`propext`, `Classical.choice` and `Quot.sound` alone; and that the held files
are byte for byte the release's at the pinned commit, with the import closures
of the challenge and the solution inside them and Mathlib. They do not
establish that the statement says what the card's result pages say. They give
no numerical tier and are no review of the manuscript's proof.

Rerunning [the reproduction script](../util/replay.sh), `fetch` and then
`check steinitz`, repeats the extraction and archive comparison, the build,
Comparator, the kernel replay and the axiom check; the
[held-files program](../util/held_files_check.py) and the
[closure program](../util/closure_check.py) repeat the comparisons of the held
files.
