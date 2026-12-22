---
name: set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence
desc: |
  Lean source, reproduction and review records for Problem 776.
created: 2026-12-22T04:53:26Z
updated: 2026-12-22T05:33:55Z
---

# set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence

[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/_index|..]]

[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 776.

***

## Source and scope

The [held archive](assets/erdos_776_formalization.tar.gz) contains
55 files from [mthiim/erdos_776](https://github.com/mthiim/erdos_776/tree/1ca43203123642edaac45bf00b6fc333c848b4c9) at
`1ca43203123642edaac45bf00b6fc333c848b4c9`. It was made with `git archive --format=tar`
at this commit, selecting `-- LICENSE lean-toolchain lakefile.lean lake-manifest.json Erdos776 Erdos776.lean`, then `gzip -n`. Only
these paths are included. Lake dependencies and verifier tools are
separate. The project root is `.`.

M. Thiim's software is licensed under MIT, copyright 2026 mthiim and
contributors. The author's credits describe language model assistance.
The selected source omits the paper, certificate examples outside the
project, Python, audit driver, logs, notes and continuous integration
metadata. The archive retains the finite-range source modules.

The project has no independent challenge. Plasma AI prepared the
[standalone statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json). The imports use
only Lean or Mathlib. Keep the [license](assets/comparator/LICENSE).
The statement preparer was independent of the reviewer and grader.

The reviewed threshold is the least strict cutoff for the maximum
formulation at multiplicity at least 378. The second theorem relates
maximum equality to the existence formulation in its stated range.
The estimate answers the asymptotic question. The exact values below
378 and the finite certificates lie outside this comparison.

See the [mechanical receipt](verify/replay_receipt.md) and
[statement review](verify/statement_fidelity/_index.md).

## Reproduction

Use a disposable, credential-free non-root environment with the full
checkout, Bash, Git, Python 3.11 or later, Elan, jq, realpath, zstd,
a C toolchain, sufficient memory and ample space. Run one build at a
time. Fetch uses the network. Check needs a disconnected environment.
On Linux provide iproute2, flock, a systemd user manager and
[Landrun](https://github.com/Zouuup/landrun/tree/811cfff51ceaf3d9843708aa6d22e9b84ccac8b4)
at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` on PATH with a supporting Landlock kernel.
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
