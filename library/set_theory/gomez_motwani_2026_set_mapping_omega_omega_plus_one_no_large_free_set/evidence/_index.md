---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence
desc: |
  Lean source, reproduction and review records for Problem 1173.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T02:30:42Z
---

# set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/_index|..]]

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1173.

***

The [archive for Problem 1173](assets/erdos_1173_formalization.tar.gz)
holds all 8 files from
[divij-mot/erdos1173](https://github.com/divij-mot/erdos1173)
at commit `cb696ea58bb3a850dffa578944b9546c9e820972`.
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
bash util/replay.sh "$WORK/1173" fetch
bash util/replay.sh "$WORK/1173" check
```
