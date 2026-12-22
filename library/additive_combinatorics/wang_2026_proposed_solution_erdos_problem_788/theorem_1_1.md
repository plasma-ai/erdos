---
name: additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1
title: Theorem 1.1 on the exponent of Choi's interval function
desc: |
  Wang proves $f(n)\gg\sqrt{n\log n}$ and the upper bound
  $f(n)\le n^{1/2+O((\log\log n/\log n)^{1/3})}$ for all sufficiently
  large integers $n$.
created: 2026-09-18T15:55:00Z
updated: 2026-12-22T04:48:32Z
---

***

## Statement

Let $I_n=(n,2n)\cap\mathbb N$ and $J_n=(2n,4n)\cap\mathbb N$.
For $B\subseteq J_n$, call $C\subseteq I_n$ admissible if
$c+c'\notin B$ for every distinct $c,c'\in C$. Let $f(n)$ be the
largest integer $t$ such that every $B$ admits such a $C$ with
$|B|+|C|\ge t$.

**Theorem 1.1** (p. 2). There are absolute constants $c,K>0$ such
that for every sufficiently large integer $n$,

$$
c\sqrt{n\log n}\le f(n)\le n^{1/2+K(\log\log n/\log n)^{1/3}}.
$$

Consequently $\log f(n)/\log n\to1/2$. For each fixed
$\varepsilon>0$, at every sufficiently large $n$ one set $B$ works
against all admissible $C$ to give $|B|+|C|\le n^{1/2+\varepsilon}$.
This is the qualitative conclusion of Remark 1.2. It alone would
not imply the quantitative rate in the theorem.

**Source.** Shouqiao Wang,
[[additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/_index|A Proposed Solution to Erdős Problem 788]],
[held manuscript](wang_2026_proposed_solution_erdos_problem_788.pdf),
revision of 2 August 2026, definition on p. 1, Theorem 1.1 and
Remark 1.2 on p. 2.

**Read depth.** Proof verified for both written inequalities, the
exponent and the deduction for the original intervals. The
[[../wiki/problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/report|independent review]]
and its
[[../wiki/problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/grade|passing grade]]
of 22 December 2026 cover all 15 pages. The attribution of the
conjecture to Choi was read in Wang, pp. 1–2 and 15. The reviewers
did not examine Choi's paper or the accompanying Lean development.

## Proof pointer

Proposition 2.1 writes $f(n)=\min_B(|B|+\alpha(G_B))$, where
distinct vertices of $I_n$ are adjacent if their sum lies in $B$.
Translation gives $N=n-1$ vertices numbered $0,\ldots,N-1$. For
$N\ge2$ the useful sums run from $1$ to $2N-3$.

**Lower bound, Section 3.** Each of the $b$ selected sums gives a
matching. Each triangle is determined by its three sums, so there
are at most $\binom b3$ triangles. At least half the vertices have
neighborhoods spanning at most $b^3/N$ edges. In the induced graph
on those vertices, apply the coloring bound below with $d=b$ and
$F=\min(b^2,N/b)$ for $N^{1/4}\le b<\sqrt{N\log N}$. The largest
color class has size $\gg (N/b)\log N$. Smaller $b$ allow greedy
coloring and larger $b$ give the lower bound directly.

**Upper bound, Sections 4–8.** Theorem 4.1 constructs a strong
seeded extractor from a code and a family of overlapping sets of
seed bits. Wang adapts Trevisan's extractor and the reconstruction
argument of Raz, Reingold and Vadhan, proving the needed results
directly. The order of the sets bounds the number of earlier output
values needed to reconstruct a word. After removing maps of deficient
rank, the remaining surjections $\mathbb F_p^{2r}\to\mathbb F_p^r$
have mean total variation distance from uniform below $1/3$ for
every input distribution of sufficient min-entropy.

Take the union of the kernels as forbidden sums. An independent set
has image under each map containing at most one of $z,-z$ for
$z\ne0$, since $p$ is odd. At most $(p^r+1)/2$ values occur, forcing
distance at least $1/3$ for every map. The uniform distribution on
the set must therefore have min-entropy below the threshold.

Each digit sum has at most two representatives before carrying, so
each forbidden vector sum gives at most $2^{2r}$ integer sums. With
$L=\log N$, Wang chooses $\log p=(L/\log L)^{1/3}+O(1)$ and
$r=\lceil L/(2\log p)\rceil$. Restricting to the first $N$ vertices
preserves all required edges. The logarithms of the number of sums
and of the independence number are each at most
$L/2+O(L^{2/3}(\log L)^{1/3})$. This gives the stated rate for every
sufficiently large $n$.

## Dependencies

Wang's Theorem 3.3 quotes Alon, Krivelevich and Sudakov,
[*Coloring graphs with sparse neighborhoods*](https://web.math.princeton.edu/~nalon/PDFS/logf4.pdf),
Theorem 1.1, p. 1. A graph of maximum degree $d$ in which each
neighborhood spans at most $d^2/F$ edges has chromatic number
$O(d/\log F)$. The statement omits the range of $F$. The application
uses only $2\le F\le d^2$. A disjoint star ensures maximum degree
exactly $d$ and halving $F$ at the upper endpoint costs only a constant
for large $d$. Theorem 2.1 on p. 2 with $\varepsilon=1/28$ also
suffices in the middle range. The review checked the statements
and the application. The coloring proofs were outside the review.

The review derives the required case of Pinsker's inequality and the
Hamming ball estimate directly. It checks the two uses of Bertrand's
postulate against its standard statement. The books [9] and [10]
were outside the reading.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0788/_index|Problem 788]].
  This gives the requested exponent. The bounds still differ by a
  subpolynomial factor.
