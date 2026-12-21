---
name: number_theory/liu_2026_number_theory_notes/erdos_145_theorem_1
title: Theorem 1 of JSP-000146 on joint moments of squarefree gaps
desc: |
  Peilin Liu claims locally uniform convergence of the joint complex moments
  of consecutive squarefree gaps on intervals of any fixed power length.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Write $1=s_1<s_2<\cdots$ for the squarefree integers and
$g_j=s_{j+1}-s_j$. Fix an integer $r\ge1$ and a real $0<\theta\le1$.
Theorem 1 claims that, uniformly for real intervals
$I=(u,u+Y]\subseteq[0,X]$ with $Y\ge X^\theta$,

$$
\frac1Y\sum_{s_j\in I}\prod_{i=1}^r g_{j+i-1}^{z_i}
\longrightarrow F_r(z)
=\sum_{d\in\mathbb N_{>0}^r}\rho(d)\prod_{i=1}^r d_i^{z_i}
\qquad (X\to\infty).
$$

Only the starting point $s_j$ must lie in $I$. Powers use the real logarithm
of the positive base. The series is claimed to define an entire function,
and convergence holds locally uniformly in $z\in\mathbb C^r$, including
after any fixed mixed differentiation.

For a tuple $d$, let $A$ consist of zero and its successive partial sums,
and let $B$ be all the other integers between zero and $\sum_i d_i$.
With $\nu_p(S)$ the number of residue classes of $S$ modulo $p^2$, the
coefficient in Section 3 is

$$
\rho(d)=\sum_{E\subseteq B}(-1)^{|E|}
\prod_{p\ \mathrm{prime}}\left(1-\frac{\nu_p(A\cup E)}{p^2}\right).
$$

**Source.** Peilin Liu,
[*Joint moments of squarefree gaps in short intervals*](https://github.com/peilinliu66-dev/number-theory-notes/blob/061b9de394ecaa1720b819c1e736705a63142a00/JSP-000146.md),
version 1, dated 13 December 2026 (12 December UTC), Section 1, Theorem 1,
and Section 3.
The [[number_theory/liu_2026_number_theory_notes/_index|collection]] has no
license file at its root in the version examined on 2026-12-20.

**Read status.** Claims checked against the full note on 2026-12-20.
The proof was read for its argument, without verifying it or its inputs.

## Proof pointer

Section 2 applies Theorem B of OpenAI's unrefereed
[*The abc conjecture*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L166-L197)
to $V\prod_{j=0}^{L-1}(U+jV)$ at $(m:1)$ with $\eta=1/2$. For
$M=m(m+1)\cdots(m+L-1)$ this gives the asserted bound
$M/\operatorname{rad}(M)\ll_L m^{3/2}$. This limits the number of entries
in a fixed block divisible by large prime squares. Section 3 uses it to
control the error in a periodic sieve. Section 4 counts tuples of prime
square divisors in a long gap, bounding the frequency of a maximum gap
above $H$ by $O_{\theta,k,r}(H^{-k})$ for each integer $k\ge1$.
Section 5 sums over dyadic ranges and uses Cauchy's integral formula.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] follows
  in
  [[number_theory/liu_2026_number_theory_notes/erdos_145_corollary_2|Corollary 2]]
  by taking $r=1$ and $I=(0,X]$.
- For [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]] (i),
  the case $r=1$, $z_1=0$ gives a positive density in intervals of any
  fixed power length. Liu also gives a
  [[number_theory/liu_2026_number_theory_notes/erdos_208_part_i|direct argument]].
