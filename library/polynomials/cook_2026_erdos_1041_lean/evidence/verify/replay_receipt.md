---
name: polynomials/cook_2026_erdos_1041_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 1041"
desc: |
  Comparator, kernel replay and axiom checks for Problem 1041 on 22 December
  2026.
created: 2026-12-22T05:42:17Z
updated: 2026-12-22T05:42:17Z
---

# Linux replay for Problem 1041

***

## Examined artifacts

The offline run on 22 December 2026 UTC started at 05:34:46. It
finished its checks at 05:42:16 and stopped at 05:42:17. The
[held archive](../assets/erdos_1041_formalization.tar.gz) comes from
[wcook04/plectis-erdos](https://github.com/wcook04/plectis-erdos/tree/0ee31b3a99ef93d2b679a427b474b23710597bad)
at `0ee31b3a99ef93d2b679a427b474b23710597bad`.
The [result](../../erdos_1041.md) names three declarations.
The scratch project used Lean 4.29.1
`f72c35b3f637c8c6571d353742168ab66cc22c00` and retained
all nine revisions of the held `lake-manifest.json`.

| Package | Revision |
| --- | --- |
| `mathlib` | `5e932f97dd25535344f80f9dd8da3aab83df0fe6` |
| `plausible` | `83e90935a17ca19ebe4b7893c7f7066e266f50d3` |
| `LeanSearchClient` | `c5d5b8fe6e5158def25cd28eb94e4141ad97c843` |
| `importGraph` | `48d5698bc464786347c1b0d859b18f938420f060` |
| `proofwidgets` | `4dd0959c44d1af0462bd604d0f87c5781307d709` |
| `aesop` | `7152850e7b216a0d409701617721b6e469d34bf6` |
| `Qq` | `707efb56d0696634e9e965523a1bbe9ac6ce141d` |
| `batteries` | `756e3321fd3b02a85ffda19fef789916223e578c` |
| `Cli` | `7802da01beb530bf051ab657443f9cd9bc3e1a29` |

No Comparator tag exists for 4.29.1. The run used the verifier
revisions named by the [Plectis release contract](https://github.com/wcook04/plectis-erdos/blob/0ee31b3a99ef93d2b679a427b474b23710597bad/verification/external-verification-release-contract.json).
That contract illustrates another theorem.
[Comparator](https://github.com/leanprover/comparator)
`789279735fe44c1c05dc54bb9f46ba4d9b8c7611` used its own Lean 4.33.0-rc2
`d8b18978322de05a8f3dba51ef03cf5461676c17` and parser
`9fb131bb100eb32ccf6836f14e4f8328d13b6792`. The standalone
[lean4export](https://github.com/leanprover/lean4export)
`6f4e21dd70c3c11d7fbd07d39e3192792c657448` used the project's Lean 4.29.1.
[Landrun](https://github.com/Zouuup/landrun)
`811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` used Go 1.24.0.
The Comparator verdict uses Lean 4.33.0-rc2. The independent
empty-kernel replays below use Lean 4.29.1. All three executables
were built offline. The builds of Comparator
and lean4export reported 16 and 6 Lake jobs respectively.

## Preparation and isolation

A separate networked fetch checked the held source inventory against a
fresh archive of the selected paths at the pinned commit. They agreed.
That machine obtained the toolchains, verifier sources, manifest
dependencies and Mathlib cache. It did not build any proof module.
The offline machine assembled a fresh project using the held archive,
the [import](../assets/assembly/Solution.lean), the
[Lake additions](../assets/assembly/append.toml),
the [statement](../assets/comparator/Challenge.lean) and
[configuration](../assets/comparator/comparator.json).
It checked the source tree, package identities and licenses before
comparison and again after comparison and replay.

The check used an x86-64 Linux 7.3.4 VM with four CPUs requested and
32 GiB of memory. Peak resident memory of the timed check was
1,646,184 KiB. The VM blocked networking and reported
no default routes or globally scoped addresses. The checker used UID
1000, nice 19 and four Lean threads. Its 14 restricted systemd services
requested `NoNewPrivileges` and denied Unix, IPv4, IPv6 and VSOCK
sockets. The probe tested the first three. Comparator used real Landrun
without its `--best-effort` flag. The build could write to `.lake`.
Readers had read access, writes under `/dev` and execution of the Lean
toolchain and loader dependencies. Setup and tool builds ran outside
the service restrictions within the offline VM.

## Comparison and replay

At 05:35:13 UTC the reader preflight began. It replayed
`Nat.add_zero` in `Init.Core` (31 entries in one call) and checked
the printer with Mathlib. A separate [probe](../util/Probe.lean)
replayed 45 entries in five calls. It exercised the four quotient
primitives and colliding `List.map_id` names. The machine then
elaborated the definition helper without running it. At 05:35:23 UTC
Comparator began with no project build outputs. It built and exported
`Challenge` (8,249 jobs) before `Solution` (8,261 jobs).
Job totals include cached work. The log names all 13 solution-side
modules including the import wrapper. Both exports selected the three
targets, allowed only `propext`, `Quot.sound` and `Classical.choice`
and included the pinned verifier's primitive targets. The configuration
left no definition holes and disabled Nanoda.

Lean emitted 1,026 warnings. Lines 43, 55 and 64 of the challenge
warned for the three intended proof placeholders. The solution emitted
1,023 diagnostics across eight files. They concerned 899 unused `simp`
arguments, 43 unused variables, 46 unnecessary tactical sequences,
16 ineffective tactics (nine `ring` and seven `push_cast`), 14
unreachable tactics, four deprecated `push_neg` uses and one suggestion
to use `simp` instead of `simpa`. They report tactic or variable usage.
None introduced a proof placeholder. The three informational axiom
prints in `HausdorffLength.lean` cover the two selected Hausdorff
theorems and a separate negation lemma.

The networked setup warned about a pager alternative, a missing pager
manual link and the combined certificate bundle during rehashing.
The host launcher for both phases warned about access permissions on
its local configuration. None was a proof diagnostic.

Comparator exited zero and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The [named definition check](../util/Compare.lean) verified 25
target-definition pairs across 14 definitions. Both witness statements
reach `f` and its ten scalar definitions. The first also reaches
`pathLength` and the second `Omega`. The third statement uses `fcLength`.
The comparison found identical universe parameters, types and bodies
in the two modules. It also checked the universe parameters and types
of the three theorems.

The [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean) ran separately on each solution target.
For the 4.29.1 API, [adapt.py](../util/adapt.py) inserts a
[batching helper](../util/Batches.lean) and replaces the single
replay invocation. It preserves the traversal, target checks and
separate challenge import. An earlier single-call run emitted 168
panics in Lean's temporary index of normalized names. A subsequent
probe stopped at `Eq.rec` when a recursor was separated from its
inductive declaration. Neither run supplies a verdict here.

The successful caller starts with an empty kernel for each target.
It partitions the complete closure by dependencies to separate names
that collide in the elaborator index. It keeps each inductive family
with its constructors and recursors. It replays equality before the
quotient primitives and places each quotient entry in a separate
call. Each call to Lean 4.29.1's stock `Lean.Environment.replay`
receives the preceding checked kernel with a fresh elaborator index.
No imported kernel entries seed the replay. `LEAN_ABORT_ON_PANIC=1`
was set for the readers.

The helper rejects omissions, repetitions, unsafe and partial entries,
and split inductive families. It checks that every closure name occurs
in the final kernel with the expected type and universe parameters.
The totals count closure entries, including declarations generated as
a block. Elapsed replay times include partitioning and coverage checks.

| Declaration | Replay start UTC | Proof constants | Statement constants | Calls | Replay ms |
| --- | --- | ---: | ---: | ---: | ---: |
| `Erdos1041.Counterexample.erdos1041_counterexample` | 05:39:25 | 52,300 | 3,337 | 19 | 43,959 |
| `Erdos1041.Counterexample.erdos1041_counterexample_hausdorff` | 05:40:22 | 52,563 | 3,388 | 19 | 44,163 |
| `Erdos1041.Counterexample.erdos1041_hausdorff_answer_false` | 05:41:19 | 52,680 | 3,706 | 19 | 44,504 |

Each replay into an empty kernel environment returned `RESULT: PASS`.
Every target type and the full statement closure agreed under the
shared reader's comparison. The statement comparison checks the types
and universe parameters, the bodies of definitions and opaque constants,
and selected data for the other constant kinds. It does not compare
proof bodies or every field of `ConstantInfo`. The reader
found no unsafe or partial constants. Each proof closure and the
separate solution-only `#print axioms` reported exactly `propext`,
`Classical.choice` and `Quot.sound`. No proof closure contained `sorryAx`.

## Reproduction differences

The [script](../util/replay.sh) takes a separate cache utility checkout
and fetches the nine pinned packages into its own scratch project.
It compares the fresh upstream archive directly with the held tar.
The recorded fetch compared file contents and modes with the held
inventory, used `lake exe cache get` in a seed project with the same
manifest, toolchain and Lake configuration, and transferred the package
directory through a filesystem snapshot. The recorded offline VM used
separate transfers for the proof, configuration and helpers. The script
reads those files from the card and uses the same definitions, proof
inputs, export targets, reader adaptation and axiom policy.

The recorded check verified the transfers, license bytes, manifest
and source inventories, checked the reader adaptation and Landrun
against reference bytes, and retained a full transcript and timings.
Comparator and the standalone exporter had no independent reference
binary. The verifier and wrapper hashes agreed across all three runs.
The VM built Landrun before the two Lean tools. The script builds
Landrun after them on Linux and compares tool executables to copies made before
the proof build. It checks the held source against the assembled files
and verifies the pinned dependency checkouts. It checks that package
licenses are present without repeating the recorded byte comparisons.
It relies on the operator for VM isolation and the service manager.
It omits the VM-specific network and service probes and the independent
host transcript audit.
The script saves the combined transcript as `check.log` and checks
for fatal diagnostics, coverage and matching closure sizes.
The macOS alternative uses the supplied sandbox profile and a Landrun
stand-in. It was not run here and offers no Landrun isolation. Neither
branch of the packaged reproducer was used to obtain this receipt.

## Scope

The checks establish that the proof terms prove the selected
[challenge statements](../assets/comparator/Challenge.lean).
Their relation to the mathematical result and to Problem 1041 is
the subject of the [separate review](statement_fidelity/_index.md).
No general parameter family or manuscript proof was checked.
