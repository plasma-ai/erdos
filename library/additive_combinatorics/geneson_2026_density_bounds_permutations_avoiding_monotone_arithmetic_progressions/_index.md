---
name: additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions
desc: |
  States that sets of positive integers, and of integers, with upper density
  approaching 2/3 can be listed without monotone 3-term progressions,
  refuting the conjectured value 1/2, and that the lower density of sets of
  integers listable without monotone 4-term progressions can approach 1.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|theorem_1_1]]: Geneson's 2026 preprint states that alpha_N(3) >= 2/3 and alpha_Z(3) >= 2/3,
by unions of separated interval blocks listed block by block, refuting
LeSaulnier and Vijay's conjectured value alpha_N(3) = 1/2.

***

Jesse Geneson, *Density bounds for permutations avoiding monotone arithmetic
progressions*, arXiv:2608.12604v1 [math.NT] (12 August 2026, 14 pages), the
copy read for this card; a preprint with one arXiv version on 2026-12-05. The
arXiv record (https://arxiv.org/abs/2608.12604, read 2026-12-05) names arXiv's
non-exclusive distribution license, every other right reserved. No file of
this source is held.

Here $\mathbb N=\{1,2,\ldots\}$, an $\omega$-permutation of a countable set
lists each element once as $p_0,p_1,\ldots$, and a set is $\ell$-permutable
when it has an $\omega$-permutation with no monotone $\ell$-term arithmetic
progression in index order. For $X\in\{\mathbb N,\mathbb Z\}$,
$\alpha_X(\ell)$ and $\beta_X(\ell)$ are the suprema of the upper and lower
densities of infinite $\ell$-permutable subsets of $X$, with densities over
$[1,n]$ for $\mathbb N$ and over $[-n,n]$, divided by $2n+1$, for
$\mathbb Z$ (p. 1). The introduction (pp. 1--2) recalls the earlier bounds,
among them LeSaulnier and Vijay's $\alpha_{\mathbb N}(3)\ge\frac12$ and
$\beta_{\mathbb N}(3)\ge\frac14$ with their conjecture of equality. Theorem
1.1 (p. 2) states $\alpha_{\mathbb N}(3)\ge\frac23$ and
$\alpha_{\mathbb Z}(3)\ge\frac23$, and the paper says that the first
inequality disproves the equality conjecture of LeSaulnier and Vijay.
Theorem 1.2 (p. 2) builds 4-permutable sets of integers of lower density
$1-a(c-1)/(2mc(a-1))$, and Corollary 1.3 deduces
$\alpha_X(\ell)=\beta_X(\ell)=1$ for all $\ell\ge4$. The paper says that the
exact values of the four length-three parameters remain open (p. 2). Section 2
(pp. 2--4) records the binary order of Ardal, Brown and Jungić on
$\mathbb Z$; Sections 3 and 4 (pp. 4--7) prove Theorem 1.1; Section 5
(pp. 7--13) proves Theorem 1.2. The paper does not mention the two-set
question. Its declaration (p. 14) says that the author used Codex with
GPT-5.6 Sol Ultra to assist with proof development, literature searches and
manuscript editing, and takes full responsibility for the content.

**Read status.** Claims checked for Theorems 1.1 and 1.2, Corollary 1.3 and
the introduction's account of earlier bounds, read in the text layer of
arXiv:2608.12604v1. The proof of $\alpha_{\mathbb N}(3)\ge\frac23$
(Section 3, pp. 4--5) was read through and its steps followed; Section 4 was
read for its structure only, and Section 5 was not read. Nothing here is
independently reviewed.

**Results.**

- [[additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|Theorem 1.1]]
  (p. 2; proved in Sections 3 and 4, pp. 4--7):
  $\alpha_{\mathbb N}(3)\ge\frac23$ and $\alpha_{\mathbb Z}(3)\ge\frac23$.

**Bears on.** [[../wiki/problems/additive_combinatorics/E0197/_index|#197]]:
Theorem 1.1 refutes the conjectured value $\alpha_{\mathbb N}(3)=\frac12$,
which with $\beta_{\mathbb N}(3)=\frac14$ would have answered the two-set
question no
([[additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|LeSaulnier and Vijay, Theorem 3]]);
it decides nothing about the question itself.
