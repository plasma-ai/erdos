---
name: analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure/theorem_3
title: "Theorem 3 (p. 9): Kolountzakis's criterion, arbitrarily long subsets with relative gaps e^{-o(n)}"
desc: |
  Kolountzakis's criterion of 1997: an infinite set of reals containing, for
  arbitrarily large n, points a_1 > ... > a_n > 0 with -log(delta_n) = o(n),
  delta_n the smallest gap a_i - a_{i+1} divided by a_1, is not universal in
  measure.
created: 2026-12-05T23:48:24Z
updated: 2026-12-05T23:48:24Z
---

***

**Source.** Theorem 3, p. 9, of Mihail N. Kolountzakis, *Infinite patterns
that can be avoided by measure*, Bull. London Math. Soc. 29 (1997), no. 4,
415--424, proved in §3.2 (pp. 9--11); the copy read, the author's, and its
pages are named on the
[[analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure/_index|source card]].

## Statement

Definition (§0.1, p. 1). A set $A\subseteq\mathbb R$ is universal (in measure)
when every measurable $E\subseteq\mathbb R$ of positive Lebesgue measure
contains an affine copy $x+tA=\{x+ta:a\in A\}$ of $A$. The display there
writes only $x,t\in\mathbb R$; the copies meant are those with $t\ne0$, since
$t=0$ would make every set universal.

**Theorem 3** (p. 9, quoted). "Let $A\subseteq\mathbf R$ be an infinite set
which contains, for arbitrarily large $n$, a subset $\{a_1,\ldots,a_n\}$ with
$a_1>\cdots>a_n>0$ and $-\log\delta_n=o(n)$, (14) where
$\delta_n=\min_{i=1,\ldots,n-1}\frac{a_i-a_{i+1}}{a_1}$. Then $A$ is not
universal."

In words: the subset may change with $n$, and it is needed only along some
sequence of $n$ tending to infinity, with $-\log\delta_n/n\to0$ along it, that
is, with smallest gap $e^{-o(n)}a_1$. The conclusion is that some measurable
set of positive measure contains no affine copy of $A$. The survey of Jung,
Lai and Mooroogen restates the theorem as its
[[analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_5|Theorem 1.5]]
with such points required "for each $n\in\mathbb N$"; a set meeting that
hypothesis meets this one, so the survey's form is a special case. The
author's paper of 2023 restates it as its Theorem 1.1, for arbitrarily large
$n$, with the denominator $a_1-a_n$ in place of $a_1$, which its footnote 2
calls an equivalent formulation
([[analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/_index|card]]).

**Read status.** Claims checked: the statement, with its quantifier "for
arbitrarily large $n$" and its definition of $\delta_n$, and the definition of
a universal set (p. 1), were read clause by clause on the page images of the
held copy, the author's copy dated June 1996, and the quotation above was
checked against p. 9 of it. The journal's print was not read. The proof
(§3.2, pp. 9--11) was read through, not checked step by step. Nothing here is
independently reviewed.

## Proof pointer

§3.2, pp. 9--11, probabilistic, for one range $[\alpha,\beta]$ of scales $t$
at a time. For a given $n$, divide $[0,1]$ into
$k=\lceil10/(\alpha a_1\delta_n)\rceil$ equal intervals and keep each
independently with probability $p=p(n)$. At every scale in the range the
points $x+ta_j$ fall in different intervals, so a copy survives with
probability $p^n$, and whether some scale works for a given $x$ is decided on
a finite set of at most $C\beta a_1nk$ scales. The expected measure of the
bad $x$ is then at most $C(\beta/\alpha)\delta_n^{-1}np^n$, and some choice
of $p\to1$, which makes the expected measure of the set tend to $1$, makes
this bound tend to $0$ exactly when $-\log\delta_n=o(n)$ (display (18),
p. 11). Intersecting such sets and removing a small open cover of the bad
$x$, as in §2.2, gives the avoiding set. §3.3 (p. 11) derives Falconer's
theorem for decreasing sequences with $x_{n+1}/x_n\to1$, and §3.4 (p. 12)
the sets $B+B$, $B=\{2^{-n^\alpha}\}$, $0<\alpha<2$.

## Dependencies

None outside the paper; the proof uses the open-cover step of §2.2 (p. 6).

## Bears on

- [[../wiki/problems/analysis/E0120/_index|Problem 120]]: answers the
  question yes for every infinite set meeting the hypothesis, and for every
  set with an affine image that meets it. Some sets whose terms, listed in
  decreasing order, have $\liminf a_{n+1}/a_n=0$ meet it, as the worked
  example on the problem page shows. It does not reach $2^{-2^n}$ or $1/n!$,
  for which every $n$ points have smallest gap far below $e^{-o(n)}$ times
  their spread, as the problem page counts.
