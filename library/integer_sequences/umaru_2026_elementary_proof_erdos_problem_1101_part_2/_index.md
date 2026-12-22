---
name: integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2
desc: |
  Umaru's elementary construction in Lean gives a good sequence with
  subexponential growth, answering the second question of Problem 1101.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:39:11Z
---

# integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2

[[integer_sequences/_index|..]]

[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii|erdos_1101_parts_ii]]: There exists a good sequence with $\log u_n=o(n)$.

[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1101.

***

Nakamoto Umaru (hhmm-umr), *Elementary Proof of Erdős Problem #1101, Part 2
(Good Sequences with Sub-Exponential Growth)*,
[Lean repository](https://github.com/hhmm-umr/erdos-1101-part2),
at `cc6a6826c675424a3ab8912d3ec8eb3bec2aed67`, as registered in
[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000020&version=1)
on 5 December 2026. The name is the creator credit on the
[Zenodo archive, v1.0.0](https://doi.org/10.5281/zenodo.24852844).
Palomar uses the account name.

**Digest.** The construction uses elementary prime counts and conditional
expectations to select moduli avoiding configurations that would give
long gaps.
[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii|The final theorem]]
gives $\log u_n=o(n)$. The file `formalization.yaml` reports assistance
from Gemini 4 Neon in proof design and formalization.

**Held source.** The
[archive](evidence/assets/erdos_1101_formalization.tar.gz) contains the
entire registered tree, with no omissions. The root `LICENSE` and the
header of `Erdos1101/Main.lean` give Apache 2.0, read 2026-12-22.
Zenodo and Palomar also record Apache 2.0. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**Read status.** Proof verified for the registered theorem. The
[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence/verify/replay_receipt|kernel replay]]
and
[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 cover the subexponential bound. The stronger estimate
$\log u_n=O(\sqrt n)$ in the abstract has no separate statement review.

**Bears on.** The theorem answers the second question of
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]] in the
affirmative.
