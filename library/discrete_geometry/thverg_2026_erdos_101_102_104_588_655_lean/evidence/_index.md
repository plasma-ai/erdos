---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence
desc: |
  Lean source and Linux reproduction for Problems 98, 102 and 104.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:15:29Z
---

# discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|..]]

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/_index|verify/]]: Kernel replays and graded statement reviews for Problems 98, 102 and 104.

***

The [held source](assets/thverg_formalization.tar.gz) is the complete
[ThVerg tree](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean)
at `00f18792b3c6700af903d51ef5d4102b4d655fd7`.
The archive was made with `git archive` and `gzip -n`. Its 22 files
include the proofs, checks, papers, Lake files and Apache-2.0 license.
The project root is the archive root.

Each independent statement file identifies the extracts it adapts from
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures)
at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The two sources use
the same [Apache-2.0 license](assets/comparator/LICENSE). The challenges
import Mathlib alone. The original checks import the proofs, so they
cannot serve as independent statements.

The three checks must be separate because the proofs all declare
`OMA.solution`. Problem 98 also uses `NY.Lnd.G6` for existence.
The [verification records](verify/_index.md) list the targets and the
limits of each check. No checks of the other problems in this archive
are included here.

## Reproduce a check on Linux

Use a fresh x86-64 Linux virtual machine with no secrets or host mounts.
Give it four CPUs and 32 GiB of memory. Use an unprivileged account,
a systemd user manager with a D-Bus session, and a kernel supporting
the pinned landrun's strict Landlock policy. Materialize the Git LFS
archive and preserve the executable bit on the [adapter](util/landrun.sh).
Use Bash, GNU coreutils, flock, Git, tar, gzip, grep, sed, iproute2, jq,
Python 3.12 or later, curl, CA certificates, zstd, xz, unzip, a C/C++
toolchain, GMP and libseccomp development files. Put elan 4.2.3, Go
1.24.0, Rust and Cargo 1.92.0 on `PATH`. Start the user manager at
nice 19. Run one build at a time.

From this evidence folder use a fresh absolute scratch directory outside
the checkout. Set `N` to 98, 102 or 104. Prepare Mathlib's cache tool in
a separate clean checkout so that the fetch phase can use it directly.

```sh
set -eu
export N=98
export WORK="$HOME/geometry-$N"
export MATHLIB_CACHE_TOOL="$HOME/cache-tool-$N"
git clone -q --depth 1 --branch v4.33.1 \
    https://github.com/leanprover-community/mathlib4 "$MATHLIB_CACHE_TOOL"
test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = \
    0df444a360eaa60ab8c11dca51a86af692955474
env -C "$MATHLIB_CACHE_TOOL" LEAN_NUM_THREADS=4 nice -n 19 lake build cache
nice -n 19 bash util/replay.sh "$WORK" fetch "$N"
```

The [script](util/replay.sh) compares the held tree with a fresh Git
archive of the pinned source when reachable. It reports any difference
and continues with the held copy. Check that the trees agree. This phase
fetches the toolchains, pinned dependencies, Mathlib cache and verifier
inputs without building the proof or challenge.

Start another virtual machine from that filesystem with networking
disabled externally. Preserve the user, paths, tool caches and `PATH`.
In the same evidence folder restore `N` and `WORK` to the same values.

```sh
export N=98
export WORK="$HOME/geometry-$N"
systemctl --user set-environment LEAN_NUM_THREADS=4
nice -n 19 bash util/replay.sh "$WORK" check "$N"
```

Before building the challenge, the script tests both restricted Lean
commands on `Nat.add_zero`. It tests the printer after importing
Mathlib and again after Comparator builds the actual proof module.
The test outputs carry a `preflight` prefix. Require
the separate, unprefixed `RESULT: PASS` and axiom print for each actual
target and a zero exit after the final `done` line.
The [validator](util/validate.py)
requires the build and export of each module, both kernel verdicts,
a passing replay for every target and separate axiom prints. Each receipt
records the actual preparation of its input filesystem, which reused
dependencies already fetched at these revisions.
