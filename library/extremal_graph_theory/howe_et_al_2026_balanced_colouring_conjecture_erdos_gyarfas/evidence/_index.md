---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence
desc: |
  Lean source, reproduction and review records for Problem 617.
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T06:06:37Z
---

# extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence

[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 617.

***

The [archive](assets/erdos_617_formalization.tar.gz) holds the 33 files of
[H0W4RD-dev/erdos-617-proof](https://github.com/H0W4RD-dev/erdos-617-proof)
at `609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf`. The Lean project is in `Lean/`.

The archive was made with `git archive` restricted to `Lean/` and
`gzip -n`. It leaves out the root README, PDF and ZIP. The
`Lean/LICENSE` file grants the Apache License 2.0. The archive preserves
the notices, including the MIT notice for the fixed point dependency.

The [comparison statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json) are separate
inputs. The statement copies the theorem header, with the source
notice and a note identifying the change.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/617" fetch
bash util/replay.sh "$WORK/617" check
```
