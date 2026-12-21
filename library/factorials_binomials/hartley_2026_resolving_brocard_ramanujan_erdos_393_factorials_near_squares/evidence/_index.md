---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence
desc: |
  The complete Lean tree at the pinned commit, the script that rebuilds
  and replays it, the macOS and Linux receipts for all 18 targets and
  four graded reviews covering 13 of their statements.
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

# factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|..]]

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/_index|verify/]]: Kernel replay record and graded statement reviews for the Lean tree of Hartley's paper on factorials near squares.

***

The development is held as
[assets/erdos_393_formalization.tar.gz](assets/erdos_393_formalization.tar.gz):
the tree of
[jon-hartley/brocard-ramanujan-erdos393](https://github.com/jon-hartley/brocard-ramanujan-erdos393)
at commit d2b5a0b45561d0caf55f986a0fe3ad4dd3765498, of 19 December 2026 (01:39
UTC), made by `git archive d2b5a0b45561d0caf55f986a0fe3ad4dd3765498 | gzip -n`:
its 1,050 files, 1,007 of them Lean files. The archive leaves out nothing of
that commit's tree. The Lean project is the folder `palomar/`; the tree also
holds the paper under `paper/` and the programs behind its unformalized
computations under `computation/`. The code is under the Apache License 2.0, as
the tree's `LICENSE` states, and the paper under CC BY 4.0, as `paper/LICENSE`
states; both permit this copy.

**The module `PairHeight`.** Five modules of the library (`FactorPairs.lean`,
`FnInfinity.lean`, `Height3.lean`, `TheoremsBC.lean` and `WindowFinal.lean`
under `palomar/BrocardErdos/`) import `BrocardErdos.PairHeight`. As fetched on
2026-12-18 the repository had no file `palomar/BrocardErdos/PairHeight.lean`
in any commit, so the tree of that day could not be built. The held commit
adds the file, of 252 lines, and changes nothing else. Two of the file's
theorems are used elsewhere in the tree. `pair_height` is a height bound for
consecutive positive integers $A$ and $J$, in either order, with
$3^5\mid AJ$; its statement also carries $2\mid AJ$, and it takes the
inequality as a hypothesis of type `Global Shape.Local`. `beal_global` is a
theorem of that type, whose proof is the term
`global_of_spectral @Spectral.inequality localBridge`. Of the other modules,
`TheoremA.lean` uses `beal_global` and `FactorPairs.lean` uses `pair_height`.
By a reading of the held tree, each of the 1,002 modules of the tree that some
file imports is present, so the import closure of `Solution.lean` lacks no
module of the tree. The build that the
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|replay receipt]]
records compiled those 1,002 modules against Mathlib at the pinned revision.

**An earlier version of the proofs.** Commit
6d96a1d0bb45f3f9cbca6305f2b80a302dc67819 of the same repository, of 18 December
2026 (13:30 UTC), holds a folder `lean/` that the commit of 17:18 UTC that day
removed from the default branch: 32 Lean files, the build script
`build_bc.sh`, the generator `gen_scan.py`, a `README.md` and a file
`axioms.txt`. The folder is not in the archive. A reading of it at that
commit, with no file built or run, found:

- None of the 32 files imports `PairHeight` or uses `beal_global` or
  `pair_height`.
