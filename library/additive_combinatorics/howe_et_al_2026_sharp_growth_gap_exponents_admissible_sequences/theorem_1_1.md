---
name: additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1
title: "Theorem 1.1 on simultaneous term and gap bounds"
desc: |
  Determines which term and gap powers hold on one admissible sequence,
  with both little-oh estimates and a unit coefficient for gaps.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/_index|Hexagon 2611.00581v1]],
Theorem 1.1, p. 2, with notation on p. 1.

**Statement.** An infinite set $A=\{a_1<a_2<\cdots\}$ of positive
integers is admissible if finite subsets of equal sum always have
equal size. Put $\Delta_n=a_{n+1}-a_n$, $c_0=(5+\sqrt{17})/2$ and
$p_*=2+2\sqrt2$. An admissible sequence with $a_n=O(n^p)$ and
$\Delta_n=O(n^c)$ exists exactly for real pairs satisfying

$$
c\ge c_0,\qquad
p\ge\begin{cases}
8c/(c-2)^2 & c_0\le c\le p_*,\\
p_* & c\ge p_*.
\end{cases}
$$

For every such pair one can have $a_n=o(n^p)$, $\Delta_n=o(n^c)$
and $\Delta_n\le n^c$ for all $n\ge1$ on the same sequence. The
least gap exponent is $c_0$ even for an eventual inequality. At
$c_0$ the least allowable $p$ is $c_0+1$. The least term exponent
overall is $p_*$ and requires $c\ge p_*$.

**Growth consequences (p. 2).** The largest $\alpha$ for which some
admissible $A$ satisfies $|A\cap[1,x]|\gg x^\alpha$ for every large
$x$ is $1/p_*=(\sqrt2-1)/2$. Evaluate the counting bound at $a_n$,
and conversely use $x<a_{n+1}$ between terms. Arbitrarily fast growth
is possible too. Choosing each term above its target and the sum of
all previous terms makes every subset sum unique.

**Proof pointer.** Under the two assumed bounds, §§3–5 count distinct
sums within a fixed cardinality. Section 4 pairs opposite indices in
a block of $2q$ terms, $q=\lfloor n/16\rfloor$, to get $q$ distinct
positive differences $E\subseteq[1,a_n]$. For $\ell=\lfloor q/2\rfloor$,
$\ell^5|E|\asymp n^6$ dominates a fixed multiple of $a_n$ in the
range $p\le5.562$ of (3.1). By
[[integer_sequences/szemeredi_2005_long_arithmetic_progressions_sumsets_thresholds_bounds/theorem_7_1|Szemerédi and Vu's Theorem 7.1]]
with $d=5$, the sums of $\ell$ distinct differences contain a proper
progression of some rank $1\le r\le5$ and volume $\gg n^{r+1}$.
The box with coordinate intervals $[0,n_i]$ has volume $\prod n_i$
and $\prod(n_i+1)$ distinct values. Adding the sum of the lower
endpoints switches one endpoint in each selected pair. Every value
then has a representation with exactly $q$ terms.

The rank estimates improve the middle layer exponent until the
resulting partial sums contradict
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|Lemma 2.1]]
at arbitrarily large indices. Section 6 builds successive blocks
with congruences ensuring that each finite relation
$\sum_i\varepsilon_i a_i=0$ with $\varepsilon_i\in\{-1,0,1\}$
has $\sum_i\varepsilon_i=0$. Contraction of the normalized stage
bound gives both little-oh estimates. The seed and first bridge
have unit gaps.

**Read status.** Proof verified for Theorem 1.1 and both growth
consequences. The
[[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/grade|grade]]
include exact checks of all eight discriminant bounds on p. 5 and a
continuous estimate giving the sign independently. For the external
result [9] they checked the definitions, statement and application
using arXiv math/0507539v2, pp. 12–13, 16 and 31–32. The proof of
that theorem and comparison with the journal edition are outside
their scope.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0875/_index|Problem 875]]
  for terms, gaps and their simultaneous growth.
