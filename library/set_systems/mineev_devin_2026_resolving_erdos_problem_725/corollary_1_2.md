---
name: set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2
title: Corollary 1.2 on Latin squares
desc: |
  The claimed square count is asymptotic to
  $e^{5/6-n/2}(n!)^{3n}/(n^2)!$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/_index|Mineev and Devin]],
Corollary 1.2 and Remark 1.3 (p. 2), `Erdos725Target.latinSquares` in
`Solution.lean`.

**Statement.** The paper states that the number of labeled Latin squares
of order $n$ satisfies

$$
L(n,n)=L(n-1,n)\sim e^{5/6-n/2}\frac{(n!)^{3n}}{(n^2)!}
\quad(n\to\infty).
$$

**Proof pointer.** Each column of an $(n-1)\times n$ rectangle lacks a
single symbol, and each symbol is missing from just one column. Thus the
last row is forced. Substitution of $k=n-1$ in
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1|Theorem 1.1]]
gives the displayed expression with the extra factor $e^{-1/(3n)}$.
Substituting $k=n$ instead would lose a limiting factor of $e^{1/2}$.

**Read status.** Claims checked on p. 2 and against the Lean asymptotic.
The completion argument was read, without checking the uniform estimate
or building the proof.

## Bears on

- [[../wiki/problems/set_systems/E0725/_index|Problem 725]].
  This covers the endpoint $k=n$.
