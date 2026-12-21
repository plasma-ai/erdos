---
name: additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1
title: Theorem 1.1 on the maximum truncated sumset
desc: |
  Discovery Lab claims that the maximum count of distinct sums up to $N$
  from $\lfloor\sqrt N\rfloor$ positive integers up to $N$ is asymptotic
  to $N/2$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/_index|Discovery Lab's paper]],
p. 1, (1.1) and Theorem 1.1, let $W_N=\{1,\ldots,N\}$ and let $f(N)$
be the maximum of $|(A+A)\cap W_N|$ over $A\subseteq W_N$ with
$|A|=\lfloor\sqrt N\rfloor$. Doubles are included. The claimed limit is
$\lim_{N\to\infty}f(N)/N=1/2$.

**Proof pointer.** The upper bound counts all unordered pairs. Section 5
enlarges the group in
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|Proposition 2.2]]
using a second coordinate in which digit sets of different colors add to
the full group. With modulus $m\le N/2$, take the least nonnegative
representatives plus one. Their sums are at most $N$ and distinct modular
sums remain distinct. Adding elements to reach the required size keeps
all these sums (pp. 2–3).

**Read status.** Claims checked on 20 December 2026 against pp. 1–3 and
`E819.limit_f` in `Final.lean` with `score` and `f` in `Base.lean`. The
outline and the transfer to integer sums were read. No proof was verified
or built here.

**Bears on.** This would give the leading term asked for in
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]].
