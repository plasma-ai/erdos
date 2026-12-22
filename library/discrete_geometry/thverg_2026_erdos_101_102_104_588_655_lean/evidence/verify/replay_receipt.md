---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 98"
desc: |
  Comparator, NanoDa, kernel replay and axiom checks for Problem 98.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:09:28Z
---

# Linux replay for Problem 98

***

On 22 December 2026 UTC, Plasma AI checked `Proofs.Erdos98` against
`Checks.Challenge98` on Lean 4.33.1.

## Source and inputs

The [held archive](../assets/thverg_formalization.tar.gz) is the full
[ThVerg tree](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean)
at `00f18792b3c6700af903d51ef5d4102b4d655fd7`. The proof is
`Proofs/Erdos98.lean`. The
[independent statement](../assets/comparator/98/Challenge.lean)
was copied to `Checks/Challenge98.lean` under the existing Lake glob.
The [configuration](../assets/comparator/98/comparator.json) names the
two modules, selects the targets below and enables NanoDa. There was
no change to an upstream source or its Lake settings.

Lean was `4.33.1` at `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`.
Lake was `5.0.0-src+819816b`. The package revisions and origins matched
`lake-manifest.json` before the build, after Comparator and after replay.

| Package | Revision |
| --- | --- |
| formal_conjectures | `9097e2f90e66d2f6244209cb1c07f7120d17ec53` |
| mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| plausible | `b7eb3304aeae834b12dda98993a37f6a41f6f0bb` |
| LeanSearchClient | `5f4d51b81cbd3f6b32b156bfad9056621a040404` |
| importGraph | `16f02aa7642864af59f1ff0e384a015994db9118` |
| proofwidgets | `4be2e3d5087eeb272cf5a8853b8f9dd025ef5957` |
| aesop | `3448c0bcc5ce01b2d1546e483ec3620e32df3d0e` |
| Qq | `92c15be17b7caf78c2ad767ec40f89052d908d81` |
| batteries | `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` |
| Cli | `6130a47896ce867c6a4a55373441e59e565bad0f` |

| Tool | Revision |
| --- | --- |
| Comparator | `575674928e239f5bc452aab72d1dd7b0f1326494` |
| lean4export | `15f6055e299ad5b89345e533cc2192f4cc00f659` |
| NanoDa | `68d5ca9db226849b41a6fff59d796ff19d0a8840` |
| landrun | `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` |

A 4.33.1 tag was unavailable for Comparator and lean4export.
Comparator used its own Lean 4.34.0-rc1
at `3447a668783dbce1a8fdb97101dd067687b2b418` and its lean4export parser
at `b18d673bd29b476466a51a3be1012df2ed322b10`. The separate exporter declares
Lean 4.33.0. It was built with `ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1`
to read the project's compiled modules.

## Build and isolation

The [reproduction instructions](../_index.md) fetch the dependencies from
scratch. This run used the script's `check` phase. Its standalone `fetch`
phase was not exercised. A Linux filesystem snapshot supplied the
toolchains, verifier sources, locked Cargo and Go dependencies and
nine Git packages with Mathlib's prebuilt cache. Its networked preparation
built the cache utility. Only the packages were taken from the other
project. The check preserved the held project's own manifest. The input
archives and original Git commit objects supplied the project and its
additional `formal_conjectures` dependency offline. The complete Git trees
matched those commits, including executable bits. The two build folders
contained no compiled project or Formal Conjectures module.

The three problem checks used distinct virtual machines concurrently.
This one ran on Linux 7.3.4 x86-64 with 32 GiB of memory. The launcher
requested four CPUs and `nproc` reported 20. External networking was
blocked. There was no default route or global network address.
An unprivileged user ran the [script](../util/replay.sh)
at nice 19 with four Lean threads. A probe under the same systemd policy
confirmed the priority and thread setting and refusal of Unix, IPv4 and
IPv6 sockets. The policy also excluded VSOCK and disallowed privilege gain.

