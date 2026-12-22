---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/replay_receipt
title: "Linux replay for Problem 18"
desc: |
  Comparator, kernel replay and axiom checks for Problem 18 on 22 December
  2026.
created: 2026-12-22T04:11:13Z
updated: 2026-12-22T04:11:13Z
---

# Linux replay for Problem 18

***

## Source and tools

On 22 December 2026 UTC the check used the
[held archive](../assets/erdos_18_formalization.tar.gz) of
[vinnor/erdos-18](https://github.com/vinnor/erdos-18/tree/92de2ab5d5025fc5bb20edaa04705f958e517d11)
at `92de2ab5d5025fc5bb20edaa04705f958e517d11`. Preparation reproduced the
compressed archive byte for byte from local Git objects at that
commit. It checked the file contents and executable bits in the
selected tree, `LICENSE` and `erdos18_lean/`. There was no fresh
network comparison for this project during the recorded check.

Lean 4.36.0 at `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`
shipped [Lake](https://github.com/leanprover/lean4/tree/611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9/src/lake)
`5.0.0-src+611c117`, Comparator, the `leanexport` exporter
and `leanchecker`. All four used that same revision. There were
no separate verifier builds. The script put the toolchain binaries
first on `PATH` and set `LEAN_SYSROOT` to the toolchain prefix.

## Dependencies and isolation

A separate fetch on 21 December 2026 UTC prepared this Lean release
and its dependencies for Problem 624, reporting 9,117 decompressed
cache files. It reported no project module built. A new virtual machine
started from that filesystem snapshot for this check. Its launcher
blocked networking. The guest found no default IPv4 or IPv6 route
and could not resolve `github.com`. The machine ran Linux 7.3.4 on
x86-64 with four CPUs requested and 32 GiB of RAM.

The checker extracted Problem 18 into a fresh directory. It matched
the toolchain and all nine packages against the fetch manifest. The
root project name differed. Mathlib's entry used an empty scope and
a trailing `.git` on the repository URL. The launcher moved only the
package directory, including cached outputs, and aligned the Mathlib
origin URL. The validator checked package names, origins, revisions
and tracked files before and after the run.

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

The launcher held the machine's Lean build lock. The checker ran as
an unprivileged user at nice 19 with four Lean threads. The check used
bubblewrap 0.12.0 with an isolated network namespace, read-only root
and writable scratch and temporary space. Comparator ran its own
nested bubblewrap sandboxes. Its dependency resolver shared only
the outer sandbox's network. The [adapter](../util/bwrap.sh) retained
the sandbox arguments and set the toolchain path, sysroot and thread
count inside the cleared environment. The reader and axiom print ran
in the outer sandbox.

## Comparator

The validator copied [Challenge.lean](../assets/comparator/Challenge.lean)
and [comparator.json](../assets/comparator/comparator.json) to
the scratch project and appended the `Challenge` library stanza to
`lakefile.toml`. The solution files and lockfile stayed unchanged.
No project build directory was present. Comparator started at
04:05:01 UTC. It built and exported `Challenge`
first (3,982 Lake jobs), then `Erdos18.PrimeFieldMain`
(5,823 Lake jobs). The counts include dependency jobs and
cached work. The build log names all eleven local solution modules.

Both exports named both targets. The configuration permitted exactly
`propext`, `Quot.sound` and `Classical.choice`. It specified no
definition holes or external kernels. Comparator exited zero
and reported

```text
Lean default kernel accepts the solution
Your solution is okay!
```

The two `sorry` warnings concerned the intentional placeholders
in the challenge. Other build warnings concerned module imports,
deprecated names and unused arguments or bindings.

## Kernel replay and axioms

The unchanged [shared reader](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean) ran once per target, in order.
Each invocation imported `Erdos18.PrimeFieldMain` and replayed its
target's full transitive dependency closure into an empty kernel
environment. The target retained its imported type after replay.
Its type matched the separate import of `Challenge`. Each invocation
ended with `RESULT: PASS`. Start times are UTC. Closure sizes count
constants. Durations measure kernel replay alone.

| Target | Start | Proof | Statement | ms |
| --- | --- | ---: | ---: | ---: |
| `Erdos18.erdos18_alpha3_loglog1` | 04:07:56 | 32,379 | 1,716 | 20,806 |
| `Erdos18.erdos18_alpha5` | 04:08:24 | 31,213 | 1,709 | 16,866 |

No proof closure contained an unsafe or partial constant. For
each target the closure inspection and separate
[`#print axioms`](../util/PrintAxioms.lean) reported exactly
`propext`, `Quot.sound` and `Classical.choice`.

The statement comparison found no differences. It checks declaration
kinds, types and universe parameters, definition and opaque values,
inductive constructors and parameter counts, and constructor parents.
For recursors it compares rule counts only. It does not compare
theorem proofs.

The validator rechecked the source, comparison additions, packages
and both replay records. The script finished at 04:08:47
UTC. The launcher verified its inputs and all selected files again.

## Scope

The [reproduction instructions](../_index.md) use the
[script](../util/replay.sh) for both phases. In the filed copy,
two line breaks in the fetch condition follow the repository's
shell formatting. The check branch is unchanged. This run replaced
the networked fetch with local source reconstruction and the matching
dependency snapshot. The fresh extraction, package transfer, VM
network controls, build lock and outer file checks were separate
from the script. The run used Linux bubblewrap. Neither landrun
nor the macOS profile was used.

The checks establish that the two solution proof terms prove
the statements in [Challenge.lean](../assets/comparator/Challenge.lean).
The [review and grade](statement_fidelity/_index.md) address how those
statements relate to the question, claim and result pages. The run
does not check the manuscript argument or assign a numerical tier.
