---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence
desc: |
  Lean source, reproduction and review records for Problem 18.
created: 2026-12-22T04:11:13Z
updated: 2026-12-22T04:33:25Z
---

# divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/_index|..]]

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 18.

***

## Source and comparison

The [held archive](assets/erdos_18_formalization.tar.gz) contains
the full `erdos18_lean/` project and the root `LICENSE` of
[vinnor/erdos-18](https://github.com/vinnor/erdos-18/tree/92de2ab5d5025fc5bb20edaa04705f958e517d11) at
`92de2ab5d5025fc5bb20edaa04705f958e517d11`, the 1.0.0 release.
The selection `git archive <commit> -- LICENSE erdos18_lean` followed
by `gzip -n` retains all 17 files in those paths. It excludes the
paper, `PROOF.md`, the README, workflow, ignore file, separate `lean/`
tree and scripts. Lake downloads the project dependencies separately.

The [MIT license](assets/comparator/LICENSE) credits vinnor,
copyright 2026. The archive and the adjacent copy retain the full
notice. Plasma AI adapted the two theorem headers for the
[comparison module](assets/comparator/Challenge.lean). It imports
three Mathlib modules and substitutes placeholders for the proofs.
The source tree has no challenge or Comparator configuration.
The [configuration](assets/comparator/comparator.json) selects both
targets in `Erdos18.PrimeFieldMain`, without definition holes.

| Target | File under `erdos18_lean/` | Lines |
| --- | --- | --- |
| `Erdos18.erdos18_alpha3_loglog1` | `Erdos18/PrimeFieldMain.lean` | 894–898 |
| `Erdos18.erdos18_alpha5` | `Erdos18/MainTheorem.lean` | 1259–1262 |

The first module imports the second directly. The check uses no
solution wrapper. The [receipt](verify/replay_receipt.md) covers
these two declarations. Neither the other theorems in the source
nor the written argument have a separate check here.

The review finds that either bound answers all three parts of
Problem 18 under the convention that each target may use a different
set of divisors. For parts (a) and (c) the first target gives the
strict fourth powers. The second gives strict sixth powers.

See the [graded statement review](verify/statement_fidelity/_index.md)
for the convention, quantitative statements and deductions.

## Reproduction on Linux

Use a disposable x86-64 virtual machine without credentials or host
mounts. Run as an unprivileged user, with one Lean build at a time.
Keep this directory and the shared reader at their original paths
in the same Git checkout. Install Git, Bash, Python 3.11 or later,
curl, tar, gzip, zstd, unzip, elan and bubblewrap. The Linux branch
uses `/usr/bin/bwrap` and needs nested user and network namespaces.
Put elan's binaries on `PATH`. Set `WORK` to a fresh absolute directory
outside the checkout. From this evidence directory, fetch the
dependencies with network access.

```sh
nice -n 19 bash util/replay.sh "$WORK" fetch
```

This extracts the archive, compares it against a fresh Git archive
where available and reports any difference. Inspect any warnings.
It installs the pinned toolchain and retrieves the dependencies and
Mathlib cache without building the solution.

Disable network access in the VM before the check. Keep the paths,
permissions, files and user unchanged. From this directory run

```sh
nice -n 19 bash util/replay.sh "$WORK" check
```

The [script](util/replay.sh) uses [bubblewrap](util/bwrap.sh),
[the input and output checks](util/validate.py) and
[the axiom commands](util/PrintAxioms.lean). Look for Comparator
acceptance, a complete replay and axiom report for each target,
the final rechecks and `done`. The recorded check used a matching
dependency snapshot in place of this project's fetch phase.
The macOS branch uses [build.sb](util/build.sb) with one shared
write boundary for the checker and build. It was not exercised.
