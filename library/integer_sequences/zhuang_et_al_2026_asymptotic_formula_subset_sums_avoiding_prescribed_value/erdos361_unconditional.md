---
name: integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional
title: "Erdos361.Final.erdos361_unconditional: the leading term at every fixed cutoff"
desc: |
  For every fixed real c > 0, the largest size of a subset of
  {1, ..., floor(cn)} with no subset summing to n, divided by n, differs from
  an explicit function of c and the divisibility of n by an error that tends
  to zero.
created: 2026-12-22T03:36:41Z
updated: 2026-12-22T06:16:32Z
---

***

## Statement

For real $c>0$ and an integer $n\ge1$ let $f_c(n)$ be the largest size of a set
$A\subseteq\{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not the sum of a
subset of $A$. The theorem states that for every fixed real $c>0$

$$
\frac{f_c(n)}n-\Gamma_n(c)\to0\qquad(n\to\infty),
$$

where $\Gamma_n(c)$ is explicit. For $0<d\le\frac12$ put

$$
M_n(d)=\max\Bigl\{\frac d{q(n)},\ \sup_{p\nmid n}P_p(d),\ S(d)\Bigr\}.
$$

- $q(n)$ is the least positive integer that does not divide $n$.
- $p$ runs over the primes that do not divide $n$, and
  $P_p(d)=\frac1p\sum_{j=0}^{p-2}\max\bigl(0,\,d-\frac j{p-1}\bigr)$.
- $S(d)$ is the supremum over the integers $k\ge1$ of the length of
  $[0,d]\cap\bigcup_{j\ge1}\bigl(\frac j{k+1},\frac jk\bigr)$.

Then

$$
\Gamma_n(c)=
\begin{cases}
M_n(c), & 0<c\le\frac12,\\
c-\frac12+M_n(1-c), & \frac12<c<1,\\
c-\frac12, & c\ge1.
\end{cases}
$$

The limit is taken for each $c$ separately. The theorem gives no rate of
convergence, no uniformity in $c$ and no exact value of $f_c(n)$.

## Relation to the preprint

The preprint on the
[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/_index|source card]]
states this formula as the first assertion of Theorem 1.1. Section 16.1 names
two differences of form. The preprint's $P_p$ has one more term, $j=p-1$, which
is zero for $d\le1$. Its formula uses only the least prime not dividing $n$ in
place of the supremum. The two agree, since $P_m(d)$ does not increase with $m$
(Lemma 3.1).

The second assertion of Theorem 1.1, $f_c(n)\ge n\Gamma_n(c)-2$ for all $c>0$
and $n\ge1$, is not part of this theorem.

## Proof pointer

In `CoreJia/Erdos361/Main.lean` the theorem is `Erdos361.Paper.erdos361_paper`,
assembled in `CoreJia/Erdos361/Paper/Main.lean` along the preprint's proof. For
$0<d\le\frac12$ the three terms of $M_n(d)$ are the densities of three
constructions: the multiples of $q(n)$, a staircase of residue classes modulo a
prime not dividing $n$, and the integers $x$ with $x/n$ in the intervals that
define $S$. For the upper bound, $a$ becomes the pair of $a/n$ and the residue
of $a$ modulo a suitable integer. A removal lemma then passes to closed additive
families over a finite cyclic group, and the preprint's Theorem 1.6 bounds these
for every finite abelian group by induction on the order.

**Read status: claims checked.** The statement and every definition it uses were
read in `Challenge.lean`, `E361/Erdos361/Model/Final/Statement.lean` and
`E361/Erdos361/W0/Contract.lean` at the commit on the source card, and compared
with Theorem 1.1 and Section 16.1 of the preprint. The proof pointer follows
Section 1.3 of the preprint and `CoreJia/Erdos361/Paper/Main.lean`. The Lean
proof passed the rebuild and kernel replay recorded on the source card.

## Standing

Accepted on the
[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/replay_receipt|rebuild, comparison and replay]]
and the
[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/_index|graded statement review]].

## Bears on

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: the leading
  term of the maximum at every fixed real $c>0$, recorded on
  [[../wiki/problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al|the claim page]].
