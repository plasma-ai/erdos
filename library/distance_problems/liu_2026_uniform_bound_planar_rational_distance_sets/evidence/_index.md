---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence
desc: |
  Lean source, reproduction and review records for Problem 213.
created: 2026-12-22T03:45:04Z
updated: 2026-12-22T03:53:47Z
---

# distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/_index|..]]

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 213.

***

## Sources and scope

The [source archive](assets/erdos_213_formalization.tar.gz) contains all
910 files of Peilin Liu's [peilinliu66-dev/jsp-000197-lean](https://github.com/peilinliu66-dev/jsp-000197-lean/tree/648c2def6664861711fe209fd20dc7be0a4e8ea0)
at `648c2def6664861711fe209fd20dc7be0a4e8ea0`. It is the complete output
of `git archive` at that revision, compressed with `gzip -n`. The
project is licensed under Apache-2.0. The archive retains the license
and the source notices.

The archive includes 871 files under `OAI/`. Each matches
the corresponding file in `lean/OAI/` in the Apache-2.0 project
[openai/math](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI)
at `0a7d702ba75db81ba09de7600adeefcd637588c1`. The source README
records that revision.

Plasma AI adapted `JSP197/Circles.lean` and `JSP197/Plane.lean` for the
[comparison module](assets/comparator/Challenge.lean). It imports only
Mathlib, preserves the selected definitions and replaces the proofs
with placeholders. It credits the Formal Conjectures Authors and retains
the [license](assets/comparator/LICENSE). The [configuration](assets/comparator/comparator.json)
names the theorems in `JSP197.Plane`. It designates no definition holes.

The selected statements give a uniform strict size bound for finite
rational-distance sets in the plane with no three collinear or four
concyclic. With the same exclusions, integer distances are impossible
for all sufficiently large sizes. This answers the universal question
for sizes from four onward in the negative. No numerical threshold
is given. The review compares the eventual statement
with the claim excerpt. There was no separate result excerpt for it.
`Erdos213.integral_bound` was not a separate target.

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
