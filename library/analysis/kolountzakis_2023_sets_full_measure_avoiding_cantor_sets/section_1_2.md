---
name: analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/section_1_2
title: "Section 1.2 (p. 3): the endpoints of a symmetric Cantor set are a sum of three infinite sets, so Bourgain's theorem applies"
desc: |
  An unlabeled observation in Section 1.2 of Kolountzakis's paper, credited
  there to its referee: the left endpoints of a symmetric Cantor set form a
  sum of three infinite sets, so by Bourgain's theorem every symmetric Cantor
  set is not universal in measure.
created: 2026-12-05T23:48:24Z
updated: 2026-12-05T23:48:24Z
---

***

**Source.** Section 1.2, p. 3, of Mihail N. Kolountzakis, *Sets of full
measure avoiding Cantor sets*, arXiv:2209.10823v2 (8 January 2023), as
identified on the
[[analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/_index|source card]].
The observation has no label in the paper; this page is named by its section.

## Statement

Definition (p. 3). A symmetric Cantor set is
$C=\bigcap_{n\ge0}C_n\subseteq[0,1]$ with $C_0=[0,1]$, where $C_n$ is a
union of $2^n$ disjoint closed intervals of one length $\ell_n$, obtained
from $C_{n-1}$ by removing from each of its intervals a middle open interval
of length $d_n>\ell_n$. The ratios are
$r_n=\ell_n/(2\ell_n+d_n)=\ell_n/\ell_{n-1}$, so $\ell_n=r_1\cdots r_n$.
Footnote 3 leaves out the case $d_n\le\ell_n$, of "fatter" sets. Since
$d_n=\ell_{n-1}-2\ell_n$, the condition $d_n>\ell_n$ is $r_n<1/3$ (checked
here). Universal in measure is Definition 1.1 (p. 1): every measurable set of
positive measure contains some $x+tA$ with $t\ne0$.

**Observation** (p. 3). Let $L_n$ be the set of left endpoints of the
intervals of $C_n$ and $L=\bigcup_nL_n\subseteq C$. Then $L_0=\{0\}$ and
$L_{n+1}=L_n+\{0,d_{n+1}+\ell_{n+1}\}$, so $L$ is the set of finite sums
drawn from $\{0,d_1+\ell_1\}+\{0,d_2+\ell_2\}+\cdots$, which is
$S_0+S_1+S_2$ with $S_j$ the finite sums drawn from the terms with
$i\equiv j\pmod 3$. Each $S_j$ is infinite, so by Bourgain's theorem $L$ is
not universal, and neither is its superset $C$. Footnote 4 credits the
remark: "Pointed out to us by the referee."

Scope: every symmetric Cantor set in the paper's sense, with no condition on
how fast $\ell_n$ decays; Remark 1.1 (p. 4) contrasts it with the paper's
Theorem 1.2, which needs a decay condition, and calls the argument fragile,
since it uses the additive structure that the exact symmetric construction
gives. Not universal passes to affine images and to supersets, so every set
containing an affine image of such a Cantor set is covered too.

Checked here: each interval $[x,x+\ell_n]$ of $C_n$ keeps
$[x,x+\ell_{n+1}]$ and $[x+\ell_{n+1}+d_{n+1},x+\ell_n]$, which gives the
recursion for $L_{n+1}$, and $S_j$ contains the numbers $d_i+\ell_i$,
$i\equiv j\pmod 3$, which are distinct, since
$d_i+\ell_i=\ell_{i-1}-\ell_i$ lies strictly between $\ell_i$ and
$\ell_{i-1}$.

**Read status.** Claims checked: the definition, the observation and
footnotes 3 and 4 were read clause by clause on the page image of p. 3 of
v2, and the decomposition was checked here. Bourgain's paper was not read;
his theorem is used as the survey of Jung, Lai and Mooroogen states it.

## Proof pointer

The observation is its own proof, given above; it rests on Bourgain's theorem
that a sum $A_1+A_2+A_3$ of three infinite sets of reals is not measure
universal, which the paper cites as [Bou87] and the library states as the
survey's
[[analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_4|Theorem 1.4]].

## Dependencies

[[analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_4|Theorem 1.4 of the survey]]:
J. Bourgain, *Construction of sets of positive measure not containing an
affine image of a given infinite structure*, Israel J. Math. 60 (1987), no. 3,
333--344.

## Bears on

- [[../wiki/problems/analysis/E0120/_index|Problem 120]]: answers the
  question yes for every symmetric Cantor set in the paper's sense, of any
  thickness and dimension. A symmetric Cantor set whose dissection ratios tend
  to $0$ has $r_n<1/3$ from some stage $N$ on, and its part in one interval of
  $C_N$ is a scaled copy of a set in the paper's sense, so it is covered too;
  that step is the problem page's, checked here. It says nothing about
  countable sets or about Cantor sets built without the symmetric structure.
