---
name: divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 1054"
desc: |
  Comparator, kernel replay and axiom checks for Problem 1054 on 22 December
  2026.
created: 2026-12-22T03:06:45Z
updated: 2026-12-22T03:06:45Z
---

# Linux replay for Problem 1054

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 1054.

## Inputs

The [archive](../assets/erdos_1054_formalization.tar.gz) holds
[linrock/math-proofs](https://github.com/linrock/math-proofs)
at `0917cd01090b52088aa82b09c8c84689047b8171`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-10-05-000005-v1`.

- Challenge `erdos-1054/Challenge.lean`
- Solution `erdos-1054/Solution.lean`

Lean `4.35.0-rc2` at
`11acb17ec6b07a8f9e9173e6845197929540936b` and Lake `5.0.0-src+11acb17`
used the following revisions. All checkouts matched the manifest.

| Package | Revision |
| --- | --- |
| plausible | `e50948299c4dc4a4c21b1c34b6a6a4fddc19f912` |
| LeanSearchClient | `95e037bfdc31d3916ac615446847fb01960e2719` |
| importGraph | `10930f8138f0462dbd744a91fc03a16fae0e046f` |
| proofwidgets | `4c70ac059693669e5756e32a7a94b57ee1e99dc5` |
| aesop | `75d936c7af167cc93fac0d31237682fc2204591d` |
| Qq | `786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334` |
| batteries | `ed9b316aabe389fec1ef43c3326ab48c7e59be42` |
| Cli | `2842b9871b04862f944c032e34052cb9448ccb71` |
| mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` |

Comparator and lean4export were built from the toolchain tag
`v4.35.0-rc2`. Comparator used landrun under a user systemd manager.
A separate test confirmed the restriction on Unix sockets.

| Tool | Revision |
| --- | --- |
| Comparator | `32bd61da1d68fbaa310234964e9b820b03a0f82f` |
| lean4export | `6cea97789dc088ea47fcea15692db85685aedac5` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Build and isolation

The check ran in an offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

The [script](../util/replay.sh) can fetch all inputs independently.
The check used a fresh extraction and a snapshot of the dependency
fetch for Problem 60. No project module was built in that fetch.
The launcher compared the toolchain and the names, sources and
revisions of all packages before using the cache.

The script compared the source outside the project's `.lake` directory
with the archive, including executable bits. The modules, targets,
definitions and permitted axioms matched `comparator.json`.
Comparator built the challenge and solution. The challenge contains
placeholders for the requested proofs. Only the solution supplies the
proofs checked here. The launcher rechecked the sources, manifest
and configuration after replay.

Lake reported 8,932 jobs for the challenge and 8,979 for the solution.
The two tool builds reported 16 and 6 jobs.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The configuration also requested NanoDa. Comparator reported
`nanoda kernel accepts the solution`.

Comparator started at 02:24:17 UTC. The axiom check finished at
03:06:34 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos1054.Palomar.answer_i` | 02:40:33 | 78,923 | 1,499 | 91,243 |
| `Erdos1054.Palomar.answer_ii` | 02:42:22 | 78,946 | 2,026 | 90,797 |
| `Erdos1054.Palomar.answer_iii` | 02:44:10 | 79,020 | 2,335 | 91,271 |
| `Erdos1054.Palomar.official_answer_i` | 02:45:59 | 78,924 | 1,499 | 92,154 |
| `Erdos1054.Palomar.official_answer_ii` | 02:47:49 | 78,947 | 2,026 | 92,113 |
| `Erdos1054.Palomar.official_answer_iii` | 02:49:39 | 79,021 | 2,335 | 90,489 |
| `Erdos1054.Palomar.limsup_on_every_density_one` | 02:51:28 | 79,031 | 2,335 | 90,735 |
| `Erdos1054.Palomar.odd_subtype_limsup` | 02:53:16 | 79,009 | 2,206 | 90,273 |
| `Erdos1054.Palomar.f_undefined_at_2` | 02:55:04 | 6,767 | 779 | 1,700 |
| `Erdos1054.Palomar.f_undefined_at_5` | 02:55:19 | 6,852 | 779 | 1,783 |
| `Erdos1054.Palomar.quantitative_odd_sharp_second_moment_logarithmic_endpoint` | 02:55:35 | 78,948 | 2,328 | 91,693 |
| `Erdos1054.Palomar.quantitative_odd_sharp_second_moment_logarithmic_endpoint_eventual_count` | 02:57:24 | 78,950 | 2,266 | 100,296 |
| `Erdos1054.Palomar.quantitative_odd_almost_full_three_plus_epsilon` | 02:59:22 | 78,950 | 2,375 | 93,691 |
| `Erdos1054.Palomar.quantitative_odd_pure_power_six` | 03:01:14 | 78,895 | 1,916 | 91,522 |
| `Erdos1054.Palomar.small_ratio_count_le_cubic` | 03:03:04 | 20,447 | 1,674 | 10,108 |
| `Erdos1054.Palomar.small_ratio_upper_density_le_cubic` | 03:03:28 | 20,463 | 1,896 | 10,472 |
| `Erdos1054.Palomar.littleO_on_subtype_imp_represented_density_zero` | 03:03:53 | 20,559 | 2,024 | 10,455 |
| `Erdos1054.Palomar.f_sigma_le` | 03:04:18 | 7,140 | 779 | 1,847 |
| `Erdos1054.Palomar.frequently_represented_small_ratio` | 03:04:33 | 67,843 | 1,354 | 57,667 |
| `Erdos1054.Palomar.cofactor_two_lower_density_eq_even_aliquot` | 03:05:47 | 19,174 | 1,635 | 7,048 |
| `Erdos1054.Palomar.cofactor_two_upper_density_eq_even_aliquot` | 03:06:09 | 19,265 | 1,633 | 7,215 |

For each target the shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
reported `RESULT: PASS`. The kernel replayed the complete dependency
closure into an empty environment. No unsafe or partial constant was
skipped. Both the replay and `#print axioms` gave exactly `propext`,
`Classical.choice` and `Quot.sound`. The target type matched the
challenge. All constants in the statement closure passed the comparison
of types, universe parameters and the values of definitions and opaque
constants. The comparison does not compare theorem proofs. For recursors
it compares the number of rules, without comparing rule bodies.

## Scope

The checks certify the formal statements at the source revisions above.
The [graded statement review](statement_fidelity/_index.md) addresses
their relation to the question and the limits of the conclusions.
