---
name: integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/replay_receipt
title: "Linux replay of the asymptotic formula for Problem 361"
desc: |
  Linux replay of Zhuang, Li, Cai and Yang's leading-term theorem on
  22 December 2026. The auxiliary nondivisor lemma is not accepted.
created: 2026-12-22T06:03:03Z
updated: 2026-12-22T06:03:03Z
---

# Linux replay of the asymptotic formula for Problem 361

***

This receipt covers only `Erdos361.Final.erdos361_unconditional`,
the asymptotic theorem for each fixed positive real cutoff
coefficient. The upstream comparison also selects a helper,
`Erdos361.Final.exists_nondivisor`. Its axiom list has two
entries. The helper is outside this acceptance.

## Source and tools

On 22 December 2026 UTC the check used the
[complete archive](../assets/erdos_361_formalization.tar.gz) of
[dyzz/erdos-361](https://github.com/dyzz/erdos-361/tree/a27274845ab5c3d995cc07c37b3219f3b29c5247)
at `a27274845ab5c3d995cc07c37b3219f3b29c5247`. Preparation fetched that
commit and reconstructed the archive with `git archive` and `gzip -n`.
It checked all 145 files against the Git objects, including their
executable bits. Nothing was excluded. The archive retains the
[Apache 2.0 license](https://github.com/dyzz/erdos-361/blob/a27274845ab5c3d995cc07c37b3219f3b29c5247/LICENSE)
and the notices for Mantas Bakšys and Yaël Dillies in `Kneser.lean`
and `MulStab.lean` under `E361/Erdos361/W0/Vendor/`.

The project's [metadata](https://github.com/dyzz/erdos-361/blob/a27274845ab5c3d995cc07c37b3219f3b29c5247/formalization.yaml)
credits Zhong Zhuang, Shisheng Li, Haijiao Cai and Xicheng Yang.
It reports human-directed use of GPT-6 through Codex, including
proof editing, module conversion and kernel replay.

The tree's `Challenge.lean` matches the
[reviewed statement](../assets/statement_fidelity/Challenge.lean)
byte for byte. Its six imports are from Mathlib. The check used
the tree's own [configuration](https://github.com/dyzz/erdos-361/blob/a27274845ab5c3d995cc07c37b3219f3b29c5247/comparator.json)
and both targets in its order. No edits were made to the extracted
sources, challenge, configuration, Lake project or manifest.

[Lean 4.36.0](https://github.com/leanprover/lean4/tree/611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9)
shipped Lake `5.0.0-src+611c117`, Comparator, `leanexport` and
`leanchecker` at `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
There were no separate verifier builds. The check put the toolchain's
binaries first on `PATH` and set `LEAN_SYSROOT` to its prefix.

## First attempt

An earlier run on 22 December 2026 stopped after Comparator and both
replays. The validator required all three standard axioms in both
closures. It exited with status 1 because the helper uses only
`propext` and `Quot.sound`. The outer file checks did not finish.

The run below used a fresh machine and the same source, comparison
and reader. The [validator](../util/validate.py) requires all three
axioms for the theorem. It records the helper separately and
requires its exact pair. The two checks carry different scopes.

## Dependencies and isolation

A separate fetch for Problem 624 on 21 December 2026 UTC prepared
the toolchain and package cache. It reported 9,117 decompressed
files and no project modules built. A new virtual machine started
from that filesystem snapshot. The launcher blocked networking.
The guest found no default IPv4 or IPv6 route and could not resolve
`github.com`. It ran Linux 7.3.4 on x86-64 with four CPUs requested
and 32 GiB of memory.

The checker extracted the held tree into a fresh directory. It
matched the toolchain and nine dependency revisions to the earlier
fetch. The project name differed. The Mathlib entry used an empty
scope, a URL ending in `.git` and the commit in place of the tag
`v4.36.0` for that commit. The launcher moved only the package
directory with its cached outputs and set Mathlib's origin URL to
the spelling in this project. The validator checked the package
set, tracked files, origins, revisions and cached imports before
and after the run.

| Package | Revision |
| --- | --- |
| `mathlib` | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| `plausible` | `054b228ce0ac61d767c6e71ba73a24728f191b72` |
| `LeanSearchClient` | `4fb58e749ef3fc0395fe274f6cab70c2ea85f1c9` |
| `importGraph` | `8370c640afcd1cc3fb1cb9bf1560cc66eafee5e0` |
| `proofwidgets` | `2f0f3520daeac2d9310ff25b7a877a0e5cdaa203` |
| `aesop` | `66ff77cf0c4c898799e4b94d14db55f7a02d0c5a` |
| `Qq` | `ff055a2fcc835935e0ae607339b455a5f5896b4b` |
| `batteries` | `b4b25a3886a16daacaf6615c2eea7170a6e8f458` |
| `Cli` | `50810f72af7618bee62fe9800dc26e806c188703` |

The launcher held the Lean build lock. The checker ran as an
unprivileged user at nice 19 with four Lean threads. Bubblewrap
0.12.0 isolated the network and mounted the file system read-only
outside scratch and temporary space. Comparator used nested
bubblewrap sandboxes. Its resolver shared the outer sandbox's
network. The [adapter](../util/bwrap.sh) supplied the toolchain
path, sysroot and thread count after the environment was cleared.
The reader and axiom print ran in the outer sandbox.

## Comparator

The project had no previous build. Comparator started at
05:56:24 UTC. It built and exported `Challenge` first
(5,252 Lake jobs), then `Erdos361Unconditional`
(7,917 Lake jobs). The counts include cached dependency jobs.
The log names all 134 local solution modules. The compiled module
inventory also matched the project manifest and the challenge.

Both exports named both targets. The configuration allowed only
`propext`, `Quot.sound` and `Classical.choice`. It specified
no definition holes or external kernels. Comparator exited zero
and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

Of 133 warnings, three concerned the challenge. Two flagged the
local auxiliary name `finalMainTerm._proof_1`. The third flagged
the intentional `sorry` at line 99. The other 130 concerned unused
variables and simp arguments, tactic and instance syntax, or
deprecated imports and names. The source's own 126 axiom reports
were separate from the following checks.

## Kernel replay and axioms

The unchanged [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
ran once per target, in order. It imported `Erdos361Unconditional`
and `Challenge` separately at trust level zero. It replayed the
full proof closure into an empty kernel environment and checked
that the replayed target kept its imported type. In each case
the type also matched the challenge, and the reader returned
`RESULT: PASS`. Times are UTC. The two sizes count constants.
The final column gives kernel replay time in milliseconds.

| Target | Scope | Start | Proof | Statement | ms |
| --- | --- | --- | ---: | ---: | ---: |
| `Erdos361.Final.erdos361_unconditional` | claim | 06:01:30 | 61,167 | 4,131 | 63,654 |
| `Erdos361.Final.exists_nondivisor` | auxiliary only | 06:02:46 | 1,413 | 51 | 209 |

Neither proof closure contained an unsafe or partial constant.
For each target the closure inspection and the separate
[`#print axioms`](../util/PrintAxioms.lean) agreed.

- `Erdos361.Final.erdos361_unconditional` uses exactly
  `propext`, `Classical.choice` and `Quot.sound`.
- `Erdos361.Final.exists_nondivisor` uses exactly `propext` and
  `Quot.sound`. Its replay and type comparison succeeded. It does
  not meet the three-axiom condition for separate acceptance.

The statement closures had no differences. The reader compared
declaration kinds, types and universe parameters, definition and
opaque values, inductive constructors and parameter counts, and
constructor parents. For recursors it compared the number of
rules only. The comparison does not inspect theorem proofs.

The validator rechecked the sources, package revisions, compiled
module inventory and both replay records. The script finished at
06:02:55 UTC. The launcher verified the inputs and original
files again.

## Reproduction and scope

The [reproduction script](../util/replay.sh) takes an absolute
scratch directory outside the repository and a phase, `fetch`
or `check`. A fresh fetch compares the extracted files against
the public commit, reports a difference or an unavailable source,
and obtains the toolchain and package cache. This run used the
local archive reconstruction and the earlier dependency snapshot
instead. The launcher handled extraction, package transfer, network
controls, the build lock and outer file checks. It ran the held
`check` phase unchanged. In the filed copy, two line breaks in the
fetch condition follow the repository's shell formatting. The run
used Linux bubblewrap. Neither landrun nor the macOS
[sandbox profile](../util/build.sb) was used.

The check establishes that the proof term for the asymptotic
theorem proves the statement in `Challenge.lean`. The
[statement review and grade](statement_fidelity/_index.md)
address how that statement relates to the problem and claim.
This is a partial answer. The check covers neither the written
argument nor the preprint's additional results. It confers no
numerical tier.
