---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence
desc: |
  Lean source, reproduction and review records for Problem 736.
created: 2026-12-22T03:59:19Z
updated: 2026-12-22T04:15:29Z
---

# graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/_index|..]]

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 736.

***

## Sources and scope

The [source archive](assets/erdos_736_formalization.tar.gz) contains all
41 files of [Ghuffy1/erdos736-jsp](https://github.com/Ghuffy1/erdos736-jsp/tree/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59) at
`c2a7fb2c83618b55492e158ed31ffb3bbcd25c59`. It is the complete output
of `git archive` at that revision, compressed with `gzip -n`.
It omits no files. The project imports its dependencies separately.

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer share equal
credit for the mathematics and the formalization. Grant Huffman led
the submission. The team credits OpenAI ChatGPT and Codex for assistance
and Chris Lambie-Hanson for the antecedent host construction. The
archive retains `ATTRIBUTION.md`, `CITATION.cff` and the source notices.

Copyright © 2026 Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer.
The [MIT license](assets/comparator/LICENSE) covers the original
formalization, scripts and repository documentation. The paper
*A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs*
and its source, `paper/erdos736.pdf` and `paper/erdos736.tex`,
are distributed unchanged under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The archive preserves `LICENSE-PAPER`, the acknowledgment and all
references. Third-party materials retain their original terms.

Plasma AI adapted `Erdos736.lean` for the
[comparison module](assets/comparator/Challenge.lean). It retains the
copyright and MIT notice, the thirteen Mathlib imports, three local
definitions and both selected theorem headers. The proofs are replaced
with placeholders. The [configuration](assets/comparator/comparator.json)
selects the two theorems in `Erdos736` without definition
holes. The archive's `verification/` directory records the authors'
own checks. The [receipt](verify/replay_receipt.md) records a separate
run against this comparison module.

The review finds a full negative answer in each arbitrary universe.
The stronger target gives a graph of chromatic number aleph one.
Any graph whose finite subgraphs occur in it has chromatic number
at most the continuum. This excludes the successor of the continuum.
The reading uses ordinary subgraphs and makes no claim about retaining
a chosen witness when moving to a larger universe.

The [graded review](verify/statement_fidelity/_index.md) compares the
statements with the frozen question, claim and Theorem 1.1 extracts.
It does not cover Proposition 2.1 as a separate target.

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
