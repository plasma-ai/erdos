---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 1182.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/_index|..]]

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1182.

***

The [archive](assets/erdos_1182_formalization.tar.gz) holds the 39 files of
[Liesegang/erdos-1182-lean](https://github.com/Liesegang/erdos-1182-lean)
at `92fa79dc1e872d725aa07c13b507c7f217a1b64a`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/1182" fetch
bash util/replay.sh "$WORK/1182" check
```
