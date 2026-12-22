---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 883.
created: 2026-12-22T04:25:26Z
updated: 2026-12-22T04:33:25Z
---

# extremal_graph_theory/hamilton_2026_erdos883_lean/evidence

[[extremal_graph_theory/hamilton_2026_erdos883_lean/_index|..]]

[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 883.

***

## Source and comparison

The [held archive](assets/erdos_883_formalization.tar.gz) contains
all 31 files of [hamiltoneyeinc/erdos883-lean](https://github.com/hamiltoneyeinc/erdos883-lean/tree/7309ba560c2096927bc793d872201b6924f1f811) at
`7309ba560c2096927bc793d872201b6924f1f811`. It is the full `git archive`
of that revision compressed with `gzip -n`. Nothing was omitted.
Lake dependencies are prepared separately.

Christopher Hamilton credits Jentges's method for the first part
and Sárközy's theorem for the second. The author claims formalization
credit and acknowledges AI assistance. The archive retains the
author's abbreviated Apache-2.0 license. The [comparison](assets/comparator/Challenge.lean)
credits the Formal Conjectures sources and includes the two selected
headers from `Erdos883/Main.lean` with definitions from `Erdos883/Defs.lean`.
Keep the [project license](assets/comparator/LICENSE) and the
[Formal Conjectures license](assets/comparator/LICENSE-FormalConjectures).

Plasma AI prepared the standalone statement and its
[configuration](assets/comparator/comparator.json). The statement imports
only Mathlib. The preparer was separate from the reviewer and grader.
The [receipt](verify/replay_receipt.md) covers the selected targets
from `Erdos883.Main` against `Challenge`.
The [graded review](verify/statement_fidelity/_index.md) covers the
mathematical statements.

The two grades cover the original odd-cycle question for every order
and the tripartite question for each fixed part size. The first also
implies the modified large-order question. The second gives no growth
rate for the part size.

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
git clone -q --depth 1 --branch v4.33.1 https://github.com/leanprover-community/mathlib4 "$MATHLIB_CACHE_TOOL"
test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = 0df444a360eaa60ab8c11dca51a86af692955474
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
