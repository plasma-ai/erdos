---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence
desc: |
  Lean source, reproduction and review records for Problem 824.
created: 2026-12-22T04:43:54Z
updated: 2026-12-22T04:48:32Z
---

# arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/_index|..]]

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/_index|verify/]]: Kernel replay and two graded statement reviews for Problem 824.

***

## Source and comparison

The [held archive](assets/erdos_824_formalization.tar.gz) contains
all 1,007 files of [cadamcat/equal-divisor-sums-lean4](https://github.com/cadamcat/equal-divisor-sums-lean4/tree/6280393739de142f3c54160ce7083110ed55f194) at
`6280393739de142f3c54160ce7083110ed55f194`. It is the full `git archive`
of that revision compressed with `gzip -n`. Nothing was omitted.
Lake dependencies are prepared separately.

Yao Xu's Apache-2.0 project supplies `Challenge.lean` and
`comparator.json` at the archive root. Keep `NOTICE`, `THIRD_PARTY.md`
and the MIT license for the port under `Erdos824/LiZhuang/` with the
source. The 826 files from `Erdos821` support this proof. They do not
include that project's own final theorem.

The archive provides both comparison files.
The [receipt](verify/replay_receipt.md) covers the selected targets
from `Erdos824` against `Challenge`.
The [first review](verify/statement_fidelity/_index.md) covers the
problem and claim excerpts. The
[second graded review](verify/statement_fidelity/erdos_824/_index.md)
also covers the full Statement on the result page. Both confirm the
count of increasing coprime pairs with equal divisor sums and the
passage from natural to real cutoffs. Neither assesses a separate
supply theorem or another problem.

## Reproduction

Use a disposable, credential-free machine. Use a non-root account,
four CPUs, 32 GiB of memory and enough disk for Mathlib and the builds.
Keep the source card and the shared reader in their repository paths.
Install elan, Git, Bash 5, Python 3.13, GNU coreutils and sed, gzip, jq,
zstd, unzip, curl, GMP, a C toolchain and flock. Put elan on `PATH`.
Rust and Cargo 1.92.0 are required for NanoDa. Use one build at a time.

On Linux use x86-64, Go 1.24.0, iproute2, strict Landlock and a systemd
user manager with a session bus, `RestrictAddressFamilies` and
`NoNewPrivileges`. On macOS put the GNU programs first on `PATH`.
The [profile](util/build.sb) denies networking and allows writes to
the scratch folder and the listed devices. It allows reads. Comparator's
stand-in on macOS does not isolate the proof build from the verifier.

Choose two new, absolute paths outside the repository for
`MATHLIB_CACHE_TOOL` and `WORK`. From the evidence directory, prepare
the cache utility in its own checkout. Run the networked fetch.

```sh
git init -q --template= "$MATHLIB_CACHE_TOOL"
git -C "$MATHLIB_CACHE_TOOL" remote add origin https://github.com/leanprover-community/mathlib4.git
git -C "$MATHLIB_CACHE_TOOL" fetch -q --depth 1 --no-tags origin d13f23b723b8a846827a245b89c10fc7d3f11612
git -C "$MATHLIB_CACHE_TOOL" checkout -q --detach FETCH_HEAD
test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = d13f23b723b8a846827a245b89c10fc7d3f11612
env -C "$MATHLIB_CACHE_TOOL" LEAN_NUM_THREADS=4 nice -n 19 lake build cache
export MATHLIB_CACHE_TOOL
nice -n 19 bash util/replay.sh "$WORK" fetch
```

The [script](util/replay.sh) compares the held tree with the pinned
upstream archive when reachable. Inspect any warning. A difference
does not prevent checking the held source. Fetch prepares the packages,
toolchains and caches without building the proof.

Disable networking outside the guest before running the offline check.
Keep the same filesystem, paths and account. On Linux require no default
routes or globally scoped addresses. Leave the user manager available.
The [check](util/check.sh) uses the [source and log validator](util/validate.py)
and on Linux the [strict wrapper](util/landrun.sh).

```sh
nice -n 19 bash util/replay.sh "$WORK" check
```

Retain the whole output and inspect warnings. Require a zero exit,
Comparator acceptance, a successful replay and axiom print for each
target and a final `done` line. A failed check or a different statement
invalidates that reproduction.
