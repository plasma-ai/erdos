---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials
desc: |
  Sigurd Høystad claims an almost sure positive deterministic lower limit
  at an explicit scale for random Littlewood polynomials, together with
  the sharp upper envelope.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials

[[polynomials/_index|..]]

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|theorem_1_1]]: Høystad claims a deterministic positive lower limit on the explicit
scale $\sqrt n\exp(-(3\pi^2/4)^{1/3}(\log\log n)^{1/3})$.

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2|theorem_1_2]]: Høystad claims an error of order $L^2$ in the logarithm of the
probability that a finite Gaussian Laplace sum stays below $e^{-L}$
in absolute value.

***

Sigurd Høystad, *A Constant-Factor Lower Envelope for Random Littlewood
Polynomials*,
[preprint](https://github.com/saasom/Erdos524/blob/v1.1.0/paper/erdos524_theta1.pdf)
dated 8 December 2026, 13 pp., and the accompanying Lean 4.35.0 development
[saasom/Erdos524, v1.1.0](https://github.com/saasom/Erdos524/tree/v1.1.0).
The [first release](https://github.com/saasom/Erdos524/releases/tag/v1.0.0)
states the result on 8 December. The version read is the one registered
on 9 December as
[PALOMAR-2026-12-09-000027, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000027&version=1).
Its `LICENSE` and `formalization.yaml` give Apache-2.0 (read 20 December
2026). No file of this source is held.

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|Theorem 1.1]]
claims both envelopes in
[[../wiki/problems/polynomials/E0524/_index|Problem 524]] and specifies an
elementary scale at which the lower limit is a positive constant independent
of the binary expansion. Its value is left unevaluated. The argument uses
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2|Theorem 1.2]]
on small deviations of a finite Gaussian sum, a replacement argument for
signs and a tail zero–one law.

The metadata credit Høystad with directing AI coding tools. The development
includes modules from the author's work on Problems 520 and 1144. The
imported `Erdos/Problem1144/HarperBlock.lean` declares an axiom,
`completeOneSidedHarperBlock`. The author's `verification/axiom-audit.txt`
lists only `propext`, `Classical.choice` and `Quot.sound` for the Problem
524 theorems, including `erdos524_exactConstant`.

**Read status.** Claims checked. The main statements were checked against
the print and the envelope statements against `Challenge.lean` and
`Erdos/Problem524/Final.lean`. Selected proof steps were read. The proofs
were not verified here and the Lean code was not built or replayed.
