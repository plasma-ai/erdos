---
name: analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/theorem_4
title: "Theorem 4: a conditional lower bound of 1.828"
desc: |
  States a lower bound of 1.828 for the length of the positivity set of a
  logarithmic potential under the normalization and selection assumptions.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

Let $\mu$ range over Borel probability measures on $[-1,1]$. Write
$U_\mu(x)=\int\log(1/|x-t|)\,d\mu(t)$ and
$E_\mu=\{x\in\mathbb R:U_\mu(x)>0\}$.
[[analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/_index|Toledo]]
(Theorem 4, p. 3,
standing assumptions on p. 4 and Section 7 on p. 6) claims
$\inf_\mu |E_\mu|\ge1.828$ under two assumptions.

- It suffices to consider $\mu$ with
  $\operatorname{supp}\mu\subseteq\{-1\}\cup[0,1]$ and
  $(-\sqrt2,0)\subseteq E_\mu$.
- If $\nu=\delta_{a_0}+\sum_i w_i\delta_{p_i}$ is a finite sum with
  $w_i\ge0$, $U_\nu>0$ on $\operatorname{supp}\mu$ and
  $U_\mu(a_0)\le0$, some $p_i$ with $w_i>0$ belongs to $E_\mu$.

**Read status.** Claims checked against the statement, assumptions and
limits in the September 2026 manuscript. The proof outline was read.
The reduction and numerical certificates were not verified.

## Proof pointer

Section 5 takes $a_0$ to be the left endpoint of the component containing
$(-\sqrt2,0)$. If $|a_0|<1.828$, it moves the other atoms at unit speed
over disjoint intervals outside $(a_0,0)$ for time $1.828-|a_0|$. The
selection assumption forces at least that much additional length. The
potential inequalities for the moving atoms use interval arithmetic.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]].
Taking normalized root measures yields a conditional lower bound.
