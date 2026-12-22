---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 742.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:14:38Z
---

# extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence

[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/_index|..]]

[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 742.

***

The [archive](assets/erdos_742_formalization.tar.gz) holds the 18 files of
[jtraverso/murty-simon-conjecture](https://github.com/jtraverso/murty-simon-conjecture)
at `adadd2fbd0ba9e9c71faadd105f357f7b12a814f`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/742" fetch
bash util/replay.sh "$WORK/742" check
```
