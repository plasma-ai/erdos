---
name: set_theory/petkov_2026_classification_obligatory_triple_systems/evidence
desc: |
  Lean source, reproduction and review records for Problem 593.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T03:05:59Z
---

# set_theory/petkov_2026_classification_obligatory_triple_systems/evidence

[[set_theory/petkov_2026_classification_obligatory_triple_systems/_index|..]]

[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 593.

***

The [archive](assets/erdos_593_formalization.tar.gz) holds the 193 files of
[SamPetkov/Erdos593-formalization](https://github.com/SamPetkov/Erdos593-formalization)
at `ea81bf26158876b457845f7998277fe47aa0fd02`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Creative Commons Attribution 4.0 International license. The license and notices are retained.

Copyright © 2026 Samuil Petkov.
[Obligatory Triple Systems: An Alternative Proof and Lean Verification](https://github.com/SamPetkov/Erdos593-formalization/tree/ea81bf26158876b457845f7998277fe47aa0fd02)
is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
without warranties. The [comparison statement](assets/comparator/Challenge.lean)
uses Petkov's definition of `isolatedReduction` in place of the placeholder
in his challenge. Plasma AI made that substitution. The two theorem
statements and [configuration](assets/comparator/comparator.json) are
unchanged. The source credits [Eric Li](https://arxiv.org/abs/2606.24882)
for the prior proof.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/593" fetch
bash util/replay.sh "$WORK/593" check
```
