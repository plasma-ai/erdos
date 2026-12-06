---
name: additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/corollary_1_2
title: "Corollary 1.2 (p. 1): a Sidon set in [1,N] with k >= 483 elements has k <= N^{1/2} + 0.94304 N^{1/4} + 0.44466"
desc: |
  A Sidon set in [1,N] with k >= 483 elements has diameter at least
  k^2 - 1.88607 k^{3/2} and k <= N^{1/2} + 0.94304 N^{1/4} + 0.44466, as the
  paper states.
created: 2026-12-05T23:10:14Z
updated: 2026-12-05T23:10:14Z
---

***

## Statement

A Sidon set is a set $A$ of integers in which $a+b=c+d$ with
$a,b,c,d\in A$ forces $\{a,b\}=\{c,d\}$. Write $\mathrm{diam}(A)$ for the
largest element of a finite set $A$ minus its smallest, and $[1,N]$ for the
set of integers from $1$ to $N$.

**Corollary 1.2** (p. 1). If $A\subseteq[1,N]$ is a Sidon set with $k\ge483$
elements, then

$$
\mathrm{diam}(A)\ \ge\ k^2-1.88607\,k^{3/2}
\qquad\text{and}\qquad
k\ \le\ N^{1/2}+0.94304\,N^{1/4}+0.44466.
$$

The constants are the paper's. With $h(N)$ the largest size of a Sidon set in
$[1,N]$, the second inequality reads $h(N)\le\sqrt N+0.94304\,N^{1/4}+0.44466$
for every $N$ with $h(N)\ge483$. The corollary is the case $\gamma=1$ of
Corollary 1.4 (p. 3), which states for $\gamma$-Golomb rulers with
$k\ge\max\{483,\gamma+1\}$ elements the diameter bound divided by $\gamma$
and the size bound with $\gamma N$ in place of $N$. For Sidon sets of every
size, Corollary 1.1 (p. 1) states the weaker
$|A|\le N^{1/2}+0.945\,N^{1/4}+0.447$.

**Source.** Daniel Carter, Kevin O'Bryant and Terence Tao, arXiv:2610.36207v1,
as identified on the
[[additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/_index|source card]];
statement p. 1; proof p. 7, from Theorem 2.3 (p. 6, proved in Section 3,
pp. 10--13) and Lemma 2.2 (p. 6).

**Read status.** Claims checked: the corollary, Theorem 2.3 and Lemma 2.2
were read clause by clause in v1, and the proof on p. 7 and the proof of
Theorem 2.3 in Section 3 were read through, not step by step. The algebraic
check behind the constant $0.44466$ was not redone, the witness of the
WT-triple was not checked, the Lean formalization recorded on the source card
was not built or replayed, and nothing here is independently reviewed.

## Proof pointer

The proof (p. 7, under the heading "Proofs of Corollaries 1.2 and 1.4")
applies Theorem 2.3 with $\gamma=1$ and the WT-triple
$(\upsilon,\alpha,\beta)=(10,0.944814,0.941259)$ of Lemma 2.2. For this
triple Table 1 (p. 6) gives $4(1+\upsilon\sqrt{\beta/\alpha})^2\approx482.4$
and $2\sqrt{\alpha\beta}\approx1.88607$, so for $k\ge483$ the theorem's
display (1) applies:

$$
\mathrm{diam}(A)\ \ge\ k^2\Bigl(\frac{1}{1+(k-1)k^{-3/2}\sqrt{\alpha\beta}}-\frac{\sqrt{\alpha\beta}}{k^{1/2}}\Bigr)-1 .
$$

Since $(k-1)k^{-3/2}<k^{-1/2}$, the right side is at least
$k^2\bigl(1/(1+c/\sqrt k)-c/\sqrt k\bigr)-1$ with $c=\sqrt{\alpha\beta}$,
which equals $k^2-2ck^{3/2}+c^2k/(1+c/\sqrt k)-1$ and so is at least
$k^2-2ck^{3/2}$ once $c^2k\ge1+c/\sqrt k$, as for every $k\ge483$; this gives
the diameter bound. The paper writes this step for Corollary 1.1 (p. 7), its
display dropping the $-1$ on the right. For the size bound the paper notes
that $k\ge483$ makes $N\ge1+\mathrm{diam}(A)\ge2\cdot10^5$, then in (1), with
$\sqrt{\alpha\beta}$ rounded up to $0.94304$, replaces $\mathrm{diam}(A)$ by
$N-1$, $k-1$ by $k$ and $k$ by $N^{1/2}+0.94304\,N^{1/4}+0.44466$, and states
that the resulting inequality, rational in $N^{1/4}$, holds for no
$N\ge2\cdot10^5$; it does not print that check. The README of the Lean
formalization recorded on the
[[additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/_index|source card]]
says that this step does not establish the constant $0.44466$ for
$483\le k\le9349$, without saying that the corollary fails for any Sidon set,
and gives $(k,N)=(483,213700)$ as a pair that satisfies (1) with the exact
triple of Claim 6 while $N^{1/2}+0.94304\,N^{1/4}+0.44466<483$.

Theorem 2.3 is proved in Section 3 (pp. 10--13). Lemma 2.8 (p. 9) rescales
the triple to $(\upsilon',\alpha',\beta')$ with
$\gamma\alpha'+\beta'/\gamma=2\sqrt{\alpha\beta}$; the bound of Theorem 2.6
(p. 8) and the hypothesis $k\ge4(1+\upsilon\sqrt{\beta/\alpha})^2$ make
$\sigma'=(\mathrm{diam}(A)+1)/k^{3/2}$ at least $2\upsilon'$, so that Lemma
2.7 (p. 9) gives a witness $(\sigma';w,t)$. The proof pairs the fattened
indicator $f$ of $A$, scaled by $k^{3/2}$, with the window $w$ and the table
$t$: the Cauchy--Schwarz inequality gives
$\mathbf E[\langle f\ast\tilde w,t\rangle]^2\le\mathbf E\|f\ast\tilde w\|_2^2\,\mathbf E\|t\|_2^2$,
and Claims 1 to 3 bound the three terms by $\gamma k^{3/2}+(k-\gamma)\beta'$,
by $(\mathrm{diam}(A)+1)k^{-3/2}+\alpha'$ and from below by $k$, the first
because each nonzero difference of $A$ has at most $\gamma$ representations.
Solving for $\mathrm{diam}(A)$ gives (1). The third triple of Lemma 2.2 is
witnessed by random step functions with six atoms (Appendix A.3, Claim 6,
pp. 30--34), found by the optimization of Section 6; the paper places their
exact values and the code that verifies them in the authors' repository.

## Dependencies

Theorem 2.3 (p. 6), proved in Section 3 with Lemmas 2.7 and 2.8 (p. 9) and
the Caicedo--Martos--Trujillo bound, Theorem 2.6 (p. 8); Lemma 2.2 (p. 6),
for the triple $(10,0.944814,0.941259)$, with its witness in Appendix A.3
(Claim 6); and the algebraic check of p. 7, which the paper does not print.

## Bears on

- [[../wiki/problems/additive_bases/E0030/_index|Problem 30]]: an explicit
  upper bound on $h(N)$ with coefficient $0.94304$ at the term $N^{1/4}$, for
  every $N$ with $h(N)\ge483$; it keeps the exponent $1/4$ and leaves the
  problem's $O_\epsilon(N^\epsilon)$ question open.
