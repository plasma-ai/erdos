---
name: ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence
desc: |
  Lean source, reproduction and review records for Problem 181.
created: 2026-12-22T04:25:30Z
updated: 2026-12-22T04:33:25Z
---

# ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence

[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/_index|..]]

[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 181.

***

## Source and scope

The [source archive](assets/erdos_181_formalization.tar.gz) contains all
773 files of Yao Xu's [cadamcat/hypercube-ramsey-lean4](https://github.com/cadamcat/hypercube-ramsey-lean4/tree/ad206e1bf8240c28b538dfe72f10364cbc1591da)
at `ad206e1bf8240c28b538dfe72f10364cbc1591da`. It is the complete output
of `git archive` at that revision, compressed with `gzip -n`. Xu
planned and reviewed the AI-assisted formalization. The project credits
OpenAI with the mathematical result.

The archive includes Xu's Apache-2.0 `LICENSE`, `NOTICE`,
`AUTHORS.md` and `THIRD_PARTY.md` with the upstream attributions.
The archive credits the Formal Conjectures Authors for the statement
and definitions in `Challenge.lean` and
`HypercubeRamsey/FormalConjectures.lean` under Apache-2.0.
The dependency preparation keeps the MIT license and copyright notice
of harfe's fixed-point library.
The dependency sources and their own licenses are fetched separately.
The [dependency helper](util/dependencies.py) retains the available
notices in scratch alongside the imported files.

The original `Challenge.lean` and `Challenge.json` at the archive root
select `Erdos181.erdos_181` in
`HypercubeRamsey.Main`. The challenge imports only Mathlib or its
submodules. The solution has no import of the challenge.

The target gives one positive real constant bounding the ordinary
two-color Ramsey number of the cube by that constant times its vertex
count in every natural dimension, including zero. Copies need only
preserve edges. This covers the question and the upper bound of Theorem
1.1. The two-block lower bound and the consequences for subgraphs are
separate. The target supplies no numerical value or convergence claim.

The [receipt](verify/replay_receipt.md) records the kernel checks.
The [graded review](verify/statement_fidelity/_index.md) compares
the challenge with the exact question, claim and result excerpts.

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
when available. Inspect any comparison warning. The fetch reads dependency
sources and patches as Git objects. It uses the [scratch Lake configuration](assets/build_configuration/lakefile.toml)
and [reduced manifest](assets/build_configuration/lake-manifest.json).
It prepares the Lean toolchain, verifier sources and Mathlib cache without
loading the project's or OpenAI's executable Lake configuration. Keep the
entire work folder for the check.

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
