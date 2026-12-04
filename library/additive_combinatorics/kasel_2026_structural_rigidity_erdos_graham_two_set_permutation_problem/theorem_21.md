---
name: additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21
title: "Theorem 21: the union of the even dyadic blocks has no enumeration free of monotone 3-term progressions"
desc: |
  The dyadic candidate for Problem 197 fails: the union of the blocks
  (2^(k-1), 2^k] with k even has no enumeration of order type omega free of
  monotone 3-term arithmetic progressions, by a reduction to one block and a
  hand proof on M divisible by 8.
created: 2026-12-04T04:08:08Z
updated: 2026-12-04T04:08:08Z
---

***

## Statement

A set $S$ of positive integers is *permutable* if there is a bijection
$\pi:\mathbb N\to S$ with no positions $i<j<k$ at which
$\pi(i),\pi(j),\pi(k)$ form an increasing or a decreasing arithmetic
progression (Definition 1, p. 4); here $\mathbb N=\{1,2,\ldots\}$, and the
enumeration has order type $\omega$. **Theorem 21** (p. 10). The set

$$
S_A=\bigcup_{k\ge2,\ k\text{ even}}\left(2^{k-1},2^k\right]
=(2,4]\cup(8,16]\cup(32,64]\cup\cdots
$$

is not permutable. In particular the partition of the positive integers into
$S_A$ and $S_B=\{1,2\}\cup(4,8]\cup(16,32]\cup\cdots$ does not witness a yes
answer to Problem 197. Remark 3 (pp. 4--5) adds that $S_A\cup\{0\}$ is not
permutable either, since deleting a value from an enumeration keeps it free of
such progressions, so the dyadic split also fails over $\{0,1,2,\ldots\}$,
whichever part receives $0$.

**Source.** W. Kasel, *Structural rigidity in the Erdős–Graham two-set
permutation problem*, arXiv:2609.02939v1 (31 August 2026; 21 pp., the copy
read for this card, dated August 2026 in its header), Theorem 21 on p. 10,
Theorem 16 on p. 8, Theorem 22 on p. 10, read in the text layer. A preprint
with one arXiv version on 2026-12-04.

**Read depth.** Claims checked: Theorems 16, 21 and 22 and Remark 3 were read
clause by clause. The proof of Theorem 16 (p. 8) was read; the proof of
Theorem 22 (Section 6, pp. 10--14) was not.

## Proof pointer

The proof of Theorem 21 (p. 10) combines two results. Theorem 16 (p. 8): for
$M\ge16$ let $\mathrm{OG}(M)$ ask for a linear order of $(M,2M]$ with no
monotone 3-term progression inside the block and with $2M+2j-x$ placed before
$M+j$ for $x\in\{15,16\}$ and $1\le j\le x/2$ (Definition 15, p. 8). If
$\mathrm{OG}(2^{2t-1})$ has no solution for infinitely many $t\ge4$, then
$S_A$ is not permutable. In a supposed enumeration, once $15$ and $16$ are
placed, a block bottom $M+j$ placed later forces its completion $2(M+j)-x$
before it; so each such block has one of its eight lowest values among the
finitely many positions up to those of $15$ and $16$, which cannot happen for
infinitely many disjoint blocks. Theorem 22 (p. 10): for every
$M\equiv0\pmod8$ with $M\ge16$, no order of $(M,2M]$ without monotone 3-term
progressions places $2M-5$ before $M+5$, $2M-3$ before $M+6$ and $2M-10$
before $M+3$. These are three of the conditions of $\mathrm{OG}(M)$, and
$2^{2t-1}\equiv0\pmod8$ for $t\ge4$. Theorem 22 is proved by hand through
ladder lemmas on arithmetic-progression ladders and two forcing theorems
(Section 6, pp. 10--14). The paper reports that its own checkers executed
that proof step by step at finitely many $M$ up to $1024$, as an audit of the
writing and not a substitute for the proof (Remark 29, p. 14).

## Dependencies

The paper's own Theorems 16 and 22 and the lemmas of Section 6; no outside
result and no solver verdict, as the paper states (Section 7, p. 14).

## Bears on

- [[../wiki/problems/additive_combinatorics/E0197/_index|Problem 197]]:
  Problem 197 asks whether $\mathbb N$ splits into two sets, each of which can
  be permuted to avoid monotone 3-term progressions. Theorem 21 rules out one
  candidate split, the dyadic one; it says nothing about other partitions, and
  the paper records the problem as open (abstract; Remark 30, p. 14). A
  preprint.
