---
name: integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/replay_receipt
title: "Linux replay for Problem 796"
desc: |
  Comparator, kernel replay and axiom checks for Problem 796 on 2026-12-22.
created: 2026-12-22T04:53:58Z
updated: 2026-12-22T04:53:58Z
---

# Linux replay for Problem 796

***

## Examination

Plasma AI checked [rishigajjala/erdos-796-lean](https://github.com/rishigajjala/erdos-796-lean/tree/37f72e245ffec2bc31326d2388547f05ab02f13c) at
`37f72e245ffec2bc31326d2388547f05ab02f13c` on 22 December 2026 UTC. The offline VM started at
04:44:44 and its shutdown was recorded at 04:53:16 UTC.
The [held archive](../assets/erdos_796_formalization.tar.gz) matched
the selected Git files from the fresh fetch. See the
[archive selection](../_index.md) and [license](../assets/comparator/LICENSE).

The installed toolchain was `leanprover/lean4:v4.30.0` on Linux x86-64,
Lean commit `d024af099ca4bf2c86f649261ebf59565dc8c622`. Comparator and
lean4export used the v4.30.0 releases. Their respective revisions were
`1cfc5d8ad183bf65efe7accd0efc175b6b8f25b6` and
`a3e35a584f59b390667db7269cd37fca8575e4bf`. Comparator's manifest also pins that
exporter and Lean4Checker `b7398199245524275543dec6113229c9bb4902e5`.

The project used its own unchanged Lake manifest.

| Package | Revision |
| --- | --- |
| `PrimeNumberTheoremAnd` | `80c12dfd932e99874e004d65537c57ef6421ff2b` |
| `mathlib` | `c5ea00351c28e24afc9f0f84379aa41082b1188f` |
| `PrimeCert` | `beeecef76cb3c72e8710df6dcf693d59e69472af` |
| `leancert` | `77fd0c1e9e215f7abd5dc50b67b02faffcc8cca6` |
| `checkdecls` | `3d425859e73fcfbef85b9638c2a91708ef4a22d4` |
| `LeanArchitect` | `b72ae37b08d264cf371f164f4ba60c5257c17727` |
| `Cli` | `6b907cf12b2e445ccb7c24bc208ef04a1f39e84c` |
| `batteries` | `32dc18cde3684679f3c003de608743b57498c56f` |
| `plausible` | `a456461b368b71d2accd95234832cd9c174b5437` |
| `LeanSearchClient` | `c5d5b8fe6e5158def25cd28eb94e4141ad97c843` |
| `importGraph` | `515cf9d0c00ece5e661f6de4326a53dedc1e8ea1` |
| `proofwidgets` | `a84b3e2475d5c5ab979567b1ad8aea21b764bcf8` |
| `aesop` | `558915ae105bfd8074e22d597613d1961822adc2` |
| `Qq` | `a6e6c34c4ef182f83b219a3a5a385f51f44bdc4c` |

## Procedure and limits

A networked preparation VM obtained the public Git sources, toolchain
and Mathlib binary cache. A second fresh VM started from its filesystem
snapshot with networking blocked. The check required no default routes,
no global address and a failed HTTPS probe. A non-root service tested
socket denial for Unix, IPv4, IPv6 and VSOCK. Comparator and both reader
commands ran under that systemd policy and no-new-privileges. The real
Landrun revision was `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4`. Its wrapper
removed best-effort mode for the four build and export invocations.
Readers also used Landrun. The build could write inside the project's
Lake directory and access devices. Reads were unrestricted. Compiler,
cache, OS, verifier binaries and host isolation remain trusted. No
macOS execution is claimed.

The recorded run used four CPUs, 32 GiB, four Lean threads and nice 19.
It used a shared dependency snapshot instead of the reproduction
script's single-project fetch. The snapshot cached nine common packages
from a separate declarative project configuration and preflighted 199
Mathlib imports across the batch. The five additional packages were restored only for this project.
The run aligned equivalent Git URLs with the individual manifest.
The release script uses the selected manifest's URLs from the start
and generates a temporary declarative project for the nine cache inputs.
Both use the published Git revisions.

The operator also installed Elan, Go and Landrun, used a VM-local
build lock, started the systemd user manager, checked storage and
the socket policy and verified transfer inventories, binaries and
logs against independent local records. The release utilities assume
an equipped machine. They use the held files in place, compare the
scratch contents directly, and check the Mathlib root cache. A source
comparison failure would have stopped the recorded run. The release
script reports it as a warning. The Linux release uses the local
environment and host Landrun. Its macOS alternative uses the write and
network profile with Comparator's stand-in. The release script was
prepared separately and was not run as part of this examination.

## Comparator

The [statement file](../assets/comparator/Challenge.lean) and
[configuration](../assets/comparator/comparator.json) were copied into
scratch. The only other source change was a Challenge library declaration
appended to `lakefile.lean`.
No solution was built in advance. The checks required a separate
`Nat.add_zero` replay and axiom print before the project builds.
Lake reported 20 jobs for Comparator, 6 for lean4export,
1,989 for Challenge and 4,005 for
`Erdos796.FullProof`. The project module check covered
75 original modules plus Challenge. The challenge produced 1 intentional placeholder warning. Comparator also printed 18 dependency warnings and 0 other warnings.
The dependency warnings concern 16 placeholder declarations in
PrimeNumberTheoremAnd and two in LeanCert. The build also compiled
LeanCert modules containing direct native evaluations. Its extra module
inventory matched 32 PrimeNumberTheoremAnd, 75 LeanCert and nine
Architect modules.

The dependency sources contain placeholders, unsafe tactics and
native evaluations. The closure and axiom checks below concern only
the selected theorem. No compiler axiom was permitted.

Comparator built and exported Challenge first, then the selected
solution. Both exports included all selected names, the three permitted
axioms and the 15 kernel primitives. No definition holes were declared.
NanoDa was disabled. Comparator exited zero and printed

```text
Lean default kernel accepts the solution
Your solution is okay!
```

## Replay

The shared reader at
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean`
needed one scratch change for Lean 4.30.0. Both the recorded check
and release script replace
`let replayed ← empty.toKernelEnv.replay closure` with
`let replayed := (← Lean.Environment.replay closure empty).toKernelEnv`.

Each target ran separately and in sequence, with import trust level
zero and replay into an empty kernel environment. Every replay printed
`RESULT: PASS`. No unsafe or partial constant occurred. Each closure
and its independent solution-only axiom print contained exactly
`propext`, `Classical.choice` and `Quot.sound`. Every target type
matched. The statement closure had zero mismatches. The shared reader
checks definition and opaque values, types and universe parameters,
inductive constructors and parameter counts, constructor parents and
recursor rule counts. For theorem dependencies it compares types.

| Target | Proof constants | Statement constants | Replay ms |
| --- | ---: | ---: | ---: |
| `Erdos796.erdosProblem796` | 75,754 | 2,103 | 80,085 |

## Scope

The mechanical checks establish that the proof terms prove the
statements in the comparison file. Whether these express the result
and problem statements is the subject of the separate
[review](statement_fidelity/report.md) and [grade](statement_fidelity/grade.md).
