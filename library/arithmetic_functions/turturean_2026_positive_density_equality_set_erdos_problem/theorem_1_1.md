---
name: arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_1
title: "Theorem 1.1 (p. 2): m_n = p_n for at least cx integers n up to x"
desc: |
  Turturean's theorem that there is a constant c > 0 such that, for all
  sufficiently large x, at least cx integers n up to x have the least prime
  congruent to one modulo n equal to the least m with n dividing phi(m).
created: 2026-10-08T17:37:10Z
updated: 2026-12-22T05:47:29Z
---

***

**Source.** Theorem 1.1, p. 2, proof in Sections 4--9 (pp. 10--57) with
Appendices A--C, of D. Turturean, *A positive-density equality set in Erdős
Problem 456, and a Dickson-conditional family of uniqueness primes*,
manuscript dated May 2026, 71 pp., the edition named on the
[[arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/_index|source card]].

## Statement

Notation (p. 1). For $n\ge1$, $p_n$ is the least prime $p\equiv1\pmod n$ and
$m_n$ is the least $m\ge1$ with $n\mid\varphi(m)$. Since
$n\mid p_n-1=\varphi(p_n)$, always $m_n\le p_n$.

**Theorem 1.1** (p. 2). There is a constant $c>0$ such that, for all
sufficiently large $x$,

$$
\#\{n\le x:m_n=p_n\}\ge cx.
$$

So the set of $n$ with $m_n=p_n$ has positive lower density. The theorem is
unconditional: the paper states (p. 5) that no prime-tuple conjecture is
used in its proof.

## Proof pointer

The integers produced are base integers $n=sP$ of clean base pairs (see
[[arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_4_2|Lemma 4.2]]):
triples $(b,s,P)$ with $1\le b\le H=\lfloor\kappa\log x\rfloor$,
$x/2<sP\le x$, $P$ and $p=bsP+1$ prime and $P^2>p$, having no peeled
competitor; for these Proposition 4.4 (p. 13) gives $m_n=p_n$. The proof
(pp. 56--57) assembles four inputs in a fixed parameter order: Proposition
6.2 (p. 41), from a dyadic form of Goldfeld's large-prime-factor argument in
arithmetic progressions (Proposition A.1, p. 60), supplies $\gg\kappa x$ base
pairs; Proposition 7.2, using the weighted tightness of the cofactor sum
$I(s)$ (Proposition 4.8, p. 14, proved in Section 5), removes the cofactors
with $I(s)>M$; Proposition 8.11, an upper-bound sieve for three linear forms
with a coefficient summation (Lemma 8.7), bounds the pairs with a peeled
competitor by $O(M\kappa^2x)$, a small fraction of the supply once $\kappa$
is chosen small in terms of $M$; and a second
moment bound for $R(n)=\#\{b\le H:bn+1\text{ prime}\}$ (Lemma 9.3, p. 55)
turns the $\gg\kappa x$ clean pairs into $\gg x$ distinct $n$ in
$(x/2,x]$ (Proposition 9.4, p. 55).

## Dependencies

[[arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_4_2|Lemma 4.2]]
and Proposition 4.4 of the same paper, with the analytic inputs named above.

## Read depth

Proof verified with the following correction in the
[[../wiki/problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/report|independent review]],
confirmed by the
[[../wiki/problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/grade|separate grade]]
of 22 December 2026 UTC. The review covers the mathematical argument
through §11 and Appendices A–C. It relies on Theorem 2 of Fan and
Pomerance, [arXiv:2401.10427v5](https://arxiv.org/abs/2401.10427v5),
p. 5, and the maximal Bombieri–Vinogradov theorem on p. 3 of
[Vaughan's November 2005 notes](https://personal.science.psu.edu/rcv4/Bombieri.pdf)
at statement depth. The review derives the weighted tail estimate and
the uniform sieve bounds, including the squarefree error terms and the
local factors at primes dividing leading coefficients.

## Correction to (5.37)

The bound on p. 31 is false as printed. For $X<e\le2X$ the sum in
(5.31) runs up to $(\log e)^\delta$. The upper limit $(\log X)^\delta$
in (5.37) misses terms, including $k=4$ at $X=256$, $e=307$, $K=3$,
$\delta=4/5$. The review shows the same defect on arbitrarily large
dyadic intervals and proves the following replacement.

Take $\log 2<\alpha<1$ and $(\log 2)/\alpha<\delta<1$ as in (5.33).
Fix $1<A_1<2$ close enough to one for (5.35) to hold. Put
$L=\log\log X$, $U_X=(\log(2X))^\delta$. Use Lemma 5.11 with
any fixed $\delta'\in(\delta,1)$, so its range contains $k\le U_X$
eventually. Together with the normal-set estimate of Lemma 5.9,
including a last interval ending at $S<2X$, this bounds the interval's
contribution to the weighted mean in (5.41) by

$$
\ll \frac{L^{O(1)}}{(\log X)^3}
\left(\sum_{K<k\le U_X} k^{-\alpha}h(k)\right)
\sum_{\substack{r,j\ge0\\r+j\le A_1L+O(1)}}
\frac{(L+C)^{r+j}}{r!\,j!}.
$$

Here $h$ is the weight of Lemma 5.10. Its mean bound gives
$O(U_X^{1-\alpha})$ for the first sum. For the second, put
$v=A_1/2<1$ and majorize the cutoff by $v^{r+j-A_1L-O(1)}$.
Summing the exponential series gives $O((\log X)^{2-c(A_1)})$,
where $c(a)=2-a+a\log(a/2)$. By (5.35),
$c(A_1)>\delta(1-\alpha)$. This yields (5.40), with a bound
$O((\log X)^{-1-\epsilon})$ for some fixed $\epsilon>0$ uniformly
in $K$ and $S$. Only intervals with $2X>\exp(K^{1/\delta})$ can
contribute. Their sum tends to zero as $K\to\infty$, proving (5.41).
The review applies Markov's inequality on the normal set after
controlling its complement.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0456/_index|Problem 456]]: on the
  set the theorem supplies, $m_n=p_n$ and $p_n/m_n=1$, so neither
  $m_n<p_n$ nor $p_n/m_n\to\infty$ holds for almost all $n$; the paper draws
  this as
  [[arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/corollary_1_2|Corollary 1.2]],
  a negative answer to the first two questions. The theorem says nothing
  about the third question.