The offline build used Go 1.24.0, Rust and Cargo 1.92.0, `--frozen --jobs 4`
for Cargo and `-p 4` for Go with its module proxy off. Go verified the
modules. Verifier builds started at 03:49:45 UTC. Lake reported
16 jobs for Comparator and 6 for lean4export.

At 03:50:24 UTC the script tested the restricted Lean reader on
`Nat.add_zero` in `Init.Core`. It replayed that theorem and separately
printed its axioms after importing Mathlib. At
03:50:44 UTC Comparator began the first builds of the
independent statement and proof.
It built and exported `Checks.Challenge98` (8,706 jobs) before building
and exporting `Proofs.Erdos98` (8,989 jobs).

The [adapter](../util/landrun.sh) removed Comparator's leading
`--best-effort` and passed the four-thread setting to landrun. Comparator
allowed its builds to write under the project's `.lake` directory and
`/dev`. Its exports, the additional kernel and the separate Lean replay
and axiom commands allowed writes to `/dev`. These restrictions apply
to those commands. The entire virtual machine had no scratch-only write
policy. The checks rely on the system, the compiler and the package cache.

Comparator reported

```text
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
```

The script compared the four verifier binaries and the adapter with
copies made before Comparator. It rechecked the project against the
archive, apart from the Lake directory and the independently checked
statement addition. The outer launcher rechecked the input files.

## Kernel replay and axioms

The [shared replay program](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was copied to scratch. One line changed there for Lean 4.33.1.

```lean
let replayed ← empty.toKernelEnv.replay closure
```

The version used was

```lean
let replayed := (← Lean.Environment.replay closure empty).toKernelEnv
```

This obtains the checked kernel environment from the returned wrapper.
The script checked the adapted copy again after Comparator. It used
the project's Lake search path and verified the pinned Lean binary's
version. The restricted reader set `LEAN_SYSROOT` to the toolchain's
prefix and `PATH` to its `bin` directory for both the replay and the
axiom print. This lets Lean find its own library without launching elan.

Before replaying the targets, the script tested the printer again with
`Proofs.Erdos98` imported, including the Formal Conjectures linters.
Both tests returned exactly the expected axiom-free message for
`Nat.add_zero`. Each generated file included a module docstring after
the import. The printer used the project's options `autoImplicit=false`
and `relaxedAutoImplicit=false`. Each target's output had to match the
expected line byte for byte, without filtering warnings.

The two targets ran in sequence, each with a separate axiom print.
The program collected each proof's transitive closure, replayed it in an
empty environment and found the target with the imported type. It then
imported the independent statement separately and compared the type and
its dependencies. Both sizes below count constants. The time in
milliseconds covers the kernel replay alone.

| Target | Start UTC | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `OMA.solution` | 04:00:22 | 74,053 | 3,660 | 80,504 |
| `NY.Lnd.G6` | 04:02:03 | 29,649 | 3,599 | 13,854 |

Every replay ended in `RESULT: PASS`. There were no unsafe or partial
constants. The closure and the independent `#print axioms` each listed
exactly `propext`, `Classical.choice` and `Quot.sound`, the permitted
axioms. The challenge uses `sorry` for the propositions to compare.
No `sorryAx` was in a checked proof closure. The script reported
completion at 04:02:35 UTC and exited successfully.

The statement comparisons found equal types and no mismatch in the
statement closures. They check universe parameters, definition and opaque
values, inductive constructors and parameter counts, and constructor
parents. They check recursor rule counts only and omit theorem proofs.

## Scope

The limit uses the minimum number of distances. The separate existence
theorem supplies configurations of every size.
The checks establish that the selected proof terms prove the statements
in `Challenge.lean`. The [graded review](statement_fidelity/_index.md) assesses how
those statements relate to Problem 98 and the result pages. This run
does not assess the manuscripts, the other proofs in the archive or any
other revision. It confers no numerical tier.
