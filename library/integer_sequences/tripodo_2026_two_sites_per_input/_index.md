---
name: integer_sequences/tripodo_2026_two_sites_per_input
desc: |
  John Tripodo proves the uniform bound of two positions per input
  for the Erdős–Surányi product problem. The Lean theorems for positive
  intervals suffice for every integer shift.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T02:47:05Z
---

# integer_sequences/tripodo_2026_two_sites_per_input

[[integer_sequences/_index|..]]

[[integer_sequences/tripodo_2026_two_sites_per_input/cover|cover]]: Tripodo proves that $2n$ positions suffice in every positive interval
of the required length and that the least such budget is at most $2n$.

[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 708.

[[integer_sequences/tripodo_2026_two_sites_per_input/signed|signed]]: The bound of two selections per input extends to any interval of $W$
consecutive integers when every input lies in $[1,W]$.

[[integer_sequences/tripodo_2026_two_sites_per_input/theorem_1|theorem_1]]: States that two positions per input suffice to match the number of
multiples of each prime power in the input set.

***

John Tripodo, *Two sites per input: a uniform bound for the Erdős–Surányi
divisibility problem*,
[Hexagon 2612.01369v1](https://hexagonmath.org/abs/2612.01369v1),
12 December 2026, and
[erdos-708-unrestricted](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted/tree/4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa)
at `4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa`, registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000021&version=1)
on 14 December 2026.
The Hexagon record credits Tripodo with direction and OpenAI ChatGPT
and Codex with assistance.

**The argument.** The Lean proof establishes
[[integer_sequences/tripodo_2026_two_sites_per_input/cover|existence and the bound on the least budget]]
for positive intervals. Reflection and the choice of zero when available
extend the bound to all integer shifts. The file also contains a
[[integer_sequences/tripodo_2026_two_sites_per_input/signed|signed declaration]]
allowing any length at least the maximum input.

The paper claims a stronger
[[integer_sequences/tripodo_2026_two_sites_per_input/theorem_1|simultaneous bound]]
for all prime powers. The proof uses a matching argument for powers
of the prime divisors of each input. A sieve induction with a finite
arithmetic certificate supplies a comparison for integers free of small
prime factors.

**Held source.** The
[archive](evidence/assets/erdos_708_formalization.tar.gz) contains the
entire registered tree, including the manuscript and its source in
`paper/`. The root `LICENSE` and README give Apache-2.0 for the Lean
source. `NOTICE` credits the definitions from Formal Conjectures. The
README gives [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
for the manuscript. These notices were read on 2026-12-22. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proofs offline.

**Read status.** Proof verified for `Erdos708.Unrestricted.cover` and
`Erdos708.Unrestricted.two_n` by the
[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/replay_receipt|kernel replay]]
and
[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22. Claims checked for the separate `signed` declaration
and for Theorem 1 of the paper.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both questions
  in the at-most convention.
