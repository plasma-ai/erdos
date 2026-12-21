---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2
title: Linux replay of Hartley's 18 Lean theorems
desc: |
  On 21 December 2026 both kernels accepted all 18 targets under Comparator.
  All 18 empty-environment replays passed with exactly the standard axioms.
created: 2026-12-21T03:10:22Z
updated: 2026-12-21T03:10:22Z
---

***

Plasma AI checked the 18 theorems of `palomar/Challenge.lean` in
[jon-hartley/brocard-ramanujan-erdos393](https://github.com/jon-hartley/brocard-ramanujan-erdos393)
at `d2b5a0b45561d0caf55f986a0fe3ad4dd3765498` on 21 December 2026 UTC.
This receipt covers the Linux run of the [reproduction script](../util/replay.sh).
The [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|macOS receipt]]
records a separate run on 20 December.

## Inputs

At 01:09:01 UTC, `fetch` extracted the [held archive](../assets/erdos_393_formalization.tar.gz)
into a fresh directory, fetched the public repository, and reported

```
the extracted tree matches git archive d2b5a0b45561d0caf55f986a0fe3ad4dd3765498
```

The compiler was Lean `4.35.0-rc2` at
`11acb17ec6b07a8f9e9173e6845197929540936b`, with Lake `5.0.0-src+11acb17`.
Each checkout matched its revision in `palomar/lake-manifest.json`.

| Package | Revision |
| --- | --- |
| mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` |
| plausible | `e50948299c4dc4a4c21b1c34b6a6a4fddc19f912` |
| LeanSearchClient | `95e037bfdc31d3916ac615446847fb01960e2719` |
| importGraph | `10930f8138f0462dbd744a91fc03a16fae0e046f` |
| proofwidgets | `4c70ac059693669e5756e32a7a94b57ee1e99dc5` |
| aesop | `75d936c7af167cc93fac0d31237682fc2204591d` |
| Qq | `786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334` |
| batteries | `ed9b316aabe389fec1ef43c3326ab48c7e59be42` |
| Cli | `2842b9871b04862f944c032e34052cb9448ccb71` |

The cache tool reported 8,915 files decompressed. The fetch phase built
no module of the held tree. The script fetched Comparator and lean4export
at `v4.35.0-rc2`.
Comparator's own manifest pinned the same lean4export revision.

| Tool | Revision |
| --- | --- |
| Comparator | `32bd61da1d68fbaa310234964e9b820b03a0f82f` |
| lean4export | `6cea97789dc088ea47fcea15692db85685aedac5` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Isolation and build

The two phases ran separately on Modal. The repository directory held the
archive, the script and the shared `Replay.lean` at the path it expects.
The offline VM started from a filesystem snapshot of the fetch VM, with
networking disabled. It had no external network interface and could not
resolve `github.com`. The check ran as an unprivileged user on Linux
7.3.4, x86-64, with 16 CPU cores requested and 64 GiB of memory.
The launcher set `LEAN_NUM_THREADS=16`. Comparator selects the environment
passed to its child processes and does not forward that setting to Lake.

The script checked the extracted source against the archive outside
`palomar/.lake` and validated the selection in `comparator.json`. The
archive, script and replay file passed byte checks before and after the
run. The challenge, solution, manifest and configuration matched the held
files at both checks. The tree's challenge matches the
[graded copy](../assets/statement_fidelity/Challenge.lean) byte for byte.

At 01:10:13 UTC the script began the offline builds. Lake reported
16 jobs for Comparator and 6 for lean4export. At 01:10:37 UTC
the script started Comparator with the built exporter and the pinned
toolchain's `nanoda_bin`. The systemd user service set
`RestrictAddressFamilies=~AF_UNIX`. A separate service with the same
setting failed to create a Unix socket with `EAFNOSUPPORT`.
Comparator used landrun built from source with Go 1.26.12. Landrun
restricts the child processes that Comparator launches. Other commands,
including the kernel replays, ran in the offline VM without landrun.
The checks rely on the toolchain, the fetched dependencies and the
integrity of the Mathlib cache.

Comparator built and exported `Challenge` first (8,932 build jobs).
The 18 placeholder warnings refer to that file's theorem statements.
No earlier step had built `Solution`. Comparator then built and exported
`Solution` (9,934 build jobs). It compared the 18 theorem statements
and the definitions `SpreadProduct`, `IsWindow` and `f393` in the
`BrocardErdos` namespace. Only `propext`, `Classical.choice` and
`Quot.sound` were permitted. Comparator exited zero and reported

```
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
```

## Kernel replays

From 01:52:47 UTC the script ran the shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
once per target, in order. Each replay ended `RESULT: PASS`. Lean replayed
the full proof closure in an empty environment with no unsafe or partial
constant skipped. Each type matched its challenge and every declaration
in the statement closure was identical. Both the closure listing and
`#print axioms` gave exactly `propext`, `Classical.choice` and `Quot.sound`
for every target. The script finished at 03:10:00 UTC with exit code zero.
Both phases used the script as written. The launcher added the offline
VM, the user service manager and the file and socket checks described above.

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `BrocardErdos.brocard_ramanujan` | 119,568 | 275 | Pass |
| `BrocardErdos.factorial_eq_two_consecutive` | 119,436 | 68 | Pass |
| `BrocardErdos.factorial_eq_three_consecutive` | 119,122 | 68 | Pass |
| `BrocardErdos.spread_one` | 119,438 | 518 | Pass |
| `BrocardErdos.spread_two` | 119,797 | 518 | Pass |
| `BrocardErdos.spread_eventually_false` | 119,054 | 519 | Pass |
| `BrocardErdos.f393_div_tendsto_one` | 119,270 | 1,497 | Pass |
| `BrocardErdos.f393_le_of_dvd` | 5,578 | 382 | Pass |
| `BrocardErdos.f393_gap_unbounded` | 5,584 | 382 | Pass |
| `BrocardErdos.f393_gap_upper` | 119,300 | 1,769 | Pass |
| `BrocardErdos.two_adic_window` | 9,060 | 436 | Pass |
| `BrocardErdos.pow2_window` | 7,390 | 346 | Pass |
| `BrocardErdos.factorial_mul_factorial_near` | 119,787 | 55 | Pass |
| `BrocardErdos.factorial_mul_factorial_finite` | 119,327 | 269 | Pass |
| `BrocardErdos.dabrowski_log` | 119,118 | 1,728 | Pass |
| `BrocardErdos.dabrowski_le` | 119,119 | 274 | Pass |
| `BrocardErdos.large_prime_factorial_add_one` | 119,110 | 1,741 | Pass |
| `BrocardErdos.large_prime_factorial_sub_one` | 119,114 | 1,741 | Pass |

## Scope

These checks establish the 18 statements as written in `Challenge.lean`.
The [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/_index|graded reviews]]
address the mathematical meaning of 13 of them. This run does not check
the paper's additional bounds, the five unreviewed statements against
the paper, the vendored development as a separate result or the later
revision registered by Palomar. It confers no numerical tier.
