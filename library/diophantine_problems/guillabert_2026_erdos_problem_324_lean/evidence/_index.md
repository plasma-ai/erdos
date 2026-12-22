---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 324.
created: 2026-12-22T01:04:28Z
updated: 2026-12-22T02:30:42Z
---

# diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence

[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 324.

***

The [archive for Problem 324](assets/erdos_324_formalization.tar.gz)
holds all 866 files from
[max-otc/crx-erdos-324](https://github.com/max-otc/crx-erdos-324)
at commit `a148f3fc5e2266efb9165090f3c212a829d59a43`.
The Lean project is at the archive root.

The tree is complete, produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and the authors'
notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/324" fetch
bash util/replay.sh "$WORK/324" check
```
