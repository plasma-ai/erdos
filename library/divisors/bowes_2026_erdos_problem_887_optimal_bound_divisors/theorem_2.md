---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2
title: Theorem 2
desc: |
  Bowes claims finiteness for monic rational quadratics of nonzero
  discriminant taking integral square values at six fixed rationals.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.**
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/_index|Bowes]],
p. 1, Theorem 2, and `Erdos887Verification.six_polynomials` in
`Erdos887.lean`.

**Statement.** Fix pairwise distinct $a_1,\ldots,a_6\in\mathbb Q$. Bowes
claims that only finitely many monic $f\in\mathbb Q[T]$ of degree two and
nonzero discriminant satisfy $f(a_i)\in\{m^2:m\in\mathbb Z\}$ for every
$i$. The square values may include zero.

**Proof pointer.** Sections 2–6 treat the surface of six square roots.
The integral roots determine the coefficients and yield integral sections.
Proposition 5 is used to exclude the exceptional locus for nonzero
discriminant. Section 6 then invokes the integral-section case of OpenAI's
unrefereed strong Bombieri–Lang theorem. In Lean, `upstreamStrongBL` uses
`OAI.NumberTheory.Vojta.strong_bombieri_lang`.

**Read status.** Claims checked. Read the statement, the application to
integral sections in Section 6 and the Lean conclusion on 2026-12-20.
The
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/replay_receipt|kernel replay]]
of 2026-12-22 covers the dependencies of the three divisor bounds.
`Erdos887Verification.six_polynomials` is a separate declaration.
The three targets omit this statement and the
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/statement_fidelity/grade|graded statement review]]
does not cover it.

**Bears on.** This supplies the
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|upper bound in Theorem 1]]
for [[../wiki/problems/divisors/E0887/_index|Problem 887]].
