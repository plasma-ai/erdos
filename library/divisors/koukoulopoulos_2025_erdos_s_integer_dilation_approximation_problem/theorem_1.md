---
name: divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1
title: "Theorem 1: positive upper logarithmic density forces a near integer dilation"
desc: |
  Koukoulopoulos, Lamzouri and Lichtman's theorem that a discrete set of
  positive reals with positive upper logarithmic density has, for every
  epsilon > 0, distinct elements alpha, beta and a positive integer n with
  |n alpha - beta| < epsilon.
created: 2026-10-08T17:41:31Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.** Dimitris Koukoulopoulos, Youness Lamzouri, Jared Duker Lichtman,
*Erdős's integer dilation approximation problem and GCD graphs*,
arXiv:2502.09539v1 (13 February 2025), Theorem 1 and the Remark after it,
p. 2; the proof is reduced to its key estimates in Section 2 (pp. 6--16) and
completed in Sections 3--11 (pp. 16--46). Labels and pages are those of this
arXiv version, identified on the
[[divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/_index|source card]].

**Read depth.** Proof verified for Theorem 1 with the local corrections
and independent derivations in part B of the
[[../wiki/problems/divisors/E0143/claims/evidence/verify/whole_claim/report|review]]
and the qualification on Proposition 7.14 in the
[[../wiki/problems/divisors/E0143/claims/evidence/verify/whole_claim/grade|grade]].
The Remark was checked at statement depth. The review covers the proof
through §11 and the application to Problem 143. Its verdict excludes
false intermediate displays, in particular the product bound on p. 38.

## Statement

**Theorem 1** (p. 2). Suppose a discrete set
$\mathcal A\subset\mathbb R_{>0}$ has positive upper logarithmic density,

$$
\limsup_{x\to\infty}\frac{1}{\log x}\sum_{\alpha\in\mathcal A\cap[1,x]}\frac{1}{\alpha}>0.
$$

Then every $\varepsilon>0$ admits distinct $\alpha,\beta\in\mathcal A$
and an integer $n\ge1$ with $|n\alpha-\beta|<\varepsilon$.

**Infinitely many pairs** (Remark after Theorem 1, p. 2). For every
$\varepsilon>0$ there are infinitely many such pairs: after a pair
$(\alpha_1,\beta_1)$ is found, the theorem applies again to
$\mathcal A\setminus\{\alpha_1,\beta_1\}$, which keeps the hypothesis, and so
on.

The abstract (p. 1) states the result with the infinitely-many-pairs
conclusion for a countable $\mathcal A\subset\mathbb R_{\geqslant1}$; the
theorem itself is stated for a discrete $\mathcal A\subset\mathbb R_{>0}$, and
the introduction (p. 1) notes that a set with an accumulation point has
solutions with $n=1$.

The paper presents Theorem 1 as resolving Erdős's 1948 problem under the
second of his two proposed conditions, (1.3) on p. 1, which is the hypothesis
of the theorem; it does not treat the first condition, (1.2):
$\sum_{\alpha\in\mathcal A,\,\alpha\geqslant2}1/(\alpha\log\alpha)=\infty$.
Haight (1988) had proved Theorem 1 when all ratios $\alpha/\beta$ of distinct
elements are irrational (p. 2).

## Proof and corrections

**Coverage (§2).** If a tolerance fails, shrink it to
$0<\varepsilon\le1$. The case $n=1$ already forces
$\varepsilon$-spacing. Discarding elements below $2$ costs bounded
reciprocal mass on $[1,x]$, and scaling by $1/\varepsilon$ preserves
positivity of the limsup. The scaled set is $1$-spaced and no two
distinct elements have integral ratio. Select $J$ finite blocks
successively from intervals $[x^c,x]$ of large reciprocal mass.
After fixing the earlier blocks, the contribution from the finitely
many earlier rational classes and bounded denominators is $o(\log x)$
by the primitive estimate in §4. The new block can therefore be chosen
to put every rational pair across blocks in the large-bracket range.

