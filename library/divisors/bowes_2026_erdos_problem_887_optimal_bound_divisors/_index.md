---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors
desc: |
  Bowes claims that five is the least absolute eventual bound for divisors
  just above the square root. The upper bound rests on a finiteness claim
  for rational quadratics and the lower bound on a Pell family.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors

[[divisors/_index|..]]

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|theorem_1]]: Bowes claims an eventual upper bound of five, attained for arbitrarily
large nonsquares for each $C>2\sqrt3$.

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|theorem_2]]: Bowes claims finiteness for monic rational quadratics of nonzero
discriminant taking integral square values at six fixed rationals.

***

Christopher Bowes, *Erdős Problem 887 and the Optimal Bound for Divisors
Near the Square Root*,
[manuscript](https://math.alestorm.net/erdos887/erdos887.pdf)
dated 13 December 2026, with a
[Lean development](https://github.com/hyperchris8887/887/tree/e5140fe1fecf4ae9a4574509bfa55745c9eed89f).
The repository's `NOTICE` credits GPT-6.2 with assistance on the original
submission and Codex with packaging and the bridge to formal-conjectures.

**Digest.**
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|Theorem 1]]
combines an eventual bound with examples attaining it. For the upper
bound
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|Theorem 2]]
applies strong Bombieri–Lang for integral sections to the surface defined
by six square values.

**Formalization.** The default branch contains `Erdos887.lean` and
`Bridge887.lean`. The latter states `Erdos887.sharp`
in the floor and ceiling formulation, with five as the least bound, and
derives both parts of the formal-conjectures problem.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000167&version=1)
records a separate port of the proof. Its
[Solution.lean](https://github.com/hyperchris8887/887/blob/689062ee98787b58794919a1f8debb9df083c0ac/Solution.lean)
derives the same statements from `Erdos887Verification.optimal`.

**License.** The repository's `NOTICE`, read 2026-12-20, states
“The paper is © Christopher Bowes.” The code is Apache-2.0 under the
same notice and `LICENSE`. No file of this source is held.

**Read status.** Claims checked. Read the statements, the reduction and
sharpness argument, the use of integral sections and the corresponding
Lean conclusions on 2026-12-20. No proof verification or build.

**Bears on.** The claimed sharp bound would answer
[[../wiki/problems/divisors/E0887/_index|Problem 887]].
