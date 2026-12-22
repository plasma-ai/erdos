---
name: divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_4_1
title: "Theorem 4.1: a weighted Behrend bound for primitive sets"
desc: |
  Koukoulopoulos, Lamzouri and Lichtman's weighted refinement of Behrend's
  theorem, bounding the sum of f(a)/a over a primitive set in a range
  [z/y, z] for a multiplicative f with 0 <= f <= tau_k.
created: 2026-10-08T17:41:31Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.** Dimitris Koukoulopoulos, Youness Lamzouri, Jared Duker Lichtman,
*Erdős's integer dilation approximation problem and GCD graphs*,
arXiv:2502.09539v1 (13 February 2025), Theorem 4.1, p. 22, with its proof on
pp. 22--23. Labels and pages are those of this arXiv version, identified on the
[[divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/_index|source card]].

**Read depth.** Proof verified for Theorem 4.1 and Corollary 4.2.
Part B of the
[[../wiki/problems/divisors/E0143/claims/evidence/verify/whole_claim/report|review]]
supplies the needed estimates, including the error term on p. 23.
The [[../wiki/problems/divisors/E0143/claims/evidence/verify/whole_claim/grade|grade]]
checks the deductions and their use for actual reduced tuples in §8.

## Statement

**Theorem 4.1** (p. 22). For a primitive set $\mathcal A$ of positive
integers and a multiplicative weight $0\le f\le\tau_k$, put
$L=\sum_{p\le y}f(p)/p$. Uniformly for $z\ge y\ge2$ and fixed $k$,

$$
\sum_{a\in\mathcal A\cap[z/y,z]}\frac{f(a)}{a}
\ll_k\frac{\log y}{\sqrt{L+1}}\exp\left(\sum_{p\le z}\frac{f(p)-1}{p}\right).
$$

Here a set $\mathcal A\subset\mathbb N$ is primitive when $a\nmid b$ for all
distinct $a,b\in\mathcal A$ (Definition 1.1, p. 2), $\tau_k$ is the $k$-th
divisor function, $p$ runs over primes, and the implied constant depends only
on $k$.

**Corollary 4.2.** For fixed $C\ge1$, $z\ge y\ge3$, integer
$1\le Q\le y^C$ and $1\le f\le\tau_k$, restrict the left side to
$(a,Q)=1$. One can replace $1/\sqrt{L+1}$ in the bound by
$(\varphi(Q)/Q)/\sqrt{\log\log y}$ with a constant depending on $k,C$.

The paper calls Theorem 4.1 a generalization of a result of Behrend
(p. 22). With $f\equiv1$ (allowed with $k=1$) the exponential factor is $1$ and
$L=\sum_{p\le y}1/p$, so the bound has the shape of the
Ahlswede--Khachatrian--Sárközy estimate (1.7) quoted on p. 3.

## Proof

On pp. 22–23 multiply each eligible $a$ by squarefree $m\le y$ and
sum $f(a)f(m)/(am)$. The inner sum in $m$ gives a factor $\gg_k e^L$.
Conversely, for fixed $n=am$ the squarefree complements form an
antichain. Counting maximal chains by permutations bounds its size by
the central binomial coefficient, including dimension zero. The two
multiplicative majorants used to sum over $n$ are bounded by
$\tau_{2k^2}$. For $y\le\sqrt z$ partial summation on $[z/y,zy]$
gives a factor $\log y/\log z$ in the harmonic estimate. For larger
$y$ the unrestricted harmonic bound suffices.

The last equality for the exponent on p. 23 needs the bounded error

$$
L=\log\log y+\sum_{p\le y}\frac{f(p)-1}{p}+O(1).
$$

Exponentiation costs only a constant. For Corollary 4.2 apply the
theorem to $f(a)\mathbf1_{(a,Q)=1}$. Missing primes above $y$ have
bounded reciprocal mass since $Q\le y^C$. Thus the exponential saves
a factor $\ll_{k,C}\varphi(Q)/Q$. For large $y$ the remaining prime
sum still has order $\log\log y$, since
$\sum_{p\mid Q}1/p\le\log\log\log y+O_C(1)$.

## Dependencies

The review derives the needed Mertens estimates, the antichain
bound and Lemma 3.2 (p. 16), including the harmonic lower bound
for squarefree support. For that lemma the readers checked the
statements of Theorem 14.2 and Exercise 14.5(a)–(b) in the author's
preliminary edition of Koukoulopoulos [20]. They did not read
Sperner [24] or the source for (1.7). Taking $f=1$, $z=qx$ and $y=x$
gives the instance on $[q,qx]$ needed in §2 independently of Theorem 1.

## Bears on

- [[../wiki/problems/divisors/E0143/_index|Problem 143]]: the paper uses
  Theorem 4.1, through Corollary 4.2 (p. 23), in Section 8 (p. 39), the proof
  of Proposition 6.2, to which Proposition 2.15 is reduced; Proposition 2.15
  is a step in the paper's proof of
  [[divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1|Theorem 1]].
  On its own Theorem 4.1 concerns primitive sets of integers and says nothing
  about the problem's real sets.
