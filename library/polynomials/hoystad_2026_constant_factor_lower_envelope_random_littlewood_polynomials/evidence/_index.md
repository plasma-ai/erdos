---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence
desc: |
  Lean source, reproduction and review records for Problem 524.
created: 2026-12-22T02:55:37Z
updated: 2026-12-22T03:05:59Z
---

# polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/_index|..]]

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 524.

***

The [archive](assets/erdos_524_formalization.tar.gz) holds the 155 files of
[saasom/Erdos524](https://github.com/saasom/Erdos524)
at `e8cc36f25e1e074690e341a2b01b7348cf9f2dcf`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/524" fetch
bash util/replay.sh "$WORK/524" check
```
