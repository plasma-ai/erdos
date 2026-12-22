---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/replay_receipt
title: "Linux replay for Problem 824"
desc: |
  Comparator, kernel replay and axiom checks for Problem 824 on 22 December
  2026.
created: 2026-12-22T04:43:54Z
updated: 2026-12-22T04:43:54Z
---

# Linux replay for Problem 824

***

## Source and toolchain

On 22 December 2026 UTC the Linux check ran from 04:15:27 to
04:37:24. The VM stopped at 04:37:25. The
[held archive](../assets/erdos_824_formalization.tar.gz) is the full
tree of [cadamcat/equal-divisor-sums-lean4](https://github.com/cadamcat/equal-divisor-sums-lean4/tree/6280393739de142f3c54160ce7083110ed55f194)
at `6280393739de142f3c54160ce7083110ed55f194`. The check
reconstructed the complete Git tree from the archive, including
executable bits, and matched it to the original commit. It left
every solution source intact.

The project used `leanprover/lean4:v4.34.1` at
`5045d0056413266e57c625dcd7c365b10e377c52`. Its resolved Lake
packages in the check were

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

[Comparator](https://github.com/leanprover/comparator) was at
`d03acab154d269c06e60e4de7e4cc85deebff94b` and
[lean4export](https://github.com/leanprover/lean4export) at
`076e8e57707e813375e8f9da8bf989799ace9680`. [Landrun](https://github.com/Zouuup/landrun)
was at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` with Go 1.24.0.

Both tools used their 4.34.0 tags and the project's compiler. The
nested parser and the standalone exporter shared a revision. The
check used the image's hash-checked Landrun binary. A separate,
offline verifier build used Rust and Cargo 1.92.0 with frozen inputs
to build [NanoDa](https://github.com/robsimmons/nanoda_lib)
at `68d5ca9db226849b41a6fff59d796ff19d0a8840`. Its executable matched
the previous build from the same tool sources. The original
configuration required NanoDa.

## Preparation and isolation

A separate online fetch supplied a clean filesystem with the compiler,
nine resolved dependencies, the Mathlib cache and verifier sources.
The new VM moved those nine packages into the fresh project. The
check confirmed the repository and revision of each package and
checked the source and dependency trees before and after execution.

The original `lakefile.lean` and `lake-manifest.json` were held
aside and checked again. The scratch [Lake configuration](../assets/build_configuration/lakefile.toml)
and [manifest](../assets/build_configuration/lake-manifest.json) select
the nine base packages from the original 43 entries and make Mathlib
direct. The [dependency helper](../util/dependencies.py) follows
the solution imports from the actual pinned sources. It uses
`openai/math` under `lean` at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
The compatibility patches applied to `AlexKontorovich/PrimeNumberTheoremAnd`
at `c39a751132c88b6e8080b74c74023fd95b3d8be0` and `math-inc/strongpnt`
at `2f5835c322314f55f1026ec2f139d704b7c45c69`. The added
`PNT5_Strong.lean` has a stale abbreviated index entry. The preparation
checked all 5,754 added lines. Only 71 OAI modules and two patched
PrimeNumberTheoremAnd modules joined the 987 local modules. No
StrongPNT source entered this import set.

The archive's `comparator.json` assigns `Erdos824.h` to
`definition_names`. This allows a hole in Comparator's definition
comparison. The shared reader checked the entire reachable statement
closure without that exception. A [separate check](../util/CompareH.lean)
also required direct use of `h` in the challenge type and verified
identical universe parameters, types and bodies for `Erdos824.h`
in both environments. It succeeded.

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
directories. At 04:15:48 UTC the shared reader replayed
`Nat.add_zero` against itself using `Init.Core`. The printer found
no axioms for that lemma after importing Mathlib and, after comparison,
the solution.

## Comparison and kernel replay

Lake reported 16 jobs for Comparator and 6 for lean4export.
At 04:16:03 UTC Comparator began with no project build outputs.
It built and exported `Challenge` first
(8,925 jobs), then `Erdos824`
(9,984 jobs). These counts include dependencies and cached
work. The build log covered 1,060 modules in the
scratch project outside the challenge. Both exports selected all
targets below. The configuration permitted only `propext`,
`Quot.sound` and `Classical.choice`.

The Comparator transcript recorded 2,075 Lean warnings.
Each challenge proof deliberately used a placeholder. All declaration placeholder warnings came from the challenge.

Comparator exited zero and reported

```text
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
```

The [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean) checked each target in sequence.
The shared reader ran unchanged.

| Declaration | Replay start UTC | Proof constants | Statement constants | Replay ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos824.erdos_824` | 04:35:30 | 92,243 | 1,923 | 99,456 |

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
The run uploaded the exact reduced import set and independently
checked all 65 patch outputs. The script reconstructs that set from
the pinned Git objects and patches, repeats it offline and compares
the entire dependency archive. It builds NanoDa and Landrun in the
check itself.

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
