---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i
title: "Theorem I: f(n) = n - O(n^(1 - c_1) log n), so f(n)/n tends to 1"
desc: |
  States that the least spread f(n) of Problem 393 satisfies f(n) = n -
  O(n^(1 - c_1) log n) with c_1 = 0.13067/1.464, so that f(n)/n tends to 1,
  and that f(n) is at least 0.98 n for n at least 10^100; deduced from a
  three-term height bound and a count of the powers of 2 in n!.
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

***

## Statement

Here $f(n)$ is, for $n\ge2$, the least $m\ge1$ such that $n!$ is a product of
distinct positive integers whose least and greatest differ by $m$ (p. 3, where
the paper writes integers and $n\ge1$), the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]. The
factorization $n!=2\cdot3\cdots n$ gives $f(n)\le n-2$ for $n\ge3$.

**Theorem H** (p. 3) is linear growth: $\liminf f(n)/n\ge c_0$, where
$c_0=0.13067/1.464$, a number just above $0.0892$. Its explicit clause is
$f(n)>n/100$ for every $n\ge10^{13}$.

**Theorem I** (p. 3) is the asymptotic. With $c_1=c_0$, the gap satisfies
$n-f(n)=O(n^{1-c_1}\log n)$, so $f(n)/n\to1$. Its explicit clause is
$f(n)\ge0.98\,n$ for every $n\ge10^{100}$.

**Proposition 8.3** (p. 13) is the count of powers of $2$ behind Theorem I.
For comparison, take integer endpoints $1\le a\le b$. If a set of integers in
$[a,b]$ has product $n!$, the stated bound is $b-a\ge n-s_2(n)-\log_2 b$,
where $s_2(n)$ counts binary ones. The Lean target `two_adic_window` gives
$b-a\ge n-s_2(n)-\lfloor\log_2 b\rfloor-2$.

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Theorems H and I, p. 3; proof of Theorem H,
pp. 11--12; Proposition 8.3, p. 13; proof of Theorem I, pp. 13--14. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statements of Theorems H and I and of
Proposition 8.3 were read clause by clause on the print. The card records how
far the proofs were read and why the results are recorded as stated, not as
verified here.

## Proof pointer

*Theorem H* (pp. 11--12). Let $n!$ be the product of a set $S$ of $t\ge2$
integers in $[a,a+K]$ with $K\le cn$. The paper pairs consecutive elements of
$S$, divides each pair by its greatest common divisor, and applies
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|Proposition 8.1]]
to each pair in both orientations. A prime $p\ge5$ of multiplicity $k$ in a
pair gains $0.464k$ and loses $1.464$ if $k=1$ and $0.928$ if $k\ge2$, against
an allowance of $\tfrac13$ per unit; the paper writes the resulting gain per
unit as $0.13067$. A prime above $K$ divides at most one element of $S$; a
prime $p\le K$ lies in at most $K/p+2$ pairs. The paper prints the sum over
the pairs as

$$0.13067\,(n\log n-n)\le3.25\,n+1.464\,K\log K+11.2\,K+16$$

(p. 12), and says that it fails for $K=cn$ with $c<c_0$ and $n$ large, and for
$c=1/100$ once $n\ge e^{29.5}$.

*Proposition 8.3* (p. 13). The interval $[a,b]$ has at most $(b-a)/2^k+1$
multiples of $2^k$, and none once $2^k>b$; summing over $k$ bounds
$v_2(n!)=n-s_2(n)$ by $(b-a)+\log_2b$.

*Theorem I* (pp. 13--14). Fix $\Lambda\ge2\log n$ and a set $S\subseteq[a,b]$
of at least two integers with product $n!$ and $b-a\le n-2$. If
$\log b\le\Lambda$, Proposition 8.3 gives $b-a\ge n-s_2(n)-\Lambda/\log2$. If
$\log b>\Lambda$, then $a\ge b/2$, so $S$ has at most
$\log n!/(\Lambda-\log2)$ elements and at most $P\le\log n!/(2\Lambda-2)+1$
pairs. The argument of Theorem H, with a prime $p\le K$ now charged in at most
$\min(P,K/p+2)$ pairs, gives an inequality that the paper says fails once
$\log P<c_1\log n-11.12$ (p. 14). It chooses
$\Lambda=e^{11.2}n^{1-c_1}\log n$, which excludes these high windows for large
$n$, and the low windows give the theorem.

