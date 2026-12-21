---
name: number_theory/liu_2026_number_theory_notes
title: "Liu: Number theory notes and Lean proofs"
desc: |
  Peilin Liu's notes and Lean developments claim bounds for divisors in
  short intervals, powerful parts of consecutive integers and squarefree
  gaps. Other notes concern rational and integral distances, sums of powers
  and Sidon sets.
license: unstated
created: 2026-12-20T02:30:32Z
updated: 2026-12-21T04:14:37Z
---

# Liu: Number theory notes and Lean proofs

[[number_theory/_index|..]]

[[number_theory/liu_2026_number_theory_notes/erdos_145|erdos_145]]: Liu's Lean theorem states convergence of the normalized squarefree gap
moment for every real exponent at least zero and a real cutoff.

[[number_theory/liu_2026_number_theory_notes/erdos_145_corollary_2|erdos_145_corollary_2]]: Peilin Liu claims a positive finite limit for each normalized moment of
the gaps starting at squarefree integers up to a real cutoff.

[[number_theory/liu_2026_number_theory_notes/erdos_145_theorem_1|erdos_145_theorem_1]]: Peilin Liu claims locally uniform convergence of the joint complex moments
of consecutive squarefree gaps on intervals of any fixed power length.

[[number_theory/liu_2026_number_theory_notes/erdos_208_part_i|erdos_208_part_i]]: Peilin Liu claims that for each positive exponent the gap following a
squarefree integer is at most that power of the integer for all large
starting points.

[[number_theory/liu_2026_number_theory_notes/erdos_212|erdos_212]]: Liu claims that a planar set whose distances lie in one finitely
generated real field is nowhere dense. For an infinite set he states
that some line misses at most four points or some circle at most three.

[[number_theory/liu_2026_number_theory_notes/erdos_213|erdos_213]]: Liu states that planar sets with integer distances, no three points
on a line and no four on a circle have uniformly bounded size.

[[number_theory/liu_2026_number_theory_notes/erdos_213_theorem_1|erdos_213_theorem_1]]: Liu claims a bound of order $r^7$ over a fixed real number field when
each point sees at most $r$ square classes and every line and circle
misses enough points.

[[number_theory/liu_2026_number_theory_notes/erdos_323|erdos_323]]: Liu claims a near-linear lower bound for the number of distinct sums of
$k$ nonnegative $k$th powers up to $x$ and an asymptotic formula when
there are fewer summands.

[[number_theory/liu_2026_number_theory_notes/erdos_323_lean|erdos_323_lean]]: Liu's Lean theorem states both lower bounds on the number of distinct
sums of nonnegative powers, using a sieve and a multiplicity bound.

[[number_theory/liu_2026_number_theory_notes/erdos_324|erdos_324]]: Liu claims that each fixed $d\ge9$ admits one threshold for the step
that works for all positive multiples of $d$ and all unit classes.

[[number_theory/liu_2026_number_theory_notes/erdos_367|erdos_367]]: Peilin Liu claims an upper exponent $r/(r-1)+o(1)$ for the product of
the $r$-full parts of consecutive integers and a lower bound with a
squared logarithm for three or more powerful parts.

[[number_theory/liu_2026_number_theory_notes/erdos_367_lean|erdos_367_lean]]: Liu's Lean theorem states the upper bound $n^{2+o(1)}$ for the product
of the powerful parts of any fixed number of consecutive integers.

[[number_theory/liu_2026_number_theory_notes/erdos_367_parts_ii|erdos_367_parts_ii]]: Peilin Liu's Lean argument for the failure of the quadratic bound uses
triples with arbitrarily high powers of five dividing the middle term.

[[number_theory/liu_2026_number_theory_notes/erdos_757|erdos_757]]: Liu claims the optimal Sidon proportion is $5/9$ in finite real sets
where every four points determine at least five positive distances.

[[number_theory/liu_2026_number_theory_notes/erdos_782|erdos_782]]: Liu states explicit bounds in terms of a uniform genus-two point
bound for quasi-progressions and Hilbert cubes of integer squares.

[[number_theory/liu_2026_number_theory_notes/erdos_782_lean|erdos_782_lean]]: Liu's Lean development states that square quasi-progressions have bounded
length at each fixed width and cubes of squares have bounded dimension.

[[number_theory/liu_2026_number_theory_notes/erdos_873|erdos_873]]: Liu claims that one block length for each positive exponent gives
the strict bound for every sequence at every positive threshold.

[[number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1|erdos_873_theorem_1]]: Liu claims that every positive reciprocal moment of the lcm of k
consecutive terms tends to zero uniformly over increasing sequences.

