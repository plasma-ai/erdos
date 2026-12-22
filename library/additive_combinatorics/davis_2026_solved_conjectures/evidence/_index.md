---
name: additive_combinatorics/davis_2026_solved_conjectures/evidence
desc: |
  Lean source, reproduction and review records for Problem 1032.
created: 2026-12-22T05:29:21Z
updated: 2026-12-22T05:33:55Z
---

# additive_combinatorics/davis_2026_solved_conjectures/evidence

[[additive_combinatorics/davis_2026_solved_conjectures/_index|..]]

[[additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1032.

***

## Source and scope

The [held archive](assets/erdos_1032_formalization.tar.gz) contains
20 files from [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/4ecd83cc043b250f9fadf2b9595f438f31a23926) at
`4ecd83cc043b250f9fadf2b9595f438f31a23926`. It was made with `git archive --format=tar`
at this commit with `--` and the paths below, then `gzip -n`.
Lake dependencies and verifier tools are separate. The project
root is `lean`.

- `LICENSE`
- `lean/Conjectures/Erdos1032UpperBranch.lean`
- `lean/Conjectures/Erdos1032UpperClosure.lean`
- `lean/Conjectures/Erdos1032UpperCost.lean`
- `lean/Conjectures/Erdos1032UpperDefault.lean`
- `lean/Conjectures/Erdos1032UpperDefs.lean`
- `lean/Conjectures/Erdos1032UpperFinal.lean`
- `lean/Conjectures/Erdos1032UpperFix.lean`
- `lean/Conjectures/Erdos1032UpperInduct.lean`
- `lean/Conjectures/Erdos1032UpperLevel.lean`
- `lean/Conjectures/Erdos1032UpperLog.lean`
- `lean/Conjectures/Erdos1032UpperPalette.lean`
- `lean/Conjectures/Erdos1032UpperPropagation.lean`
- `lean/Conjectures/Erdos1032UpperWitness.lean`
- `lean/Conjectures/Erdos917Edges.lean`
- `lean/Conjectures/Erdos917Forced.lean`
- `lean/Conjectures/Erdos917Grids.lean`
- `lean/lake-manifest.json`
- `lean/lakefile.toml`
- `lean/lean-toolchain`

OpenAI Codex and [Cinna Davis](https://itsdavis.com/) are credited for
the collection. The [upper bound source](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos1032UpperDefs.lean#L5-L16)
credits Ethan Yang with the upper estimate. This formalization proves
the bound by counting colorings indexed by oriented edges.
The MIT license credits 2026 Repository contributors. The archive
includes the license, the three project configuration files, thirteen
upper bound modules and three imported Problem 917 modules. It omits
the matching construction, other results, notes, scripts and metadata.
The selected tree contains no vendored libraries.

For this theorem Plasma AI prepared the
[standalone statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json). The imports use
only Mathlib. Keep the [license](assets/comparator/LICENSE).
The statement preparer was independent of the reviewer and grader.

The formal statement gives the bound $d\log n\le112n$ on a nonempty
simple graph of chromatic number four when each edge deletion leaves
chromatic number three. The integer $d$ can be any nonnegative lower
bound on every degree. Taking the minimum degree excludes a fixed
positive linear fraction for arbitrarily large orders. That last step
is the separate mathematical implication in the statement review.
The matching lower bound, the full order theorem, Problem 917 and
other formalizations are outside this comparison.

See the [mechanical receipt](verify/replay_receipt.md) and
[statement review](verify/statement_fidelity/_index.md).

## Reproduction

Use a disposable, credential-free non-root environment with the full
checkout, Bash, Git, Python 3.11 or later, Elan, jq, realpath, zstd,
a C toolchain, sufficient memory and ample space. Run one build at a
time. Fetch uses the network. Check needs a disconnected environment.
On Linux provide iproute2, flock, a systemd user manager and
[Landrun](https://github.com/Zouuup/landrun/tree/573aa723afb16bb1da2dbe24fc00df46cd0ad13b)
at `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` on PATH with a supporting Landlock kernel.
On macOS provide `sandbox-exec`. Use a new absolute directory outside
the repository for WORK. From this evidence directory run

```sh
nice -n 19 util/replay.sh "$WORK" fetch
```

Disconnect the machine from the network before running

```sh
nice -n 19 util/replay.sh "$WORK" check
```

[The driver](util/replay.sh) uses the held archive even if the public
comparison fails or differs. It obtains the pinned compiler, packages,
Mathlib cache and verifier sources. [The offline script](util/check.sh)
builds the verifiers first and lets Comparator perform the first project
builds. [The validator](util/validate.py) checks the held source, pins,
added comparison files, project modules and replay results.

Linux uses the [Landrun wrapper](util/landrun.sh) and restricted systemd
services. The [macOS profile](util/build.sb) denies network access and
confines file writes to the scratch folder and listed devices. Reads
are unrestricted. On macOS Comparator uses its stand-in script. The
stand-in provides no Landrun isolation. Scratch contents, including
verifiers, can be changed by a build under that profile. Never run
untrusted projects on a machine with sensitive files.