*Reading notes.* The printed derivation does not deliver four of its explicit
numbers as stated. The notes concern the derivation; the reading found no
counterexample to Theorem H or Theorem I, and it does not show that a repaired
argument fails.

- The gain $0.13067$. The proof of Theorem H equates it with
  $0.464-\tfrac13$, which is $49/375=0.130666\ldots$ and so slightly smaller.
  The constant multiplies the smaller side of the displayed inequality, so
  the rounding is not in the safe direction. With $49/375$ the ratio is
  $49/549=0.089253\ldots$: above the $0.0892$ that the paper quotes, and below
  the printed $c_0=c_1=0.089255\ldots$. The exponent $c_1$ of Theorem I is
  therefore not delivered by this derivation.
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|Theorem J(b)]]
  of the same paper states the stronger $n-f(n)=O(\log n)$.
- The crossover $e^{29.5}$. Taking the display as printed, with $K=n/100$ its
  two sides cross near $\log n=29.52$, not at $29.5$. That is still below
  $\log10^{13}=29.93$.
- The odd case of Theorem H. When $t$ is odd the pairing puts the element
  $s_{t-1}$ in two pairs. The proof allows for this at the primes above $K$,
  but its bound for the powers of $2$ and $3$,
  $\sum_i\ell_i\le v_2(n!)\log2+v_3(n!)\log3\le1.2431\,n$, counts each element
  once, so the printed sum needs a justification for odd $t$. A crude repair
  allows the whole budget of the primes $2$ and $3$ a second time: the term
  $3.25\,n$ becomes at most $3.83\,n$, and the display then gives $f(n)>n/100$
  only from about $\log n=34.5$, that is $n$ near $10^{15}$. A different
  pairing may recover $10^{13}$.
- The bound $0.98\,n$ of Theorem I. The proof says that evaluating the
  constants gives it. With the $\Lambda$ it names, $\Lambda/\log2$ is about
  $0.0288\,n$ at $n=10^{100}$, so the low-window bound
  $n-s_2(n)-\Lambda/\log2$ is about $0.971\,n$ there. The shortfall is for
  that choice of $\Lambda$; a smaller admissible one may give $0.98\,n$, and
  the paper names none.

*In Lean.* The target `f393_div_tendsto_one` of the tree's `Challenge.lean`
states the limit $f(n)/n\to1$, for `f393` defined as the least $K$ for which
some interval $[a,a+K]$ with $a\ge1$ contains at least two distinct natural
numbers with product $n!$, and as $0$ at $n=0,1$, where there is none;
`two_adic_window` states Proposition 8.3 in the
weaker form $b-a\ge n-s_2(n)-\lfloor\log_2b\rfloor-2$. The paper's Appendix A
(p. 22) lists Theorem H and the error term of Theorem I as proved on paper
only. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the Lean tree. In the Linux replay of 2026-12-21 both targets passed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|receipt]]).
A graded statement review of 20 December found the limit target faithful,
and found `two_adic_window` weaker than the stated bound of Proposition 8.3
by two units on integer windows, the form given above
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]).
On that difference and the one in Theorem J(b), its verdict on the Problem
393 targets as a whole is refuted-as-stated.
Its grade required the wording of Proposition 8.3 above, with integer endpoints
and the stated bound beside the Lean target's; in that place the page differs
from the text that review read, and the second review read the page as it
stands.
A second graded review, to which those two targets were put in their weaker
forms, found all ten faithful, with the verdict refutation-failed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]).

## Dependencies

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|Proposition 8.1]]
of the paper with what it depends on. The bound
$\theta(x)\le(1+2\cdot10^{-8})x$ of Broadbent, Kadiri, Lumley, Ng and Wilk and
the bounds of Rosser and Schoenfeld for $\sum_{p\le x}(\log p)/p$, as the
paper cites them.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: the
  theorem states the first-order behavior of $f$, namely $f(n)\sim n$.
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|Theorem J]]
  sharpens the error term to $O(\log n)$.