[[number_theory/liu_2026_number_theory_notes/erdos_885|erdos_885]]: Liu's Lean development claims a negative answer by bounding the smaller
side of a rectangle of square sums.

[[number_theory/liu_2026_number_theory_notes/erdos_885_corollary_2|erdos_885_corollary_2]]: Liu claims that for all sufficiently large $k$, no $k$ distinct positive
integers have $k$ common factor differences.

[[number_theory/liu_2026_number_theory_notes/erdos_885_theorem_1|erdos_885_theorem_1]]: Liu claims an absolute bound on the number of common factor differences
of three distinct positive integers.

[[number_theory/liu_2026_number_theory_notes/erdos_886|erdos_886]]: Liu claims a bound depending only on $\epsilon$ for the divisor count
in the strict upper interval of length $n^{1/2-\epsilon}$.

[[number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|erdos_886_theorem_1]]: Liu claims a uniform bound on the number of divisors of $n$ in a closed
interval of relative length $n^{-\delta}$.

[[number_theory/liu_2026_number_theory_notes/erdos_887|erdos_887]]: Liu claims an absolute divisor bound in every fixed fourth-root window
once $n$ is at least the eighth power of the coefficient.

[[number_theory/liu_2026_number_theory_notes/erdos_931|erdos_931]]: Liu claims finiteness of the pairs of disjoint blocks of lengths
$k\ge\ell\ge3$, in that order, whose products have the same prime divisors.

[[number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|erdos_931_power_separation]]: Liu claims that for fixed ordered lengths the start of the second block
eventually exceeds a fixed power greater than one of the first index.

[[number_theory/liu_2026_number_theory_notes/erdos_931_proposition|erdos_931_proposition]]: Liu claims that two complex polynomials of equal degree and ordered
leading coefficients must be affinely related if the preimages of two
integer intervals differ by at most one point.

[[number_theory/liu_2026_number_theory_notes/erdos_935|erdos_935]]: Peilin Liu claims affirmative answers to all three questions of Problem
935, with an upper bound from a moving binary form and a lower bound
from a Pell sequence.

[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_i|erdos_935_parts_i]]: Liu's Lean theorem states the eventual $n^{2+\varepsilon}$ bound on
the powerful part of a fixed block of consecutive integers.

[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_ii|erdos_935_parts_ii]]: Liu's Lean theorem states an infinite limsup for the ratio of the
powerful part to $n^2$, using a Chebyshev polynomial recurrence.

[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_iii|erdos_935_parts_iii]]: Liu states a zero limit for the powerful part divided by $n^{\ell+1}$
for every fixed $\ell\ge2$.

[[number_theory/liu_2026_number_theory_notes/erdos_935_theorem_2|erdos_935_theorem_2]]: Liu claims an upper bound of $n^{2+\varepsilon}$ for the powerful part
of a product over a fixed number of distinct shifts of subpower size.

[[number_theory/liu_2026_number_theory_notes/erdos_936|erdos_936]]: Liu claims that beyond the fifth iterate of exponentiation with base two
at $3\cdot10^{15}$, neither neighbor of $2^n$ or of $n!$ is powerful.

[[number_theory/liu_2026_number_theory_notes/erdos_943|erdos_943]]: Liu claims $O_\varepsilon(N^\varepsilon)$ ordered representations of
$N$ by two positive powerful summands for every $\varepsilon>0$.

[[number_theory/liu_2026_number_theory_notes/erdos_943_theorem_1|erdos_943_theorem_1]]: Liu claims a uniform bound on representations of $N$ as a sum of two
powerful integers for which the product of the squarefree parts away
from $N$ exceeds $N^\delta$.

***

