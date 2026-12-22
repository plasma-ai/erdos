---
name: integer_sequences/li_2026_erdos_971_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 971"
desc: |
  Comparator, kernel replay and axiom checks for Problem 971 on 22 December
  2026.
created: 2026-12-22T04:34:10Z
updated: 2026-12-22T04:34:10Z
---

# Linux replay for Problem 971

***

## Source and toolchain

On 22 December 2026 UTC the Linux check ran from 04:14:37 to
04:28:22. The VM stopped at 04:28:23. The
[held archive](../assets/erdos_971_formalization.tar.gz) is the full
tree of [daizisheng/erdos-971-lean](https://github.com/daizisheng/erdos-971-lean/tree/5221258c2b44143832605ee77378224b9bbe8685)
at `5221258c2b44143832605ee77378224b9bbe8685`. The check
reconstructed the complete Git tree from the archive, including
executable bits, and matched it to the original commit. It left
every solution source intact.

The project used `leanprover/lean4:v4.33.1` at
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. Its resolved Lake
packages in the check were

| Package | Revision |
| --- | --- |
| `BombieriVinogradov` | `7a1748306e026825ed6a5555516cc2f28989b2ac` |
| `mathlib` | `0df444a360eaa60ab8c11dca51a86af692955474` |
| `Robin1984` | `bfa72aec0c25c8ee29cefe4449d778ff30412bee` |
| `PrimeNumberTheoremAnd` | `0f15a38c619298b5cd786d39a84dd4bb8997324c` |
| `plausible` | `b7eb3304aeae834b12dda98993a37f6a41f6f0bb` |
| `LeanSearchClient` | `5f4d51b81cbd3f6b32b156bfad9056621a040404` |
| `importGraph` | `16f02aa7642864af59f1ff0e384a015994db9118` |
| `proofwidgets` | `4be2e3d5087eeb272cf5a8853b8f9dd025ef5957` |
| `aesop` | `3448c0bcc5ce01b2d1546e483ec3620e32df3d0e` |
| `Qq` | `92c15be17b7caf78c2ad767ec40f89052d908d81` |
| `batteries` | `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` |
| `leancert` | `621a43d7cf21f87872392a01e874f2f1dbddc926` |
| `checkdecls` | `3d425859e73fcfbef85b9638c2a91708ef4a22d4` |
| `LeanArchitect` | `d9013cc08bd2b5483e837368dfa4cc7ead92a5c2` |
| `Cli` | `6130a47896ce867c6a4a55373441e59e565bad0f` |

[Comparator](https://github.com/leanprover/comparator) was at
`575674928e239f5bc452aab72d1dd7b0f1326494` and
[lean4export](https://github.com/leanprover/lean4export) at
`15f6055e299ad5b89345e533cc2192f4cc00f659`. [Landrun](https://github.com/Zouuup/landrun)
was at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` with Go 1.24.0.

The tools had no 4.33.1 tag. Comparator ran with its own Lean
4.34.0-rc1 at `3447a668783dbce1a8fdb97101dd067687b2b418` and its nested
parser dependency `b18d673bd29b476466a51a3be1012df2ed322b10`.
The standalone exporter used the 4.33.0 tag under the project's
4.33.1 compiler. The supplied comparison selected no definition
holes and disabled NanoDa. The check built Landrun offline.

## Preparation and isolation

A separate online fetch supplied a clean filesystem with the compiler,
nine resolved dependencies, the Mathlib cache and verifier sources.
The new VM moved those nine packages into the fresh project. The
check confirmed the repository and revision of each package and
checked the source and dependency trees before and after execution.

The check kept the manifest and Lake configuration. It added the
[statement](../assets/comparator/Challenge.lean) at `Erdos971/Challenge.lean`
to distinguish it from dependency modules named `Challenge`, and the
[configuration](../assets/comparator/comparator.json) at the root.
Six additional dependencies came from pinned shallow Git packs. Their
commits and trees were reconstructed and checked offline. The Mathlib
origin spelling was normalized to the root manifest after matching
its repository and revision.

The check copied the ten Lean files in
`vendor/PrimeNumberTheoremAnd-f8f58c7/PrimeNumberTheoremAnd/` into
the same paths of that package, replacing four files and adding six.
They correspond to the source at
`f8f58c749d6cde8a641348fcd5e4702993651cd6`. The validator checked that exact
overlay, including file contents. Lake warned about the changed
checkout on both builds. The vendor sources contain ten `sorry`
occurrences. The target's transitive proof closure and axiom print
are the checks for any dependence on those placeholders.

The VM ran Linux 7.3.4 on x86-64 with networking blocked, four CPUs
requested and 32 GiB of RAM. It had no default routes or global
addresses. The user service probe reported UID 1000, nice 19 and four
Lean threads. Each restricted service requested `NoNewPrivileges` and
denied Unix, IPv4, IPv6 and VSOCK sockets. The probe confirmed denial
of the first three families. Comparator used real Landrun with
`--best-effort` removed. The reader and printer used read access to
the filesystem, writes only under `/dev` and execution of the Lean
toolchain and required loader files. Outer setup and verifier builds
ran outside these restrictions within the offline VM.

The compiler's own binary directory led `PATH` and `LEAN_SYSROOT`
named its prefix. The search path came directly from the package
directories. At 04:15:05 UTC the shared reader replayed
`Nat.add_zero` against itself using `Init.Core`. The printer found
no axioms for that lemma after importing Mathlib and, after comparison,
the solution.

## Comparison and kernel replay

Lake reported 16 jobs for Comparator and 6 for lean4export.
At 04:15:23 UTC Comparator began with no project build outputs.
It built and exported `Erdos971.Challenge` first
(8,706 jobs), then `Erdos971.Main`
(9,642 jobs). These counts include dependencies and cached
work. The build log covered 14 modules in the
scratch project outside the challenge. Both exports selected all
targets below. The configuration permitted only `propext`,
`Quot.sound` and `Classical.choice`.

The Comparator transcript recorded 43 Lean warnings.
Each challenge proof deliberately used a placeholder. All declaration placeholder warnings came from the challenge.

Comparator exited zero and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean) checked each target in sequence.
For Lean 4.33.1 the script replaced the one kernel replay call
in a scratch copy with `Lean.Environment.replay closure empty`
and took the returned environment's `toKernelEnv`. The rest of
the shared reader stayed unchanged.

| Declaration | Replay start UTC | Proof constants | Statement constants | Replay ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos971.erdos_971` | 04:26:47 | 80,677 | 1,889 | 76,607 |

Every target replayed into an empty kernel environment and returned
`RESULT: PASS`. The target types agreed and every definition reached
by the statement matched. There were no unsafe or partial constants.
Each proof closure and the separate solution-only `#print axioms`
reported exactly `propext`, `Classical.choice` and `Quot.sound`.
No proof closure contained `sorryAx`.

## Reproduction differences

The [reproduction script](../util/replay.sh) prepares its own clean
project and cache inputs. Its fetch reports a fresh upstream comparison
when available. The recorded run used a prior fetch for the common
dependencies, a held archive checked against its original commit and
separate checksums for the transfers. The script uses the held source
as the reference for all subsequent file comparisons.
The script checks out all fifteen packages directly when fetching.
The check used six separate packs for the additional dependencies.

The recorded launcher also checked service isolation separately,
limited the VM lifetime, checked the transferred files before and
after execution, recorded resource use and audited the complete log
after termination. The script leaves those outer controls to the
operator. The alternative macOS sandbox and its Landrun stand-in
were not exercised.

## Scope

These checks establish that the selected proof terms prove the
statements written in `Challenge.lean`. The
[statement review](statement_fidelity/_index.md) addresses what those
statements mean. The replay confers no numerical tier.
