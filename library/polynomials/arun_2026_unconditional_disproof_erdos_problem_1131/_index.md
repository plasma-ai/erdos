---
name: polynomials/arun_2026_unconditional_disproof_erdos_problem_1131
desc: |
  Arun claims that the zeros of an explicit combination of three Legendre
  polynomials give a Lagrange integral below $2-41047/(40960n)$ for all
  sufficiently large $n$.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# polynomials/arun_2026_unconditional_disproof_erdos_problem_1131

[[polynomials/_index|..]]

[[polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/theorem_1|theorem_1]]: For a specific family of $n$ nodes, Arun claims a lower limit of at least
$3-(73/24)\arctan(3/4)>1$ for $n(2-I)$.

***

Rohan Arun, *Unconditional Disproof of Erdős Problem #1131: An Explicit
Node Family Beating $2-(1+o(1))/n$*, December 2026, 6 pp.,
[release v1.0.0](https://github.com/rohanarun/erdos-1131-disproof/releases/tag/v1.0.0)
of 4 December 2026. The
[citation file](https://github.com/rohanarun/erdos-1131-disproof/blob/v1.0.0/CITATION.cff)
lists CC-BY-4.0 for the article (read 20 December 2026). No separate
license for the Lean code was seen. No file of this source is held.

[[polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/theorem_1|Theorem 1]]
claims a disproof of the asymptotic in
[[../wiki/problems/polynomials/E1131/_index|Problem 1131]] by perturbing
the Legendre–Lobatto nodes. The author uses uniform Darboux asymptotics
away from the endpoints to bound the defect of the integral from $2$.
The accompanying Lean file treats algebraic and rational steps.

**Read status.** Claims checked. The theorem and parts of the proof in
[the PDF](https://github.com/rohanarun/erdos-1131-disproof/blob/v1.0.0/paper.pdf)
and selected statements in
[the Lean file](https://github.com/rohanarun/erdos-1131-disproof/blob/v1.0.0/lean1131/Erdos1131.lean)
were read. The argument and computations were not verified.
