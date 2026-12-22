---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/replay_receipt
title: "Linux replay for Problem 556"
desc: |
  Comparator, kernel replay and axiom checks for Problem 556 on 22 December
  2026.
created: 2026-12-22T04:48:08Z
updated: 2026-12-22T04:48:08Z
---

# Linux replay for Problem 556

***

## Inputs and environment

On 22 December 2026 UTC the Linux check used the
[held archive](../assets/erdos_556_formalization.tar.gz) of
[vinnor/proof-ledger](https://github.com/vinnor/proof-ledger/tree/76eb2acc6d9888f388fe8d6e65523c21ba123f00)
at `76eb2acc6d9888f388fe8d6e65523c21ba123f00`. The preparation check matched
the decompressed bytes against the selected Git archive from the local
upstream object store. The [source description](../_index.md) gives
the selection and notices.

A separate online fetch had prepared the toolchain, verifier sources
and Mathlib cache for another project without building its solution.
The check ran in a fresh VM from that filesystem with networking
blocked. It found no IPv4 or IPv6 default route or global address.
The guest ran Linux 7.3.4 on x86-64 with four CPUs requested and
32 GiB of RAM. The user service probe reported UID 1000, nice 19
and four Lean threads.

The guest extracted a fresh project. All nine packages matched the
fetch by repository, revision, type and configuration paths. It moved
the package directory into this project's `.lake` and checked the
origins, revisions and tracked files. The project dependencies were

| Package | Revision |
| --- | --- |
| `mathlib` | `0df444a360eaa60ab8c11dca51a86af692955474` |
| `plausible` | `b7eb3304aeae834b12dda98993a37f6a41f6f0bb` |
| `LeanSearchClient` | `5f4d51b81cbd3f6b32b156bfad9056621a040404` |
| `importGraph` | `16f02aa7642864af59f1ff0e384a015994db9118` |
| `proofwidgets` | `4be2e3d5087eeb272cf5a8853b8f9dd025ef5957` |
| `aesop` | `3448c0bcc5ce01b2d1546e483ec3620e32df3d0e` |
| `Qq` | `92c15be17b7caf78c2ad767ec40f89052d908d81` |
| `batteries` | `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` |
| `Cli` | `6130a47896ce867c6a4a55373441e59e565bad0f` |

The restored Mathlib remote needed a change of spelling. The manifest
uses a trailing `.git`. The repository and revision matched before the
change. The solution library uses `-j1` and `-DwarningAsError=true`.
Its five-cycle proof includes generated Lean declarations. The replay
below checks the proof terms in the target's closure. It does not
separately certify the certificate generator or the auxiliary integer
and witness theorems.

The toolchain was Lean 4.33.1 at
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6` with Lake
`5.0.0-src+819816b`. [Comparator](https://github.com/leanprover/comparator)
was at `3927ad383f208ae977c340a91c48ac9b497d2097` and
[lean4export](https://github.com/leanprover/lean4export) was at
`15f6055e299ad5b89345e533cc2192f4cc00f659`. Both verifier tags were
`v4.33.0`. The projects lacked verifier tags for the patch release.
The check restored Comparator from its pinned Git archive and verified
its full tree against the commit. It copied the fetched standalone
exporter checkout as Comparator's sole dependency. It did not use the
fetch project's Comparator or nested exporter. All three compiler
versions matched. The exact binary directory led `PATH` and
`LEAN_SYSROOT` pointed to its prefix.

## Comparison and isolation

Verifier builds began at 04:04:55 UTC. Lake reported 16 jobs for
Comparator and 6 for lean4export. The check built
[Landrun](https://github.com/Zouuup/landrun) at
`811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` with Go 1.24.0.
The [wrapper](../util/landrun.sh) removed `--best-effort`. The
independent readers used read access to the filesystem, write access
to `/dev` and execution access to the Lean toolchain and required
loader files. The verifier builds and outer checks ran outside those
restrictions in the offline VM.

The Comparator, replay and printer services each requested nice 19,
four Lean threads, `NoNewPrivileges` and denial of `AF_UNIX`, `AF_INET`,
`AF_INET6` and `AF_VSOCK`. A separate probe failed to create sockets
of the first three families. At 04:05:10 UTC the shared reader
replayed `Nat.add_zero` from `Init.Core` against itself. A separate
axiom print after importing Mathlib found no axioms for that theorem.

The source validator checked the entire tree before copying the
[challenge](../assets/comparator/Challenge.lean) and
[configuration](../assets/comparator/comparator.json) into the scratch
project root and appending a `Challenge` library to `lakefile.toml`.
There were no project build outputs. The solution sources stayed intact.

Comparator started at 04:05:27 UTC. It built `Challenge` first
(3 Lake jobs), then `Erdos556.Main`
(1,354 jobs). Counts include dependencies and cached work. The
solution build covered all 169 reachable project modules.
Both exports selected `Erdos556.erdos_556`.
The challenge had one deliberate `sorry` warning. The configuration
permits only `propext`, `Quot.sound` and `Classical.choice`, specifies
no definition holes and disables NanoDa. Comparator exited zero and
reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

## Kernel replay and axioms

A second printer preflight found no axioms for `Nat.add_zero` after
importing the solution. A scratch copy of the [shared replay](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
used `let replayed := (← Lean.Environment.replay closure empty).toKernelEnv`
for the Lean 4.33.1 API. The reader imported the solution, replayed the
full dependency closure into an empty kernel environment and found the
target with its imported type. A separate import of `Challenge` gave
the same target type. The result was `RESULT: PASS`. Both closure
columns count constants. The duration measures kernel replay alone.

| Target | Start UTC | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos556.erdos_556` | 04:36:04 | 176,178 | 144 | 593,970 |

No proof constant was unsafe or partial. Both the closure and a
separate `#print axioms` gave exactly `propext`, `Classical.choice`
and `Quot.sound`. The statement closure had no mismatch in declaration
kinds, types, universe parameters, definition or opaque values,
inductive constructors or parameter counts, or constructor parents.
The reader checks recursor rule counts only and skips theorem proofs
when comparing statements.

The check finished at 04:46:11 UTC. It rechecked source contents and
executable bits, allowing only the comparison additions and excluding
the project `.lake` directory. The guest also rechecked package origins,
revisions and tracked files, and both sets of held inputs.

## Reproduction differences and scope

The [filed script](../util/replay.sh) selects this one project and its
validator retains just this project's record. The original Linux check
also checked a private checksum of the adapted reader. The filed script
retains the exact substitution and compares the scratch reader with
that transformation. The [fetch instructions](../_index.md) prepare
fresh pinned checkouts in place of the shared fetch and package transfer.
The VM setup, initial socket probe and outer file checks were external
to the script. The run used real Landrun on Linux. It did not test the
macOS profile or stand-in.

These checks establish that the selected proof terms prove the
statement in `Challenge.lean`. The [review and grade](statement_fidelity/_index.md)
address correspondence to the frozen mathematical text. The check
does not assess the written proof, establish formal derivability in
ZFC or confer a numerical tier.
