---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 361 formalization"
desc: |
  Build, Comparator check and kernel replay of Plasma AI's Problem 361
  formalization on Lean v4.36.0, on 2026-12-20 and 2026-12-21: Comparator
  accepts the 14 targets against the challenge, each replays in the kernel
  from an empty environment, and each depends only on propext,
  Classical.choice and Quot.sound.
created: 2026-12-21T19:00:00Z
updated: 2026-12-21T21:30:23Z
---

***

**Subject.** The tree of
[plasma-ai/erdos-361](https://github.com/plasma-ai/erdos-361) at commit
`df9e8f8223b24d8198209b33aaafb19cc20ebcc4`, archived with `git archive` and
`gzip -n` as the held [archive](../assets/erdos_361_formalization.tar.gz) is.
On 2026-12-20 its extraction matched, file for file, a fresh `git archive` of
that commit from a fresh clone of the repository. The held archive is the
tree at commit `6c786da6184443faad2d179ae1f33ed7e349e631`. On 2026-12-21 a
`git archive` of that commit with `gzip -n` reproduced the held archive byte
for byte, and the tree the run checked held the same 7,398 files with the
same executable bits, differing in seven of them:
`.github/workflows/palomar.yaml`, `README.md`, `blueprint/proof.md`,
`formalization.yaml`, `paper/forbidden_subset_sums.tex`,
`paper/forbidden_subset_sums.pdf` and `scripts/verify-comparator.sh`. The
build and the checks below use none of them; the script's input check only
compares them with the archive. Every Lean file, the lakefile,
`lake-manifest.json`, `lean-toolchain` and `comparator.json` are identical in
the two trees. The 14 targets are stated with `sorry` in `Challenge.lean` and
proved in `Solution.lean`; the tree's `comparator.json` names them and
permits the axioms `propext`, `Quot.sound` and `Classical.choice`.

**Environment.** The toolchain the tree pins, `leanprover/lean4:v4.36.0`,
commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, with Mathlib at the commit
its `lake-manifest.json` pins, `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`,
from Mathlib's prebuilt cache; the tree's vendored code under `vendor/` and
its own modules were compiled from source. Lake's Comparator, the exporter and
NanoDa are those of the same toolchain. The machine was an Apple M4 Mac, and
the work folder was outside the repository.

**Command.** [replay.sh](../util/replay.sh) `WORKDIR fetch`, then
`WORKDIR check`, with the script's pinned commit set to `df9e8f8` and its
archive made from that commit; the script is otherwise the card's. The check
ran under [build.sb](../util/build.sb). The profile denied network access.
It allowed writes to the work folder, temporary folders, `~/.cache`,
`~/.elan` (including installed toolchains) and the listed device files.
Comparator's Linux sandbox does not run on macOS, so the script disabled it.
Comparator printed "WARNING: Sandbox disabled, this run is not trustworthy."
The profile does not isolate the checker from build code. This receipt claims no
bubblewrap isolation. The check ran at reduced scheduling priority
(`nice -n 5`) under a memory guard that stops the run's process group when
free memory falls below a set level.

**Interruptions.** The check ran in seven attempts in the same work folder,
each a fresh `check`. Lake kept the modules earlier attempts had built and
rebuilt none of them. Six attempts were stopped before the end, at
`LEAN_NUM_THREADS` of 6, 4, 3, 4, 3 and 2 in that order: the memory guard
stopped the second, fifth and sixth, and the first, third and fourth were
stopped by hand, to keep the machine out of swap or to change the thread
count. The sixth attempt completed the build, 22,960 jobs, all succeeding,
and was stopped while Lean's default kernel was checking the export. The
script refuses a check once `Solution` has been built, so the build outputs
of the `Solution` module alone were deleted, and the seventh attempt, at
`LEAN_NUM_THREADS=2`, started on 2026-12-20 at 10:30 UTC, rebuilt `Solution`
and ran every step of the check from Comparator on. No module of the tree was
restored from a cache. The results below are those of the seventh attempt.

**Result (2026-12-20 to 2026-12-21).**

- **Comparator**: it built `Challenge` (3,164 jobs) and `Solution` (22,960
  jobs, all succeeding), exported both, matched the 14 statements, and Lean's
  default kernel accepted the solution: "Lean default kernel accepts the
  solution" and "Your solution is okay!". The build printed the challenge's 14
  intended `sorry` warnings, no other warning and no error; its other messages
  were information-level notes from tactics, suggestions to use `ring_nf` and
  a `linarith` preprocessing message. Comparator took 10 h 45 min, nearly all
  of it the export and Lean's kernel check.
- **Kernel replay** with the Conjectures.io card's
  [Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean),
  from an empty environment on Lean 4.36.0, the script replaying one target at
  a time. For each target the closure holds no unsafe or partial constant, its
  axioms are `propext`, `Classical.choice` and `Quot.sound`, the kernel
  accepted it and the target's type equals the challenge's. Every constant
  in the statement closure passed the comparison in `Replay.lean`. The
  comparison checks types and universe parameters, and compares the values
  of definitions and opaque constants. It does not compare theorem proofs.
  For recursors it compares the number of rules, not their bodies.

  | Target | Constants replayed | Replay | Statement constants |
  | --- | --- | --- | --- |
  | `Erdos361.gcd_table_approximation` | 33,908 | 11 s | 1,032, identical: PASS |
  | `Erdos361.real_gcd_table_approximation` | 33,932 | 11 s | 1,347, identical: PASS |
  | `Erdos361.limiting_profile` | 33,965 | 12 s | 1,348, identical: PASS |
  | `Erdos361.computed_gcd_table_approximation` | 37,521 | 15 s | 1,308, identical: PASS |
  | `Erdos361.computed_real_gcd_table_approximation` | 37,521 | 15 s | 1,627, identical: PASS |
  | `Erdos361.reciprocal_leading_term` | 24,043 | 7 s | 1,063, identical: PASS |
  | `Erdos361.strict_reciprocal_leading_term` | 24,042 | 7 s | 782, identical: PASS |
  | `Erdos361.leading_term` | 221,431 | 25,393 s | 1,396, identical: PASS |
  | `Erdos361.maximumSizeReal_no_limit` | 24,382 | 7 s | 1,585, identical: PASS |
  | `Erdos361.maximumSizeReal_eq_of_one_le` | 9,162 | 2 s | 1,247, identical: PASS |
  | `Erdos361.eventual_exact` | 246,716 | 26,613 s | 1,758, identical: PASS |
  | `Erdos361.square_root_bound` | 246,629 | 26,899 s | 1,605, identical: PASS |
  | `Erdos361.reciprocal_exact` | 25,868 | 11 s | 1,063, identical: PASS |
  | `Erdos361.all_targets` | 8,682 | 2 s | 1,307, identical: PASS |

  The replays took 22 hours, nearly all of it the three targets whose
  closures hold more than 200,000 constants. On 2026-12-21, while the script
  was replaying `Erdos361.square_root_bound`, `Erdos361.reciprocal_exact` and
  `Erdos361.all_targets` were also replayed by hand with the script's command;
  both passed. The figures above are the script's own.

- **`#print axioms`** on each of the 14 targets: `propext`,
  `Classical.choice`, `Quot.sound`.
- **`scripts/StatementCheck.lean`**, the tree's own statement check, ran
  without error; each of its 11 checks depends on `propext`,
  `Classical.choice` and `Quot.sound`.
- **NanoDa**, the script's last step, with one worker on a fresh export of
  the same build and targets: not recorded here. It was still running when
  this receipt was filed. `docs/verification.md` does not require it.

**Statement check.** Whether the targets say what Problem 361's Statement
and the claim's Claim say is the separate, graded
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]]:
refutation-failed for statement fidelity, with both grades finding that the
14 statements address both questions on the problem page's reading of
irregularity. The review read the retained
[`Challenge.lean`](../assets/statement_fidelity/Challenge.lean), which on
2026-12-21 was byte for byte the `Challenge.lean` of both commits named
above.

**Scope.** These checks establish that the proof terms prove the statements
`Challenge.lean` writes. They do not establish that those statements say what
the result pages say; that is the statement review's question.
