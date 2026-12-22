# Problem 197

Frozen 2026-12-22 04:52:30 UTC. No native L-claims are consumed.

## wiki/problems/additive_combinatorics/E0197/_index.md

**Statement.** Can $\mathbb{N}$ be partitioned into two sets, each of which can
be permuted to avoid monotone 3-term arithmetic progressions?

## wiki/problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia.md

**Claim.** The GitHub account `humanfia` claims a Lean 4 proof that the answer
to [[problems/additive_combinatorics/E0197/_index|Problem 197]] is no. Its
theorem `erdos_197` states that there are no complementary sets
$A,B\subseteq\mathbb N$ with bijections $a:\mathbb N\to A$ and
$b:\mathbb N\to B$ such that neither sequence $a_0,a_1,\ldots$ nor
$b_0,b_1,\ldots$ has indices $i<j<k$ whose terms form an increasing or
decreasing 3-term arithmetic progression. Here $\mathbb N$ contains $0$. The
shift $n\mapsto n+1$ preserves 3-term progressions, so the same answer holds
for the positive integers, and the project's proof makes this shift. As in the
Formal Conjectures statement, a set is permuted by enumerating it as a sequence
indexed by $\mathbb N$, so both parts are infinite. A split with a finite part
is not in the Lean theorem, and excluding it is a minor completion: the other
part then contains every integer from some $N$ on, the terms of its
enumeration that are at least $N$ form, after a shift, a permutation of the
positive integers, and every permutation of the positive integers has a
monotone 3-term arithmetic progression, by Fact 3 of Davis, Entringer, Graham
and Simmons
([[../library/additive_combinatorics/davis_nd_permutations_containing_no_long_arithmetic_progressions/_index|source card]]).
The project's proof notes make the same exclusion in a sentence. Those notes
take limits of the two enumerations at scales tending to infinity and end in a
contradiction from a dilation-invariant average.

## Written subject

[humanfia, 3 December 2026 edition](https://github.com/humanfia/math/tree/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference).
The assignment was the opening and §§1–11 of
[`proof.md`](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/proof.md)
together with the mathematical notes from line 6 to the end of
[`corrections.md`](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/corrections.md),
omitting two formalization status qualifications. The formal development
and any project status material were outside scope.

The subject was the mathematical assertion above, including the shift
between conventions on zero and the finite-part case. The opening
argument on a tail supplies the needed case of Fact 3 directly. There
is no further specialized external theorem. The assignment includes
all nonstandard limit, approximation, stability and extraction steps
and the use of the partial and alternative arguments in the notes.
In §4 it includes both orientations and the choice of tolerance.
