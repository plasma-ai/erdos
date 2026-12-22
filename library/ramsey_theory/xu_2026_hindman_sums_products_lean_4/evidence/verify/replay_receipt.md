---
name: ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/replay_receipt
title: "Linux replay for Problem 172"
desc: |
  Comparator, kernel replay and axiom checks for Problem 172 on 22 December
  2026.
created: 2026-12-22T04:59:06Z
updated: 2026-12-22T04:59:06Z
---

# Linux replay for Problem 172

***

## Inputs and environment

On 22 December 2026 UTC the Linux check used the
[held archive](../assets/erdos_172_formalization.tar.gz) of
[cadamcat/hindman-sums-products-lean4](https://github.com/cadamcat/hindman-sums-products-lean4/tree/3064cac5f9133a968482886ab1c7a1d69c16207f)
at `3064cac5f9133a968482886ab1c7a1d69c16207f`. The preparation check matched
it byte for byte to the compressed Git archive regenerated from the
pinned source repository. A second bare fetch of Xu's commit gave
the same archive.

A separate networked virtual machine prepared the toolchain, verifier
dependencies and Mathlib cache (8,908 files) using the Problem 213
project. It built no module of that project. The check started in a fresh
machine from that filesystem snapshot with networking disabled. It found
no IPv4 or IPv6 default route and could not resolve `github.com`. The
machine ran Linux 7.3.4 on x86-64 with four CPUs requested and 32 GiB of
RAM. The user service probe reported uid 1000, nice 19 and four Lean
threads.

The check extracted Xu's archive afresh. Its `lakefile.lean` and
`lake-manifest.json` moved intact outside the project. The
[scratch configuration](../assets/build_configuration/lakefile.toml)
and [manifest](../assets/build_configuration/lake-manifest.json)
preserve the package name and default library. Mathlib became a direct
dependency. The remaining fields of its package record and the other
eight records match the held manifest. All nine records and the toolchain
matched the fetch project before the check moved only its package
directory into the new project's `.lake`. The validator checked the
actual package sets, Git origins, revisions and tracked files for the
project and both verifiers.

| Lake package | Revision |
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

The original 43-package manifest and OpenAI's manifest agree on the
42 dependencies other than OpenAI's own library. Of the 34 entries
omitted from the scratch manifest, only the following repositories
supply additional source modules. Their code was prepared separately
from the shared fetch, using pinned Git objects as data.

| Additional source | Revision |
| --- | --- |
| [OAI](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a) | `adc7f1241b42e322a6451854ab7e4b4c146bf78a` |
| [PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/c39a751132c88b6e8080b74c74023fd95b3d8be0) | `c39a751132c88b6e8080b74c74023fd95b3d8be0` |
| [StrongPNT](https://github.com/math-inc/strongpnt/tree/2f5835c322314f55f1026ec2f139d704b7c45c69) | `2f5835c322314f55f1026ec2f139d704b7c45c69` |

The [dependency helper](../util/dependencies.py) reads OpenAI's
`lean/` subtree. It applies the required compatibility patches under
`lean/patches/` to the indicated dependencies. The preparation checked
forward and reverse applicability and reconstructed each patched file
from its original bytes and the diff hunks. Neither the executable
OpenAI configuration nor the project's patch script ran.

The preparation applied `PrimeNumberTheoremAnd-lean4341.patch`
(55 files) and `StrongPNT-lean4341.patch` (10 files). The main
PrimeNumberTheoremAnd library sets `autoImplicit = false`. The
`PrimeNumberTheoremAndErdos970` and `StrongPNTErdos970` libraries
retain their separate roots, globs and default Lean options. The narrower
PrimeNumberTheoremAnd root follows the broader one in the configuration
so Lake resolves the narrower library first.

Two PrimeNumberTheoremAnd diffs omit index lines. Neither file belongs
to the imports. In StrongPNT the diff for `Erdos970/PNT5_Strong.lean`
has a stale index line. All 5,754 added lines agreed byte for byte with
the patch. No source edit was made to reconcile that line.

The project library, `Challenge` and `OAI` each retain
`autoImplicit = false`. One OAI root covers the imported subtrees.
The check installed only the additional imported Lean sources and
available license and notice files. The following counts cover the
solution's imports including its main module, excluding the toolchain
and the nine Lake packages. The build list matched the source inventory.

| Library | Modules |
| --- | ---: |
| `HindmanSumsProducts` | 70 |
| `OAI` | 2,446 |
| `PrimeNumberTheoremAnd` | 4 |
| `PrimeNumberTheoremAndErdos970` | 16 |
| `StrongPNTErdos970` | 7 |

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

Verifier builds began at 03:29:27 UTC. Lake reported 16 jobs for
Comparator and 6 for lean4export. The validator checked the
entire held tree and the exact scratch substitutions. Xu's solution,
`Challenge.lean` and `Challenge.json` were unchanged. No project build
outputs were present before Comparator.

Comparator started at 03:29:56 UTC under a systemd user service
with `AF_UNIX` blocked. A separate service probe using the same
restriction failed to create a Unix socket. The [adapter](../util/landrun.sh)
removed `--best-effort` and passed the remaining command restrictions
to landrun at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4`,
built with Go 1.24.0. It set `LEAN_NUM_THREADS=4`. The later kernel
replays and axiom prints ran in the offline VM outside this service.

Comparator built `Challenge` first (8,925 Lake jobs) and then
`HindmanSumsProducts.Main` (11,466 jobs), exporting the selected target
from each. Job counts include dependencies and cached work. The
original `Challenge.json` allows exactly
`propext`, `Quot.sound` and `Classical.choice`. It specifies no
definition holes and disables NanoDa. Comparator exited zero and
reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The build reported `sorry` at the deliberate challenge placeholder.
No selected solution closure contained `sorryAx`.

## Kernel replay and axioms

For each target the unchanged [shared replay](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
imported `HindmanSumsProducts.Main` and replayed the full transitive dependency
closure into an empty kernel environment. The replayed target existed
with its imported type. A separate import of `Challenge` gave the
same target type. Every row returned `RESULT: PASS`. Times are UTC.
Both closure columns count constants. Durations measure kernel replay
alone.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `HindmanSumsProducts.hindman_finite_sums_products` | 04:48:20 | 132,233 | 523 | 532,925 |

No proof closure contained an unsafe or partial constant. For each
target both the closure audit and a separate `#print axioms` gave
exactly `propext`, `Quot.sound` and `Classical.choice`.

The statement comparison found no mismatch in declaration kinds,
types, universe parameters, definition or opaque values, inductive
constructors or parameter counts, or constructor parents. It checks
recursor rule counts only. It does not compare theorem proofs.

The script finished at 04:57:50 UTC. The validator rechecked source
contents and executable bits against the archive and the scratch
substitutions, excluding the project's `.lake` directory. The launcher
rechecked the inputs, landrun binary, `HindmanSumsProducts/Main.lean`,
manifest, toolchain file, scratch configuration, comparison pair and all
added dependency files.

## Scope

The [reproduction instructions](../_index.md) use the held project for
both fetch and check. They use the same build, comparison, replay and
axiom commands. The VM setup, service probe and launcher checks were
external to the [script](../util/replay.sh). This run used Linux and
real landrun. It did not use the macOS profile or `fake-landrun.sh`.

The standalone helper obtains file identities directly from the pinned
Git trees. The preparation also had redundant literal checks on three
patches and the OpenAI Lake configuration. The filed helper regenerated
the identical dependency bundle from the cached public objects without
those literals.

These checks establish that the solution proves the statement written
in `Challenge.lean`. The [review and grade](statement_fidelity/_index.md)
address its meaning in the cited passages. Neither check assesses the
written proof or confers a numerical tier.
