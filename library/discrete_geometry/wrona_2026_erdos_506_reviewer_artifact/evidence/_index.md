---
name: discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence
desc: |
  Lean source, reproduction and review records for Problem 506.
created: 2026-12-22T05:11:03Z
updated: 2026-12-22T05:33:55Z
---

# discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence

[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/_index|..]]

[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 506.

***

## Source and scope

The [held archive](assets/erdos_506_formalization.tar.gz) contains
452 files from [rafalwronapl/erdos506-review-package-2026-08-16](https://github.com/rafalwronapl/erdos506-review-package-2026-08-16/tree/f647646e77e48c10cf7928d5203214b520537506) at
`f647646e77e48c10cf7928d5203214b520537506`. It was made with `git archive --format=tar`
at this commit, selecting `-- LICENSE formalization`, then `gzip -n`. Only
these paths are included. Lake dependencies and verifier tools are
separate. The project root is `formalization`.

Rafal Wrona's reviewer artifact is licensed under Apache-2.0.
It retains the complete `formalization` directory, including the LRAT
file. The separate challenge credits Formal Conjectures and Wrona. Keep
the [adaptation notice](assets/comparator/NOTICE) with both the archive
and comparison. The manuscript, audit material outside that directory,
notes, scripts and other top-level metadata are omitted.

The project has no independent challenge. Plasma AI prepared the
[standalone statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json). The imports use
only Lean or Mathlib. Keep the [license](assets/comparator/LICENSE).
The statement preparer was independent of the reviewer and grader.

The reviewed result gives the minimum number of circles for the modified
problem on noncollinear, nonconcyclic configurations of at least four
points. It includes attainment. It does not supply explicit configurations
or settle the original or no-three-collinear variants.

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
