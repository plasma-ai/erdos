---
name: arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence
desc: |
  Lean source, reproduction and review records for Problem 1144.
created: 2026-12-22T05:15:56Z
updated: 2026-12-22T05:33:55Z
---

# arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence

[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/_index|..]]

[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1144.

***

## Source and scope

The [archive](assets/erdos_1144_formalization.tar.gz) holds all 627 files
of Sigurd Høystad's [Erdos1144 v1.0.0](https://github.com/saasom/Erdos1144/tree/a0050daf4bf4992355b5ab189ee9c75cd44795a3), published on
6 September 2026 at `a0050daf4bf4992355b5ab189ee9c75cd44795a3`.
It is `git archive` of that commit compressed with `gzip -n`. No files
are omitted. Lake obtains the dependencies separately. The submission
credits GPT 6 Astra, GPT 5.6 Sol Pro and Fable 5 for assistance.

The development and vendored sources carry [Apache 2.0](assets/comparator/LICENSE)
notices. The archive preserves `LICENSE`, `CITATION.cff`,
`THIRD_PARTY_NOTICES.md`, the original source headers and the external
license texts. The [additional notice](assets/NOTICE) credits the shared
Problem 520 development and its extensions, the PrimeNumberTheoremAnd
and LeanArchitect sources adapted from v4.29.0, the sieve code of
Arend Mellendijk and the DocGen4 routines credited to Henrik Böving.
The porting record is `Erdos/Problem520/External/PNT_PROVENANCE.md`.
The third-party list names a separate `BrunTitchmarsh.lean` that
is absent from the published tree.

Plasma AI adapted the [comparison statement](assets/comparator/Challenge.lean)
from `Model.lean`, `Statistics.lean`, `Targets.lean` and `Final.lean`
under `Erdos/Problem1144/`. See the [adaptation notice](assets/comparator/NOTICE).
The statement imports nine Mathlib modules directly. Its theorem proof
is a placeholder. The [configuration](assets/comparator/comparator.json)
selects only `Erdos.Problem1144.erdos1144` in
`Erdos.Problem1144.Final`. The [receipt](verify/replay_receipt.md)
records the comparison, replay and direct axiom print.

The graded statement review covers the full Problem 1144 Statement and
the claim, plus the statement and definitions in the proposed result
page `erdos1144.md`. The comparison concerns the almost sure infinite positive
limsup of the normalized sums of the completely multiplicative random
sign function.

The [review and grade](verify/statement_fidelity/_index.md) concern
the statement. The verification does not cover the 5 September draft,
the written proof guide, another problem's result, or the separate
question about weighted sums.

## Reproduction

Use a disposable machine without credentials or host mounts. Work as an
unprivileged user. Materialize the archive with Git LFS and keep the
evidence and shared reader in their original paths in a Git checkout.
Set `WORK` to a fresh absolute path outside the repository. Install
Bash, Git, Python 3.13, curl, zstd, unzip, a C toolchain, GMP, and
elan 4.5.0 with its binaries on `PATH`. Run one build at a time.

For the Linux route use x86-64, a kernel with Landlock, iproute2,
and a systemd user manager with a session bus and support for
`NoNewPrivileges` and `RestrictAddressFamilies`. Build
[landrun](https://github.com/Zouuup/landrun/tree/811cfff51ceaf3d9843708aa6d22e9b84ccac8b4)
at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` with Go 1.24.0.
From its source root run the following command and put the resulting
binary on `PATH`.

```sh
GOTOOLCHAIN=local CGO_ENABLED=0 go build -p 4 -mod=readonly -o landrun ./cmd/landrun
```

From this evidence directory fetch the dependencies with the network
enabled. Read any warning about a difference from a fresh Git archive
or an unavailable source. The held archive supplies the project.

```sh
nice -n 19 bash util/replay.sh "$WORK" fetch
```

For the Linux check start a fresh VM from the fetched filesystem with
networking disabled, no default routes and no globally scoped addresses.
Keep the same paths and user. Leave at least 32 GiB and 100,000 free
inodes initially. Run `systemctl --user set-environment LEAN_NUM_THREADS=4`
before the check. The alternative macOS route needs `sandbox-exec`
and the [sandbox profile](util/build.sb). It restricts writes and
networking for the check commands, with no Landlock protection between
the solution build and the checker.

From this evidence directory run

```sh
nice -n 19 bash util/replay.sh "$WORK" check
```

The [script](util/replay.sh) uses the [sandbox adapter](util/landrun.sh)
and [validator](util/validate.py). It reuses the fetched source tree.
Require Comparator acceptance, `RESULT: PASS` for the target,
its axiom print and the final `done` marker. The receipt describes
the recorded Linux launcher and its additional checks.
