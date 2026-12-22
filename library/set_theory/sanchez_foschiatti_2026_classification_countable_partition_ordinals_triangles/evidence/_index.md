---
name: set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence
desc: |
  Source, reproduction and review of the Problem 592 formalization.
created: 2026-12-22T10:38:05Z
updated: 2026-12-22T10:47:48Z
---

# set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence

[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/_index|..]]

[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/_index|verify/]]: Mechanical and statement checks for Problem 592.

***

## Formalization

The [held archive](assets/erdos_592_formalization.tar.gz) is the complete Git tree of
[JoaFoschiatti/erdos-592-palomar](https://github.com/JoaFoschiatti/erdos-592-palomar/tree/61f09883ff124fd1f89a752eedf6a4b7effb2203) at
`61f09883ff124fd1f89a752eedf6a4b7effb2203`. It contains all 559 files from
`git archive` of that revision, compressed with `gzip -n`. Nothing
was excluded. The project is at the root. It includes the generator,
its inputs and the expected file manifest. It generates the table
data during the build. Toolchains and the package cache are separate.

The [README](https://github.com/JoaFoschiatti/erdos-592-palomar/blob/61f09883ff124fd1f89a752eedf6a4b7effb2203/README.md#provenance)
and [project metadata](https://github.com/JoaFoschiatti/erdos-592-palomar/blob/61f09883ff124fd1f89a752eedf6a4b7effb2203/formalization.yaml)
cover this snapshot under [Apache 2.0](https://github.com/JoaFoschiatti/erdos-592-palomar/blob/61f09883ff124fd1f89a752eedf6a4b7effb2203/LICENSE).
The archive retains the Formal Conjectures Authors' 2025 notices
on the predicate in `Challenge.lean` and `Ordinal592/Ramsey.lean`.
External dependencies retain their own terms.

Joaquín Sanchez Foschiatti selected the problem, directed the project,
sought feedback and maintains the port. The project credits OpenAI
Codex (gpt-6.3-astra) with developing the argument, writing the proof
and manuscript, generating certificates, checking the work and porting
it to this Lean release. It reports no independent verification of
the mathematics by the maintainer. The earlier manuscript and Lean
project are separate sources. Neither is held here.

The [mechanical receipt](verify/replay_receipt.md) concerns only
`Erdos592.erdos_592` in the port. The [statement review](verify/statement_fidelity/_index.md)
compares the upstream challenge with the full classification and the
ordinal reading of Problem 592.

## Reproduction

Use an isolated, disposable environment without credentials or sensitive
files and an unprivileged account. Supply a complete checkout including
the Git LFS archive, Bash, Git, tar, Elan, realpath, zstd and the tools
required by Mathlib's cache. After locating Lean, the scripts search
only its `bin` directory and `/usr/local/bin:/usr/bin:/bin`. Make sure
this path provides `python3` at version 3.11 or newer and a C++17
compiler. Linux needs user namespaces and bubblewrap at `/usr/bin/bwrap`.
The macOS alternative needs `sandbox-exec`. Only Linux was tested.

Reserve ample disk, memory and time. The recorded VM check took about
241.6 minutes including startup and shutdown.
Run one build at a time, under the Lean build lock.

Use a fresh absolute `WORK` path outside the repository. From this
directory run the networked phase first.

```sh
nice -n 19 util/replay.sh "$WORK" fetch
```

That phase compares the held tree against a fresh archive of the pin.
A difference or an unavailable upstream is reported. The held archive
remains the input. The [seed script](util/seed.sh) and
[declarative project](util/seed.toml) fetch the toolchain and packages
without loading the submitted `lakefile.lean`.

Disconnect the environment from the network before running the check.

```sh
nice -n 19 util/replay.sh "$WORK" check
```

The [driver](util/replay.sh) invokes the bundled Comparator first.
It runs the shared kernel reader and prints the axiom dependencies.
The [validator](util/validate.py) checks the archive contents, package
pins and generated files and requires all three verdicts. The build
executes upstream Python, C++ and Lean metaprograms. Do not rely on
the [macOS profile](util/build.sb) for read isolation. It restricts
writes and network access but shares scratch space between the build
and the checks. On macOS the inner Comparator sandbox is disabled.
