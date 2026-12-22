---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1
title: "Theorem 1.1: square-full sums and differences"
desc: |
  Van Rijn claims a bound uniform in the target $N$ for both signs of
  $a\pm b=N$ with positive powerful $a,b\le X$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:14:38Z
---

***

## Statement

In
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/_index|van Rijn's TeX manuscript]],
Theorem 1.1 (`thm:pairs`), $R_\pm(N;X)$ counts ordered pairs of positive
powerful integers $a,b\le X$ satisfying $a\pm b=N$. For each
$\varepsilon>0$ the claimed estimate, uniform for $X\ge2$ and integers
$1\le N\le2X$, is

$$
R_+(N;X)+R_-(N;X)\ll_\varepsilon X^\varepsilon.
$$

With the joint radical estimate available only in a fixed dimension
$m\ge2$, the stated bound is
$O_{m,\varepsilon}(X^\varepsilon\operatorname{rad}(N)^{2/m})$.
The first bound with $X=N$ gives the upper bound in
[[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]] for $N\ge2$.
There is no positive sum representation for $N=1$.

## Proof pointer

The proof divides by $g=\gcd(a,b)$, then writes the reduced entries as
$Dx^2,Ez^2$ with $D,E$ squarefree. For $DE$ large, OpenAI's joint radical
estimate and polynomial interpolation bound the number of pairs for each
$g$ and sign. Otherwise the proof groups solutions by a divisor of $N/g$
and dyadic intervals for $x^2,z^2$. For two solutions in one group the
paper shows $N/g\mid2(xz'-x'z)$ and $2|xz'-x'z|<N/g$. The determinant
therefore vanishes, forcing equality of the solutions.
Choosing $m>4/\varepsilon$ and applying the fixed-dimensional bound with
$\varepsilon/2$ absorbs the radical factor.

**Read status.** Claims checked. Theorem 1.1 and its proof were read in
the TeX manuscript on 2026-12-20. The written proof was not independently
verified. The
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/statement_fidelity/grade|graded review]]
of 2026-12-22 covers the
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943|registered sum bound]]
alone. It distinguishes the two signs at $N=1$, where $9-8=1$ is a
valid difference for $X\ge9$. It leaves the difference estimate and
the fixed-dimension estimate unassessed.
