---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence
desc: |
  Lean source, reproduction and review records for Problem 415.
created: 2026-12-22T04:13:18Z
updated: 2026-12-22T04:33:25Z
---

# arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence

[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/_index|..]]

[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 415.

***

## Sources and scope

The [held archive](assets/erdos_415_formalization.tar.gz) contains
16 files of [midhatn/jsp-000342-erdos415-lean](https://github.com/midhatn/jsp-000342-erdos415-lean/tree/97ec99b1de98660944c625dbc999b3eb895364a8) at
`97ec99b1de98660944c625dbc999b3eb895364a8`. It is the selected Git archive
at that revision, compressed with `gzip -n`. Lake fetches external
dependencies separately.

The archive contains the entire repository. Midhat Nashar
(`midhatn`) formalized the result. The source credits Erdős, Pollack,
Pomerance, Treviño and Chojecki for the mathematics. The project
retains its [MIT license](assets/comparator/LICENSE), copyright 2026
midhatn. The comparison imports the same six Mathlib modules and
retains fifteen declarations from `Erdos415/Defs.lean` and the
conjunction from `Erdos415.lean`.

Plasma AI prepared the [standalone comparison](assets/comparator/Challenge.lean)
by replacing the proof with a placeholder. The [configuration](assets/comparator/comparator.json)
selects `Erdos415.erdos_415_complete` from
`Erdos415` without importing the solution into the
challenge. The [receipt](verify/replay_receipt.md) records the check.

The graded review finds three negative answers under the supplied
conventions. The first question requires a positive constant, the
first two concern strict rankings and the third compares densities
with ties allowed. The conjunction includes the two second-order
expansions, recurrence, the finite test at 826 and the length-two
densities. The count of 15 rankings and the four individual totients
in the manuscript are outside the target.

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
