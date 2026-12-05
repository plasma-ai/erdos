---
name: additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions
desc: |
  Shows that the number of permutations of 1 to n with no 3-term progression
  is at least (1/2)2.152^n for n >= 8, that permutations of the positive
  integers can avoid 4-term but not 3-term progressions of odd difference,
  and bounds the densities of sets that can be permuted to avoid 3- and
  4-term progressions.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|theorem_3]]: LeSaulnier and Vijay's bounds alpha(4) = 1, alpha(3) >= 1/2, beta(4) >= 1/3
and beta(3) >= 1/4, with their remark that alpha(3) + beta(3) < 1 would
answer the Erdős-Graham two-set question no and their conjecture that the
length-three bounds are sharp.

***

Timothy D. LeSaulnier and Sujith Vijay, *On permutations avoiding arithmetic
progressions*, Discrete Math. **311** (2011), no. 2--3, 205--207, DOI
10.1016/j.disc.2010.10.006 (Crossref record read 2026-12-05). The copy read
for this card is arXiv:1004.1740v1 (10 April 2010, 4 pages), whose PDF prints
the journal's title while its arXiv record gives the title *On Permutations
Avoiding Short Progressions*; the journal version was not read, and its page
breaks differ from the preprint's four pages. The arXiv record
(https://arxiv.org/abs/1004.1740, read 2026-12-05) names arXiv's non-exclusive
distribution license, every other right reserved. No file of this source is
held.

The note works with permutations of finite sets and with permutations
$a_1,a_2,\ldots$ of infinite sets of positive integers, and a permutation
contains a $k$-term progression when $k$ of its terms, in the order they
appear, form an increasing or decreasing arithmetic progression. Theorem 1
(p. 1) gives $M(n)\ge\frac12c^n$ for $n\ge8$, where $M(n)$ counts the
permutations of $\{1,\ldots,n\}$ with no 3-term progression and
$c=(2132)^{1/10}=2.152\ldots$, by the doubling inequalities of Davis,
Entringer, Graham and Simmons started from the tabulated value $M(10)=1066$.
Theorem 2 (p. 2) shows that every permutation of the positive integers has a
3-term progression with odd common difference, and that some permutation has
no 4-term progression with odd common difference. Theorem 3 (p. 3) bounds
$\alpha(n)$ and $\beta(n)$, the suprema of the upper and lower densities of
sets of positive integers that can be permuted to avoid $n$-term progressions:
$\alpha(4)=1$, $\alpha(3)\ge\frac12$, $\beta(4)\ge\frac13$ and
$\beta(3)\ge\frac14$. The closing paragraph (p. 4) recalls the Erdős--Graham
question whether the positive integers split into two sets that can each be
permuted to avoid 3-term progressions, remarks that the answer is no if
$\alpha(3)+\beta(3)<1$, conjectures $\alpha(3)=\frac12$ and
$\beta(3)=\frac14$, and says the authors could not show even $\beta(3)<1$.

**Read status.** Claims checked for Theorems 1--3 and the closing paragraph,
read in the text layer of arXiv:1004.1740v1; the proof of Theorem 3 (pp. 3--4)
was read through and its steps followed, and the proofs of Theorems 1 and 2
were read for their structure only. Nothing here is independently reviewed.

**Results.**

- [[additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|Theorem 3]]
  (p. 3) and the closing paragraph (p. 4): $\alpha(3)\ge\frac12$ and
  $\beta(3)\ge\frac14$ from one set, the remark that
  $\alpha(3)+\beta(3)<1$ would answer the two-set question no, and the
  conjecture that both bounds are sharp.

**Bears on.** [[../wiki/problems/additive_combinatorics/E0197/_index|#197]]:
the density test for the two-set question and the conjectured values that
would answer it no; the conjectured upper density is refuted by Geneson's 2026
preprint
([[additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|Theorem 1.1]]).
