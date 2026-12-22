---
name: graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence
desc: |
  Lean source, reproduction and review records for Problem 738.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T02:30:42Z
---

# graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence

[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/_index|..]]

[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 738.

***

The [archive for Problem 738](assets/erdos_738_formalization.tar.gz)
holds all 75 files from
[RaphaelSteiner21/gyarfas-sumner](https://github.com/RaphaelSteiner21/gyarfas-sumner)
at commit `403d60e417e1c7c0c7c25b18bb2e7962ab4c2104`.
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
bash util/replay.sh "$WORK/738" fetch
bash util/replay.sh "$WORK/738" check
```
