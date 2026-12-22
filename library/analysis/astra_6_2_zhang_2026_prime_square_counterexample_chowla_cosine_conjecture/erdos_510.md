---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/erdos_510
title: Erdos510.erdos_510
desc: |
  Negates in Lean a uniform square-root bound on the minimum cosine sum
  even when it need hold only for sufficiently large sets.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

***

**Statement.** In the
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/_index|registered development]],
`Erdos510.erdos_510` in `Challenge.lean` and `Solution.lean` asserts that
there is no $c>0$ for which, for every sufficiently large natural number $N$
and every $N$-element $A\subset\mathbb N$ excluding zero, some real
$\theta$ satisfies $\sum_{n\in A}\cos(n\theta)<-c\sqrt N$. This also
rules out the bound for all sizes in the modified Statement of
[[../wiki/problems/analysis/E0510/_index|Problem 510]].

**Proof pointer.** The solution takes $\varepsilon=c$ and the alleged
threshold in the Lean version of
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1|Theorem 1]].
It maps the positive integers into the naturals and evaluates at
$t=\theta/(2\pi)$ to contradict the strict upper bound.

**Read status.** Claims checked in both files and against `cosineSum` in
`ChowlaOpus/Basic.lean`. The
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/replay_receipt|kernel replay]]
and
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the disproof. Negating the strict upper
bound gives a weak lower bound at every angle for some set above any
given size threshold. Applying this with $c=\varepsilon/2$ and $N\ge1$
gives the strict lower bound at $\varepsilon$.

**Bears on.** The positive-integer counterexamples also disprove the
integer formulation of [[../wiki/problems/analysis/E0510/_index|Problem 510]].
