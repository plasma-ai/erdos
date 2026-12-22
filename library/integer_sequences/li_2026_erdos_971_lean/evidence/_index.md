---
name: integer_sequences/li_2026_erdos_971_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 971.
created: 2026-12-22T04:34:10Z
updated: 2026-12-22T04:48:32Z
---

# integer_sequences/li_2026_erdos_971_lean/evidence

[[integer_sequences/li_2026_erdos_971_lean/_index|..]]

[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/_index|verify/]]: Kernel replay and two graded statement reviews for Problem 971.

***

## Source and comparison

The [held archive](assets/erdos_971_formalization.tar.gz) contains
all 36 files of [daizisheng/erdos-971-lean](https://github.com/daizisheng/erdos-971-lean/tree/5221258c2b44143832605ee77378224b9bbe8685) at
`5221258c2b44143832605ee77378224b9bbe8685`. It is the full `git archive`
of that revision compressed with `gzip -n`. Nothing was omitted.
Lake dependencies are prepared separately.

Shisheng Li's Apache-2.0 project credits Formal Conjectures for the
statement and identifies its external analytic inputs in `README.md`.
The vendor directory holds ten Lean files and its license. The
[comparison](assets/comparator/Challenge.lean) retains the definitions
in `Erdos971/Statement.lean` and the theorem header in `Erdos971/Main.lean`.
See the [license](assets/comparator/LICENSE).

Plasma AI prepared the standalone statement and its
[configuration](assets/comparator/comparator.json). The statement imports
only Mathlib. The preparer was separate from the reviewer and grader.
The [receipt](verify/replay_receipt.md) covers the selected targets
from `Erdos971.Main` against `Erdos971.Challenge`.
The [first review](verify/statement_fidelity/_index.md) covers the
problem and claim excerpts. The
[second graded review](verify/statement_fidelity/erdos_971/_index.md)
also covers the full statement on the result page. Both confirm
the strict lower bound on the least prime for a uniform positive
proportion of distinct reduced classes for all large moduli.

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
