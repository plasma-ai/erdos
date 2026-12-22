---
name: integer_sequences/xu_2026_erdos_689_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 689.
created: 2026-12-22T03:21:53Z
updated: 2026-12-22T03:39:11Z
---

# integer_sequences/xu_2026_erdos_689_lean/evidence

[[integer_sequences/xu_2026_erdos_689_lean/_index|..]]

[[integer_sequences/xu_2026_erdos_689_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 689.

***

The [held tree](assets/erdos_689_formalization.tar.gz) contains all
198 files of [linrock/math-proofs](https://github.com/linrock/math-proofs)
at `54f272582dd71321ab9d458663d675edd3d0a463`. It was made by
`git archive` and `gzip -n`. The Lean project is in `erdos-689/`.

The root `LICENSE` grants the MIT License for Linmiao Xu's work,
copyright 2026 Linmiao Xu. Third-party material retains its own terms.
See `erdos-689/THIRD_PARTY.md` and the MIT and Apache 2.0 licenses,
notice and Goldbach compatibility patch in `erdos-689/third_party/`.
The project includes its source inventory in `source-manifest.json`.

## Reproduce the Linux check

Use a fresh x86-64 Linux VM with no secrets or host mounts. Install
Git LFS and materialize the archive in a checkout. Use an unprivileged
account with a running systemd user manager, cgroup delegation and a
kernel supporting the pinned landrun's strict Landlock policy. The
[adapter](util/landrun.sh) must be executable. Allow four CPUs and
32 GiB of memory for the check. Some Lean modules set a 24 GiB limit.

The run used Debian with GNU coreutils, Bash, tar, gzip, sed, grep,
find, flock, Git, curl, CA certificates, zstd, xz, unzip, jq, Python 3,
build-essential, libgmp-dev, libseccomp-dev and systemd with a user
D-Bus session. Install elan 4.2.3, Go 1.24.0 and Rust with Cargo 1.92.0.
Put their bin directories on `PATH`. Start the user manager at nice 19.
Use one build at a time.

From this evidence directory, set `WORK` to a fresh absolute path
outside the checkout. Run the networked phase of the
[script](util/replay.sh) on its own.

```sh
export WORK="$HOME/erdos689"
nice -n 19 bash util/replay.sh "$WORK" fetch
```

It extracts the archive, compares it with a fresh Git archive if
available, installs the Lean toolchains and fetches packages, the
Mathlib cache and tool dependencies. A failed or differing upstream
comparison is a warning. Check that it reports a match. The fetch
must build no project module.

Start a second VM from the fetched filesystem with networking disabled.
Preserve the same user, paths, home and caches. Check that no default
route remains. With the same `PATH`, in the same evidence directory,
use the account's systemd session to run the offline phase.

```sh
export WORK="$HOME/erdos689"
systemctl --user set-environment LEAN_NUM_THREADS=4
nice -n 19 bash util/replay.sh "$WORK" check
```

The [validator](util/validate.py) compares the source tree with the
archive and checks the target, verdicts and axioms. The script exits
nonzero on a failed proof check. Require a successful exit after
`RESULT: PASS`, the axiom print and the final `done` line. The
[receipt](verify/replay_receipt.md) gives the build, its limits,
the checks specific to this run and the measured times.
