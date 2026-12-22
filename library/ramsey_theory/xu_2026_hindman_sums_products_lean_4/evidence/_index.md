---
name: ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence
desc: |
  Lean source, reproduction and review records for Problem 172.
created: 2026-12-22T04:59:06Z
updated: 2026-12-22T05:33:55Z
---

# ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence

[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/_index|..]]

[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 172.

***

## Source and scope

The [source archive](assets/erdos_172_formalization.tar.gz) contains all
101 files of Yao Xu's [cadamcat/hindman-sums-products-lean4](https://github.com/cadamcat/hindman-sums-products-lean4/tree/3064cac5f9133a968482886ab1c7a1d69c16207f)
at `3064cac5f9133a968482886ab1c7a1d69c16207f`. It is the complete output
of `git archive` at that revision, compressed with `gzip -n`. Xu
planned and reviewed the AI-assisted formalization. The project credits
OpenAI with the mathematical result.

The archive includes Xu's Apache-2.0 `LICENSE`, `NOTICE`,
`AUTHORS.md` and `THIRD_PARTY.md` with the upstream attributions.
Xu identifies adaptations from OpenAI's Apache-2.0 Lean library and
credits the Formal Conjectures Authors for the catalog statement. The
catalog translations in `audit/OpusFidelityProbes.lean` and
`audit/Erdos172.lean` are outside the selected target.
The dependency preparation keeps PrimeNumberTheoremAnd's Apache-2.0
license and notices. The StrongPNT revision has no root license file.
Its seven imported files are additions in the OpenAI patch.
The dependency sources and their own licenses are fetched separately.
The [dependency helper](util/dependencies.py) retains the available
notices in scratch alongside the imported files.

The original `Challenge.lean` and `Challenge.json` at the archive root
select `HindmanSumsProducts.hindman_finite_sums_products` in
`HindmanSumsProducts.Main`. The challenge imports only Mathlib or its
submodules. The solution has no import of the challenge.

For every finite coloring and prescribed finite size the target gives a
set of that many positive integers. All nonempty subset sums and products
share one color. This is the full finite question and the common-color
clause of Theorem 1.1. It omits the separation inequalities, the distinct
output counts and intersection of Corollary 1.2, and any infinite case.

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
