---
name: discrete_geometry/zhao_2026_jsp_000694_formalization/evidence
desc: |
  Lean source, reproduction and review records for Problem 838.
created: 2026-12-22T03:33:53Z
updated: 2026-12-22T03:53:47Z
---

# discrete_geometry/zhao_2026_jsp_000694_formalization/evidence

[[discrete_geometry/zhao_2026_jsp_000694_formalization/_index|..]]

[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 838.

***

## Sources and scope

The [source archive](assets/erdos_838_formalization.tar.gz) contains all
38 files of Qin Zhao's [Drag0ndddd1118/jsp-000694-formalization](https://github.com/Drag0ndddd1118/jsp-000694-formalization/tree/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb)
at `1c3a5374356c07bbdb8499d75fa7e12dd324e2fb`. It is the complete output
of `git archive` at that revision, compressed with `gzip -n`. The
project is licensed under Apache-2.0. The archive retains the license
and the source notices.

Zhao credits the mathematical solution to Will Howe, Grant Huffman,
Jensen Kohlmeyer and Liam Kruer. The [NOTICE](assets/comparator/NOTICE)
also identifies the underlying Formal Conjectures files. The license
here applies to the formalization. The manuscript is a separate work.

Plasma AI adapted `JSP694/Defs.lean` and `JSP694/Main.lean` for the
[comparison module](assets/comparator/Challenge.lean). It imports only
Mathlib, preserves the selected definitions and replaces the proofs
with placeholders. It credits the Formal Conjectures Authors and retains
the [license](assets/comparator/LICENSE). The [configuration](assets/comparator/comparator.json)
names the theorems in `JSP694.Main`. It designates no definition holes.

The statements give existence of the natural-log limit, positive lower
and upper bounds for the same chosen limit and a leading asymptotic for
the logarithm of the minimum number of convex subsets. They answer the
limit question. They leave the constant undetermined and cover only part
of the manuscript theorem, which also claims a one-sided error bound.
The review compares part (i) with the claim and manuscript extracts.
There was no separate result excerpt for it.

The [receipt](verify/replay_receipt.md) records the kernel checks.
The [graded review](verify/statement_fidelity/_index.md) compares the
statements with the frozen question, claim and result extracts.

## Reproduction on Linux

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
