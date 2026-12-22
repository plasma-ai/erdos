---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/replay_receipt
title: "Linux replay for Problem 524"
desc: |
  Comparator, kernel replay and axiom checks for Problem 524 on 22 December
  2026.
created: 2026-12-22T02:55:37Z
updated: 2026-12-22T02:55:37Z
---

# Linux replay for Problem 524

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 524.

## Inputs

The [archive](../assets/erdos_524_formalization.tar.gz) holds
[saasom/Erdos524](https://github.com/saasom/Erdos524)
at `e8cc36f25e1e074690e341a2b01b7348cf9f2dcf`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-12-09-000027-v1`.

- Challenge `Challenge.lean`
- Solution `Solution.lean`

Lean `4.35.0` at
`eb6cafb7290e8bd5f2937522d8d804f58f02bafc` and Lake `5.0.0-src+eb6cafb`
used the following revisions. All checkouts matched the manifest.

| Package | Revision |
| --- | --- |
| mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| plausible | `dfa4f38190d07c37e315953e08b90fe2d95b3c24` |
| LeanSearchClient | `d6b4c7be5be75ec4917c873ac50c756dc1436372` |
| importGraph | `a41f0e9a4dea23188ea9cc1c41ac9f8bbafe0b93` |
| proofwidgets | `df72b022e558978a1c50264cfc4d7fec86fa8e04` |
| aesop | `4a174c490d8707121c4a9290800489f105d85e07` |
| Qq | `dce0ad79c486cb1fb504af04f953c3466b0c6db8` |
| batteries | `66e469188fe07963e5cf666c7d4433f45b8131c5` |
| Cli | `c24fe6078c630e89b489bffe59b3e20ac30d12c8` |

Comparator and lean4export were built from the toolchain tag
`v4.35.0`. Comparator used landrun under a user systemd manager.
A separate test confirmed the restriction on Unix sockets.

| Tool | Revision |
| --- | --- |
| Comparator | `e3dcf3083fc53d44b27a4431fabf7d43181583f5` |
| lean4export | `5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Build and isolation

The check ran in an offline Modal VM on Linux 7.3.4, x86-64.
The network was disabled at creation. The VM had no external network
interface and could not resolve `github.com`. The request was for four
CPUs and 32 GiB of memory. The check ran as an unprivileged user
with `LEAN_NUM_THREADS=4`. Comparator controls its own child processes.

The [script](../util/replay.sh) can fetch all inputs independently.
The check used a fresh extraction and a snapshot of the dependency
fetch for Problem 52. No project module was built in that fetch.
The launcher compared the toolchain and the names, sources and
revisions of all packages before using the cache.

The script compared the source outside the project's `.lake` directory
with the archive, including executable bits. The modules, targets,
definitions and permitted axioms matched `comparator.json`.
Comparator built the challenge and solution. The challenge contains
placeholders for the requested proofs. Only the solution supplies the
proofs checked here. The launcher rechecked the sources, manifest
and configuration after replay.

Lake reported 2,597 jobs for the challenge and 9,163 for the solution.
The two tool builds reported 16 and 6 jobs.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

Comparator started at 02:39:08 UTC. The axiom check finished at
02:55:19 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos.Problem524.erdos524_upperEnvelope` | 02:42:57 | 58,990 | 4,187 | 53,612 |
| `Erdos.Problem524.erdos524_theta1_bounds` | 02:44:03 | 68,357 | 4,191 | 71,570 |
| `Erdos.Problem524.erdos524_theta1_liminf` | 02:45:27 | 68,366 | 4,193 | 71,800 |
| `Erdos.Problem524.erdos524_theta1` | 02:46:51 | 68,489 | 4,196 | 71,566 |
| `Erdos.Problem524.erdos524_theta1_exact_liminf` | 02:48:15 | 68,446 | 4,193 | 71,602 |
| `Erdos.Problem524.erdos524_exactConstant` | 02:49:39 | 68,565 | 4,196 | 71,716 |
| `Erdos.Problem524.erdos524_lowerEnvelope_bounds` | 02:51:03 | 68,359 | 4,190 | 71,538 |
| `Erdos.Problem524.erdos524_lowerEnvelope` | 02:52:27 | 68,368 | 4,187 | 71,249 |
| `Erdos.Problem524.erdos524` | 02:53:51 | 68,491 | 4,190 | 71,577 |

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
