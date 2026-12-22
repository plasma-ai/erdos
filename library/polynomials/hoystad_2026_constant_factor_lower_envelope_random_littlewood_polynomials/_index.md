---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials
desc: |
  Sigurd Høystad proves an almost sure positive deterministic lower limit
  at an explicit scale for random Littlewood polynomials, together with
  the sharp upper envelope.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:05:59Z
---

# polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials

[[polynomials/_index|..]]

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 524.

[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|theorem_1_1]]: Høystad proves a deterministic positive lower limit on the explicit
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

**Held source.** The
[archive](evidence/assets/erdos_524_formalization.tar.gz) holds the
complete tree at `e8cc36f25e1e074690e341a2b01b7348cf9f2dcf`, including
the paper under `paper/` and the modules from Høystad's work on Problems
520 and 1144. The project's `LICENSE` and `formalization.yaml` give
Apache-2.0 (read 20 December 2026). The
[replay script](evidence/util/replay.sh) fetches the dependencies and
checks the proofs offline.

**Results.**
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|Theorem 1.1]]
gives both envelopes in
[[../wiki/problems/polynomials/E0524/_index|Problem 524]] and specifies an
elementary scale at which the lower limit is a positive constant independent
of $t$. Its value is left unevaluated. The paper uses
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2|Theorem 1.2]]
on small deviations of a finite Gaussian sum, a replacement argument for
signs and a tail zero–one law.

The metadata credit Høystad with directing AI coding tools. The imported
`Erdos/Problem1144/HarperBlock.lean` declares the axiom
`completeOneSidedHarperBlock`. The author's `verification/axiom-audit.txt`
lists only `propext`, `Classical.choice` and `Quot.sound` for the Problem
524 theorems. The replay confirms this for all nine registered targets.

**Read status.** Proof verified for the conclusions of Theorem 1.1 by the
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/replay_receipt|kernel replay]]
and
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22. The printed statements and selected proof steps were read.
For Theorem 1.2 only the claims were checked. Its Gaussian estimate
is outside the nine registered statements.
