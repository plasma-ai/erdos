---
name: additive_combinatorics/firsching_2026_erdos_789_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 789.
created: 2026-12-22T04:48:54Z
updated: 2026-12-22T05:33:55Z
---

# additive_combinatorics/firsching_2026_erdos_789_lean/evidence

[[additive_combinatorics/firsching_2026_erdos_789_lean/_index|..]]

[[additive_combinatorics/firsching_2026_erdos_789_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 789.

***

## Held source and comparison

The [source archive](assets/erdos_789_formalization.tar.gz) contains
239 selected files from
[mo271/formal-conjectures](https://github.com/mo271/formal-conjectures/tree/57a0dc60e2cc245b69870647d122fb851f72d8e4)
at `57a0dc60e2cc245b69870647d122fb851f72d8e4`.

The Formal Conjectures selection contains `AUTHORS`, `LICENSE`, the
compiler and Lake files, `FormalConjecturesForMathlib` and
`FormalConjecturesUtil` with their root modules, and only Problem
789 under `FormalConjectures/ErdosProblems`. Each archive uses
`git archive --format=tar` with the listed paths, followed by
`gzip -n`. The package checkouts are separate.

Moritz Firsching's development states the lower estimate of Samuel
Korsky. Keep the Formal Conjectures authors, copyright notices and
[Apache license](assets/comparator/LICENSE).

Plasma AI prepared the [statement](assets/comparator/Challenge.lean)
and [configuration](assets/comparator/comparator.json) independently
of the reviewer and grader. The challenge imports only Mathlib.
Append the [library declarations](assets/assembly/append.toml) to
the scratch Lake configuration and keep the manifest unchanged.
The reproduction script performs these steps.

The scratch `Solution.lean` imports
`FormalConjectures.ErdosProblems.«789»`. The selected lower bound
is at lines 907–909. The original problems library has
`warn.sorry = false` and `weak.google.answer = "always_true"`.
Other questions in the file include placeholders. The comparison
states the lower bound directly. The definition check traces the
type through `Erdos789.subsetSumThreshold` to
`Erdos789.IsSubsetSumSeparatingCard`.

See the [receipt](verify/replay_receipt.md) and
[graded statement review](verify/statement_fidelity/_index.md).

The review covers Korsky's asymptotic lower bound for integer sets
under the nonempty-subset convention. It treats the result as partial
for Problem 789. Straus's upper bound and the order of growth are
outside the selected theorem.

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
