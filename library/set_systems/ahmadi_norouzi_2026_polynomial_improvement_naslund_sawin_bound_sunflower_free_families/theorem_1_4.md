---
name: set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/theorem_1_4
title: "Theorem 1.4 (p. 2): a sunflower-free family of subsets of [n] has O(n^{1/6} (3/2^{2/3})^n) members"
desc: |
  Ahmadi and Norouzi's Theorem 1.4 states that a family of subsets of
  {1,...,n} with no three distinct members of pairwise equal intersections has
  O(n^{1/6} (3/2^{2/3})^n) members, where Naslund and Sawin's bound is of order
  n^{1/2} (3/2^{2/3})^n.
created: 2026-12-05T23:10:14Z
updated: 2026-12-05T23:10:14Z
---

***

## Statement

Definitions (pp. 1 and 4). For $k\ge3$, a family $\mathcal F$ of subsets of
$[n]=\{1,\ldots,n\}$ contains a $k$-sunflower when $k$ pairwise distinct
members of $\mathcal F$ have all their pairwise intersections equal, and it is
$k$-sunflower free when it contains none. The paper calls a family
sunflower-free when it is $3$-sunflower free: no three distinct
$A,B,C\in\mathcal F$ satisfy $A\cap B=A\cap C=B\cap C$ (Section 3, p. 4).

**Theorem 1.4** (p. 2). If $\mathcal F$ is a sunflower-free family of subsets
of $[n]$, then

$$
|\mathcal F|\le O\Bigl(n^{1/6}\Bigl(\frac{3}{2^{2/3}}\Bigr)^n\Bigr).
$$

That is, one constant $C$ bounds every such family by
$Cn^{1/6}(3/2^{2/3})^n$ for all large $n$; the paper names neither the
constant nor the range of $n$. Its Section 5.3 (p. 10) gives, for all
sufficiently large $n$, with $B_n=\binom{n}{\lfloor n/3\rfloor}$ and
$t=\lfloor\frac13\log_2n\rfloor$,

$$
|\mathcal F|\le\bigl(12\cdot4^t+2(n+3)2^{-t}\bigr)B_n=O\bigl(n^{2/3}B_n\bigr),
$$

and Stirling's formula in the form $B_n=\Theta(n^{-1/2}(3/2^{2/3})^n)$
(p. 11) turns this into the theorem. The paper presents Theorem 1.4 as a
polynomial improvement of its Theorem 1.3 (p. 2), its restatement of Naslund
and Sawin's bound as
$|\mathcal F|\le3n\sum_{k\le n/3}\binom nk=O(n^{1/2}(3/2^{2/3})^n)$; Naslund
and Sawin's own statement, with the factor $3(n+1)$, is their
[[set_systems/naslund_2017_upper_bounds_sunflower_free_sets/theorem_3|Theorem 3]].
The base $3/2^{2/3}$ is the same in both, so the bound
$\limsup_{n\to\infty}F_3(n)^{1/n}\le3/2^{2/3}$ on the largest size $F_3(n)$
of a sunflower-free family of subsets of $[n]$ is unchanged.

**Source.** Omran Ahmadi and Hassan Norouzi, arXiv:2606.30593v1, as
identified on the
[[set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/_index|source card]];
statement p. 2, proof in Sections 2, 4 and 5, pp. 2--11.

**Read status.** Claims checked: the definitions of Sections 1 and 3 and the
theorem were read clause by clause in v1, and the proofs of Lemma 2.5,
Proposition 4.1, Lemma 5.2, Theorem 5.3 and Section 5.3 were read through,
not step by step; nothing here is independently reviewed. The Lean
formalization of the theorem in the formal-papers collection, described on
the source card, was not built or replayed here.

## Proof pointer

*A slice-rank lemma for triangular tensors* (Section 2, pp. 2--4). For a
totally ordered finite set $A$, a $k$-tensor $T:A^k\to\mathbb F$ is
$i$-triangular when $T(x)=0$ at every off-diagonal $x$ with $x_i\le x_j$ for
all $j\ne i$ (Definition 2.3, p. 3). Lemma 2.5 (p. 3): for $k\ge2$, such a
tensor with nonzero diagonal entries has slice rank $|A|$. The proof orders
the $i$-th copy of $A$ in reverse, checks that every diagonal point is a
maximal point of the support of $T$, and applies Lemma 2.4, the paper's form
of Proposition 4 of Tao and Sawin's notes on slice rank.

*The tensor* (Section 4, pp. 5--6). Order the subsets of $[n]$ by size, with
an arbitrary order within each size, and put
$T(A,B,C)=P(A,B,C)\,\mathbf 1_{\{|B|=|C|\}}$, where
$P(A,B,C)=\prod_i(2-a_i-b_i-c_i)$ is Naslund and Sawin's function of the
characteristic vectors. Proposition 4.1 (p. 5): on a sunflower-free
$\mathcal F$, $T$ is $1$-triangular, with diagonal entries
$\prod_i(2-3a_i)\ne0$, so $|\mathcal F|\le\operatorname{sr}(T)$
(Corollary 4.2, p. 6). In place of Naslund and Sawin's split of the family
into $n+1$ layers of sets of equal size, one tensor covers the whole family.

*The count* (Section 5, pp. 6--11). Expand $P$ into monomials $a_Ib_Jc_K$
with disjoint $I,J,K$ and $|I|+|J|+|K|\le n$. For integers
$r_A,r_B,r_C\le n/2$ with $r_A+r_B+r_C\ge n$, slice a monomial through $A$
when $|I|\le r_A$, else through $B$ when $|J|\le r_B$, else through $C$.
Lemma 5.2 (p. 7) gives the dimension of the span of the functions
$\mathbf 1_{\{|B|=\ell\}}b_J(B)$ with $|J|\le r$ as
$D(r)=2\sum_{i<r}\binom ni+(n-2r+1)\binom nr$, by Gottlieb's full-rank
theorem for inclusion matrices, so Theorem 5.3 (p. 8) bounds
$|\mathcal F|$ by $N(r_A)+D(r_B)+D(r_C)$ with $N(r)=\sum_{i\le r}\binom ni$.
Section 5.3 (p. 10) takes $r_B=r_C=\lfloor n/3\rfloor-t$ and
$r_A=n-2r_B$; ratio estimates for binomial coefficients bound $N(r_A)$ by
$12\cdot4^tB_n$ and each $D(r_B)$ by $(n+3)2^{-t}B_n$, and the choice of $t$
balances the two.

## Dependencies

Lemma 2.4 (p. 3), the paper's reformulation of Proposition 4 of T. Tao and
W. Sawin's notes on the slice rank of tensors (What's new, 24 August 2016);
D. H. Gottlieb's full-rank theorem for inclusion matrices (Proc. Amer. Math.
Soc. 17 (1966), 1233--1237); and Stirling's formula. Nothing in the corpus.

## Bears on

- [[../wiki/problems/set_systems/E0857/_index|Problem 857]]: under either
  convention of the problem page's threshold section, distinct sets or
  indexed lists, the theorem claims $m(n,3)=O(n^{1/6}(3/2^{2/3})^n)$, where
  the bound of Naslund and Sawin's Theorem 3 is of order
  $n^{1/2}(3/2^{2/3})^n$; recorded on
  [[../wiki/problems/set_systems/E0857/claims/2026_06_29_ahmadi_norouzi|Ahmadi and Norouzi's claim page]].
  It is an upper bound for $k=3$ only.
