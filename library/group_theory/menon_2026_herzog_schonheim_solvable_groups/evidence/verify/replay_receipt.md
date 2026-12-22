---
name: group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/replay_receipt
title: "Linux replay for Problem 274"
desc: |
  Linux build, comparison and kernel replay for Problem 274.
created: 2026-12-22T06:44:49Z
updated: 2026-12-22T06:44:49Z
---

# Linux replay for Problem 274

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked the index and
cardinality statements for solvable groups in Problem 274.

## Sources

The [archive](../assets/erdos_274_formalization.tar.gz) holds all 51 files from
[Jostamon/erdos274-hs-solvable](https://github.com/Jostamon/erdos274-hs-solvable/tree/d701decf37c225a3e5326fade4bd92121b1f93d4)
at `d701decf37c225a3e5326fade4bd92121b1f93d4`. Murali Menon is
the author. The project credits Claude and OpenAI Codex with work on
the proof and formalization. The archive retains the Apache 2.0 license
and the attribution to Google DeepMind's Formal Conjectures project
for the covering definition.

The check used the upstream `Challenge.lean`, `Solution.lean` and
`comparator.json` unchanged. The challenge imports only Mathlib. It
declares the covering structure at lines 53–61 and the two targets
at lines 67–71 and 76–80. The configuration selects both theorems,
no definition holes and only the three axioms listed below.

Lean `4.35.0-rc2` at `11acb17ec6b07a8f9e9173e6845197929540936b`
and Lake `5.0.0-src+11acb17` used all nine package revisions from
the manifest.

| Package | Revision |
| --- | --- |
| mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` |
| plausible | `e50948299c4dc4a4c21b1c34b6a6a4fddc19f912` |
| LeanSearchClient | `95e037bfdc31d3916ac615446847fb01960e2719` |
| importGraph | `10930f8138f0462dbd744a91fc03a16fae0e046f` |
| proofwidgets | `4c70ac059693669e5756e32a7a94b57ee1e99dc5` |
| aesop | `75d936c7af167cc93fac0d31237682fc2204591d` |
| Qq | `786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334` |
| batteries | `ed9b316aabe389fec1ef43c3326ab48c7e59be42` |
| Cli | `2842b9871b04862f944c032e34052cb9448ccb71` |

Comparator and lean4export used the tag `v4.35.0-rc2`. Comparator's
own lean4export dependency used the same revision. The Linux check
used landrun built with Go 1.26.12.

| Tool | Revision |
| --- | --- |
| Comparator | `32bd61da1d68fbaa310234964e9b820b03a0f82f` |
| lean4export | `6cea97789dc088ea47fcea15692db85685aedac5` |
| landrun | `573aa723afb16bb1da2dbe24fc00df46cd0ad13b` |

## Reproduction and isolation

The first launch exited with status 127 before verification. Its
search path omitted `runuser`. The retry kept the inherited path after
prepending the toolchain manager's bin directory. This was the only
change to the guest inputs.

The retry ran in a separate Modal VM on x86-64 Linux 7.3.4, requested
with four CPUs and 32 GiB. Networking was disabled at creation. The
guest had no default route or global address. A DNS lookup for
`github.com` failed. The host client warned about permissions on its
local configuration file. This warning came before the guest check.

The [script](../util/replay.sh) has a networked fetch phase. In its
place the operator compared the archive with the pinned Git tree,
including every executable bit, and reused the offline dependency
snapshot from Problem 60. The toolchain and resolved packages matched.
The manifests differed in project name and the spelling and scope of
the Mathlib source. The guest adjusted the disposable Mathlib clone's
origin. The toolchain files differed by a final newline. The project
started from a fresh extraction without a prior build.

The guest ran the script's check phase. The
[validator](../util/validate.py) compared every source file and its
executable bit outside `.lake` with the archive before Comparator, after
Comparator and after replay. It checked package and tool revisions,
origins and tracked files each time. The run also checked a private
checksum of the archive. The retained validator checks its upstream
revision and contents without this extra checksum. The launcher
rechecked the original inputs and source after replay.

The services ran as an unprivileged user under systemd with niceness
19, four Lean threads and no new privileges. The policy denied Unix,
IPv4, IPv6 and VSOCK socket creation. A separate test confirmed the
first three denials. Comparator used the [landrun wrapper](../util/landrun.sh)
without best-effort mode. The separate readers used landrun with
read-only access to the filesystem apart from `/dev`. These services
shared a VM. The macOS profile was not tested.

## Build and comparison

The tool builds started at 06:36:30 UTC and reported 16 and 6 Lake
jobs. At 06:36:48 UTC the shared reader began its preflight on
`Nat.add_zero`. Its replay passed. The guest elaborated the additional
comparison program without running its main function before the
solution build.

Comparator began at 06:36:50 UTC. It built the challenge first
(1,080 Lake jobs) and then the solution (2,275 jobs), including all
41 local solution modules. The challenge produced four warnings.
Lines 38 and 73 exceeded the line limit. Lines 67 and 76 used `sorry`
for the two challenge proofs. The solution emitted no warnings.

Comparator exported both selected declarations from each module with
the same primitives and permitted axioms. It exited zero and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The configuration did not request NanoDa. The separate
[comparison](../util/Compare.lean) confirmed the same `ExactCovering`
inductive declaration and five-field constructor. It checked both
wrappers' types and universe parameters. The first wrapper uses
`Erdos274.herzog_schonheim.variants.solvable`. The second uses
`Erdos274.erdos_274.variants.solvable`.

## Kernel replay

The [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
ran separately on each target. The columns give the UTC start, proof
and statement closure sizes in constants and kernel replay time in
milliseconds.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos274.Palomar.herzog_schonheim_solvable` | 06:38:00 | 23,478 | 1,356 | 11,888 |
| `Erdos274.Palomar.erdos_274_solvable` | 06:38:17 | 23,503 | 1,169 | 12,068 |

Both runs ended `RESULT: PASS`. The kernel replayed the complete
proof closures into empty environments. Neither closure contained
unsafe or partial constants. Each target type matched its challenge.
All statement dependencies matched, including the types, universe
parameters and values of definitions and opaque constants. The reader
omits theorem proof comparison. For recursors it compares the number
of rules without comparing rule bodies.

Each closure and each separate [axiom print](../util/PrintAxioms.lean)
gave exactly `propext`, `Classical.choice` and `Quot.sound`. The axiom
step began at 06:38:35 UTC. The check ended at 06:38:36 UTC with
status zero. The timed check took 136.54 seconds.

## Reading the combined log

The host's original line reader rejected the combined log with
`Incomplete restricted services`. The guest had already checked
Comparator's own output separately and returned zero. In the combined
log, systemd wrote four lines into the middle of the module name in
Comparator job 2272. The interrupted record read

```text
COMPARATOR ✔ [2272/2275] Built Erdos27Finished with result: success
Main processes terminated with: code=exited/status=0
Service runtime: 1min 4.820s
CPU time consumed: 2min 2.595s
4.KnownCases.Solvable.SmallPrimes (2.1s)
```

The post-run audit used a separate copy. It moved the final 41 bytes
of this record, including the newline, immediately before the 143
bytes of service output. This rejoined the single build line for
`Erdos274.KnownCases.Solvable.SmallPrimes`. The interruption was unique.
Reversing this one exchange reproduced the original log byte for byte.
The audit reran the unchanged checks on the two streams read this way.
All ten services reported success and exit zero. An independent check
matched the service records, build inventory, timings, warnings,
exports, premises and replay results. No proof check was repeated or
waived.

## Scope

These checks establish the two theorems as stated in `Challenge.lean`.
The [graded statement review](statement_fidelity/_index.md) addresses
the mathematical translation. This is a partial answer for solvable
groups, finite or infinite. The general question and novelty lie
outside this check.
