---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/replay_receipt
title: "Linux replay for Problem 736"
desc: |
  Comparator, kernel replay and axiom checks for Problem 736 on 22 December
  2026.
created: 2026-12-22T03:59:19Z
updated: 2026-12-22T03:59:19Z
---

# Linux replay for Problem 736

***

## Inputs and environment

On 22 December 2026 UTC the Linux check used the
[held archive](../assets/erdos_736_formalization.tar.gz) of
[Ghuffy1/erdos736-jsp](https://github.com/Ghuffy1/erdos736-jsp/tree/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59)
at `c2a7fb2c83618b55492e158ed31ffb3bbcd25c59`. The preparation check matched
it byte for byte to the compressed Git archive regenerated from the
pinned source repository. A networked fetch compared this tree with
a fresh upstream extraction at the same revision and found no difference.

The fetch prepared the verifier dependencies and Mathlib cache
(8,908 files) without building a project module. The check ran in a
fresh virtual machine from that filesystem snapshot with networking
blocked. It found no IPv4 or IPv6 default route or globally scoped
address and could not resolve `github.com`. The system was Linux 7.3.4
on x86-64 with four CPUs requested and 32 GiB of RAM. The user service
probe reported uid 1000, nice 19 and four Lean threads.

The check extracted the held archive into a fresh source directory.
It matched the toolchain and all nine package records with the fetch
project before moving only the package directory into this project's
`.lake`. It checked the package sets, origins, revisions and tracked
files for the project and both verifiers. These are the project pins.

| Package | Revision |
| --- | --- |
| `mathlib` | `5ed2965256430c3649e86755f9576b54eca72435` |
| `plausible` | `118aa17ee84656b8bd727fef7c458ee8c833385c` |
| `LeanSearchClient` | `ddf04cf3949fa556442341e87d47f9f6e6074707` |
| `importGraph` | `e928b72544873815af278d38681b31c0293588e3` |
| `proofwidgets` | `106ff4fafc74ef4ac99d81dbf3ab399118f497a5` |
| `aesop` | `355695d523e41d0554926416cba2a2b3544fbbc9` |
| `Qq` | `6a489d9af5d0c47e5b259e2e8bcdfc1811b5a259` |
| `batteries` | `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` |
| `Cli` | `e92c9f15fdfacc8536f31cfb3b7ad26c3c8cd204` |

The toolchain was Lean 4.34.0 at
`293d5d0c0c3f3dded4688b3ccd6a33939ac5102b` with Lake
`5.0.0-src+293d5d0`. [Comparator](https://github.com/leanprover/comparator)
was at `d03acab154d269c06e60e4de7e4cc85deebff94b` and
[lean4export](https://github.com/leanprover/lean4export) was at
`076e8e57707e813375e8f9da8bf989799ace9680`. Comparator's exporter
dependency had the same revision. Both verifier tags were `v4.34.0`,
matching the project's Lean version. After checking the toolchain,
the script put its binary directory first on `PATH` and set
`LEAN_SYSROOT` to its prefix.

## Comparison

Verifier builds began at 03:53:18 UTC. Lake reported 16 jobs for
Comparator and 6 for lean4export. The source validator checked
the archive tree before adding [Challenge.lean](../assets/comparator/Challenge.lean)
and [comparator.json](../assets/comparator/comparator.json) at the scratch
project root. The only other change was a `Challenge` library stanza
appended to `lakefile.toml`. No project build outputs were present.

Before any project build the shared reader replayed `Nat.add_zero`
from `Init.Core` and checked its statement against the same module.
The replay passed. A separate axiom print found no axioms.

Comparator started at 03:53:33 UTC under a systemd user
service. The preflight, each target replay and the axiom print
also ran as separate services. Each requested nice 19, four Lean
threads, `NoNewPrivileges` and a deny list for `AF_UNIX`, `AF_INET`,
`AF_INET6` and `AF_VSOCK`. A separate probe with those restrictions
failed to create a socket of each family.

The [adapter](../util/landrun.sh) removed `--best-effort` and passed
the remaining command restrictions to landrun at
`811cfff51ceaf3d9843708aa6d22e9b84ccac8b4`, built with Go 1.24.0.
The reader and axiom prints ran directly under landrun with read access
to the filesystem, write access to `/dev` and execution access to
the Lean toolchain and required loader files. The verifier builds and
the outer validation commands ran in the offline VM outside these services.

Comparator built `Challenge` first (1,374 Lake jobs) and then
`Erdos736` (1,374 jobs), exporting both selected targets
from each. Job counts include dependencies and cached work. The
[configuration](../assets/comparator/comparator.json) allows exactly
`propext`, `Quot.sound` and `Classical.choice`. It specifies no
definition holes and disables NanoDa. Comparator exited zero and
reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The build reported `sorry` at both deliberate challenge placeholders.
No selected solution closure contained `sorryAx`.

## Kernel replay and axioms

For each target the unchanged [shared replay](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
imported `Erdos736` and replayed the full transitive dependency
closure into an empty kernel environment. The replayed target existed
with its imported type. A separate import of `Challenge` gave the
same target type. Every row returned `RESULT: PASS`. Times are UTC.
Both closure columns count constants. Durations measure kernel replay
alone.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos736.erdos_736` | 03:53:54 | 11,907 | 999 | 3,586 |
| `Erdos736.full_solution` | 03:54:04 | 11,901 | 1,016 | 3,574 |

No proof closure contained an unsafe or partial constant. For each
target both the closure audit and a separate `#print axioms` gave
exactly `propext`, `Quot.sound` and `Classical.choice`.

The statement comparison found no mismatch in declaration kinds,
types, universe parameters, definition or opaque values, inductive
constructors or parameter counts, or constructor parents. It checks
recursor rule counts only. It does not compare theorem proofs.

The script finished at 03:54:15 UTC. The validator rechecked source
contents and executable bits against the archive, allowing the
comparison additions and excluding the project's `.lake` directory.
The launcher rechecked the inputs, landrun binary, solution source
`Erdos736.lean`, manifest, toolchain file, scratch configuration
and comparison files.

## Scope

The [reproduction instructions](../_index.md) use the same
[script](../util/replay.sh) for the fetch and the serial check.
The VM setup, fresh extraction, package transfer, service probe,
build lock and outer checks were external to it. The script alone
reuses the fetch tree. This run used Linux and real landrun. It did
not exercise the macOS profile or `fake-landrun.sh`.

These checks establish that the selected solution proof terms prove
the statements in [Challenge.lean](../assets/comparator/Challenge.lean).
The [review and grade](statement_fidelity/_index.md) address how those
statements relate to the problem, claim and result pages. Neither
check assesses the written proof, establishes formal derivability
in ZFC or confers a numerical tier.
