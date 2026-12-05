---
name: ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17
title: "Theorem 3.17 (p. 94): for distinct m_1, ..., m_r a partition of N into A_1, ..., A_r in which an SP_{m_i}-system can lie only in A_i"
desc: |
  Smith's partition of the positive integers, for distinct m_1, ..., m_r, into
  cells A_1, ..., A_r such that a set of sums of m_i products over increasing
  blocks of a sequence lies inside a cell only if that cell is A_i; at r = 2,
  m_1 = 2, m_2 = 3 it answers Problem 1198 no.
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T06:53:35Z
---

***

## Statement

Notation (printed pp. 77--78). $\mathbb{N}$ is the set of positive integers
(p. 78). The systems $SP_n$ are defined in the introduction, quoted (p. 77):
"given $n\in\mathbb{N}$ and a sequence $\langle y_t\rangle_{t=1}^\infty$ in
$\mathbb{N}$, we let
$SP_n(\langle y_t\rangle_{t=1}^\infty)=\{\sum_{k=1}^n\prod_{t\in F_k}y_t:F_1,F_2,\ldots,F_n$
are finite nonempty subsets of $\mathbb{N}$ and for
$k\in\{1,2,\ldots,n-1\}$, $\max F_k<\min F_{k+1}\}$." So an element of
$SP_n$ is a sum of $n$ products of terms of the sequence over finite
nonempty blocks of indices, each block lying wholly below the next; the
abstract calls these "the sums of $m$ increasing products". The sequence is
any sequence in $\mathbb{N}$: the paper asks neither that it increase nor that
its terms differ. For $n=1$ the system is the set of finite products,
$SP_1(\langle x_t\rangle_{t=1}^\infty)=FP(\langle x_t\rangle_{t=1}^\infty)$
(p. 90). A set is monochrome for a finite partition "if the elements of $A$
all lie in the same cell" (p. 78). The paper writes $\subset$ and $\subseteq$
alike for an inclusion that may be an equality: Lemma 2.2(b) concludes
$SP_r(\langle x'_t\rangle_{t=1}^\infty)\subset SP_r(\langle x_t\rangle_{t=1}^\infty)$,
which is an equality when the product subsystem is the sequence itself.

Distinguishing. The paper gives the word no formal definition. Section 3 is
titled "Distinguishing $SP_m(\langle x_t\rangle_{t=1}^\infty)$ from
$SP_n(\langle y_t\rangle_{t=1}^\infty)$" and opens (p. 81) with a finite
partition "such that no cell contains
$SP_m(\langle x_t\rangle_{t=1}^\infty)\cup SP(\langle y_t\rangle_{t=1}^\infty)$
[sic] for any sequences", which Theorem 3.16 (p. 91) proves for $m>n$; the
proof of Theorem 3.17 (p. 94) calls such a partition one "which
distinguishes $SP_{m_i}(\langle x_t\rangle_{t=1}^\infty)$ from
$SP_{m_j}(\langle y_t\rangle_{t=1}^\infty)$ whenever
$SP_{m_i}(\langle x_t\rangle_{t=1}^\infty)$ and
$SP_{m_j}(\langle y_t\rangle_{t=1}^\infty)$ are monochrome". In the paper's
use, then, a partition distinguishes the two kinds of system when no cell
contains an $SP_{m_i}$-system together with an $SP_{m_j}$-system.

**Theorem 3.17** (printed p. 94). "Let $m_1,m_2,\ldots,m_r$ be elements of
$\mathbb{N}$ such that $m_i\neq m_j$ whenever $i\neq j$. Then there is a
partition $\mathbb{N}=\bigcup_{j=1}^rA_i$ [sic] such that whenever
$i,j\in\{1,2,\ldots,r\}$ and $\langle x_t\rangle_{t=1}^\infty$ is a sequence
in $\mathbb{N}$ with $SP_{m_i}(\langle x_t\rangle_{t=1}^\infty)\subset A_j$
one has $i=j$."

The union is $\bigcup_{i=1}^rA_i$, as the proof writes it, and the proof
shows the $A_i$ pairwise disjoint. In words: for distinct positive integers
$m_1,\ldots,m_r$ the positive integers split into $r$ cells such that, for
every $i$ and every sequence of positive integers, if the set of all sums of
$m_i$ increasing-block products of the sequence lies inside one cell, that
cell is $A_i$. In particular, for $i\neq j$ no cell contains both an
$SP_{m_i}$-system and an $SP_{m_j}$-system: the partition distinguishes them.
The theorem is stronger than that consequence, since it also names the one
cell in which each kind of system may lie.

**The two-cell case.** With $r=2$ the theorem gives the two-cell statement of
the introduction (p. 78): for $m\neq n$, one cell contains no
$SP_n$-system and the other no $SP_m$-system. The sentence before the
theorem (p. 94) presents it so: "We now show that to distinguish
$SP_m(\langle x_t\rangle_{t=1}^\infty)$ and
$SP_n(\langle y_t\rangle_{t=1}^\infty)$ a two cell partition will suffice.
More generally we have the following Theorem." The statement and its case
$(n,m)=(1,2)$ are paged on
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_p78|theorem_p78]].

