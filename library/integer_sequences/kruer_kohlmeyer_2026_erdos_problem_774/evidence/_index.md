---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence
desc: |
  Reproduction files and graded review for the finite union and uniform
  coloring in Problem 774.
created: 2026-12-22T03:40:54Z
updated: 2026-12-22T03:53:47Z
---

# integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence

[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/_index|..]]

[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/_index|verify/]]: Two kernel replays and graded statement review for Problem 774.

***

The [replay receipt](verify/replay_receipt.md) and
[graded statement review](verify/statement_fidelity/_index.md) cover
the finite-union answer to Problem 774 and the uniform bound on
the number of colors for each fixed positive extraction fraction.

The [comparison statement](assets/comparator/Challenge.lean) imports
Mathlib and uses the two set predicates from
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/774.lean).
Plasma AI changed the import, stated the affirmative answer and added
an independent statement of the uniform coloring theorem and its four
predicates. The [configuration](assets/comparator/comparator.json)
selects both declarations.
The copyright notice and [Apache License 2.0](assets/comparator/LICENSE)
accompany the adapted material. The
[submission](https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution)
has reserved terms. No copy of the submission is held here.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [script](util/replay.sh) from this folder. The `fetch` phase
needs network access, Git, curl, Python 3 and elan. It uses the
[assembler](util/assemble.py) to prepare a fresh project. The run
recorded here used the file retrieved on 20 December 2026. A download
attempt on 22 December timed out before receiving any bytes. A fresh
fetch depends on the site serving the file again.

Run `check` offline in an isolated environment. Linux needs landrun and
a user systemd manager. On macOS the [sandbox profile](util/build.sb)
restricts writes and denies network access. The macOS stand-in for
landrun does not isolate Comparator from the build.

```sh
bash util/replay.sh "$WORK/774" fetch
bash util/replay.sh "$WORK/774" check
```
