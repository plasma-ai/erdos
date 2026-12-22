---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 790.
created: 2026-12-22T04:48:26Z
updated: 2026-12-22T05:33:55Z
---

# additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence

[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/_index|..]]

[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 790.

***

## Held source and comparison

The [source archive](assets/erdos_790_formalization.tar.gz) contains
6 selected files from
[lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents/tree/b30a2461d03f943f0c574537237cf39e61aa3a4e)
at `b30a2461d03f943f0c574537237cf39e61aa3a4e`. These are four proofs and the Apache
license and notice. The [Formal Conjectures archive](assets/formal_conjectures.tar.gz)
contains 292 selected files from
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53)
at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, the upstream revision
named in the source catalog. No site content or catalog material
is included.

The Formal Conjectures selection contains `AUTHORS`, `LICENSE`, the
compiler and Lake files, `FormalConjecturesForMathlib` and
`FormalConjecturesUtil` with their root modules, and only Problem
790 under `FormalConjectures/ErdosProblems`. Each archive uses
`git archive --format=tar` with the listed paths, followed by
`gzip -n`. The package checkouts are separate.

The Left to Solve submissions by 0xa2d provide the lower estimate
of Samuel Korsky and the consequences in parts II and III and the
near-linear variant. The upper estimate of Choi, Komlós and Szemerédi
is from caa1982's submission. The proofs correspond to submissions
154587, 154401, 154470 and 204382, all merged in December 2026.
Keep the [Apache license](assets/comparator/LICENSE),
[publisher notice](assets/comparator/NOTICE),
[attribution](assets/assembly/ATTRIBUTION) and
[HongJin HE notice](assets/assembly/NOTICE-He).

Plasma AI prepared the [statement](assets/comparator/Challenge.lean)
and [configuration](assets/comparator/comparator.json) independently
of the reviewer and grader. The challenge imports only Mathlib.
Append the [library declarations](assets/assembly/append.toml) to
the scratch Lake configuration and keep the manifest unchanged.
The reproduction script performs these steps.

The scratch `Solution.lean` imports `Solution.Lower` and
`Solution.Upper`. The four proof files have prefix
`proofs/Erdos790.erdos_790.`. The upper module is
`variants.upper_bound.lean` unchanged. The lower module is
`parts.iii.lean` followed by `assembly/LowerSuffix.lean`. This gives
the private lemma `l_lower_log_sq` the public name
`Erdos790Short.lower` and keeps `OMA.disproof`. Lines 4–337 of
`parts.ii.lean` and `variants.near_linear.lean` match those of
`parts.iii.lean`. The suffix includes each declaration from line
338 onwards with the colliding name `OMA.solution` changed to
`OMA.ratio` and `OMA.near_linear` respectively. The proof bodies
are unchanged. The upper target is `OMA.E790.main`. The added
solution library enables the usual implicit binders, as for the
standalone submissions. All five types reach `Erdos790.l`,
`Erdos790.Guarantees` and `Erdos790.DistinctSubsetSumFree`.

See the [receipt](verify/replay_receipt.md) and
[graded statement review](verify/statement_fidelity/_index.md).

The review covers the shared definitions and all five statements.
The two subsidiary questions have answers yes and no respectively.
The two estimates leave a logarithmic factor. Only the upper half of
the 1975 result is a direct target. The implication of its lower
estimate from the stronger bound is separate.

## Reproduction

Use a disposable, credential-free machine. Use a non-root account,
four CPUs, 32 GiB of memory and enough disk for Mathlib and the builds.
Keep the source card and the shared reader in their repository paths.
Install elan, Git, Bash 5, Python 3.13, GNU coreutils and sed, gzip, jq,
zstd, unzip, curl, GMP, a C toolchain and flock. Put elan on `PATH`.
Use one build at a time.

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
git -C "$MATHLIB_CACHE_TOOL" fetch -q --depth 1 --no-tags origin 0df444a360eaa60ab8c11dca51a86af692955474
git -C "$MATHLIB_CACHE_TOOL" checkout -q --detach FETCH_HEAD
test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = 0df444a360eaa60ab8c11dca51a86af692955474
env -C "$MATHLIB_CACHE_TOOL" LEAN_NUM_THREADS=4 nice -n 19 flock -n "$MATHLIB_CACHE_TOOL/cache-build.lock" lake build cache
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