Peilin Liu,
[number-theory-notes](https://github.com/peilinliu66-dev/number-theory-notes/tree/408ba48498f5bb07c29dd7352c6378887fac37f5)
at its revision of 15 December 2026. The companion Lean 4.34.1 repository,
[jsp-000737-lean](https://github.com/peilinliu66-dev/jsp-000737-lean/tree/b9d5d0840dff05ca21088735f99836291af8c8a6)
at its revision of 13 December 2026, is titled *Short intervals between
divisors and sums of powerful numbers*. Its README credits Liu with the
proofs, OpenAI Codex with assistance and Formal Conjectures with the
statements and definitions adapted for Lean. The Markdown notes discussed
here are each marked version 1, 13 December 2026. The JSP numbers refer
to the Justin Sun Prize. Liu's
[JSP-000737 submission](https://github.com/TheJustinSunPrize/awards/pull/5777)
opened on 12 December 2026 UTC.

**Divisors.** In `JSP-000737.md`, Liu counts each prime only once in
a height inequality for tuples of divisor ratios. Theorem 1 claims a
bound depending only on $\delta>0$ for the number of divisors of $n$ in
$[X,X(1+n^{-\delta})]$ for any $X>0$. Corollaries 2 and 3 specialize it
at $\sqrt n$ for
[[../wiki/problems/divisors/E0886/_index|#886]] and
[[../wiki/problems/divisors/E0887/_index|#887]]. In Lean the same bound,
`ShortDivisors.short_interval`, enters the count of consecutive blocks
whose least common multiple falls below a threshold
in [[../wiki/problems/integer_sequences/E0873/_index|#873]] and the
pointwise upper bound on representations as a sum of two powerful numbers
in [[../wiki/problems/diophantine_problems/E0943/_index|#943]].

**Consecutive integers.** Liu distinguishes the product of the powerful
parts in [[../wiki/problems/arithmetic_functions/E0367/_index|#367]] from
the powerful part of the product in
[[../wiki/problems/diophantine_problems/E0935/_index|#935]]. The Lean
argument for [[../wiki/problems/integer_sequences/E0145/_index|#145]]
uses `Consecutive.upper` from the latter proof to control long squarefree
gaps. It states convergence of the single-gap moments for all real
exponents $\alpha\ge0$. The note also treats joint moments in short
intervals. A separate note claims the subpower gap bound in part (i) of
[[../wiki/problems/integer_sequences/E0208/_index|#208]].

**Squares and distances.** The notes on quasi-progressions and Hilbert
cubes in the squares
([[../wiki/problems/diophantine_problems/E0782/_index|#782]]) and on
common factor differences
([[../wiki/problems/divisors/E0885/_index|#885]]) use curves of genus two.
Both Lean arguments use `SquareGrid.integer_bound`, which states that if
every sum of an element of $A$ and an element of $B$ is a square, the
smaller of the two finite sets of integers has bounded size. The planar
notes claim that a set with rational distances is
nowhere dense ([[../wiki/problems/distance_problems/E0212/_index|#212]])
and that a set with integral distances, no three collinear and no four
concyclic, has bounded size
([[../wiki/problems/distance_problems/E0213/_index|#213]]).

**Arithmetic inputs.** The notes draw on OpenAI's unrefereed *The abc
conjecture* and *Vojta's conjecture and strong Bombieri–Lang*. In
[[../wiki/problems/diophantine_problems/E0936/_index|#936]], Liu uses
effective $abc$ to claim a common cutoff beyond which all four numbers
$2^n\pm1$, $n!\pm1$ fail to be powerful. Liu invokes a truncated height
inequality for disjoint blocks with the same prime divisors in
[[../wiki/problems/diophantine_problems/E0931/_index|#931]] and strong
Bombieri–Lang to construct a Sidon polynomial in
[[../wiki/problems/diophantine_problems/E0324/_index|#324]].
The note on sums of like powers also uses strong Bombieri–Lang. It claims
both lower bounds in [[../wiki/problems/diophantine_problems/E0323/_index|#323]]
and an asymptotic formula when the number of summands is less than the
exponent. The separate
[Erdos323 development](https://github.com/peilinliu66-dev/number-theory-notes/tree/4806cba98f15e64781335a06422da12e14761411/Erdos323)
states the two lower bounds and credits OpenAI Dot with additional
formalization.

**Sidon subsets.** For [[../wiki/problems/additive_bases/E0757/_index|#757]],
*Five ninths for Sidon subsets of $(4,5)$-sets* claims the sharp proportion
$5/9$ by bounding the size of a transversal of the three-term progressions.
Theorem 1 is the same in
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/db012ce289bc6803402d1827601ba7cb976285fb/JSP-000621.pdf)
of 14 December and version 3 of 15 December. In version 3 the test for
marked edges in §8 allows the degree-three point to be the center of $F$,
a case addressed in §14. The separate
[Erdos757 development](https://github.com/peilinliu66-dev/number-theory-notes/tree/13a5f699f19ba3d0d8a31c215eca3cff9426f656/Erdos757)
credits Open Problems Lab with the upper bound and the transfer from
transversals to Sidon subsets.

**License.** The notes state no license, and GitHub's record of the
collection names none. The companion repository and the two separate Lean
projects each carry the Apache License 2.0 in their own `LICENSE` file.
The terms were read on 2026-12-20. No file of this source is held.

**Read status.** The passages read on 2026-12-20 cover the notes' main
statements and their citations, the Lean READMEs and selected declarations.
For JSP-000621 the reading covered pages 1 and 20 of version 1 and pages 1,
20, 33 and 39–40 of version 3, as well as the version 3 TeX source. The
result pages give the scope of each statement check. No proof was verified
here and no Lean development was built or replayed.
