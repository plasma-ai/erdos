---
name: factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be
desc: |
  Kearney claims $f(n)\sim n$ via abc. The accompanying Lean proof covers
  divergence and the finiteness of width one.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

# factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be

[[factorials_binomials/_index|..]]

[[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_1|theorem_1]]: Kearney claims $f(n)\to\infty$ by applying abc to the two endpoints.

[[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_3|theorem_3]]: Kearney claims $n-f(n)=O_\varepsilon(n^{1/2+\varepsilon})$ for each
$\varepsilon>0$.

***

Steven Kearney, *How close can the factors of a factorial be? A bound
for Erdős problem 393*, [release](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos393-v1.0.0),
12 December 2026. The [original paper](https://github.com/steven-khimba/open-math-agents/releases/download/erdos393-v1.0.0/original-Erdos393.pdf)
credits OpenAI Codex and claims no priority. The release also supplies
a Lean archive. The paper and the archive are linked externally.

**Scope.** Theorem 1 concerns the endpoints of a shortest factorization.
Theorem 3 uses all the factors and gives a rate. The
[Lean submission](https://github.com/steven-khimba/palomar393/tree/7082638a72023db7f8d315755b1fb1ab09503436)
of 14 December targets just Theorem 1 and its width-one consequence.
The metadata credits Left to Solve contributors for elementary arguments
and identifies the imported abc development at `0a7d702b`. The port is
under Apache-2.0. No copy of it is held here.

**Standing.** The [Palomar entry](https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000260-v1.json)
pins `7082638a` on Lean `v4.35.0-rc2`. It reports verification by
`con-ron` and `nanoda` on 14 December 2026 at 10:20 UTC, allowing
`propext`, `Quot.sound` and `Classical.choice`. Its automated review
was neutral. Neither the port nor the original archive was built
or replayed here. The proof of the rate is unrefereed.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]] for its leading asymptotic and the width-one question.