Around each multiple $n\alpha$ of a selected element take the open
interval of radius $1/2$, restricting to $n$ with no prime factor
$\le\alpha$. For fixed $J$ the sum $K$ of limiting measures on
$[0,T]$, normalized by $T$, satisfies $K\asymp_c J$. The overlap
estimates of Lemmas 2.6–2.9 and 2.12, the sums in Lemmas 2.13–2.14
and Proposition 2.15 give an upper limit $K^2+O_c(J)$ for the second
moment. Cauchy–Schwarz now gives arbitrarily high coverage by first
choosing $J$ large, then $T$ large for this fixed family. The disjoint
unit intervals about unselected elements miss the union. Thus the
count is $o(T)$, contradicting the positive limsup by partial summation.

**Overlaps (§§2–3).** The reviewer used the following corrections.

- In (2.12) and (2.15) allow $O(1/T)$ in normalized measure for
  clipped intervals. In (2.15) the radius must be $1/2$. For
  $(\alpha,\beta,T)=(\sqrt5,2,2)$ the sum truncated at the centers
  is empty but the overlap has length $5/2-\sqrt5$. For irrational
  ratios integration of nonconstant torus characters gives the
  limiting product measure. Finite Möbius inversion of the interval
  indicators yields (2.16) directly.
- For rational $\alpha/\beta=s/t$ in lowest terms, count residues
  over a full period for each fixed pair. The first product on the
  last line of (3.10) runs only over $2<p\le\beta$ dividing $jQ_1$.
  With $(s,t,\alpha,\beta,j)=(12,11,24/11,2,3)$ only $2$ is sifted.
  The printed factor for $3$ doubles the density. The sum after
  (3.11) uses the right range. In (3.13) a rescaled cutoff below
  $1$ gives an empty triangular sum with main term $O(1)$.

**Graph restrictions (§§5–7, 9–11).** Sections 5–6 reduce Proposition
2.15 to Proposition 6.2 for rationals. Take a global maximum of the
graph's $4$-weight and rescale by the least vertex. One and two edges
from it give rational heights at most $x^3$ and $x^6$. The argument on
p. 27 needs every edge to a chosen vertex. Containment alone does
not ensure this. Restrict to its neighbors and drop isolates. The
minimum degree bound retains the required weight. At each unassigned
prime the reviewer rederived the quality changes for signed valuations,
including primes that cease to be residual after maximization.

The vacuous range in the p. 41 footnote is $p\le C_2$. The integral
after (10.7) is of order $x^{-c}$, so the loss is at most
$(1+4/\tau)C_6^{-\tau/4}<0.01$. Use a non-strict inequality in (10.10)
when the threshold is zero. In Case 1b of Lemma 11.1 normalize both
vertex masses.

**Maximality.** Proposition 7.14 on p. 33 allows nonmaximal graphs.
Lemma 11.1 on p. 44 assumes maximality. The grader qualified the
reviewer's deduction accordingly. In §8 the input $G_2$ is maximal
and each application yields another maximal graph. This suffices for
Theorem 1. Proposition 7.15 is unused.

The grader also supplied an argument for nonmaximal input. Fix a
negative residual prime $p$ before maximizing at fixed data. If it
remains residual, use Lemma 11.1. Otherwise its original center had to
be $-1$, since a center at most $-2$ forces a common denominator factor
on every edge. Only $(-1,0)$ and $(0,-1)$ can survive. One carries at
least half the edge mass. Assigning $p$ exactly there gains a factor
at least $p/2^t>1$, after which one can maximize again.

**The right denominator (§8).** Here $E_4\subseteq E_3$. Equation
(8.15) fixes $q'A^-\asymp X$ on the left and $r'B^-\asymp Y$ on
the right. The printed $S_2$ on p. 38 uses $X$ on the right. The
product upper bound with that definition is **refuted-as-stated**.

