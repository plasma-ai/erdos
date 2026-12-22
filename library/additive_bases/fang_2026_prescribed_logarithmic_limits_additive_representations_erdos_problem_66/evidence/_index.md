---
name: additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence
desc: |
  Lean source, reproduction and review records for Problem 66.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T03:05:59Z
---

# additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence

[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/_index|..]]

[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 66.

***

The [archive](assets/erdos_66_formalization.tar.gz) holds the 215 files of
[F1Justin/MathLab](https://github.com/F1Justin/MathLab)
at `c10dd69e2898d285a6b277aa6172b3d72cf417b5`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the MIT License. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/66" fetch
bash util/replay.sh "$WORK/66" check
```
