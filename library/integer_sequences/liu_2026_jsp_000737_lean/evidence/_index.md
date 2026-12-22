---
name: integer_sequences/liu_2026_jsp_000737_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 873.
created: 2026-12-22T03:33:28Z
updated: 2026-12-22T03:53:47Z
---

# integer_sequences/liu_2026_jsp_000737_lean/evidence

[[integer_sequences/liu_2026_jsp_000737_lean/_index|..]]

[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 873.

***

## Sources and scope

The [source archive](assets/erdos_873_formalization.tar.gz) contains all
664 files of Peilin Liu's [peilinliu66-dev/jsp-000737-lean](https://github.com/peilinliu66-dev/jsp-000737-lean/tree/103c3009c4563e483cc3c9ae883917f01f048851)
at `103c3009c4563e483cc3c9ae883917f01f048851`. It is the complete output
of `git archive` at that revision, compressed with `gzip -n`. The
project is licensed under Apache-2.0. The archive retains the license
and the source notices.

The archive includes 646 files under `OAI/`. Each matches
the corresponding file in `lean/OAI/` in the Apache-2.0 project
[openai/math](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI)
at `0a7d702ba75db81ba09de7600adeefcd637588c1`. The source README
records that revision.
The [result in Liu's notes](../../../number_theory/liu_2026_number_theory_notes/erdos_873.md)
is a separate source. The Lean project's license covers no such notes.

Plasma AI adapted `JSP724.lean` for the
[comparison module](assets/comparator/Challenge.lean). It imports only
Mathlib, preserves the selected definitions and replaces the proofs
with placeholders. It credits the Formal Conjectures Authors and retains
the [license](assets/comparator/LICENSE). The [configuration](assets/comparator/comparator.json)
names the theorems in `JSP724`. It designates no definition holes.

Both answers concern strictly increasing sequences of positive integers
and positive real cutoffs. The uniform block length depends only on the
positive exponent. The other length may also depend on the sequence.
Although the length has natural-number type, a block of length zero has
least common multiple one and gives infinitely many qualifying starts
at cutoff two. Neither target concerns Problems 886 or 887.

The [receipt](verify/replay_receipt.md) records the kernel checks.
The [graded review](verify/statement_fidelity/_index.md) compares the
statements with the frozen question, claim and result extracts.

## Reproduction on Linux

Materialize the archive with Git LFS before starting.
Use a disposable x86-64 virtual machine with no credentials or host
mounts. Use an unprivileged account and a fresh absolute `WORK` path
outside the repository. Install Git, Bash, Python 3.13, curl, zstd,
unzip, a C toolchain, GMP, elan 4.5.0 and a systemd user manager
with a session bus. Put the elan binaries on `PATH`. Use a kernel with
Landlock and support for systemd address-family restrictions.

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
default route. Set the user manager's scheduling priority to nice 19
and verify the service inherits it. From this evidence directory run

```sh
systemctl --user set-environment LEAN_NUM_THREADS=4
nice -n 19 bash util/replay.sh "$WORK" check
```

The [script](util/replay.sh) uses [landrun.sh](util/landrun.sh) and
[validate.py](util/validate.py). The Linux check must finish with
Comparator acceptance, `RESULT: PASS` for every target, an axiom
report for each and the final `done` line. Its macOS branch uses
[build.sb](util/build.sb) and a stand-in for landrun. It does not
provide the Linux isolation used for the receipt.
