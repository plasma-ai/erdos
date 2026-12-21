---
name: integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/theorem_1
title: "Theorem 1. A quantitative half-density bound"
desc: |
  States a uniform upper bound with an explicit threshold and an error of
  order at most N exp(−0.57 sqrt(log N)) for fixed t.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For integers $N,t\ge1$ let $M_t(N)$ be the largest size of a subset of
$\{1,\ldots,N\}$ in which no two elements $a<b$ satisfy both $b-a\ge t$
and $b-a\mid b$. Arun states that some absolute $C>0$ gives

$$
M_t(N)\le\lceil N/2\rceil+
 C N(\log N)^{2e}\exp\bigl(-\sqrt{(\log N)/3}\bigr)
$$

for every $t\ge1$ and every
$N\ge\max\{4096,\lceil\exp(3\max\{\log t,2\}^2)\rceil\}$. In particular,
the excess over $\lceil N/2\rceil$ is $O_t(N\exp(-0.57\sqrt{\log N}))$.

**Source.**
[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/_index|Arun]],
[release PDF](https://github.com/rohanarun/erdos-635-sharper-bound/releases/download/v1.0.0/paper.pdf),
Theorem 1, pp. 1–2.

**Proof pointer.** Section 2 pairs consecutive numbers for $t=1$. For
$t\ge2$, Sections 2–5 use weighted cliques
$\{a-d,a,a+d\}\cap[1,N]$ for odd $a$ and divisors $d\mid a$ with $d\ge t$.
The proof estimates the extra weight at the boundary by prime counting and
partial summation. Section 6 uses Rankin's bound for smooth numbers to count
exceptions and concludes on p. 7.

**Read status.** Claims checked against the print. The proof was read for
its structure only. Section 7, item 1, places the analytic estimates outside
the Lean formalization.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0635/_index|#635]] would have a
  positive answer to the half-density question with this rate.
