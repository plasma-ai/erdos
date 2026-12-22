---
name: group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence
desc: |
  Lean source and verification records for Problem 274.
created: 2026-12-22T06:44:49Z
updated: 2026-12-22T06:44:49Z
---

# group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence

[[group_theory/menon_2026_herzog_schonheim_solvable_groups/_index|..]]

[[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 274.

***

The [archive](assets/erdos_274_formalization.tar.gz) contains all 51 files in
[Jostamon/erdos274-hs-solvable](https://github.com/Jostamon/erdos274-hs-solvable/tree/d701decf37c225a3e5326fade4bd92121b1f93d4)
at `d701decf37c225a3e5326fade4bd92121b1f93d4`. It was made with
`git archive` and `gzip -n`. Nothing was omitted. It retains Murali
Menon's notices and `LICENSE`, the Apache License 2.0. The definitions
credit Google DeepMind's Formal Conjectures project. The upstream
metadata describes assistance from Claude and OpenAI Codex.

The project root contains `Challenge.lean`, `Solution.lean` and
`comparator.json`. The [receipt](verify/replay_receipt.md) records
the Linux check of these files and both selected theorems.

## Run the check

Set `WORK` to the absolute path of a new directory outside this
repository. From this folder use the [script](util/replay.sh) to
fetch dependencies with network access and then run the check offline.
Linux needs landrun and a user systemd manager inside a network-disabled
VM. The [macOS profile](util/build.sb) confines writes and denies the
network. It does not isolate the verifier from the build.

```sh
bash util/replay.sh "$WORK/274" fetch
bash util/replay.sh "$WORK/274" check
```
