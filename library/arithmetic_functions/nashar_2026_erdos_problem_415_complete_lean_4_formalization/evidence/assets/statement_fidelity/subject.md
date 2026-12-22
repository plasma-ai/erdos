# Mathematical subject for Problem 415

Frozen 2026-12-22T03:51:09Z. The verification guide is
`docs/verification.md`.

Source repository midhatn/jsp-000342-erdos415-lean at
`97ec99b1de98660944c625dbc999b3eb895364a8`.
The selected statement is `Erdos415.erdos_415_complete` in
`Erdos415.lean`, lines 81–105.
The solution module is `Erdos415`. The toolchain is
`leanprover/lean4:v4.33.1`.

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge uses a placeholder for the proof.

Source wiki/problems/arithmetic_functions/E0415/_index.md lines 24–39

**Statement.** For any $n$ let $F(n)$ be the largest $k$ such that any of the
$k!$ possible ordering patterns appears in some sequence of
$\phi(m+1),\ldots,\phi(m+k)$ with $m+k\leq n$. Is it true that

$$
F(n)=(c+o(1))\log\log\log n
$$

for some constant $c$? Is the first pattern which fails to appear always

$$
\phi(m+1)>\phi(m+2)>\cdots >\phi(m+k)?
$$

Is it true that the 'natural' ordering which mimics what happens to
$\phi(1),\ldots,\phi(k)$ is the most likely to appear?

The formulation on lines 41 and 46–54 of the same page takes $c>0$.
The first two questions use strict orderings of distinct values.
The third uses weak orderings and reads "most likely" as the largest
asymptotic density.

Source wiki/problems/arithmetic_functions/E0415/claims/2026_04_19_chojecki.md lines 50–58

- Theorem 1.1: as $x\to\infty$,
  $$
  F_{\mathrm{str}}(x)=\frac{\log_3x}{\log_6x}
  +(\alpha-\gamma+o(1))\frac{\log_3x}{(\log_6x)^2},
  $$
  with $\log_j$ the $j$-fold iterated logarithm, $\gamma$ Euler's constant
  and $e^\alpha=\prod_p(1-1/p)^{-1/p}$; the longest strictly decreasing
  block has the same asymptotic, and every fixed strict permutation occurs
  infinitely often.

Source wiki/problems/arithmetic_functions/E0415/claims/2026_04_19_chojecki.md lines 62–66

- Proposition 1.2: $F_{\mathrm{str}}(826)=3$, while
  $(\phi(823),\phi(824),\phi(825),\phi(826))=(822,408,400,348)$. The
  decreasing pattern of length four occurs below $826$ while only $15$ of
  the $24$ strict patterns of that length do, the increasing one among the
  nine missing; so the decreasing pattern is not always the first to fail.

Source wiki/problems/arithmetic_functions/E0415/claims/2026_04_19_chojecki.md lines 68–73

- Proposition 1.3: for $k=2$ the natural ordering of $\phi(1),\phi(2)$ is
  the tie $\phi(1)=\phi(2)$, which has density $0$ by Erdős's 1936 theorem
  (Proc. Cambridge Philos. Soc. 32, 530--540) that $\phi(m)<\phi(m+1)$ and
  $\phi(m)>\phi(m+1)$ each hold on a set of density $1/2$, while each strict
  ordering has density $1/2$; so under the density reading the natural
  ordering is not the most likely to appear.

Source library/arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete.md lines 17–33

**Statement.** In consecutive blocks of $\phi(1),\ldots,\phi(x)$ let $F$
be the largest length for which every strict ranking occurs and $D$ the
largest length of a strictly decreasing block. Write $L_j$ for the $j$-fold
iterated natural logarithm of $x$, $\gamma$ for Euler's constant and
$\alpha=\sum_p p^{-1}\log((1-1/p)^{-1})$ over primes. The file claims that
as the integer $x$ tends to infinity both $F(x)$ and $D(x)$ have expansion

$$
\frac{L_3}{L_6}+(\alpha-\gamma+o(1))\frac{L_3}{L_6^2}.
$$

Both are asymptotic to $L_3/L_6$, so $F(x)/L_3$ tends to zero and has no
positive limit. Each fixed strict ranking occurs infinitely often. At $826$
the theorem states $F=3$ with a decreasing but no increasing block of length
four. Thus decreasing need not be absent at length $F+1$. Among adjacent
pairs the densities of increase, decrease and equality are respectively
$1/2,1/2,0$. Equality is the natural weak order at length two.
