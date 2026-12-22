---
name: polynomials/cook_2026_erdos_1041_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 1041.
created: 2026-12-22T05:42:17Z
updated: 2026-12-22T06:06:37Z
---

# polynomials/cook_2026_erdos_1041_lean/evidence

[[polynomials/cook_2026_erdos_1041_lean/_index|..]]

[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1041.

***

## Held source and comparison

[Will Cook's Plectis](https://github.com/wcook04/plectis-erdos/tree/0ee31b3a99ef93d2b679a427b474b23710597bad)
at `0ee31b3a99ef93d2b679a427b474b23710597bad` supplies a Lean
formalization of ani's [counterexample](../erdos_1041.md).
The [held archive](assets/erdos_1041_formalization.tar.gz) contains
all 14 Lean files in `lean/ErdosProblems/Erdos1041/Counterexample/`,
`lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, `REUSE.toml`
and `LICENSE`. It is a `git archive --format=tar --worktree-attributes`
of those paths compressed with `gzip -n`. There are no vendored
packages. The archive omits other programs, verification projects,
research papers and images, third-party material, documentation,
tests, scripts and unrelated Lean modules.

The [Apache-2.0 license](assets/comparator/LICENSE) and `REUSE.toml`
cover Cook's code. The adapted comparison credits Cook and the
Formal Conjectures authors and includes the latter's
[Apache-2.0 terms](assets/comparator/LICENSE-FormalConjectures).
The upstream [Problem 1041 statement](https://github.com/google-deepmind/formal-conjectures/blob/a01ad23474c14781e4f16f48f6e5a430895e10a0/FormalConjectures/ErdosProblems/1041.lean)
uses the Hausdorff measure of the path image. The project depends on
eight packages under Apache-2.0 and Cli under MIT. The script retrieves
these separately.

The repository's own comparisons cover other theorems. Plasma AI
prepared the [statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json) independently of
the reviewer and grader. The challenge imports only Mathlib. The script
adds the [two root libraries](assets/assembly/append.toml) to the
scratch Lake configuration and places the challenge, the configuration
and [solution import](assets/assembly/Solution.lean) at its root. The
import leads to `HausdorffLength` and through it to `Assembly`.
The proof modules and manifest stay unchanged. `Algebra.lean` and
`CatalogueAdapter.lean` are held outside the selected import graph.

See the [receipt](verify/replay_receipt.md) and
[graded statement review](verify/statement_fidelity/_index.md).

The review covers the explicit degree-seven polynomial at
$s=10^{-6}$, total variation, Hausdorff measure on connected sets
and the negative answer with root multiplicity. It finds full coverage
of Problem 1041. No other parameter value is part of the comparison.

## Reproduction

Use a disposable, credential-free machine. Use a non-root account,
four CPUs, 32 GiB of memory and enough disk for Mathlib and the builds.
Keep the source card and the shared reader in their repository paths.
Install elan, Git, Bash 5, Python 3.13, GNU coreutils and sed, gzip, jq,
zstd, unzip, curl, GMP, a C toolchain and flock. Put elan on `PATH`.
Use one build at a time. The recorded versions of Comparator and
lean4export use different Lean releases. Both releases must be available.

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
git -C "$MATHLIB_CACHE_TOOL" fetch -q --depth 1 --no-tags origin 5e932f97dd25535344f80f9dd8da3aab83df0fe6
git -C "$MATHLIB_CACHE_TOOL" checkout -q --detach FETCH_HEAD
test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = 5e932f97dd25535344f80f9dd8da3aab83df0fe6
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
a clean probe, Comparator acceptance, complete batch coverage,
a successful replay and an axiom print for each target and a final
`done` line. Reject any panic, exception or backtrace. A failed check
or a different statement invalidates that reproduction.
