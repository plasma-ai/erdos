---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence
desc: |
  Lean source, reproduction and review records for Problem 117.
created: 2026-12-22T04:11:14Z
updated: 2026-12-22T04:33:25Z
---

# group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|..]]

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 117.

***

## Sources and scope

The [archive](assets/erdos_117_formalization.tar.gz) holds all
24 files of [haoruilee/jsp-000125-lean](https://github.com/haoruilee/jsp-000125-lean/tree/717fd3a8716e3e853f0637217368984ce554594b) at
`717fd3a8716e3e853f0637217368984ce554594b`, produced by `git archive`
and `gzip -n`. The 21 files at the [proof revision](https://github.com/haoruilee/jsp-000125-lean/tree/ca62cb920c4a51497adeec564af638ab44616fb9)
agree byte for byte. This edition adds `formalization.yaml`, the
commit verification workflow and the upstream verification report.

Guillaume Lecomte gave the [asymptotic result](https://arxiv.org/abs/2608.20507v1).
The account haoruilee credits AI coding agents for help with the
formalization. The archive retains the 2026 haoruilee copyright, the
[Apache 2.0 license](assets/comparator/LICENSE), `THIRD_PARTY.md`
and all five vendored modules from [OpenAI's algebra library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)
at `0a7d702ba75db81ba09de7600adeefcd637588c1`, also under Apache 2.0.
The selected solution uses three of the five.

Plasma AI adapted `JSP000125/Defs.lean`, `JSP000125/Main.lean`
and `JSP000125/FiniteReduction.lean` for the comparison. The four
types concern the estimate, root limit, least bound and equality
across universes. The module `JSP000125.Main` imports the last
declaration from `JSP000125.FiniteReduction`.

The [comparison module](assets/comparator/Challenge.lean) imports
Mathlib directly, retains the definitions and theorem statements
under review and replaces the proofs with placeholders. The
[configuration](assets/comparator/comparator.json) gives the exact
targets in `JSP000125.Main`. The [receipt](verify/replay_receipt.md)
records a separate check of this solution against the comparison module.
The [graded review](verify/statement_fidelity/_index.md) compares
the statements against extracts of the problem, claim and results.

The four statements together give the full claimed logarithmic
estimate and root limit for the unrestricted group class, including
infinite groups. The auxiliary statements give the least universal
bound and its independence of the universe. Optimality of the error and
exact values for general indices fall outside the grade.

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
