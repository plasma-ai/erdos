---
name: integer_sequences/tripodo_2026_two_sites_per_input
desc: |
  John Tripodo claims an unrestricted bound of two positions per input
  for the Erdős–Surányi product problem, with a Lean proof for signed
  intervals.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/tripodo_2026_two_sites_per_input

[[integer_sequences/_index|..]]

[[integer_sequences/tripodo_2026_two_sites_per_input/cover|cover]]: States that 2n positions suffice in every positive interval of the
required length and that the least such budget is at most 2n.

[[integer_sequences/tripodo_2026_two_sites_per_input/signed|signed]]: States a bound of two selections per input in any interval of W integers
when every input lies in [1,W].

[[integer_sequences/tripodo_2026_two_sites_per_input/theorem_1|theorem_1]]: States that two positions per input suffice to match the number of
multiples of each prime power in the input set.

***

John Tripodo, *Two sites per input: a uniform bound for the Erdős–Surányi
divisibility problem*,
[Hexagon 2612.01369v1](https://hexagonmath.org/abs/2612.01369v1),
12 December 2026, and
[erdos-708-unrestricted](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted/tree/4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa)
at the revision identified by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000021&version=1).
The Hexagon record credits Tripodo with direction and OpenAI ChatGPT
and Codex with assistance.

**The argument.** The paper claims a
[[integer_sequences/tripodo_2026_two_sites_per_input/theorem_1|simultaneous bound]]
for all prime powers. The proof uses a matching argument for powers
of the prime divisors of each input. A sieve induction with a finite
arithmetic certificate supplies a comparison for integers free of small
prime factors. The Lean file states both
[[integer_sequences/tripodo_2026_two_sites_per_input/cover|existence and the bound on the least budget]]
for positive intervals and a
[[integer_sequences/tripodo_2026_two_sites_per_input/signed|signed version]]
allowing any length at least the maximum input.

**License.** The repository's `LICENSE` and README give Apache 2.0 for the
Lean source. The README and Hexagon record give CC BY 4.0 for the paper.
These terms were read 2026-12-20. No file of this source is held.

**Read status.** Claims checked in `Erdos708/Unrestricted708.lean` and
`Erdos708/DeepMind708Spec.lean` and on p. 1 of the manuscript. The start
of Section 2, the registry record and the Lean entry points were read,
without a build or proof check.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both questions
  in the at-most convention.
