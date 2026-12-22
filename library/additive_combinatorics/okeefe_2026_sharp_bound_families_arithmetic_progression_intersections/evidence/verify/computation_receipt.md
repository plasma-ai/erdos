---
name: additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt
title: Arithmetic supplement execution for Problem 272
desc: |
  Records the software, observed stage outputs and limits of a
  supervised execution of O’Keefe’s version 1 arithmetic supplement.
created: 2026-12-22T08:16:04Z
updated: 2026-12-22T08:16:04Z
---

***

## Subject

The role here is to reproduce and inspect execution of the author’s
checker. The input is Devin O’Keefe’s [version 1 supplement](../assets/Erdos272-verification-v1.zip)
for [Theorem 1.1](../../theorem_1_1.md), frozen as
`library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/assets/Erdos272-verification-v1.zip`.
The [source and reproduction instructions](../_index.md) identify the
licenses, commands and prerequisites. The execution covered `verify.py`,
`inventory.py`, `check/<stage>/check.py` and their dependencies, followed
by `review.py` on the full driver transcript.

## Observations

The run took place from 2026-12-22T06:00:43Z to 2026-12-22T08:07:19Z UTC on isolated 64-bit
Linux 7.3.4. It used CPython 3.12.10 with assertions enabled,
`rustc` 1.99.0 on `x86_64-unknown-linux-gnu` and `cc (Debian 12.2.0-14+deb12u1) 12.2.0`. Four stages
could overlap. The driver reported 7576.5 seconds. The separate
transcript check took 0.35 seconds.

The restricted probe, driver and separate transcript review exited
with status zero. The observer’s stream and saved copies agreed for
each phase. The driver matched all 302 listed files before and after
the computation. The extracted 303 members, including the inventory,
matched the source archive. The driver ended with
`All 13 verification stages passed.` The transcript review reported
`Transcript complete. Reported stage durations in seconds` and gave
the matching 13 durations.

The operator verified the clean extraction and read-only source files,
the prescribed interpreter and compiler, the isolated environment
and the phase exits. A separate inspection accounted for all 1,079
lines of the control, probe, driver and transcript-check records. The
controller and the local audit each exited successfully. After the
controller finished and the captured data matched, the launcher
explicitly terminated the disposable machine. Its immediate poll was
inconclusive. A later poll returned 137 for the terminated machine.
This status concerned the shutdown after all three phase exits.

| Stage | Scope | Observed last stage line | Files | Receipts | Seconds |
| --- | --- | --- | ---: | ---: | ---: |
| `initial` | Common point and orders 1–12 | `PASS initial` | 0 | 0 | 17.6 |
| `common` | Grid ideals, support, private triples | `PASS common` | 0 | 0 | 0.8 |
| `bridge` | Omitters, orders 15–675 | `PASS finite bridge` | 0 | 0 | 44.9 |
| `infinite` | Uniform and interval bounds | `PASS infinite ranges` | 0 | 0 | 512.8 |
| `star` | Large omitters at one site | `PASS unrestricted star` | 0 | 0 | 25.1 |
| `pairs` | Two-site transversals | `PASS transversal pairs` | 0 | 0 | 529.0 |
| `teen` | Orders 13–19 and shared triple bounds | `PASS teen` | 45 | 46 | 388.3 |
| `twenties` | Repeated triples and orders 20–27 | `twenties passed` | 14 | 14 | 330.6 |
| `three` | Links from 13 and triples from 28 | `PASS triples` | 0 | 0 | 3153.2 |
| `five` | Minimum at least five through 36 and five through 79 | `PASS minimum five` | 26 | 26 | 6101.0 |
| `six` | Minimum at least six, orders 37–79 | `Six check passed late` | 0 | 0 | 3856.0 |
| `four` | Minimum four, orders 28–79 and auxiliary checks | `Full minimum-four verification passed, cases 3221` | 0 | 0 | 7576.5 |
| `large` | Minimum at least four, orders 80–999 | `PASS large` | 7 | 7 | 3796.1 |

The time column gives each stage’s reported elapsed time. File counts
give distinct compressed inputs. `teen` uses `L13.xz` both in the example
and in the main check. The stated inventory and the transcript counts
are separate observations.

| Stage | Compressed bytes | Expanded bytes | Records | Terms or combinations |
| --- | ---: | ---: | ---: | ---: |
| `teen` | 13,465,156 | 171,318,281 | 5,804 | 2,491,294 |
| `twenties` | 28,431,060 | 291,838,517 | 4,882 | 4,068,801 |
| `five` | 26,231,100 | 39,028,840 | 648 | 2,366,187 |
| `large` | 2,642,972 | 37,768,239 | 323 | 357,168 |

The driver reported 92 files and emitted 93 individual certificate
receipts. A separate reading of all 92 XZ streams checked their names,
compressed lengths, complete decompression and expanded lengths.
They expand to 539,953,877 bytes. The record and term counts above
are those of the supplied inventory check.

The 13-site worked chart reported `250 914 18578 18592`. The explicit
progression enumeration gave `[458955, 617, 14028186, 29986]`.
The minimum-four stage reported 3,221 cases, including 38 auxiliary
cases and 1,020, 1,435 and 728 cases in its three columns from order
28 through 79. The seven large-order bands from 80 through 999
reported 323 ranges, 357,168 combinations and 175 pivots.

## Limits

The execution records what the supplied implementation emitted. Stage
output combines standard output and standard error, and the driver
decodes the text and normalizes newlines. Matching copies check the
transport from that point. The transcript review uses the author’s
own code. It cannot establish what silent subprocesses computed or
independently establish every assertion. The archive and the platform,
interpreter, compiler, runtime and execution environment remain trusted.

The prescribed arithmetic uses integers and rationals. The Rust builds
enable overflow checks. A separate review must justify the
correspondence to each mathematical claim, including division, shifts,
casts, resource limits, omitted cases and coverage of the infinite
ranges. This record gives no independent proof or claim verdict.
