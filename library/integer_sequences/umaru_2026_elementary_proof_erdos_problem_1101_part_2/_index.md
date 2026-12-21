---
name: integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2
desc: |
  Claims an elementary construction of a good sieve with subexponential
  moduli in Lean, answering the second question of Problem 1101.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2

[[integer_sequences/_index|..]]

[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii|erdos_1101_parts_ii]]: States the existence of a good sequence with $\log u_n=o(n)$.

***

Nakamoto Umaru (hhmm-umr), *Elementary Proof of Erdős Problem #1101, Part 2
(Good Sequences with Sub-Exponential Growth)*,
[Lean repository](https://github.com/hhmm-umr/erdos-1101-part2), December
2026. The name is the creator credit on the
[Zenodo archive, v1.0.0](https://doi.org/10.5281/zenodo.24852844).
[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000020&version=1)
uses the account name.

The construction uses elementary prime counts and conditional expectations
to select moduli avoiding configurations that would give long gaps.
[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii|The final theorem]]
claims the subexponential bound of
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]].

**License.** The header of `Erdos1101/Main.lean` names the Apache License,
Version 2.0. Zenodo and Palomar also record Apache 2.0. Terms read on
2026-12-20. No file of this source is held.

**Read status.** Claims checked in `Erdos1101/Defs.lean` and
`Erdos1101/Main.lean` as available on 2026-12-20. The last deduction and
the registry's account of the construction were read. No build or replay.
