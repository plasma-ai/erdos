---
name: discrete_geometry/tokengrinder_2026_erdos_588/evidence
desc: |
  Lean source, reproduction and review records for Problem 588.
created: 2026-12-21T22:17:29Z
updated: 2026-12-21T22:27:08Z
---

# discrete_geometry/tokengrinder_2026_erdos_588/evidence

[[discrete_geometry/tokengrinder_2026_erdos_588/_index|..]]

[[discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 588.

***

The [archive for Problem 588](assets/erdos_588_formalization.tar.gz)
holds all 547 files from
[tokengr1nder/Erdos588](https://github.com/tokengr1nder/Erdos588)
at commit `aebd8ab627eee5789942ed4939baf9f8d441126b`.
The Lean project is at the archive root.

The tree is complete, produced by `git archive` and `gzip -n`. The
`LICENSE` and README give Apache 2.0 for original contributions and
identify reused Epoch AI material as CC BY 4.0. The extracted Formal
Conjectures definitions are Apache 2.0. The archive retains the license
and the authors' notices.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/588" fetch
bash util/replay.sh "$WORK/588" check
```
