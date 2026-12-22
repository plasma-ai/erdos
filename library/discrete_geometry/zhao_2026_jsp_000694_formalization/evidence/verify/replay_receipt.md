---
name: discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/replay_receipt
title: "Linux replay for Problem 838"
desc: |
  Comparator, kernel replay and axiom checks for Problem 838 on 22 December
  2026.
created: 2026-12-22T03:33:53Z
updated: 2026-12-22T03:33:53Z
---

# Linux replay for Problem 838

***

## Inputs and environment

On 22 December 2026 UTC the Linux check used the
[held archive](../assets/erdos_838_formalization.tar.gz) of
[Drag0ndddd1118/jsp-000694-formalization](https://github.com/Drag0ndddd1118/jsp-000694-formalization/tree/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb)
at `1c3a5374356c07bbdb8499d75fa7e12dd324e2fb`. The preparation check matched
it byte for byte to the compressed Git archive regenerated from the
pinned source repository. The shared networked fetch compared the Problem 213 archive with
its upstream revision. It made no second upstream comparison for
Problem 838.

The fetch ran in a separate networked virtual machine using Problem
213's project. It prepared the verifier dependencies and Mathlib cache
(8,908 files) without building any module of that project. The check
started in a fresh machine from that filesystem snapshot, with the
network blocked. The check found no IPv4 or IPv6 default route and
could not resolve `github.com`. The system was Linux 7.3.4 on x86-64
with four CPUs requested and 32 GiB of RAM. The user service probe
reported uid 1000, nice 19 and four Lean threads.

The check extracted the held archive into a fresh source directory.
It matched the toolchain and all nine package records with the fetch
project before moving only the package directory into this project's
`.lake`. It checked the package sets, origins, revisions and tracked
files for the project and both verifiers. These are the project pins.

| Package | Revision |
| --- | --- |
| `mathlib` | `d13f23b723b8a846827a245b89c10fc7d3f11612` |
| `plausible` | `118aa17ee84656b8bd727fef7c458ee8c833385c` |
| `LeanSearchClient` | `ddf04cf3949fa556442341e87d47f9f6e6074707` |
| `importGraph` | `e928b72544873815af278d38681b31c0293588e3` |
| `proofwidgets` | `106ff4fafc74ef4ac99d81dbf3ab399118f497a5` |
| `aesop` | `355695d523e41d0554926416cba2a2b3544fbbc9` |
| `Qq` | `6a489d9af5d0c47e5b259e2e8bcdfc1811b5a259` |
| `batteries` | `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` |
| `Cli` | `e92c9f15fdfacc8536f31cfb3b7ad26c3c8cd204` |

The toolchain was Lean 4.34.1 at
`5045d0056413266e57c625dcd7c365b10e377c52` with Lake
`5.0.0-src+5045d00`. [Comparator](https://github.com/leanprover/comparator)
was at `d03acab154d269c06e60e4de7e4cc85deebff94b` and
[lean4export](https://github.com/leanprover/lean4export) was at
`076e8e57707e813375e8f9da8bf989799ace9680`. Comparator's exporter
dependency had the same revision. Both tools have a `v4.34.0` tag
and lacked a `v4.34.1` tag. The check built both with the project's
Lean via `ELAN_TOOLCHAIN`, leaving the toolchain files unchanged.

## Comparison

Verifier builds began at 03:19:44 UTC. Lake reported 16 jobs for
Comparator and 6 for lean4export. The source validator checked
the archive tree before adding [Challenge.lean](../assets/comparator/Challenge.lean)
and [comparator.json](../assets/comparator/comparator.json) at the scratch
project root. The only other change was a `Challenge` library stanza
appended to `lakefile.toml`. No project build outputs were present.

Comparator started at 03:19:59 UTC under a systemd user service
with `AF_UNIX` blocked. A separate service probe using the same
restriction failed to create a Unix socket. The [adapter](../util/landrun.sh)
removed `--best-effort` and passed the remaining command restrictions
to landrun at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4`,
built with Go 1.24.0. It set `LEAN_NUM_THREADS=4`. The later kernel
replays and axiom prints ran in the offline VM outside this service.

Comparator built `Challenge` first (8,925 Lake jobs) and then
`JSP694.Main` (8,951 jobs), exporting all 3 selected targets
from each. Job counts include dependencies and cached work. The
[configuration](../assets/comparator/comparator.json) allows exactly
`propext`, `Quot.sound` and `Classical.choice`. It specifies no
definition holes and disables NanoDa. Comparator exited zero and
reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The build reported `sorry` at the 3 deliberate challenge placeholders.
No selected solution closure contained `sorryAx`.

## Kernel replay and axioms

For each target the unchanged [shared replay](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
imported `JSP694.Main` and replayed the full transitive dependency
closure into an empty kernel environment. The replayed target existed
with its imported type. A separate import of `Challenge` gave the
same target type. Every row returned `RESULT: PASS`. Times are UTC.
Both closure columns count constants. Durations measure kernel replay
alone.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos838.erdos_838.parts.ii` | 03:29:29 | 43,475 | 3,488 | 64,682 |
| `Erdos838.c_star_pos_and_bounds` | 03:30:51 | 43,476 | 3,489 | 67,333 |
| `Erdos838.erdos_838.parts.i` | 03:32:16 | 43,622 | 3,498 | 65,808 |

No proof closure contained an unsafe or partial constant. For each
target both the closure audit and a separate `#print axioms` gave
exactly `propext`, `Quot.sound` and `Classical.choice`.

The statement comparison found no mismatch in declaration kinds,
types, universe parameters, definition or opaque values, inductive
constructors or parameter counts, or constructor parents. It checks
recursor rule counts only. It does not compare theorem proofs.

The script finished at 03:33:42 UTC. The validator rechecked source
contents and executable bits against the archive, allowing the
comparison additions and excluding the project's `.lake` directory.
The launcher rechecked the inputs, landrun binary, solution source
`JSP694/Main.lean`, manifest, toolchain file, scratch configuration
and comparison files.

## Scope

The [reproduction instructions](../_index.md) use the held project for
both fetch and check. They use the same build, comparison, replay and
axiom commands. The VM setup, service probe and launcher checks were
external to the [script](../util/replay.sh). This run used Linux and
real landrun. It did not use the macOS profile or `fake-landrun.sh`.

These checks establish that the selected solution proof terms prove
the statements in [Challenge.lean](../assets/comparator/Challenge.lean).
The [review and grade](statement_fidelity/_index.md) address how those
statements relate to the problem, claim and result pages. Neither
check assesses the written proof or confers a numerical tier.
