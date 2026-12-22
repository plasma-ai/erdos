---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 790"
desc: |
  Comparator, kernel replay and axiom checks for Problem 790 on 22 December
  2026.
created: 2026-12-22T04:48:26Z
updated: 2026-12-22T04:48:26Z
---

# Linux replay for Problem 790

***

## Source and toolchain

On 22 December 2026 UTC the successful Linux check ran from 04:43:53
to 04:48:25. The launcher recorded termination at 04:48:26. An earlier
attempt stopped at the printer preflight before Comparator. Lean
rejected `-Dpp.width=512`. The successful run removed only this
argument from the printer invocation. The proof inputs and validation
checks were identical.

The [source archive](../assets/erdos_790_formalization.tar.gz) contains
6 selected files from
[lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents/tree/b30a2461d03f943f0c574537237cf39e61aa3a4e)
at `b30a2461d03f943f0c574537237cf39e61aa3a4e`. These are four proofs and the Apache
license and notice. The [Formal Conjectures archive](../assets/formal_conjectures.tar.gz)
contains 292 selected files from
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53)
at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, the upstream revision
named in the source catalog. No site content or catalog material
is included.

The Formal Conjectures selection contains `AUTHORS`, `LICENSE`, the
compiler and Lake files, `FormalConjecturesForMathlib` and
`FormalConjecturesUtil` with their root modules, and only Problem
790 under `FormalConjectures/ErdosProblems`. Each archive uses
`git archive --format=tar` with the listed paths, followed by
`gzip -n`. The package checkouts are separate.

The preparation compared the paths, file modes and bytes against the
corresponding entries of each original tree, leaving the held archives
intact. The guest assembled a new scratch project and checked each
file against the prepared inventory.
The project used `leanprover/lean4:v4.33.1` at
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. Its resolved Lake
packages in the check were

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

[Comparator](https://github.com/leanprover/comparator) was at
`575674928e239f5bc452aab72d1dd7b0f1326494` and
[lean4export](https://github.com/leanprover/lean4export) at
`15f6055e299ad5b89345e533cc2192f4cc00f659`. [Landrun](https://github.com/Zouuup/landrun)
was at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` with Go 1.24.0.

Comparator used its own Lean 4.34.0-rc1 at
`3447a668783dbce1a8fdb97101dd067687b2b418` and its nested parser at
`b18d673bd29b476466a51a3be1012df2ed322b10`. The standalone exporter
used the 4.33.0 tag under the project's 4.33.1 compiler. These tool
repositories had no matching 4.33.1 tag. The comparison selected no
definition holes and disabled NanoDa. Landrun was built offline.

## Preparation and isolation

A separate online fetch supplied a clean filesystem with the compiler,
nine resolved dependencies, the Mathlib cache and verifier sources.
The new VM moved those nine packages into the fresh project. The
check confirmed the repository and revision of each package and
checked the source and dependency trees before and after execution.

The two root libraries were added to the scratch Lake configuration.
The [statement](../assets/comparator/Challenge.lean) and
[configuration](../assets/comparator/comparator.json) were placed
at the scratch root for the comparison. The manifest was unchanged.

The scratch `Solution.lean` imports `Solution.Lower` and
`Solution.Upper`. The four proof files have prefix
`proofs/Erdos790.erdos_790.`. The upper module is
`variants.upper_bound.lean` unchanged. The lower module is
`parts.iii.lean` followed by `assembly/LowerSuffix.lean`. This gives
the private lemma `l_lower_log_sq` the public name
`Erdos790Short.lower` and keeps `OMA.disproof`. Lines 4–337 of
`parts.ii.lean` and `variants.near_linear.lean` match those of
`parts.iii.lean`. The suffix includes each declaration from line
338 onwards with the colliding name `OMA.solution` changed to
`OMA.ratio` and `OMA.near_linear` respectively. The proof bodies
are unchanged. The upper target is `OMA.E790.main`. The added
solution library enables the usual implicit binders, as for the
standalone submissions. All five types reach `Erdos790.l`,
`Erdos790.Guarantees` and `Erdos790.DistinctSubsetSumFree`.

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
directories. At 04:44:17 UTC the shared reader replayed
`Nat.add_zero` against itself using `Init.Core`. The printer found
no axioms for that lemma after importing Mathlib and, after comparison,
the solution.

## Comparison and kernel replay

Lake reported 16 jobs for Comparator and 6 for lean4export.
At 04:44:29 UTC Comparator began with no project build outputs.
It built and exported `Challenge` first
(8,707 jobs), then `Solution`
(8,991 jobs). These counts include dependencies and cached
work. The build log covered 285 modules in the
scratch project outside the challenge. Both exports selected all
targets below. The configuration permitted only `propext`,
`Quot.sound` and `Classical.choice`.

The Comparator transcript recorded 70 Lean warnings.
The five intentional challenge placeholders warned at lines 44, 48,
53, 56 and 60. The solution produced 59 copyright-header warnings
(33 in Lower, 25 in Upper, one in the root), two missing module
docstrings (Upper and the root), one warning on the scoped use of
`Classical` in Lower and three deprecations of `Set.mem_setOf_eq`
in Upper. The header warnings concern the Formal Conjectures style
rule. The held release retains its own license and notices.

The local launcher separately warned about access permissions on its
configuration file. That message preceded the guest checks.

Comparator exited zero and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The [named definition check](../util/Compare.lean) confirmed each
target's type and its path through the definitions above, with
identical universe parameters, types and bodies in both modules.

The [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean) checked each target in sequence.
For Lean 4.33.1 the script replaced the one kernel replay call
in a scratch copy with `Lean.Environment.replay closure empty`
and took the returned environment's `toKernelEnv`. The rest of
the shared reader stayed unchanged.

| Declaration | Replay start UTC | Proof constants | Statement constants | Replay ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos790Short.lower` | 04:46:32 | 26,975 | 1,848 | 11,653 |
| `OMA.disproof` | 04:46:54 | 27,441 | 1,941 | 11,933 |
| `OMA.E790.main` | 04:47:17 | 26,979 | 1,891 | 11,898 |
| `OMA.ratio` | 04:47:40 | 27,485 | 1,596 | 11,939 |
| `OMA.near_linear` | 04:48:02 | 27,441 | 1,941 | 11,952 |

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
It checks out all nine packages anew, extracts only the held sources
and includes the paths for this problem in its named definition check.
The recorded check used a helper supporting several problem numbers,
selected this one and used the identical definition paths. The script
reads the comparison inputs from the card. The recorded run checked
those bytes against the frozen review packet and supplied them to the
VM separately. Its configuration path was outside the scratch tree
and the same configuration was also present at the project root.

The recorded run checked package license bytes and verifier executables
against held references. The script checks for the license files, checks
the source revisions and compares the newly built executables against
copies made before comparing the proof. Both use the same build order,
export requirements, reader, printer and proof-closure checks.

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
