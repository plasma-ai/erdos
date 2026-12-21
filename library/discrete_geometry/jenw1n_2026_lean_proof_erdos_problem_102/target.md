---
name: discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/target
title: The target for the divergence of maximal collinearity
desc: |
  JenW1N claims that $h_c(n)$ eventually exceeds any fixed bound, for
  every fixed $c>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/_index|JenW1N]],
[Conjectures.io result](https://conjectures.io/results/4b80edb7-0894-4f76-9ee6-c534577ddd9b)
for `Erdos102.erdos_102`, verified on 12 December 2026. The
[results list](https://conjectures.io/results) gives the target and the
review of 15 December.

**Statement.** Let $c>0$. Among sets of $n$ distinct points in the real
plane that determine at least $cn^2$ lines containing four or more of
the points, let $h_c(n)$ be the minimum of the largest number on a line.
Take $h_c(n)=\infty$ if there is no such set. For every nonnegative
integer $M$, the submission claims that $h_c(n)\ge M$ for all sufficiently
large $n$, with the threshold allowed to depend on $c$ and $M$.

**Proof pointer.** The review describes a proof that if each line contains
at most $K$ points, for fixed $K$, then only $o_K(n^2)$ lines contain at
least four. It passes to a dual arrangement, seeks a stationary limit and
uses algebraic coordinates over a number field. The reported obstruction
is a finiteness result for points of bounded height. Taking $K=M$ in the
bound would rule out any admissible configuration with maximum
collinearity at most $M$ once $n$ is large enough.

**Read status.** Claims checked on 20 December 2026. The public target and
the review's definition of $h_c(n)$ agree with
[the formal-conjectures formulation](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/102.lean).
The task bundle and submitted proof were not inspected. The argument above
is the review's account.

## Bears on

- [[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]] asks
  whether $h_c(n)$ tends to infinity.
- [[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]] fixes
  $K=4$.
- [[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]] fixes
  $K=k\ge4$ and counts only lines containing $k$ points.
