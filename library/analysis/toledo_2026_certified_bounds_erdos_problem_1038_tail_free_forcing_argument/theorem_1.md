---
name: analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/theorem_1
title: "Theorem 1: an upper bound for the infimum over measures"
desc: |
  States that a probability measure with an atom at −1 and a continuous
  part on [0.804462,1] gives length at most 1.8344304971959906.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

Put $U_\mu(x)=\int\log(1/|x-t|)\,d\mu(t)$,
$E_\mu=\{x\in\mathbb R:U_\mu(x)>0\}$ and $L(\mu)=|E_\mu|$.
For $a=0.804462$ and $A=0.8245218$ exactly, set

$$
\mu=A\delta_{-1}+f(y)\,dy,\qquad
f(y)=\frac{1-A\sqrt{2(1+a)}/(1+y)}{\pi\sqrt{(y-a)(1-y)}}
\quad(a<y<1)
$$

with $f$ zero off that interval.
[[analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/_index|Toledo]]
(Theorem 1, p. 2)
states that $f\ge0$, that $\mu$ is a probability measure and that
$E_\mu=(x_L,x_R)\setminus\{-1\}$, with

$$
\begin{aligned}
x_L&\in[-1.8081074413361424,-1.808107441336006],\\
x_R&\in[0.02632305585964334,0.026323055859847976],\\
L(\mu)=x_R-x_L&\in[1.834430497195649,1.8344304971959906].
\end{aligned}
$$

**Qualification.** The exclusion of $-1$ in the printed set equality
conflicts with the definition on p. 1. The atom gives
$U_\mu(-1)=+\infty$. This point does not affect the length. For a
normalized root measure of a monic polynomial $p$ of degree $n\ge1$,
$U_\mu=-\log|p|/n$, so positivity means $|p|<1$ despite the opposite
description in the sentence after the definition.

**Read status.** Claims checked against pp. 1–2 and 6 of the September
2026 manuscript. The interval enclosures were not verified here.

## Proof pointer

Section 2 expresses the potential off its support by Green functions and
encloses the endpoints using logarithms and square roots. The calculation
assumes the arcsine potential identity and the formula for sweeping a
point mass onto an interval.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]].
The example bounds the infimum over probability measures. The paper gives
no approximation argument transferring this bound to polynomials.
