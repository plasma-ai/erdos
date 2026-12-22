---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence
desc: |
  Lean source, reproduction and review records for ten Lean projects.
created: 2026-12-21T22:17:29Z
updated: 2026-12-22T02:30:42Z
---

# extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|..]]

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for ten Lean projects.

***

The [archive for Problems 60, 573, 706 and 911](assets/erdos_60_formalization.tar.gz)
holds all 1,488 files from
[miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs)
at commit `1c0bc1e398939d7f6bb512efbb0c844a60a33041`.
The projects are `erdos-60/`, `erdos-573/`, `erdos-706/` and `erdos-911/`.

The [archive for Problems 643 and 996](assets/erdos_996_formalization.tar.gz)
holds all 635 files from
[miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs)
at commit `e9d5fe02a609187db84fd7e2d27c0199b09d4fd0`.
The projects are `erdos-643-parts-i/` and `erdos-996/`.

The [archive for Problem 566](assets/erdos_566_formalization.tar.gz)
holds all 834 files at commit `8408bf583121c0af9081233c56d573ab5d8e6ca0`.
The project is `erdos-566/`.

The [archive for Problem 569](assets/erdos_569_formalization.tar.gz)
holds all 715 files at commit `7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee`.
The project is `erdos-569/`.

The [archive for Problem 1199](assets/erdos_1199_formalization.tar.gz)
holds all 1,601 files at commit `fe89b6601e7a779f9a0a9832644ef2b1dbdcad17`.
The project is `erdos-1199/`.

The [archive for Problem 620](assets/erdos_620_formalization.tar.gz)
holds all 1,601 files at commit `685fd7877cffea5a0bbdba88015276fabf0b84c0`.
The project is `erdos-620/`.

Each tree is complete, produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and the authors'
notices are retained.

## Nine registered targets

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[first](verify/replay_receipt.md) and [second](verify/replay_receipt_2.md)
receipts record the Linux environments.

```sh
bash util/replay.sh "$WORK/60" 60 fetch
bash util/replay.sh "$WORK/60" 60 check
bash util/replay.sh "$WORK/573" 573 fetch
bash util/replay.sh "$WORK/573" 573 check
bash util/replay.sh "$WORK/911" 911 fetch
bash util/replay.sh "$WORK/911" 911 check
bash util/replay.sh "$WORK/996" 996 fetch
bash util/replay.sh "$WORK/996" 996 check
bash util/replay.sh "$WORK/566" 566 fetch
bash util/replay.sh "$WORK/566" 566 check
bash util/replay.sh "$WORK/569" 569 fetch
bash util/replay.sh "$WORK/569" 569 check
bash util/replay.sh "$WORK/643" 643 fetch
bash util/replay.sh "$WORK/643" 643 check
bash util/replay.sh "$WORK/706" 706 fetch
bash util/replay.sh "$WORK/706" 706 check
bash util/replay.sh "$WORK/1199" 1199 fetch
bash util/replay.sh "$WORK/1199" 1199 check
```

## The order of the Erdős–Rogers function

The [statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json) select
`Erdos620.erdos_620`. Use a fresh folder for this
[separate check](verify/replay_receipt_3.md). Run `fetch` online
and `check` offline.

```sh
bash util/replay_3.sh "$WORK/620-full" fetch
bash util/replay_3.sh "$WORK/620-full" check
```
