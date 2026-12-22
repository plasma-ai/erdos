---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence
desc: |
  Reproduction files and review records for the polynomial question of Problem
  1101.
created: 2026-12-22T03:22:07Z
updated: 2026-12-22T03:39:11Z
---

# integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence

[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/_index|..]]

[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/_index|verify/]]: Kernel replays and graded statement review for the polynomial question of
Problem 1101.

***

The [replay receipt](verify/replay_receipt.md) and
[graded statement review](verify/statement_fidelity/_index.md) cover the
polynomial question of Problem 1101 and the stronger growth theorem.

The [comparison statement](assets/comparator/Challenge.lean) imports
Mathlib and uses the four sieve definitions from
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1101.lean).
Plasma AI changed the import and supplied the two statements selected
by the [configuration](assets/comparator/comparator.json). The copyright
notice and [Apache License 2.0](assets/comparator/LICENSE) accompany
the definitions. The [submission](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution)
has reserved terms. No copy of the submission is held here.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [script](util/replay.sh) from this folder. The `fetch` phase
needs network access, Git, curl, Python 3 and elan. It uses the
[assembler](util/assemble.py) to prepare a fresh project. The run
recorded here used the file retrieved on 20 December 2026. On 22 December
the download returned HTTP 522. A fresh fetch depends on the site serving
the file again.

Run `check` offline in an isolated environment. Linux needs landrun and
a user systemd manager. On macOS the [sandbox profile](util/build.sb)
restricts writes and denies network access. The macOS stand-in for
landrun does not isolate Comparator from the build.

```sh
bash util/replay.sh "$WORK/1101" fetch
bash util/replay.sh "$WORK/1101" check
```
