---
name: ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_p78
title: "Two-cell statement (p. 78): for m ≠ n a two-cell partition of N with no SP_n-system in one cell and no SP_m-system in the other"
desc: |
  Smith's two-cell statement, announced in the abstract and introduction and
  proved as the case r = 2 of Theorem 3.17: for m ≠ n the positive integers
  split into two cells, one containing no sum system SP_n of any sequence and
  the other no SP_m; at (n, m) = (1, 2) it gives the route to Problem 1198
  through the products a_{2i}a_{2i+1}.
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T06:53:35Z
---

***

## Statement

Notation as on the
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17|Theorem 3.17]]
page: $\mathbb{N}$ is the set of positive integers, and for $n\in\mathbb{N}$
and a sequence $\langle y_t\rangle_{t=1}^\infty$ in $\mathbb{N}$ the system
$SP_n(\langle y_t\rangle_{t=1}^\infty)$ is the set of sums
$\sum_{k=1}^n\prod_{t\in F_k}y_t$ over finite nonempty
$F_1,\ldots,F_n\subseteq\mathbb{N}$ with $\max F_k<\min F_{k+1}$ for
$k\in\{1,\ldots,n-1\}$ (definition quoted there, p. 77). For $n=1$ there is
no ordering condition, and $SP_1(\langle x_t\rangle_{t=1}^\infty)$ is the set
of products $\prod_{t\in F}x_t$ over finite nonempty $F\subseteq\mathbb{N}$,
which the paper writes $FP(\langle x_t\rangle_{t=1}^\infty)$ (p. 90).

**The statement** (printed p. 78, in the introduction). "given $m\neq n$
there is a two cell partition of $\mathbb{N}$ so that one cell does not
contain $SP_n(\langle y_t\rangle_{t=1}^\infty)$ for any sequence
$\langle y_t\rangle_{t=1}^\infty$ and the other cell does not contain
$SP_m(\langle x_t\rangle_{t=1}^\infty)$ for any sequence
$\langle x_t\rangle_{t=1}^\infty$."

The abstract (p. 77) states a weaker form, which follows: "given $m\neq n$
there is a two cell partition of $\mathbb{N}$ so that neither cell contains
$SP_n(\langle x_t\rangle_{t=1}^\infty)\cup SP_m(\langle y_t\rangle_{t=1}^\infty)$
for any sequences $\langle x_t\rangle_{t=1}^\infty$ and
$\langle y_t\rangle_{t=1}^\infty$." The paper gives the statement no number.
It is Theorem 3.17 with $r=2$, $m_1=n$ and $m_2=m$: then $A_1$ contains no
$SP_m$-system and $A_2$ no $SP_n$-system. The sentence before that theorem
(p. 94) introduces it as the proof that "to distinguish
$SP_m(\langle x_t\rangle_{t=1}^\infty)$ and
$SP_n(\langle y_t\rangle_{t=1}^\infty)$ a two cell partition will suffice".

**The case $(n,m)=(1,2)$.** There is a partition $\mathbb{N}=X\sqcup Y$
($X=A_2$ and $Y=A_1$ of Theorem 3.17 with $m_1=1$, $m_2=2$) such that $X$
contains $FP(\langle b_t\rangle_{t=1}^\infty)$ for no sequence and $Y$
contains $SP_2(\langle c_t\rangle_{t=1}^\infty)$ for no sequence. For
infinite sets $B=\{b_1<b_2<\cdots\}$ and $C=\{c_1<c_2<\cdots\}$ of positive
integers this says: some product of the $b_t$ over a finite nonempty set of
indices lies outside $X$, and some sum
$\prod_{t\in F_1}c_t+\prod_{t\in F_2}c_t$ with $\max F_1<\min F_2$ lies
outside $Y$. A sum of two products of the $c_t$ over disjoint index sets is
more general, so the form the erdosproblems.com thread uses, with only "all
indices distinct", follows.

**Source.** Gregory L. Smith, Partitions and ($m$ and $n$) sums of products,
J. Combin. Theory Ser. A 72 (1995), no. 1, 77--94,
doi:10.1016/0097-3165(95)90029-2; the statement on printed p. 78 (PDF p. 2),
the abstract on p. 77 (PDF p. 1), Theorem 3.17 and the sentence before it on
p. 94 (PDF p. 18), $SP_1=FP$ on p. 90 (PDF p. 14), read on the page images.
The artifact is identified in the
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/_index|source digest]].

**Read status.** Claims checked: the statement (p. 78), the abstract's form
(p. 77) and the sentence before Theorem 3.17 (p. 94) were read clause by
clause on the page images on 2026-12-05. The statement was derived here from
Theorem 3.17 at $r=2$, whose proof was followed given Theorem 3.16 and
Corollary 2.5; the proofs of those two results were read and not checked step
by step (see the
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17|Theorem 3.17]]
page). Nothing here is independently reviewed.

## Proof pointer

The case $r=2$ of
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17|Theorem 3.17]]
(p. 94), which rests on Theorem 3.16 (p. 91) for the pair $m>n$ and on the
partition regularity of Corollary 2.5 (p. 80).

## Bears on

- [[../wiki/problems/ramsey_theory/E1198/_index|Problem 1198]]: the route the
  erdosproblems.com thread took first. For an infinite
  $A=\{a_1<a_2<\cdots\}$ put $b_i=a_{2i}a_{2i+1}$ and $c_i=a_i$. A product of
  the $b_i$ over a finite nonempty index set is a product of at least two of
  the $a_t$, and an element of $SP_2(\langle a_t\rangle)$ is a sum of two
  products of the $a_t$ over disjoint blocks; both are multilinear
  expressions of $A$ other than a single term, so
  a cell holding all of them would contain an $FP$-system and an
  $SP_2$-system, which neither $X$ nor $Y$ does. The problem page writes the
  deduction out.
