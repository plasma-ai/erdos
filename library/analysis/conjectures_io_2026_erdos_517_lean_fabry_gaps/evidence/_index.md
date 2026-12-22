---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence
desc: |
  Reproduction files and graded review for Problem 517 with strictly
  increasing exponents.
created: 2026-12-22T03:40:54Z
updated: 2026-12-22T03:53:47Z
---

# analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence

[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/_index|..]]

[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/_index|verify/]]: Kernel replay and graded statement review of Jordan's answer to Problem 517.

***

The [replay receipt](verify/replay_receipt.md) and
[graded statement review](verify/statement_fidelity/_index.md) cover
Jordan's answer to Problem 517 under the power-series convention.
The exponents list the degrees of the nonzero Taylor coefficients in
increasing order. The review explains why repeated powers with
cancellation change the answer.

The [comparison statement](assets/comparator/Challenge.lean) imports
Mathlib and uses the
[Fabry gap definition](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjecturesForMathlib/Analysis/HasGaps.lean)
from formal-conjectures. Plasma AI changed the imports and stated the
affirmative answer to the
[catalog question](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/517.lean).
The [configuration](assets/comparator/comparator.json) selects
`Bounty.target`.
The copyright notice and [Apache License 2.0](assets/comparator/LICENSE)
accompany the adapted material. The
[submission](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c/solution)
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
bash util/replay.sh "$WORK/517" fetch
bash util/replay.sh "$WORK/517" check
```
