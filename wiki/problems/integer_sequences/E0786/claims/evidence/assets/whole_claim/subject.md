# Problem 786

Frozen 2026-12-22 05:02:09 UTC.

## wiki/problems/integer_sequences/E0786/_index.md

**Statement.** Let $\epsilon>0$. Is there some set $A\subset \mathbb{N}$ of
density $>1-\epsilon$ such that $a_1\cdots a_r=b_1\cdots b_s$ with $a_i,b_j\in
A$ can only hold when $r=s$?

Similarly, can one always find a set $A\subset\{1,\ldots,N\}$ with this property
of size $\geq (1-o(1))N$?

**Statement (modified).** Let $\epsilon>0$. Is there some set $A\subset
\mathbb{N}$ of density $>1-\epsilon$ such that $a_1\cdots a_r=b_1\cdots b_s$
with $a_i,b_j\in A$ (where each product runs over a subset of $A$) can only
hold when $r=s$?

Similarly, can one always find a set $A\subset\{1,\ldots,N\}$ with this property
of size $\geq (1-o(1))N$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-04
(page last edited 11 April 2026); its
[full commentary](https://www.erdosproblems.com/latex/786) distinguishes the
two conventions. The two subsets in the Statement (modified) may overlap, and
the Lean definition quoted in
[forum post 4031](https://www.erdosproblems.com/forum/thread/786#post-4031)
likewise has no disjointness hypothesis.

## wiki/problems/integer_sequences/E0786/claims/2026_09_28_li.md

**Claim.** Under the distinct-factor reading of
[[problems/integer_sequences/E0786/_index|Problem 786]], call
$A\subseteq\{1,\ldots,N\}$ admissible when two finite subsets of $A$ whose
products agree always have the same number of elements.

For the finite question: there is an absolute
$\eta>0$ such that every admissible $A\subseteq\{1,\ldots,N\}$ has
$\lvert A\rvert<(1-\eta)N$ for all large $N$, so no admissible set has size
$(1-o(1))N$. For the infinite question: an admissible $A\subset\mathbb N$ has
$\sum_{a\in A,\,a\le N}1/a\le\tfrac12\log N+O((\log\log N)^2)$, so its
logarithmic density, and with it its natural density where that exists, is at
most $1/2$, and no admissible set has density above $1-\epsilon$ for
$\epsilon<1/2$. Both answers are no.

## Written proof

Shisheng Li, [arXiv:2609.37471v1](https://arxiv.org/abs/2609.37471v1),
posted 28 September 2026, paper dated 30 September. `li.pdf` gives
property (P), Theorems 1 and 2, notation, §§2–3 and §§4.2–4.9,
pp. 1–5. The subject is the finite and infinite distinct-factor
questions, including the stated reciprocal-sum estimate. The two
subsets may intersect. No extremal constant conjecture is included.

## External premise

J. B. Rosser and L. Schoenfeld,
[Approximate formulas for some functions of prime numbers](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf),
Illinois J. Math. 6 (1962), `rosser-schoenfeld.pdf`, printed pp. 65
and 70. The constant $B$ is defined in (2.7). Theorem 5, (3.17)
and (3.18), gives the bounds on $\sum_{p\le x}1/p-\log\log x-B$
used in §§3 and 4 for $x\ge286$.
