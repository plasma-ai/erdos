---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_3
title: Theorem 15.3 (Progressions)
desc: |
  A claimed height bound for a reduced fraction in terms of its denominator
  and simple prime factors of its numerator and the difference of squares.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|December 2026 preprint]],
pp. 159–160, set $P(j)=\prod_{p\parallel j}p$ and

$$
W_*(j)=j\prod_{p^m\parallel j,\,m\ge3}p^{3.09+1.801(m-3)}.
$$

Take $b=\sqrt3$ or $b=b_*=1+\sqrt{5/8}$, $R=8b/3-1/b$,
$Y=2-2/b$, $A=Y-R/6$, and $A_0$ the value of $A$ at $b=\sqrt3$.
For coprime integers $N>D>0$, Theorem 15.3 asserts

$$
A\log N+A_0\log\frac{W_*(N)}N
<C_2+Y\log P(N)+\frac R2\log P(N^2-D^2)+\frac{5R}6\log D.
$$

The five columns for $C_2$ are, in order, $D$ even and then $D$ odd with
$v_2(N)$ equal to $0$, $1$, $2$ or at least $3$.

$$
\begin{array}{c|ccccc}
 b & & & C_2 & & \\
 \sqrt3 &12.823642&15.625&14.22431&13.1952&13.3491\\
 b_* &13.436237&16.35881&14.89752&13.8339&13.9872
\end{array}
$$

**Proof.** Section 15 uses the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_3_5|spectral inequality]]
over $\mathbb Q(\sqrt3)$ with interval $[3/(8b),b]$. The calculation of
local contributions in Proposition 15.13 and the denominator correction
for even $D$ give (15.2).

**Read status.** Claims checked against Definitions 15.1–15.2 and Theorem
15.3. The final deduction was read, without verifying the local estimates.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  uses the first interval to restrict the center in the claimed exclusion.
