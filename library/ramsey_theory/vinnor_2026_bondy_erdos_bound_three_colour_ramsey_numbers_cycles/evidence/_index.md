---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence
desc: |
  Lean source, reproduction and review records for Problem 556.
created: 2026-12-22T04:48:08Z
updated: 2026-12-22T05:02:36Z
---

# ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence

[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/_index|..]]

[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 556.

***

## Sources and scope

The [held archive](assets/erdos_556_formalization.tar.gz) contains
174 files of [vinnor/proof-ledger](https://github.com/vinnor/proof-ledger/tree/76eb2acc6d9888f388fe8d6e65523c21ba123f00) at
`76eb2acc6d9888f388fe8d6e65523c21ba123f00`. It is the selected Git archive
at that revision, compressed with `gzip -n`. Lake fetches external
dependencies separately.

The archive contains `LICENSE` and the complete Lean project under
`erdos/erdos-556/lean`. It excludes the manuscript, fonts, other
projects, scripts and records outside this directory. The project
retains its [MIT license](assets/comparator/LICENSE), copyright 2026
vinnor. The account vinnor directed the work and credits a team of
Astra agents with the Lean formalization. The comparison uses the
implicit Init import, seven declarations from `Erdos556/Spec.lean`
and the theorem header in `Erdos556/Main.lean`.

Plasma AI prepared the [standalone comparison](assets/comparator/Challenge.lean)
by replacing the proof with a placeholder. The [configuration](assets/comparator/comparator.json)
selects `Erdos556.erdos_556` from
`Erdos556.Main` without importing the solution into the
challenge. The [receipt](verify/replay_receipt.md) records the check.

The graded review finds a full match to the modified Statement for
every length at least four. The original Statement has only partial
coverage if it includes triangles. The target is the upper bound for
simple monochromatic cycles, with chords allowed. It makes no claim
about a matching lower bound.

The [review and grade](verify/statement_fidelity/_index.md) identify
the frozen mathematical text and limits of the comparison.

## Reproduction

Use a disposable x86-64 Linux VM without credentials or host mounts.
Allow four CPUs, 32 GiB of RAM and space for Mathlib and the build.
Use an unprivileged account and keep the evidence and shared reader at
their original paths in a Git checkout. Install Git, Bash, Python 3.13,
jq, gzip, tar, curl, unzip, zstd, GMP, a C toolchain, GNU coreutils,
flock, elan and Go 1.24.0. Put the elan binaries on `PATH`. Use a kernel
supporting strict Landlock and a systemd user manager with a session bus,
`NoNewPrivileges` and `RestrictAddressFamilies`.

Set `MATHLIB_CACHE_TOOL` and `WORK` to two unused absolute paths
outside the repository. Keep the same paths through both phases and
run one build at a time. From the evidence directory prepare the
Mathlib cache tool and run the networked fetch.

```sh
git clone -q --depth 1 --branch v4.33.1 https://github.com/leanprover-community/mathlib4 "$MATHLIB_CACHE_TOOL"
test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = 0df444a360eaa60ab8c11dca51a86af692955474
env -C "$MATHLIB_CACHE_TOOL" LEAN_NUM_THREADS=4 nice -n 19 lake build cache
export MATHLIB_CACHE_TOOL
nice -n 19 bash util/replay.sh "$WORK" fetch
```

The [fetch helper](util/fetch.sh) extracts the held source, compares it
with a fresh Git archive where available, and prepares the dependencies,
cache and verifier sources. Inspect any comparison warning. The check
uses the held bytes even if the upstream comparison differs.

Start a fresh VM from that filesystem with the network disabled. Keep
the same user and paths. Require no IPv4 or IPv6 default route or
globally scoped address. Keep the local session bus available. Run

```sh
systemctl --user set-environment LEAN_NUM_THREADS=4
nice -n 19 bash util/replay.sh "$WORK" check
```

The [script](util/replay.sh) uses [landrun.sh](util/landrun.sh) and
[validate.py](util/validate.py). Require a successful exit, Comparator
acceptance, `RESULT: PASS`, a three-axiom report and the final `done`
line. Retain the entire output.

On macOS use GNU coreutils first on `PATH` and install flock. Use the
same two phases in a disposable environment without credentials. Omit
the systemctl command. The check invokes [mac.sh](util/mac.sh) under
[build.sb](util/build.sb). The profile denies the network and confines
file writes to the work tree and the listed devices. It allows reads.
The stand-in for Landrun does not isolate the build from the verifier.
Only the Linux path was exercised in this record.
