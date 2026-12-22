---
name: number_theory/liu_2026_number_theory_notes/evidence
desc: |
  Lean source, reproduction and review records for Problem 323.
created: 2026-12-22T04:25:22Z
updated: 2026-12-22T04:33:25Z
---

# number_theory/liu_2026_number_theory_notes/evidence

[[number_theory/liu_2026_number_theory_notes/_index|..]]

[[number_theory/liu_2026_number_theory_notes/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 323.

***

## Sources and scope

The [archive](assets/erdos_323_formalization.tar.gz) holds all
58 files in [Erdos323](https://github.com/peilinliu66-dev/number-theory-notes/tree/4806cba98f15e64781335a06422da12e14761411/Erdos323) of `peilinliu66-dev/number-theory-notes`
at `4806cba98f15e64781335a06422da12e14761411`. It was made with
`git archive --format=tar` at this revision with pathspec `-- Erdos323`,
then `gzip -n`. It retains the top directory and excludes everything
else in the repository, including the written notes and other projects.

The project README credits Peilin Liu's mathematics and Lean groundwork
and additional formalization by OpenAI Dot. The [Apache 2.0 license](assets/comparator/LICENSE)
is from `Erdos323/LICENSE`. It covers this package only. The wider
collection has no stated license. The archive retains the
[Formal Conjectures license](assets/comparator/LICENSE-FormalConjectures)
and the original source credits. The [upstream statement](https://github.com/google-deepmind/formal-conjectures/blob/40e7c98697de6f66b8cbdbf641749ab39ed9c152/FormalConjectures/ErdosProblems/323.lean)
credits the Formal Conjectures Authors. The comparison preserves the
2025 notice on `JSP269/Targets.lean` and records the 2026 upstream notice.
Plasma AI adapted that definition and the single conjunctive theorem
from `JSP269/Solution.lean`.

The archive contains the project's bootstrap script. Its external
[OpenAI library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean) is fetched separately under Apache 2.0 at
`0a7d702ba75db81ba09de7600adeefcd637588c1`. The [fetch helper](util/dependencies.py)
reads the pinned Git objects for `lean/LICENSE` and the 762 imported
modules in [the path list](util/oai.json). The list selects the transitive
imports of the solution. The check copies just those modules into `OAI/`.
It leaves the license in the dependency archive. It does not run the
bootstrap script, which requests the whole upstream library.

The [comparison module](assets/comparator/Challenge.lean) imports
Mathlib directly, retains the definitions and theorem statements
under review and replaces the proofs with placeholders. The
[configuration](assets/comparator/comparator.json) gives the exact
targets in `JSP269.Solution`. The [receipt](verify/replay_receipt.md)
records a separate check of this solution against the comparison module.
The [graded review](verify/statement_fidelity/_index.md) compares
the statements against extracts of the problem, claim and results.

The grade covers both lower bounds for fixed integer parameters
and the whole Lean result page. The constants and thresholds may depend
on those parameters and, on the diagonal, on the positive real error
parameter. The review accounts for real cutoffs by flooring. The
separate claim has only partial coverage. The positive asymptotic
coefficient for fewer summands than the exponent and the separate
density-zero variant are outside the checked statement.

## Reproduction on Linux

Use a disposable x86-64 virtual machine with no credentials or host
mounts. Use an unprivileged account. Set `WORK` to a fresh absolute
path outside the repository. Keep the evidence and the shared reader
at their original paths in a Git checkout. Install Git, Bash, Python
3.13, curl, zstd, unzip, a C toolchain, GMP, elan 4.5.0 and a systemd user manager
with a session bus. Put the elan binaries on `PATH`. Use a kernel with
Landlock and support for systemd address-family restrictions. The
user manager must allow `NoNewPrivileges` and `RestrictAddressFamilies`.

Build [landrun](https://github.com/Zouuup/landrun/tree/811cfff51ceaf3d9843708aa6d22e9b84ccac8b4)
at `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` with Go 1.24.0.
From that source tree run the following command, then install the
binary on `PATH`.

```sh
GOTOOLCHAIN=local CGO_ENABLED=0 go build -p 4 -mod=readonly -o landrun ./cmd/landrun
```

From this evidence directory fetch the dependencies with the network
enabled. Run only one build at a time in the machine.

```sh
nice -n 19 bash util/replay.sh "$WORK" fetch
```

This step compares the held archive with a fresh upstream extraction
when available. Inspect any comparison warning. It prepares the Lean
toolchain, verifier sources, dependencies and Mathlib cache.

Start a fresh VM from the fetched filesystem with the network disabled.
Keep the same paths and user. Check that neither IPv4 nor IPv6 has a
default route or globally scoped address. Keep the local session bus
available for the systemd user manager. From this evidence directory run

```sh
systemctl --user set-environment LEAN_NUM_THREADS=4
nice -n 19 bash util/replay.sh "$WORK" check
```

The [script](util/replay.sh) reuses the extracted source and dependencies.
It uses [landrun.sh](util/landrun.sh) and [validate.py](util/validate.py).
The recorded run also re-extracted the held tree before moving the
checked package directory across. The VM setup, socket probe and
outer file checks are separate, as the receipt describes.
The Linux check must finish with
Comparator acceptance, `RESULT: PASS` for every target, an axiom
report for each and the final `done` line. Its macOS branch uses
[build.sb](util/build.sb) and a stand-in for landrun. It does not
provide the Linux isolation used for the receipt.
