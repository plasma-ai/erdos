---
name: arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/replay_receipt
title: "Linux replay for Problem 1144"
desc: |
  Comparator, kernel replay and axiom checks for Problem 1144 on 22 December
  2026.
created: 2026-12-22T05:15:56Z
updated: 2026-12-22T05:15:56Z
---

# Linux replay for Problem 1144

***

## Inputs and environment

On 22 December 2026 UTC the check used the
[archive](../assets/erdos_1144_formalization.tar.gz) of
[saasom/Erdos1144](https://github.com/saasom/Erdos1144/tree/a0050daf4bf4992355b5ab189ee9c75cd44795a3)
at `a0050daf4bf4992355b5ab189ee9c75cd44795a3`. The networked fetch ran
from 04:51:35 to 04:53:03 UTC.
It compared the extracted source with a fresh Git archive at the same
commit and found no difference. It obtained the toolchain, verifier
sources, dependency packages and Mathlib cache, reporting 8,297 files
decompressed. No module of the project was built during the fetch.

The check ran from 04:53:24 to 05:14:55 UTC
on Linux 7.3.4, x86-64, in a fresh virtual machine from that filesystem
snapshot with networking blocked. There was no IPv4 or IPv6 default
route or globally scoped address. A GitHub name lookup failed.
The VM requested four CPUs and 32 GiB of memory. The command limit
was 10,500 seconds and the VM limit was 10,800 seconds. The initial
storage check reported 529058455552 bytes and 33375774 inodes free.

The launcher extracted the source afresh and checked all 627 files.
It compared the toolchain and all nine package records with the fetch
project before moving only its package directory to `.lake/packages`.
It found compiled files for all 170 direct Mathlib imports including
the root. It checked the package sets, origins, revisions and tracked
files for the project and both verifiers. The upstream author's own
report mentions six removed benchmark files in a Mathlib checkout.
This check required clean tracked dependencies.

| Project dependency | Revision |
| --- | --- |
| `mathlib` | `5450b53e5ddc75d46418fabb605edbf36bd0beb6` |
| `plausible` | `86210d4ad1b08b086d0bd638637a75246523dbb8` |
| `LeanSearchClient` | `c5d5b8fe6e5158def25cd28eb94e4141ad97c843` |
| `importGraph` | `cdab3938ccabbdb044be6896e251b5814bec932e` |
| `proofwidgets` | `2db6054a44326f8c0230ee0570e2ddb894816511` |
| `aesop` | `f0c6e183ea26531e82773feb4b73ab6595ca17a5` |
| `Qq` | `1cc7e819b9b9bc1e87c9edcccb62e0269e00a809` |
| `batteries` | `5c57f3857ba81924a88b2cdf4f062e34ec04ff11` |
| `Cli` | `13567aed1ac4f12aea9484178e07e51f8c9f7658` |

The toolchain was Lean 4.30.0-rc2 at `3dc1a088b6d2d8eafe25a7cd7ec7b58d731bd7cc`
with Lake `5.0.0-src+3dc1a08`. Both verifier repositories used their
`v4.30.0-rc2` tags. [Comparator](https://github.com/leanprover/comparator)
was at `95e46e658f5955ba1b01596d4ac668630476008c` and the
[lean4export](https://github.com/leanprover/lean4export) executable came
from `12581a6b680d8478175596338eb2d53383a323e3`. Comparator's own
manifest uses the lean4export library at `048394e1afeeb52b0fa27bcf3f1ade2ff0f0ab6d`
and Lean4Checker at `b7398199245524275543dec6113229c9bb4902e5`.
Both libraries were built under Comparator's toolchain.

## Comparison

The non-root check used scheduling priority 19, four Lean threads and
a build lock. Verifier builds began at 04:53:48 UTC. Lake
reported 20 jobs for Comparator and 6 for lean4export.
A restricted preflight replayed `Nat.add_zero` from `Init.Core`
and checked its statement against the same module. A separate print
reported no axioms.

An earlier run on the same source stopped when Comparator rejected
the definition `Erdos.Problem1144.Erdos1144`. The standalone statement
had omitted `Y` and `SquareTarget`. In an isolated reconstruction,
Lean chose a different name for an auxiliary proof used by `∀ᵐ`.
The statement here includes both definitions in source order.
The target, its definition, the submission and the comparison
settings are unchanged.

Before any project build the validator checked the held tree, added
[Challenge.lean](../assets/comparator/Challenge.lean) and
[comparator.json](../assets/comparator/comparator.json) to the scratch
root and appended one `Challenge` library stanza to `lakefile.toml`.
It checked that there were no previous project outputs.

Comparator started at 04:54:01 UTC under a systemd user
service. The preflight, replay and axiom checks also ran as separate
services with `NoNewPrivileges` and a deny list for `AF_UNIX`,
`AF_INET`, `AF_INET6` and `AF_VSOCK`. A probe with the same settings
failed to create each kind of socket. Verifier builds and outer
validators ran outside those services in the offline VM.

This Comparator resolves its tools through `PATH`. The
[adapter](../util/landrun.sh) checked the requested arguments and
removed `--best-effort` to require strict Landlock. Both builds and
exports used landrun at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4`,
built with Go 1.24.0. The builds had write access to `.lake` and
`/dev`. Exports had write access to `/dev` only. The restricted
reader and axiom prints used the direct toolchain binary with its
bin directory alone on `PATH`, an explicit `LEAN_SYSROOT` and Lake's
module path. They could read the filesystem, write to `/dev` and
execute the toolchain and required loader files.

Comparator built and exported `Challenge` first (3,392 Lake jobs),
then `Erdos.Problem1144.Final` (8,890 jobs).
The solution build logged all 578 project modules reached
by literal imports. Job counts include dependencies and cached work.
Both exports named `Erdos.Problem1144.erdos1144`, the three
permitted axioms and the 15 built-in targets. The configuration
disables NanoDa and specifies no definition holes. Comparator exited
zero and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The challenge build warned about the deliberate placeholder on line
61. The solution sources logged 1,192 warnings. There
are historical alternative axioms in `Final.lean` and placeholder
tooling in the vendored Architect source. The following checks concern
only the selected declaration. The development also prints axiom lists
during the build. The independent print below came from a separate
invocation after replay.

## Kernel replay and axioms

This Lean release exposes the replay entry point on `Lean.Environment`.
In a scratch copy of the [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean) the sole edit replaced
`let replayed ← empty.toKernelEnv.replay closure` with
`let replayed := (← Lean.Environment.replay closure empty).toKernelEnv`.
The comparison of statement definitions was unchanged.

The reader imported `Erdos.Problem1144.Final`, collected the proof's
transitive dependencies and replayed that closure into an empty kernel
environment. It recovered the target with its imported type. A separate
import of `Challenge` gave the identical target type. The replay ended
`RESULT: PASS`. Both closure columns count constants. Start is UTC and
the duration measures kernel replay alone.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos.Problem1144.erdos1144` | 05:12:22 | 80,713 | 2,887 | 133,405 |

The proof closure contained no unsafe or partial constants. The closure
and the independent `#print axioms` both showed exactly `propext`,
`Classical.choice` and `Quot.sound`. The statement comparison found no
difference in declaration kinds, types, universe parameters, definition
or opaque values, inductive constructors or parameter counts, or
constructor parents. It checks recursor rule counts only and does not
compare theorem proofs.

The script finished at 05:14:55 UTC. The validators rechecked
the archive contents, comparison additions, executable bits and package
records, excluding generated files in the project's `.lake` directory.
The launcher checked all 629 scratch files outside that directory and
rechecked its held inputs, operator files and landrun binary.

## Reproduction and scope

The [reproduction script](../util/replay.sh) reports a difference from
a fresh upstream extraction and keeps the held tree. The recorded
fetch required a successful match. The script reuses the fetch tree.
The fresh extraction, package transfer, service probe, build lock and
outer checks were part of the separate VM launcher. The run checked
the adapted reader and manifests against fixed digests and checked
binary integrity by checksum. The reproduction utilities compare
the reader edit and binaries directly, and verify manifests against
the archive or pinned tool checkouts. The macOS branch was outside
this Linux run.

The checks establish that the selected proof term proves the statement
written in [Challenge.lean](../assets/comparator/Challenge.lean).
The separate [statement review and grade](statement_fidelity/_index.md)
address its relation to the question and claim. This replay does not
verify the written argument or confer a numerical tier.