- The files import 51 modules: 28 of the folder itself; 12 of Mathlib; five of
  OpenAI's repository, present at its commit
  d8a83e95f2784780115951f4e26343f0de305676; four of
  [Tariolle/brocard-ramanujan](https://github.com/Tariolle/brocard-ramanujan)
  (`BrocardBound`, `Erdos398Pure`, `HeightBridge` and `LowJets`), present at
  the revision `8b32ea8` that the script names; and two data modules,
  `ScanBData.All` and `ScanCData.All`, which are in no commit and which
  `gen_scan.py` writes. Three imports of `Height3.lean` have the form
  `import all`, which reads another module's private declarations, so a build
  depends on the exact revisions of the two outside repositories. The folder
  has no lakefile, toolchain file or manifest; its `README.md` and the script
  name those revisions.
- The script first runs Tariolle's replay and certificate programs, which
  build OpenAI's library and his proof and write his certificate modules, then
  runs `gen_scan.py`, and then compiles 31 of the 32 files in order with Lean
  4.34.1; it leaves out `paper-lemmas/Lemmas.lean`. In this version Theorem A
  is Tariolle's theorem `erdos_398`, which the files import; the folder holds
  no proof of it.
- `axioms.txt` is headed as the output of a clean run of 17 December 2026. No
  line of it names an axiom other than `propext`, `Classical.choice` and
  `Quot.sound`. Its last 18 lines are for the theorems that `AxAll.lean`
  lists, among them `erdos_398`, `FnInfinity.erdos393_tendsto`,
  `Erdos393Limit.f_div_tendsto_one`, `Erdos393Gap.gap_unbounded`,
  `Erdos393GapUpper.gap_upper` and `FactProd.finite`. The file is the
  author's record, not a check made here.

No build of this version was run here, its statements were not compared with
the paper's, and the replay script below does not cover it. The folder's
`README.md` reports that the script was run from a clean copy on 17 December
2026, at those revisions, with no errors and no `sorry`, and `axioms.txt`
holds that run's axiom output; both are the author's records. For the proof
modules the script prints a module's error lines and goes on to the next.

What a reading of the tree, and a check of its pinned revisions, found:

- **Toolchain and dependencies.** `palomar/lean-toolchain` pins Lean
  `v4.35.0-rc2`. `palomar/lakefile.toml` is declarative: one requirement,
  Mathlib, and four libraries, `OAI`, `BrocardErdos`, `Challenge` and
  `Solution`. `palomar/lake-manifest.json` pins nine revisions, those of
  Mathlib, plausible, LeanSearchClient, import-graph, ProofWidgets4, aesop,
  quote4, batteries and lean4-cli, each with the URL of its repository. On
  2026-12-20 each was checked against the repository the manifest names: all
  nine are commits on the default branches of `leanprover/lean4-cli` and of
  the `leanprover-community` repositories, and lean4-cli's is also its tag
  `v4.35.0-rc2`. No revision is one that only a fork holds.
- **The vendored library.** `palomar/OAI/` holds 806 Lean files, about 155,000
  lines, from [openai/math](https://github.com/openai/math) at commit
  d8a83e95f2784780115951f4e26343f0de305676, of 15 December 2026 (07:46 UTC),
  under the Apache License 2.0 (`palomar/OAI/LICENSE`). Against that commit's
  `lean/OAI/` folder, 802 of the files are identical and four differ, in six
  lines in all, each inside a proof; `palomar/OAI/PATCHES.md` lists those
  changes, which port the files from Lean `v4.34.1` to the pinned toolchain.
  The paper's Appendix A calls them four one-line changes. The inequality the
  paper uses is `inequality` in
  `OAI/NumberTheory/Beal/SpectralBound/Inequality.lean`, of type
  `SpectralInequality`; `Global`, the name the paper uses, is a definition in
  `OAI/NumberTheory/Beal/Cyclic/Global.lean`, and `global_of_spectral` in
  `Cyclic/Bridge.lean` derives it from hypotheses of types
  `SpectralInequality` and `LocalBridge`; `localBridge` in
  `Cyclic/LocalEstimate.lean` has the second type. No theorem of the vendored
  files states `Global Shape.Local` by itself; `beal_global` in
  `PairHeight.lean` does.
- **The challenge.** `palomar/Challenge.lean` imports Mathlib alone, defines
  `SpreadProduct`, `IsWindow` and `f393` in the namespace `BrocardErdos`, and
  states 18 theorems, each with the placeholder `sorry` for its proof.
  `palomar/Solution.lean` repeats the three definitions and the 18 statements
  word for word and supplies for each a proof term that refers to the
  library. `palomar/comparator.json` names the 18 theorems and the three
  definitions, permits only the axioms `propext`, `Quot.sound` and
  `Classical.choice`, and requests NanoDa beside Lean's own kernel
  (`enable_nanoda`).
- **The finite ranges.** The cases below the analytic cutoffs are covered by
  160 data modules: $8\le n<10^6$ for $n!+1=m^2$ and for $n!=x(x+1)$, and
  $7\le n<50{,}000$ for $n!=x(x+1)(x+2)$. Each module states the result of a
  checker run over a block of consecutive $n$ and invokes `decide +kernel`
  for it, a tactic that asks the kernel to evaluate the checker and adds no
  axiom; `ScanCore.lean`, `ScanA.lean`, `ScanB.lean` and `ScanC.lean` hold the
  theorems that state the checker's soundness.
- **A text search.** With comments removed, the library, the challenge and the
  solution contain `sorry` only in the 18 proofs of `Challenge.lean`, and no
  `axiom`, `admit`, `native_decide`, `implemented_by`, `extern` or `unsafe`.
  The vendored files contain none of these either. The same files of the
  library, the challenge and the solution contain no `#eval`, `run_cmd` or
  `initialize` command, no `elab`, `macro` or `syntax` declaration and no
  use of `IO`. The vendored files contain no `#eval`, `run_cmd` or
  `initialize` command and no use of `IO`; six of them declare tactics of
  their own, with `elab`, `elab_rules`, `syntax` or a `meta` definition, and
  those six are identical to their source. A text search is not a check of
  the proof.

The reproduction script is [util/replay.sh](util/replay.sh), with the sandbox
profile [util/build.sb](util/build.sb). From the corpus root, with a fresh
scratch directory:

```sh
bash library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, attempts a comparison with the source
repository, reporting a difference and never refusing one, and fetches the
toolchain the tree pins and Mathlib with its prebuilt cache; it warns if that
step leaves a file in the tree's build folder. It then fetches Comparator and
lean4export at the toolchain's tag. The `check` phase runs without the
network. It compares the extracted source, outside the project's `.lake`
folder, with the archive and checks that `comparator.json` names the 18
targets, the three definitions and the three axioms. It builds Comparator
and lean4export and runs Comparator on the tree's challenge, solution and
configuration with the toolchain's own NanoDa. It then uses the shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
to replay each theorem's full dependency closure in an empty kernel
environment. It requires exactly the three standard axioms in each closure
and prints the axioms.

On macOS the commands of `check` run under the sandbox profile, which
denies network access and writes outside the scratch directory. Comparator
uses its `fake-landrun.sh` stand-in. The outer sandbox does not separate
the checker from the code it builds. On Linux, run `check` in an offline
environment with landrun and a systemd user manager. The script runs
Comparator with the address-family restriction in its
[README](https://github.com/leanprover/comparator/blob/32bd61da1d68fbaa310234964e9b820b03a0f82f/README.md).
The other Linux commands have no outer sandbox. A successful run checks the
formal proof terms. It does not by itself check that their statements
express the intended mathematics.

The [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|Linux receipt]]
records the run of 21 December 2026. Comparator and lean4export were built
at the toolchain's tag. Under landrun, the builds and exports of the
challenge and solution passed. Both kernels accepted the 18 targets.
Each proof closure replayed from an empty environment with exactly the
three standard axioms. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|macOS receipt]]
records the separate run of 20 December with the bundled tools and
Comparator's sandbox off.

Four graded statement reviews of 20 December read 13 of the 18 statements
of `Challenge.lean` against the result pages, the claim pages and the
problems' Statements: one review for each of Problems 398 and 373, and two
for Problem 393. Each has a reviewer and a grader who worked in fresh
contexts, and each grade is a pass.

- [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity/_index|statement_fidelity/]],
  Problem 398: verdict refutation-failed. `brocard_ramanujan` states Theorem
  A and answers the problem in full, reading the square root as an integer.
- [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/_index|statement_fidelity_2/]],
  Problem 393: verdict refuted-as-stated on the ten targets as they were put
  to the reviewer. Eight are faithful, the limit $f(n)/n\to1$ among them;
  `f393_gap_upper` and `two_adic_window` state weaker bounds than Theorem
  J(b) and Proposition 8.3.
- [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/_index|statement_fidelity_4/]],
  Problem 393, a second independent cycle on the same ten targets, read
  against the pages as the first grade corrected them, with those two
  targets put forward in their weaker forms: verdict refutation-failed. All
  ten are faithful, and the limit answers the problem in full on the
  reading the claim page gives. Its two programs are
  `verify/statement_fidelity_4/util/check.py` and
  `verify/statement_fidelity_4/util/recount.py`.
- [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/_index|statement_fidelity_3/]],
  Problem 373: verdict refutation-failed. The first target states Corollary
  8.7, finiteness for two factorials. The second states that a solution
  with $c-b\le4$ must be $(6,7,10)$; that the triple is a solution is the
  direct check $8\cdot9\cdot10=6!$. They cover the problem in part.

An independent grader found the disclosed exposures immaterial in all four
cycles, including the general instruction file on writing style and tools
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/exposure_ruling|exposure ruling]]).
Plasma AI accepts the formal proofs for Problem 398, the leading
asymptotic for Problem 393 and the two-factor results for Problem 373.
Proposition 9.3 on Problem 368 has no corresponding Lean statement.

Each review's assignment and reviewed text are kept under `assets/`, in the
folder of the same name, and all four read the copy of the statement file at
`assets/statement_fidelity/Challenge.lean`, which is byte for byte
`palomar/Challenge.lean` of the held archive. The grades of the Problem 373
review and of the first Problem 393 review require corrections of wording, in
six places, and they were made word for word: the first Covers sentence of the
Problem 373 claim page; on the Problem 393 claim page, the sentence that
introduces the list of the paper's claims and the Covers sentence on Theorem
J(b); the statement of Proposition 8.3 on the result page for Theorem I; and, on
the result page for Theorem J, the sentence on the location of the windows and
the statement of Proposition 8.4. In those six places the pages differ from the
text those reviews read; the second review of Problem 393 read the pages with
the corrections made, and its grade requires none. The other five targets have
no statement review, and the earlier version has no receipt and no review.
