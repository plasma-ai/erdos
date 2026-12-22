---
name: integer_sequences/xu_2026_erdos_689_lean/evidence/verify/replay_receipt
title: "Linux replay for Problem 689"
desc: |
  Comparator, NanoDa, kernel replay and axiom checks for Problem 689 on 22
  December 2026.
created: 2026-12-22T03:21:53Z
updated: 2026-12-22T03:21:53Z
---

# Linux replay for Problem 689

***

On 22 December 2026 UTC, Plasma AI rebuilt and checked
`Erdos689.Palomar.eventual_double_cover`.

## Source and tools

The [archive](../assets/erdos_689_formalization.tar.gz) holds the complete
[linrock/math-proofs](https://github.com/linrock/math-proofs) tree
at `54f272582dd71321ab9d458663d675edd3d0a463`. The files
`erdos-689/Challenge.lean` and `erdos-689/Solution.lean` matched the
digests in [the registration](https://data.palomar-registry.org/entries/PALOMAR-2026-09-20-000002-v1.json)
`PALOMAR-2026-09-20-000002-v1`. The project, challenge, solution,
`comparator.json` and Lake inputs were unchanged.

The project used Lean `4.33.1` at
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6` and Lake `5.0.0-src+819816b`.
All nine package checkouts matched `erdos-689/lake-manifest.json`.

| Package | Revision |
| --- | --- |
| plausible | `b7eb3304aeae834b12dda98993a37f6a41f6f0bb` |
| LeanSearchClient | `5f4d51b81cbd3f6b32b156bfad9056621a040404` |
| importGraph | `16f02aa7642864af59f1ff0e384a015994db9118` |
| proofwidgets | `4be2e3d5087eeb272cf5a8853b8f9dd025ef5957` |
| aesop | `3448c0bcc5ce01b2d1546e483ec3620e32df3d0e` |
| Qq | `92c15be17b7caf78c2ad767ec40f89052d908d81` |
| batteries | `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` |
| Cli | `6130a47896ce867c6a4a55373441e59e565bad0f` |
| mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |

The check used the four verifier revisions from the registration.

| Tool | Revision |
| --- | --- |
| Comparator | `575674928e239f5bc452aab72d1dd7b0f1326494` |
| lean4export | `15f6055e299ad5b89345e533cc2192f4cc00f659` |
| NanoDa | `68d5ca9db226849b41a6fff59d796ff19d0a8840` |
| landrun | `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` |

Comparator used its own Lean `4.34.0-rc1` at
`3447a668783dbce1a8fdb97101dd067687b2b418` and its lean4export parser
dependency at `b18d673bd29b476466a51a3be1012df2ed322b10`.
The standalone exporter declares Lean `4.33.0`. Its Lake environment
and build used `ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1` to read the
project's compiled modules. This is the stable patch case of the
[registration workflow's compatibility check](https://github.com/PalomarRegistry/PalomarSubmission/blob/3561d237dcc4b28482558ad28a64d767d7cc8615/scripts/verify_submission.py#L249-L271).
No toolchain file was edited.

## Build and isolation

A networked Linux VM compared the extracted tree, including executable
bits, with a fresh Git archive of the pinned commit. They matched. It
fetched Mathlib's prebuilt cache, the verifier sources, locked Cargo
crates and Go modules. It built no module of the submitted project.
The setup used elan 4.2.3, Go 1.24.0 and Rust and Cargo 1.92.0.

A separate Linux 7.3.4 x86-64 VM started from that filesystem snapshot.
It requested four CPUs and 32 GiB of memory with networking disabled.
There was no IPv4 or IPv6 default route and `github.com` did not
resolve. An unprivileged user ran the check. A test service under
the same systemd socket policy reported nice 19, four Lean threads
and refusal of Unix sockets.

The [script](../util/replay.sh) built the four verifiers offline.
Cargo used `--frozen --jobs 4` and Go used `-p 4` with its proxy off.
Go verified the modules. Comparator ran under the user manager with
`RestrictAddressFamilies=~AF_UNIX`. Its [adapter](../util/landrun.sh)
removed the leading `--best-effort`, passed `LEAN_NUM_THREADS=4`
and invoked the real landrun. This restriction covers Comparator's
sandboxed commands. The separate replay and axiom print relied on the
offline VM and the unprivileged account. No check established a
scratch-only write boundary for the entire VM.

Lake reported 16 jobs for Comparator and 6 for lean4export.
Comparator built and exported `Challenge` (8,707 jobs) before
building and exporting `Solution` (8,882 jobs). The configuration
names one theorem, no additional definitions and three permitted
axioms. NanoDa was enabled. Comparator reported

```text
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
```

The verifier binaries passed the post-Comparator byte check.
Before and after verification the validator compared the full source
with the archive, including executable bits, excluding only the
project's `.lake` directory. The launcher rechecked the inputs and
six project files, including the manifest and the configuration.

## Kernel replay

The [shared Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was unchanged. For Lean 4.33.1 the script replaced one line in a
scratch copy. The original line was

```lean
let replayed ← empty.toKernelEnv.replay closure
```

The line used was

```lean
let replayed := (← Lean.Environment.replay closure empty).toKernelEnv
```

That API returns an environment wrapping the checked kernel environment.
The lookup uses the latter. All other lines were identical. The run
imported `Solution` and checked the target's complete dependency closure
in an empty environment. It found the replayed target with the imported
type. It separately imported `Challenge` and found the same target type.

Verifier builds began at 02:59:51 UTC. Comparator started at
03:00:39, replay at 03:20:16 and the script reported completion
at 03:21:42 UTC. Both closure sizes count constants. The duration
measures kernel replay alone.

| Target | Proof | Statement | ms |
| --- | ---: | ---: | ---: |
| `Erdos689.Palomar.eventual_double_cover` | 81,175 | 512 | 71,470 |

The result was `RESULT: PASS`. The closure contained no unsafe or
partial constant. The closure and the separate `#print axioms` each
gave exactly `propext`, `Classical.choice` and `Quot.sound`.
The build warned about `sorry` in the challenge and in
`Proofs/PrimeNumberTheoremAnd/Wiener.lean` at lines 324 and 343.
No `sorryAx` occurs in the solution target's closure.

The statement comparison found no mismatch in types, universe
parameters, definition and opaque values, inductive constructors
and parameter counts, or constructor parents. It compares recursor
rule counts only and does not compare theorem proofs.

## Reproduction and limits

The [instructions](../_index.md) give the Linux prerequisites. The VM
setup, network restriction, probes and outer file checks were separate
from the script. The run additionally checked fixed digests for the
archive, the two registered files and the adapted replay. The retained
scripts use the held archive and the shared replay by path and check
the substitution directly. Their build, comparison, replay and axiom
commands are the ones used here. The source inventory in the archive
does not constitute an independent provenance audit. This run did not
repeat the registry's protected challenge alias or provenance procedure.

These checks establish that the solution proves the statement in
`Challenge.lean`. The [graded review](statement_fidelity/_index.md)
addresses what that statement says about Problem 689. The run gives
no assessment of the written manuscript and confers no numerical tier.
