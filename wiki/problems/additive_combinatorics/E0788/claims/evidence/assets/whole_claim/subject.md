# Problem 788

Frozen on 22 December 2026 at 04:22:45 UTC. The review concerns the
written proof of both inequalities in Theorem 1.1, the quantitative
exponent and the application to the question. No native claim or
formalization is part of the proof under review.

## wiki/problems/additive_combinatorics/E0788/_index.md

**Statement.** Let $f(n)$ be maximal such that if $B\subset (2n,4n)\cap
\mathbb{N}$ there exists some $C\subset (n,2n)\cap \mathbb{N}$ such that
$c_1+c_2\not\in B$ for all $c_1\neq c_2\in C$ and $\lvert C\rvert+\lvert B\rvert
\geq f(n)$.

Estimate $f(n)$. In particular is it true that $f(n)\leq n^{1/2+o(1)}$?

## wiki/problems/additive_combinatorics/E0788/claims/2026_07_19_wang.md

**Claim.** For the function $f(n)$ of
[[problems/additive_combinatorics/E0788/_index|Problem 788]] there are
absolute constants $c,C>0$ such that, for all sufficiently large $n$,

$$
c\sqrt{n\log n}\le f(n)\le n^{\frac12+C\left(\frac{\log\log n}{\log n}\right)^{1/3}},
$$

so that $f(n)=n^{1/2+o(1)}$. This answers the problem's particular question
yes and gives the order of growth of $f(n)$ up to the $o(1)$ in the
exponent, the exponent Choi conjectured in 1971.

## Written proof and premises

`wang.pdf` is the full 15-page manuscript by Shouqiao Wang,
[*A Proposed Solution to Erdős Problem 788*](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/788/paper.pdf).
The [held PDF](../../../../../../../../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/wang_2026_proposed_solution_erdos_problem_788.pdf)
has metadata dated 22 July 2026. The review covers both inequalities
of Theorem 1.1 and the quantitative exponent.

For Theorem 3.3, `aks.pdf` gives pp. 1–2 of Alon, Krivelevich and
Sudakov, [*Coloring graphs with sparse neighborhoods*](https://web.math.princeton.edu/~nalon/PDFS/logf4.pdf).
Theorem 1.1 bounds the chromatic number of a graph of maximum degree
$d$ by $O(d/\log F)$ if each neighborhood spans at most $d^2/F$ edges.
The transfer to the stated degree and endpoint conventions is in scope.

For [9] use the standard finite-alphabet Pinsker inequality with natural
logs, relative entropy at least twice squared total variation (half the
L1 distance before squaring). The exact Hamming-ball bound and parameter
range are displayed on p. 7. For [10] use Bertrand's postulate, a prime
strictly between m and 2m for every integer m greater than one.
