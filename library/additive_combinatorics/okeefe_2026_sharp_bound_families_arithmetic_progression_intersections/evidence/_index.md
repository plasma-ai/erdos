---
name: additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence
title: O’Keefe’s arithmetic supplement for Problem 272
desc: |
  Holds the complete version 1 supplement, its conditions of reuse
  and the procedure for rerunning the finite checks in Theorem 1.1.
created: 2026-12-22T08:16:04Z
updated: 2026-12-22T08:30:02Z
---

# O’Keefe’s arithmetic supplement for Problem 272

[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/_index|..]]

[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/_index|verify/]]: Identifies the execution record for the version 1 arithmetic
supplement to Theorem 1.1.

***

## Source and reuse

Devin O’Keefe, [*A sharp bound for families with arithmetic progression
intersections*](https://doi.org/10.5281/zenodo.25211062), Zenodo 25211062,
version 1, 14 December 2026. The [supplement](assets/Erdos272-verification-v1.zip)
is held unchanged. Inside it, `article/LICENSE` covers O’Keefe’s original
text and data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The original Python and Rust programs, including the root scripts and the
article builder, are MIT licensed, copyright © 2026 Devin O’Keefe.
`check/LICENSE` carries the copyright, terms and disclaimer. Keep both
notices. Third-party material is outside those grants. The paper credits
OpenAI Codex (GPT-6) with arguments, code, certificates and drafting, and
Claude Fable 5.2 and Gemini 4 Neon with development and review.

## Scope

[Theorem 1.1](../theorem_1_1.md) asks for the largest family of distinct
subsets of $n$ consecutive integers with every two different members
meeting in a nonempty arithmetic progression. For each integer $n\ge1$
the proposed size is $1+\binom n2+\lfloor(n-1)/4\rfloor$. The finite
estimates and enumerations support the upper bound in Sections 2–22.
`PROOF.md`, `article/INDEX.md` and `DATA.tsv` in the archive specify the
dependencies, computation sites and certificates. Section 23 gives
separate results.

## Manual reproduction

Use an ordinary clone with Git LFS data present. The ZIP is 71,437,793
bytes. Treat it as external code. On a disposable network-isolated
64-bit Linux system with no credentials or private mounts, provide
CPython 3.12.10 with `lzma`, Rust 1.99.0 for `x86_64-unknown-linux-gnu`,
a native C linker and a writable temporary directory where programs may
run. Use the standard library only. Allow hours and several GiB of
available RAM per simultaneous stage. The [execution record](verify/computation_receipt.md)
gives measured times. No search output or earlier run is needed.

Use a fresh extraction owned by a separate account and read-only to the
unprivileged checker. Set `ZIP` to the absolute path of the archive,
`SRC` to a fresh extraction directory and `OUT` to a fresh writable directory
outside it. Run the extraction under the owning account.

```sh
nice -n 19 unzip -q "$ZIP" -d "$SRC"
```

Run the following with the unprivileged account and clean environment.
Use enabled Python assertions. Each stage starts in a fresh working
directory. The driver invokes `rustc` in edition 2021 with optimization
and integer overflow checks. Do not pass Python `-O` or `-OO`.

```sh
env -C "$SRC" nice -n 19 python -I -B -S verify.py --jobs 4 > "$OUT/driver.log" 2>&1 &&
env -C "$SRC" nice -n 19 python -I -B -S review.py --log "$OUT/driver.log" > "$OUT/review.log" 2>&1
```

Require both exits to be zero. Inspect all output. Require a full plan,
both 302-file inventory checks, every terminal and receipt in the execution
record, the last driver line `All 13 verification stages passed.` and a
complete transcript review with matching durations. Timings and
interleaving vary. Any diagnostic or incomplete stage requires investigation.

The author’s scripts use assertions and depend on the stated runtime.
This manual replay reproduces their outputs. An independent mathematical
review must check the reductions, bounds on machine integers, validity of
the certificates, domain coverage and the deductions from the outputs.
