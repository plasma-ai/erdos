---
name: additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/replay_receipt
title: "Linux replay for Problem 66"
desc: |
  Comparator, kernel replay and axiom checks for Problem 66 on 22 December
  2026.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T02:48:27Z
---

# Linux replay for Problem 66

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the registered
targets for Problem 66.

## Inputs

The [archive](../assets/erdos_66_formalization.tar.gz) holds
[F1Justin/MathLab](https://github.com/F1Justin/MathLab)
at `c10dd69e2898d285a6b277aa6172b3d72cf417b5`.
The source files match the two SHA-256 digests registered in
`PALOMAR-2026-12-14-000045-v1`.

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

Lake reported 2,037 jobs for the challenge and 4,025 for the solution.
The two tool builds reported 16 and 6 jobs.

## Verdicts

Comparator reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

Comparator started at 02:39:01 UTC. The axiom check finished at
02:47:08 UTC. Each row gives the start of the individual replay in
UTC, the constant counts in the proof and statement closures and
the time spent on kernel replay in milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos66.prescribed_ncard` | 02:41:46 | 76,337 | 2,163 | 55,501 |
| `Erdos66.sumRep_eq_ncard` | 02:42:49 | 7,266 | 827 | 1,221 |
| `Erdos66.prescribed_sumRep` | 02:42:55 | 76,346 | 2,034 | 55,434 |
| `Erdos66.erdos_66` | 02:43:57 | 76,347 | 2,033 | 55,746 |
| `Erdos66.prescribed_unordered` | 02:45:00 | 76,340 | 1,994 | 55,486 |
| `Erdos66.prescribed_strict` | 02:46:03 | 76,345 | 1,994 | 55,459 |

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
