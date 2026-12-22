---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors
desc: |
  Bowes proves that five is the least absolute eventual bound for divisors
  just above the square root. The upper bound rests on a finiteness claim
  for rational quadratics and the lower bound on a Pell family.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:05:59Z
---

# divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors

[[divisors/_index|..]]

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 887.

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|theorem_1]]: Five is the least universal eventual bound. Bowes also claims that for
every $C>2\sqrt3$ arbitrarily large nonsquares attain it.

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|theorem_2]]: Bowes claims finiteness for monic rational quadratics of nonzero
discriminant taking integral square values at six fixed rationals.

***

Christopher Bowes, *Erdős Problem 887 and the Optimal Bound for Divisors
Near the Square Root*,
[manuscript](https://math.alestorm.net/erdos887/erdos887.pdf)
dated 13 December 2026. The
[copy cited by the formalization](https://github.com/hyperchris8887/887/blob/58934d30250c15b967a612533ddc8d22e56857bd/erdos887.pdf)
has the same statements on p. 1. The registered port's `NOTICE` credits
GPT-6.2 with assistance on the original submission and Codex with
packaging, the bridge to formal-conjectures and the port.

**Digest.**
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|Theorem 1]]
combines an eventual bound with examples attaining it. For the upper
bound
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|Theorem 2]]
applies strong Bombieri–Lang for integral sections to the surface defined
by six square values.

**Formalization.** The
[Lean 4.34.1 development](https://github.com/hyperchris8887/887/tree/e5140fe1fecf4ae9a4574509bfa55745c9eed89f)
uses `Bridge887.lean` to express the divisor count in the floor and
ceiling formulation of formal-conjectures.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000167&version=1)
of 18 December 2026 records a
[port to Lean 4.35.0-rc2](https://github.com/hyperchris8887/887/tree/689062ee98787b58794919a1f8debb9df083c0ac).
Its `Solution.lean` derives `Erdos887.sharp` from
`Erdos887Verification.optimal` and deduces both parts of the question.

**Held source.** The
[archive](evidence/assets/erdos_887_formalization.tar.gz) contains the
entire registered tree of `hyperchris8887/887` at
`689062ee98787b58794919a1f8debb9df083c0ac`, including the dependencies
from [OpenAI's Lean development](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)
with adaptations for Lean 4.35. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline. The port's `LICENSE` and `NOTICE`, read
2026-12-22, give Apache-2.0 for the code. The notice states “The paper
is © Christopher Bowes.” The paper is not held.

**Read status.** Claims checked in the manuscript and Lean statements.
The reading covered the reduction, the use of integral sections and
the Pell construction. The
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/replay_receipt|kernel replay]]
and
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the upper bound and its optimality. The three
targets omit Theorem 1's assertion of nonsquare examples for every
$C>2\sqrt3$ and the separate finiteness statement of Theorem 2.

**Bears on.** The upper bound answers
[[../wiki/problems/divisors/E0887/_index|Problem 887]] affirmatively.