- Take $30\mid r$ large and the single edge from $30$ to $(r+1)/r$,
  with $x=r+1$, $y=r/2$, $z=1$. The bracket is $r$ and the ratio
  retains $2,3,5$, with reciprocal sum $31/30$. There are no common
  numerator or denominator primes. With trivial data $X=1$, $Y=r$.
  Any denominator on the right is divisible by $r$, so the printed
  sum is zero despite positive edge weight.
- Reverse the edge, take $x=2r$ and adjoin isolated right vertices
  $b/s$ with $r\le s\le3r/2$, $7r/4\le b\le2r$ and $(b,s)=1$.
  The reduced numerators are primitive at each fixed denominator.
  Maximization drops the isolates, leaving $X=r$, $Y=1$. The printed
  sum still tests membership in the original set. Its $\gg r^2$
  coprime pairs contribute $\gg r$, violating the $O(\log r)$
  bound in (8.18).

Use $Y$ on the right and retain the actual reduced tuples. At fixed
$A^\pm,q'$ the reduced denominator and the multiplier of the free
numerator are fixed, so the free numerators are primitive. This
justifies applying
[[divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_4_1|Theorem 4.1]]
through Corollary 4.2 with $h\le\tau_{55}$ and modulus
$(NA^+/A^-)J^-\le x^2$. Membership alone in the enlarged sum does
not imply primitivity. For instance $\{3/2,3\}$ permits both $3$ and
$6$ over the unreduced denominator $2$. The review separately handles
the enlargement by grouping according to the canceled common divisor.
Writing $P(n)=\varphi(n)/n$, the resulting bounds are

$$
S_1\ll X\log x\,P(J^-),\qquad S_2\ll Y\log x\,P(J^-).
$$

These factors cancel the loss from the denominator iteration. This
gives $q(G)\ll(y\log x)^2e^{-4z}$ as needed for Proposition 6.2.

## Dependencies

The readers compared the following statements and selected proof steps.
The review derives the needed special cases. The general proofs in
these works were outside scope.

- Koukoulopoulos [20], *The Distribution of Prime Numbers*, author's
  preliminary edition. Theorem 1.10 is used for linear functions,
  Theorem 14.2 and Exercise 14.5(a)–(b) for multiplicative averages,
  and Axioms 1–2 and Theorem 18.11(a) for the sieve.
- Koukoulopoulos and Maynard [21],
  [arXiv:1907.04593v3](https://arxiv.org/pdf/1907.04593v3),
  §§6, 10–11, and Koukoulopoulos, Maynard and Yang [22],
  [arXiv:2404.14628v2](https://arxiv.org/pdf/2404.14628v2),
  §§8, 11, 13–14 and Lemma 15.1, especially Case 2, (15.10)–(15.15).
  The integer graph results use additional Euler factors in their
  quality. The review derives the estimates for Propositions 7.11–7.14
  with the quality in Definition 7.5 and rational vertices.

The reviewer proved the needed cases of Haight's estimate (2.11),
Lemma 2.1, (1.7) and the antichain bound directly. Haight [17],
the second moment citation [18], the source for (1.7) and Sperner [24]
were outside the reading.

## Bears on

- [[../wiki/problems/divisors/E0143/_index|Problem 143]]: the hypothesis of
  Problem 143, $|kx-y|\geq1$ for all distinct $x,y\in A$ and integers
  $k\geq1$, is the failure of Theorem 1's conclusion at $\varepsilon=1$, and
  with $k=1$ it makes $A$ $1$-spaced, hence discrete. Read contrapositively,
  Theorem 1 therefore gives
  $\limsup_{n\to\infty}\frac{1}{\log n}\sum_{x\in A,\,x<n}\frac1x=0$, that is,
  $\sum_{x\in A,\,x<n}1/x=o(\log n)$, the problem's second displayed
  assertion; the paper states this target as (1.9) on p. 3. The paper does
  not treat the first displayed assertion, the convergence of
  $\sum_{x\in A}1/(x\log x)$.
