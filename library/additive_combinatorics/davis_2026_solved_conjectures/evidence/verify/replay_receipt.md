---
name: additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/replay_receipt
title: "Linux replay for Problem 1032"
desc: |
  Comparator, kernel replay and axiom checks for Problem 1032 on 2026-12-22.
created: 2026-12-22T05:29:21Z
updated: 2026-12-22T05:29:21Z
---

# Linux replay for Problem 1032

***

## Examination

Plasma AI checked [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/4ecd83cc043b250f9fadf2b9595f438f31a23926) at
`4ecd83cc043b250f9fadf2b9595f438f31a23926` on 22 December 2026 UTC. The offline VM was requested at
05:19:16 and its shutdown was recorded at 05:21:52 UTC.
The [held archive](../assets/erdos_1032_formalization.tar.gz) matched
the selected Git files from the fresh fetch. See the
[archive selection](../_index.md) and [license](../assets/comparator/LICENSE).

The installed toolchain was `leanprover/lean4:v4.35.0` on Linux x86-64,
Lean commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`. Comparator and
lean4export used the v4.35.0 releases. Their respective revisions were
`e3dcf3083fc53d44b27a4431fabf7d43181583f5` and
`5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`. Comparator's manifest also pins that
exporter as its sole package.

The project used its own unchanged Lake manifest.

| Package | Revision |
| --- | --- |
| `mathlib` | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| `plausible` | `dfa4f38190d07c37e315953e08b90fe2d95b3c24` |
| `LeanSearchClient` | `d6b4c7be5be75ec4917c873ac50c756dc1436372` |
| `importGraph` | `a41f0e9a4dea23188ea9cc1c41ac9f8bbafe0b93` |
| `proofwidgets` | `df72b022e558978a1c50264cfc4d7fec86fa8e04` |
| `aesop` | `4a174c490d8707121c4a9290800489f105d85e07` |
| `Qq` | `dce0ad79c486cb1fb504af04f953c3466b0c6db8` |
| `batteries` | `66e469188fe07963e5cf666c7d4433f45b8131c5` |
| `Cli` | `c24fe6078c630e89b489bffe59b3e20ac30d12c8` |

## Procedure and limits

The fresh comparison of selected source files used an anonymous
shallow Git fetch at the exact commit. The check ran in a fresh Linux
VM from an earlier dependency snapshot taken on the same date for
Problem 52. That preparation fetched the toolchain, a Mathlib cache
with 9,031 files and the pinned verifier sources. Its nine package
revisions and URLs matched this project's manifest. The earlier
manifest requested Mathlib by commit and this one by tag. Both
resolved to the same revision. Only the checked package directory
moved into the fresh project. The other project's sources stayed
outside the import paths.

The VM had networking blocked. The checks found no default routes or
global address, and the HTTPS probe failed. A non-root service tested
socket denial for Unix, IPv4, IPv6 and VSOCK. Comparator and the reader
and printer commands ran under that systemd policy with no new
privileges. The real Landrun revision was
`573aa723afb16bb1da2dbe24fc00df46cd0ad13b`. The wrapper checked the argument
lists and removed best-effort mode for both builds and both exports.
The reader and printer also used Landrun. The project build could
write inside its Lake directory and access devices. Reads were
unrestricted. Compiler, cache, OS, verifier binaries and VM isolation
remain trusted.

The recorded check requested four CPUs and 32 GiB of memory. It set
four Lean threads and nice level 19. The timeout was 10,800 seconds
for the VM and 10,500 for the guest command. The operator checked
storage, locked the build, started the user manager, tested sockets
and checked transfer and binary inventories. The installed Landrun
binary matched the build output and carried the pinned revision
without local modifications. The operator checked the verifier
sources and manifests and the eleven direct Mathlib cache entries.
The recorded source comparison required a match.

The [reproduction script](../util/replay.sh) instead prepares a
fresh workspace from the held archive. It warns on a failed public
comparison and keeps the held files authoritative. It fetches the
pinned Git revisions into a single-project workspace and creates a
temporary declarative project for the Mathlib cache. Its check assumes
an equipped disconnected host, uses the local tools and compares
the scratch files and binaries directly. Linux requires systemd and
Landrun. The macOS profile denies networking and confines writes.
Comparator uses a stand-in there with no Landrun isolation. The
reproduction utilities were prepared separately. They were not run
as part of this examination.

## Comparator

The [statement file](../assets/comparator/Challenge.lean) and
[configuration](../assets/comparator/comparator.json) were copied into
scratch. The only other source change was a Challenge library declaration
appended to `lakefile.toml`.
No solution was built in advance. The checks required a separate
`Nat.add_zero` replay and axiom print before the project builds.
Lake reported 16 jobs for Comparator, 6 for lean4export,
3,163 for Challenge and 3,177 for
`Conjectures.Erdos1032UpperFinal`. The project module check covered
16 original modules plus Challenge. A second axiom print
on `Nat.add_zero` checked the printer with the solution imported.

The declaration in `Challenge.lean` at line 41 produced the single
expected placeholder warning. Lean also recommended module syntax
for 11 Mathlib imports in Challenge and 12 in four solution modules.
These account for all build warnings. There was no solution placeholder
warning.

Comparator built and exported Challenge first, then the selected
solution. Both exports included four quotient declarations,
`Erdos1032.degree_bound`, the three permitted axioms and 26 kernel
primitives. No definition holes were declared. The statement file
includes the concrete definition `Erdos917.Critical`.
NanoDa was disabled. Comparator exited zero and printed

```text
Lean default kernel accepts the solution
Your solution is okay!
```

## Replay

The shared reader was used unchanged. It is
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean`.
It imported each module separately at trust level zero and replayed
the proof closure into an empty kernel environment. It printed
`RESULT: PASS`. No unsafe or partial constant occurred. The closure
and the independent solution-only axiom print contained exactly
`propext`, `Classical.choice` and `Quot.sound`. The target types
matched. The statement closure had zero mismatches. The shared reader
checks definition and opaque values, types and universe parameters,
inductive constructors and parameter counts, constructor parents and
recursor rule counts. For theorem dependencies it compares types.

| Target | Proof constants | Statement constants | Replay ms |
| --- | ---: | ---: | ---: |
| `Erdos1032.degree_bound` | 17,495 | 2,307 | 6,084 |

## Scope

The mechanical checks establish that the proof terms prove the
statements in the comparison file. Whether these express the result
and problem statements is the subject of the separate
[review](statement_fidelity/report.md) and [grade](statement_fidelity/grade.md).
