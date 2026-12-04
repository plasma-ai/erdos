---
name: primes/pomerance_1979_prime_number_graph/theorem_p407
title: "Result (p. 407, unnumbered): f(π(x)+1, x) = 2π(√x)+1 for an unbounded set of x, so the Erdős–Straus conjecture (5.7) is false"
desc: |
  States Pomerance's application of the Corollary to Theorem 2.2: for n with
  p_n^2 > p_{n-i}p_{n+i} for all 0 < i < n, Erdős's f(π(x)+1, x) equals
  2π(√x)+1 at x = p_n^2 - 1, so equality holds in the Erdős–Straus bound for
  an unbounded set of x.
created: 2026-11-26T01:02:13Z
updated: 2026-11-26T02:28:38Z
---

***

**Source.** The unnumbered result on p. 407 of C. Pomerance, *The prime
number graph*, Math. Comp. 33 (1979), no. 145, 399--408, DOI
10.1090/S0025-5718-1979-0514836-7, as identified on the
[[primes/pomerance_1979_prime_number_graph/_index|source card]]. Pages are
those of the journal print.

**Read depth.** Claims checked: the definition of $f(k,x)$, displays (5.6)
and (5.7) and the argument on p. 407 were read clause by clause on the page
image of the print, with the statement of (1.1) (p. 399), the Corollary to
Theorem 2.2 (p. 400) and the reference [3] (p. 408). The deduction on p. 407
was checked step by step against its two inputs below. The proof of the
Corollary was read but not checked, as the source card records. Nothing here
is independently reviewed.

## Statement

**Setting** (p. 407). Following Erdős [3], $f(k,x)$ is the least integer $r$
such that whenever $1<a_1<\cdots<a_k\le x$ are integers, some $r+1$ of the
$a$'s are composed of at most $r$ different primes; it exists when
$k\ge\pi(x)+1$. In [3] Erdős gives proofs, due to him and Straus, of

$$
f(\pi(x)+1,x)\le2\pi(\sqrt x)+1 \tag{5.6}
$$

for all $x$ and of $f(\pi(x)+1,x)\sim2\pi(\sqrt x)$, and they conjectured

$$
2\pi(\sqrt x)-f(\pi(x)+1,x)\to\infty. \tag{5.7}
$$

**Result** (p. 407). Let $n$ satisfy (1.1), that is
$p_n^2>p_{n-i}p_{n+i}$ for every integer $0<i<n$, and let $x=p_n^2-1$. Then

$$
f(\pi(x)+1,x)\ge2n-1=2\pi(\sqrt x)+1,
$$

so equality holds in (5.6) at this $x$. Since infinitely many $n$ satisfy
(1.1), equality holds in (5.6) for an unbounded set of $x$, and (5.7) is
false. The lower bound the proof cites holds, as Pomerance states it, at
every such $n\ge3$ (see Dependencies). In the paper's words, it
shows "that (5.7) is false by showing that equality can hold in (5.6) for
arbitrarily large values of $x$". On the same page Pomerance conjectures that
the expression in (5.7) is unbounded, and says that he cannot show this.

## Proof pointer

P. 407, one paragraph. By [3], $f(\pi(x)+1,x)\ge t+1$, where $t$ is the
largest integer such that every product $p_ip_j$ with $i+j=t+2$ and $i\ne j$
is at most $x$. At $x=p_n^2-1$ the products with $i+j=2n$ and $i\ne j$ are
the $p_{n-i}p_{n+i}$ with $0<i<n$, each less than $p_n^2$ by (1.1) and so at
most $x$; hence $t\ge2n-2$ and $f(\pi(x)+1,x)\ge2n-1$. Since
$p_{n-1}^2<x<p_n^2$, $\pi(\sqrt x)=n-1$, and $2n-1=2\pi(\sqrt x)+1$.

## Dependencies

- The Corollary to Theorem 2.2 (p. 400) of this paper: infinitely many $n$
  satisfy (1.1). It applies Theorem 2.2 to $a_n=\log p_n$, which is $o(n)$,
  and exponentiates.
- The lower bound of P. Erdős, *Some applications of graph theory to number
  theory* (1970), the paper's [3]
  ([[integer_sequences/erdos_1970_applications_graph_theory_number_theory/_index|source card]]):
  display (17), p. 140, $f(\pi(x)+1,x)\ge t+1$, outlined there for the $t$
  primes up to $(2-\epsilon)x^{1/2}$ and all large $x$. Erdős's set has
  $\pi(x)+1$ members: the $t$ products of the set $A_t$ of display (16)
  (p. 139), which joins $p_1,\ldots,p_t$ in a cycle, each prime in exactly
  two products; the two numbers $2p_{t+1}$ and $3p_{t+1}$; and the primes
  $p_j\le x$ with $j\ge t+2$. That no set of fewer than $t+1$ primes composes
  more of these members than it has primes is a step that [3] calls clear.
  The products that (16) prints are $p_ip_j$ with $i<j$ and
  $t\le i+j\le t+2$; (16) leaves the closing of the cycle to the reader ("we
  close up the cycle"), and the closed cycles of its examples $t=8,9$ keep
  $i+j\le t+2$. Pomerance quotes the bound from [3] without a display number
  and with his own $t$, the largest such that every $p_ip_j$ with $i+j=t+2$
  and $i\ne j$ is at most $x$. A product $p_ip_j$ with $i<j$ and
  $i+j\le t+2$ is at most $p_ip_{t+2-i}$, where $i\ne t+2-i$, so his
  condition bounds it by $x$, and it bounds $2p_{t+1}=p_1p_{t+1}$; it does
  not bound $3p_{t+1}=p_2p_{t+1}$, whose indices sum to $t+3$.

  With the prime $p_{t+1}$ in place of $3p_{t+1}$, the same argument gives
  $f(\pi(x)+1,x)\ge t+1$ under Pomerance's condition as he states it, for
  every $t\ge3$. Take the cycle $p_1,p_t,p_2,p_{t-1},p_3,\ldots$, closed back
  to $p_1$, whose products have $i+j\le t+2$. The set is then the primes
  $p_j\le x$ with $j\ge t+2$, the $t$ products of the cycle, and the two
  numbers $p_{t+1}$ and $2p_{t+1}$: again $\pi(x)+1$ members, all at most
  $x$. Each prime $p_j$ with $j\ge t+2$ composes only itself; $p_{t+1}$ adds
  at most two members, itself and $2p_{t+1}$, the second only together with
  $p_1$; and a nonempty proper subset of $p_1,\ldots,p_t$ composes fewer
  products of the cycle than it has primes, since a nonempty proper subset of
  a cycle's vertices spans fewer edges than it has vertices. So a set of primes
  composes more members than it has primes only if it contains all of
  $p_1,\ldots,p_{t+1}$, which compose $t+2$ members, and no set of at most
  $t$ primes does. Neither paper prints this cycle, the replacement of
  $3p_{t+1}$ by $p_{t+1}$ or this last step; all three are this corpus's.
  Display (20) of [3] (p. 141) prints $f(\pi(x)+1,x)=t$ with $t$ the largest
  integer for which the members of $A_t$ are at most $x$; Pomerance's $t+1$
  agrees with (17) and with the example $f(26,100)=9$ on p. 140, where
  $t=8$.

## Bears on

- [[../wiki/problems/integer_sequences/E0983/_index|Problem 983]]: the
  answer no to the first question. The problem's sets may contain $1$ and its
  $f$ asks for a set of $r$ primes; the claim page
  [[../wiki/problems/integer_sequences/E0983/claims/1979_01_01_pomerance|Pomerance's disproof]]
  reads the result against that Statement.
