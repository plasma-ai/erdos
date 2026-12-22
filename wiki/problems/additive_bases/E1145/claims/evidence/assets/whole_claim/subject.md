# Problem 1145

Frozen 2026-12-22 04:22:08 UTC.
The contract is `docs/verification.md`. No native L-claims are consumed.

## wiki/problems/additive_bases/E1145/_index.md

**Statement.** Let $A=\{1\leq a_1<a_2<\cdots\}$ and $B=\{1\leq b_1<b_2<\cdots\}$
be sets of integers with $a_n/b_n\to 1$.

If $A+B$ contains all sufficiently large positive integers then is it true that
$\limsup 1_A\ast 1_B(n)=\infty$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-04. On this
page $1_A\ast 1_B(n)$ is read as the number of ordered pairs
$(a,b)\in A\times B$ with $a+b=n$, so the question asks whether, once every
sufficiently large positive integer has such a representation, the
representation count is unbounded; this reading is made here, not on
erdosproblems.com.

## wiki/problems/additive_bases/E1145/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md

**Claim.** The authors claim infinite sets of positive integers $A$ and $B$
whose increasing enumerations satisfy $|a_i-b_i|\le5\sqrt{b_i}$ for all
$i\ge1$. Every $n\ge16384$ lies in $A+B$, and at most $47005$ ordered
pairs in $A\times B$ sum to any given integer. Thus $a_i/b_i\to1$ while
the limsup of the ordered representation count is finite, a counterexample
to [[problems/additive_bases/E1145/_index|Problem 1145]].

## Written proof

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[Balanced additive complements with bounded representation functions](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.tex),
November 2026, supplied as howe.tex. The subject is Theorem 1.1,
all three quantitative conclusions and the implication for the question.
The final everywhere-covering formulation is included for context.
The introductory references describe the question and related constructions.
