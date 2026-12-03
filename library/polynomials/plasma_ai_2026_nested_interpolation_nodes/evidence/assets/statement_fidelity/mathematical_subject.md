# Mathematical subject

Frozen 2026-12-02T23:09:56Z.

## wiki/problems/polynomials/E1132/_index.md

**Statement.** For $x_1,\ldots,x_n\in [-1,1]$ let

$$
l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},
$$

which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.

Let $x_1,x_2,\ldots\in [-1,1]$ be an infinite sequence, and let

$$
L_n(x) = \sum_{1\leq k\leq n}\lvert l_k(x)\rvert,
$$

where each $l_k(x)$ is defined above with respect to $x_1,\ldots,x_n$.

Must there exist $x\in (-1,1)$ such that

$$
L_n(x) >\frac{2}{\pi}\log n-O(1)
$$

for infinitely many $n$?

Is it true that

$$
\limsup_{n\to \infty}\frac{L_n(x)}{\log n}\geq \frac{2}{\pi}
$$

for almost all $x\in (-1,1)$?

**Formulation.** The Statement does not say whether the constant in the
$O(1)$ term may depend on $x$ or on the sequence, a gap Tao [Ta26b, Remark
1.12] notes. Erdős's sources read it as one absolute constant. The booklet
[Va99, 2.43] asks for the bound "with some absolute constant $c$", and
[Er67, p. 68] writes an unadorned $c$, as for the absolute constants
$c_1,\ldots,c_4$ of pp. 66-67. This page reads the first question so: is
there an absolute $c$ such that every sequence has a point $x\in(-1,1)$ with
$L_n(x)>\frac2\pi\log n-c$ for infinitely many $n$? Both sources pose the
question for an arbitrary triangular array, of which the Statement's single
sequence is a special case; for non-nested arrays Gu's companion note claims
the answer no.

## wiki/problems/polynomials/E1132/claims/2026_12_01_plasma_ai.md

**Claim.** Let $x_1,x_2,\ldots$ be a sequence of distinct points of $[-1,1]$,
and for each $n$ let $L_n(x)=\sum_{k\le n}\lvert l_k(x)\rvert$ be the Lebesgue
function of its first $n$ terms, the $l_k$ being the Lagrange basis polynomials
of $x_1,\ldots,x_n$. Then there is a comeager subset $G$ of $(-1,1)$ such that,
for every $x\in G$,

$$
\limsup_{n\to\infty}\Bigl(L_n(x)-\frac2\pi\log n\Bigr)=+\infty .
$$

A comeager subset of $(-1,1)$ is not empty. So for every such sequence there is
a point $x\in(-1,1)$ with $L_n(x)>\frac2\pi\log n$ for infinitely many $n$: the
bound of the first question of
[[problems/polynomials/E1132/_index|Problem 1132]] holds with the absolute
constant $0$.

**Covers.** The first question of Problem 1132, in the reading the problem
page's Formulation records, one absolute constant for every sequence: the
answer is yes, with the constant $0$. The claim is for the first $n$ terms of
one sequence, as the Statement poses the question. It does not address Erdős's
question for triangular arrays whose rows are chosen independently. It does not
claim the second question: a comeager set can have measure zero, so the claim
says nothing about almost every $x$.
