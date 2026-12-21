---
name: additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1
title: "Theorem 1.1 on simultaneous term and gap bounds"
desc: |
  States the region of attainable polynomial exponents for the terms and
  gaps, including both boundaries.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/_index|Hexagon 2611.00581v1]],
Theorem 1.1, p. 2, with notation on p. 1.

**Statement.** In a strictly increasing infinite sequence of positive
integers call the sequence admissible if finite subsets of equal sum
always have equal size. Put $\Delta_n=a_{n+1}-a_n$,
$c_0=(5+\sqrt{17})/2$ and $p_*=2+2\sqrt2$. The authors claim that an
admissible sequence with $a_n=O(n^p)$ and $\Delta_n=O(n^c)$ exists
exactly for real pairs satisfying

$$
c\ge c_0,\qquad
p\ge\begin{cases}
8c/(c-2)^2 & c_0\le c\le p_*,\\
p_* & c\ge p_*.
\end{cases}
$$

For every such pair they claim simultaneous $a_n=o(n^p)$,
$\Delta_n=o(n^c)$ and $\Delta_n\le n^c$ for all $n\ge1$. Thus the
least gap exponent is $c_0$ even for an eventual inequality, and the
largest $\alpha$ for which $|A\cap[1,x]|\gg x^\alpha$ is
$1/p_*=(\sqrt2-1)/2$.

**Proof pointer.** Sections 3–5 count sums within fixed cardinalities,
use the progression theorem of Szemerédi and Vu (their reference [9],
Theorem 7.1), and compare the resulting growth of the partial sums with
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|the large gaps of Lemma 2.1]].
Section 6 builds successive blocks while preserving congruences on signed
sums that force every zero relation with coefficients in $\{-1,0,1\}$
to have coefficient sum zero.

**Read status.** Claims checked against the print. The lower-bound
assembly and parts of the construction were read, without verifying the
rank estimates, numerical comparisons or induction.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0875/_index|Problem 875]] for
  terms,
  gaps and their simultaneous growth.