**Source.** Gregory L. Smith, Partitions and ($m$ and $n$) sums of products,
J. Combin. Theory Ser. A 72 (1995), no. 1, 77--94,
doi:10.1016/0097-3165(95)90029-2; Theorem 3.17 with its proof on printed
p. 94 (PDF p. 18 of the publisher's scan; printed p. $n$ is PDF p. $n-76$),
the definition of $SP_n$ on p. 77, "monochrome" on p. 78, the opening of
Section 3 on p. 81, Corollary 2.5 on p. 80 and Theorem 3.16 on p. 91, read on
the page images. The artifact is identified in the
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/_index|source digest]].

**Read status.** Claims checked: Theorem 3.17, the definition of $SP_n$, the
definition of "monochrome", the identity $SP_1=FP$ and the sentences that use
"distinguish" (pp. 77, 78, 81, 90 and 94) were read clause by clause on the
page images, rendered at 300 dpi, on 2026-12-05. The proof of Theorem 3.17
(p. 94) was followed given Theorem 3.16 and Corollary 2.5, including the
case $i=r$, which the proof leaves to the reader. The proofs of Theorem 2.4
(pp. 79--80), on which Corollary 2.5 rests, and of Theorem 3.16 with Lemmas
3.4--3.15 (pp. 82--94) were read in full in transcribing the paper and were
not checked step by step. Nothing here is independently reviewed.

## Proof pointer

Pages 78--94. Section 2 proves that the systems are partition regular:
Theorem 2.4 (p. 79) finds, for any finite partition, any $r$ and any
sequence, a product subsystem (Definition 2.1: products over consecutive
increasing blocks) whose $SP_r$-system is monochrome. Its proof takes an
idempotent $q=q\cdot q$ of $(\beta\mathbb{N},\cdot)$ in
$\bigcap_{j\geq1}\overline{FP(\langle y_t\rangle_{t=j}^\infty)}$, a cell $A$
belonging to the $r$-fold sum $\sigma_r(q)$ of Definition 2.3, and chooses
the terms one at a time; the case $r=1$ is cited to Bergelson and Hindman.
Corollary 2.5 (p. 80) restates this as: an $SP_r$-system covered by finitely
many sets has an $SP_r$-system inside one of them.

Section 3 fixes $m>n$ and a prime power $p^k$ dividing $m$ exactly and not
dividing $n$ (p. 81; one exists since $m\nmid n$). Definition 3.3 (p. 82)
builds a finite partition $\mathbb{P}$ from five bands of size relative to the
powers $p^{j/2}$ (Definition 3.1), the residue modulo $p^{k+1}$, three
base-$p$ digit patterns $D$, $L_1$ and $L_2$, and the set $E$ of numbers with
exactly $m$ nonzero base-$p$ digits (pp. 81--82). Theorem 3.16 (p. 91): no
$SP_n(\langle x_t\rangle_{t=1}^\infty)\cup SP_m(\langle y_t\rangle_{t=1}^\infty)$
is monochrome for $\mathbb{P}$. After passing to product subsystems, Lemma
3.13 forces every term to be divisible by $p$ through the residues, Lemma 3.12
keeps the finite products out of the two middle bands, and nine cases on the
bands holding the two sets of finite products are closed by comparing base-$p$
digits (Lemmas 3.4--3.15 and the claims (I) and (II), pp. 82--94).

Theorem 3.17 then refines the partitions of Theorem 3.16 for all pairs
$i\neq j$ to one partition $\{B_1,\ldots,B_s\}$ in which no $B_\alpha$
contains an $SP_{m_i}$-system and an $SP_{m_j}$-system together, lets $A_i$
for $i<r$ be the union of the $B_\alpha$ containing some $SP_{m_i}$-system
and $A_r$ the rest. If an $SP_{m_i}$-system lies in $A_j$, Corollary 2.5 puts
another inside a single $B_\alpha\subseteq A_j$; then $B_\alpha\subseteq A_i$
(for $i=r$ because such a $B_\alpha$ lies in no $A_l$ with $l<r$), so $A_i$
and $A_j$ meet and $i=j$.

## Dependencies

Within the paper: Theorem 3.16 (p. 91), Corollary 2.5 (p. 80) and Theorem
2.4 (p. 79). Outside it: Bergelson and Hindman's Lemma 2.1 (the case $r=1$
of Theorem 2.4, cited as to appear in Combin. Probab. Comput.), Hindman's
Lemma 2.4 in Contemp. Math. 65 (1987) and Ellis's Corollary 2.10 (1969), none
held here. The sentence before Lemma 3.7 (p. 86) presents "several lemmas
based on similar lemmas in [3]", Hindman's 1980 paper, filed as
[[ramsey_theory/hindman_1980_partitions_sums_products_two_counterexamples/_index|hindman_1980_partitions_sums_products_two_counterexamples]].

## Bears on

- [[../wiki/problems/ramsey_theory/E1198/_index|Problem 1198]]: at $r=2$,
  $m_1=2$, $m_2=3$, applied to the sequence $\langle a_t\rangle$ of an infinite
  $A=\{a_1<a_2<\cdots\}$. The sums in $SP_2(\langle a_t\rangle)$ and
  $SP_3(\langle a_t\rangle)$ are multilinear expressions of $A$ with two and
  three terms, so a cell holding all multilinear expressions of $A$ would hold
  both systems and would be $A_1$ and $A_2$ at once. The deduction, made in
  the erdosproblems.com thread, is written out on the problem page. The paper
  states Erdős's 1976 question in its introduction (p. 77), a cell and an
  infinite subset all of whose multilinear expressions lie in that cell, and
  says that Hindman's 1980 counterexample answered it in the negative; it does
  not draw an answer from Theorem 3.17.
