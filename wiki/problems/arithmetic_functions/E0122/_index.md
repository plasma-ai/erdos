---
name: problems/arithmetic_functions/E0122
title: Problem 122
desc: |
  Asks for which number theoretic functions $f$ the shifted values $n+f(n)$
  cluster unboundedly in short intervals infinitely often.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T01:53:06Z
---

# Problem 122

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0122/claims/_index|claims/]]: The 3 claim pages of Problem 122, one per claimant's result; the problem's standing derives from them.

***

**Statement.** For which number theoretic functions $f$ is it true that, for any
$F(n)$ such that $F(n)/f(n)\to 0$ for almost all $n$, there are infinitely many
$x$ such that

$$
\frac{\#\{ n\in \mathbb{N} : n+f(n)\in (x,x+F(x))\}}{F(x)}\to \infty?
$$

**Statement (modified).** For which number theoretic functions $f$ is it true
that, for any $F(n)$ with $F(n)\to\infty$ such that $F(n)/f(n)\to 0$ for almost
all $n$, there are infinitely many $x$ such that

$$
\frac{\#\{ n\in \mathbb{N} : n+f(n)\in (x,x+F(x))\}}{F(x)}\to \infty?
$$

**Notes.** The erdosproblems.com wording (accessed 2026-09-04; page last edited
2026-04-01) fails in two ways that the thread records. The erdosproblems.com
revision of 2026-04-01 replaced $f(n)/F(n)\to0$ by $F(n)/f(n)\to0$ after thread
comments of 2026-03-26 and 2026-03-27 showed that the earlier wording fails for
every $f$: a fast-growing $F$, say $F(x)=x$, satisfies it and keeps the ratio
bounded. The curator agreed on 2026-03-27 that [Er97] and [Er97e] carry the
inverted ratio as a typo, while noting that [Er97] explicitly has the width of
the interval tend to infinity faster than the normal order of $f$, so the
correction there is more than a typo. A thread comment of 2026-07-24 shows that
the current wording, read literally with $x$ a positive integer and $F$
real-valued, fails for every positive-integer-valued $f$: $F(x)=1/x$ has
$F/f\to0$, and $(x,x+1/x)$ contains no integer, so the count is zero for every
$x$; that is a thread comment, not a claim. The change adds $F(n)\to\infty$: in
[Er97] the width of the interval tends to infinity. The phrase "infinitely
many $x$ such that the ratio tends to infinity" is read as a limit along a
sequence of $x$: some short intervals receive many more values of $n+f(n)$ than
their length. The erdosproblems.com commentary adds that [Er97] considers only
$f$ growing more slowly than $(\log n)^{1-c}$ for some $c>0$.

The curator's reading, which this page follows, is not what [Er97] prints.
Problem 2 of [Er97] runs from the last eight lines of p. 155 to line 5 of
p. 156, and it differs from the erdosproblems.com wording in three ways. First,
its $F$ is not a width. It is the normal order of $f$: the function $f$ is one
"which has a normal order $F(x)$; i.e. for almost all $n<x$,
$(f(x)/F(x))\to0$" (p. 155, lines 3 and 2 from the foot). A normal order has
ratio tending to $1$, so the printed limit is a misprint inside that
definition and is not a condition on a width. Second, the width is another
function, $h$, and it outgrows the normal order where erdosproblems.com's width
is small against $f$: Erdős writes of "an interval $(u,u+h(u))$ where $h(u)$
tends to infinity faster than does $F(x)$" (p. 156, lines 1 and 2). Third, the
assertion is that such intervals exist, and no width is quantified
universally: "we can in fact prove that there is, for infinitely many $x$, an
interval" in which the number of integers $n+f(n)$, "divided by $h(u)$, tends
to infinity" (p. 155, last line, to p. 156, line 4). The passage asks no
question. It reports this for the number of distinct prime factors and for the
number of divisors, and adds that "it probably fails for $\phi(n)$ and
$\sigma(n)$" (p. 156, lines 4 and 5); "for which number theoretic functions
$f$" is the framing of Bloom's catalog. In the comment of 2026-03-27 the
curator takes erdosproblems.com's $F$ to be Erdős's width, and offers the
reading with reserve: "I think this is the correct interpretation". [Er97e] was
not read for this
page. The one copy located, in the digital collections of Japan's National
Diet Library, opens only to registered readers, so what this page says of
[Er97e] rests on Bloom's catalog and on the curator's comment.

The two readings answer different questions. Erdős's printed property is the
existence, for infinitely many $x$, of intervals whose widths tend to infinity
faster than the normal order of $f$ and whose normalized counts tend to
infinity. It holds for $\omega$, by the proof of [EPS97] Theorem 1, as the
Current assessment shows. For $\tau$ it is reported, and the search the
Current assessment records found no published proof. For $\phi$ and $\sigma$,
which lie outside the passage's hypothesis of slow growth and are of size
about $n$, it fails for a plain reason once the width outgrows $n$: at most
$u+h(u)$ integers $n$ have $n+f(n)<u+h(u)$, so the normalized count is at most
$1+u/h(u)$. The modified Statement asks instead whether, at every width that
tends to infinity and is small against $f$ for almost all $n$, the normalized
counts tend to infinity along infinitely many $x$. Under it the December 2026
claim shows that none of $\omega$, $\Omega$, $\phi$, $\sigma$ and $\tau$ has
the property. The two do not conflict, and for $\omega$ both hold. The reason
is the exceptional set: a width of the modified Statement need not be small
against $f$ on a set of density zero, where it may be very wide, and Erdős's
intervals, which are asserted only at infinitely many places, can all lie
there. Greater width alone would not reconcile the two, since a wide interval
with a large normalized count contains a narrower one with a large normalized
count.

**Status.** Open. One reading of the modified Statement has an accepted
partial answer. The reading: $f$ is real-valued and nonnegative, the locations
$x$ are real, the width $F$ tends to infinity, "almost all" means outside one
set of natural density zero that serves every accuracy, and the ratio is
unbounded on every tail. In that reading
[[problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai|Plasma AI's Lean development]],
public since 2026-12-01, decides these functions: $\omega$, $\Omega$, $\phi$,
$\sigma$ and $\tau$ do not have the property, and neither does any
nondecreasing positive integer-valued function that tends to infinity;
functions with the property exist below every growth bound; and a function
with no admissible width, such as a bounded one, has it vacuously. It also
gives a condition on the counts at integer starts and integer widths that is
equivalent to the property. That condition follows from the definitions and
decides no function by itself, so the question, which functions have the
property, is answered in part. The claim does not address the
erdosproblems.com wording, without $F\to\infty$, which read literally fails
for every positive-integer-valued $f$, as the Notes record; widths required to
be monotone; or the intervals that Erdős reported for $\tau$ and $\omega$,
with which one admissible width with bounded ratios is compatible. The
reading's two conditions, a width that tends to infinity and one exceptional
set of density zero, were first stated publicly, as far as the development's
README knows, in an open pull request to formal-conjectures of 28 September
2026; by the same README this page's modified Statement first appeared on 8
October 2026.

The claim is accepted as a partial claim. This corpus built its Lean proof and
replayed it in the kernel on 2026-12-02; a graded statement review found that
the Lean statements say what the claim says; and a second graded review, of
the claim as an answer to the whole question, found that it answers the
question in part, which is why it is recorded as partial. Bloom's catalog
labeled the problem OPEN (page last edited 2026-04-01), and its proof-claims
tab carried no entry. Of the two earlier claims, one is rejected and one
stays pending.
[[problems/arithmetic_functions/E0122/claims/1997_01_01_erdos_pomerance_sarkozy|Erdős's report of a proof for the divisor and prime-divisor counting functions]]
is rejected as answering a variant: it concerns the property that [Er97]
prints, which the Notes give, and not the modified Statement. The
[[theory/number_theory/L34_exceptional_widths_for_omega/_index|Plasma AI counterexample]]
of October 2026, at tier 1 on the project's own review and grade, answers the
$f=\omega$ case negatively in the same reading; it is recorded on
[[problems/arithmetic_functions/E0122/claims/2026_10_19_plasma_ai|its claim page]],
whose outside sign-off is outstanding, and the Lean development's $\omega$
theorem formalizes its construction.

**Source.** [erdosproblems.com/122](https://www.erdosproblems.com/122), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #122,
https://www.erdosproblems.com/122.

**References.**

- [EPS97] Erdős, Paul and Pomerance, Carl and Sárközy, András, On locally
  repeated values of certain arithmetic functions. IV. Ramanujan J. (1997),
  227-241. Library home:
  [[../library/arithmetic_functions/erdos_1997_locally_repeated_values_arithmetic_functions_iv/_index|erdos_1997_locally_repeated_values_arithmetic_functions_iv]].
- [Er97] Erdős, Paul, Problems in number theory. New Zealand J. Math. (1997),
  155-160.
- [Er97e] Erdős, Paul, Some of my favourite unsolved problems. Math. Japon.
  (1997), 527-537.

**Formalization.** Plasma AI's separate Lean development
([[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/_index|card]])
states the property of the modified Statement, in one precise reading, and
eight theorems about it from Mathlib alone, and proves them. On 2026-10-07 the
formal-conjectures tree had no statement file for the problem, and
erdosproblems.com's external database entry recorded no formalized statement.
The development's README says that an open pull request to formal-conjectures
of 28 September 2026 states the problem with a growing width, without a proof.
Neither was read again here.

## Current assessment

The derived standing is open, with one accepted partial claim in the reading
the Status paragraph gives. Erdős's report that he, Pomerance and Sárközy can
prove a property of $\tau$ and $\omega$ is on
[[problems/arithmetic_functions/E0122/claims/1997_01_01_erdos_pomerance_sarkozy|its
claim page]], rejected as answering a variant: the property is the one [Er97]
prints and not the modified Statement's. Erdős expected it to fail for $\phi$
and $\sigma$.

Known results. For $f=\omega$, [EPS97]
([[../library/arithmetic_functions/erdos_1997_locally_repeated_values_arithmetic_functions_iv/_index|card]])
proves results at single widths only: its Theorem 1 gives, for every large
$x$, some $n\le x$ with more than $c(\log x)^{1/2}(\log\log x)^{-1}$ values
$m$ satisfying $m+\omega(m)=n$, and its proof (Section 3, p. 235) gives an
interval of width about $((\log x)/\log\log x)^{1/2}$, more than a quarter of
whose points $n$ have $n+\omega(n)$ in one interval of width about
$(\log\log x)^{1/2}$. The erdosproblems.com commentary and the curator's
comment of 2026-03-27 state this for every point of the interval, which is
more than the proof shows. Each fixes one width $F$ and
settles no instance of the property, which quantifies over every $F$; the
curator wrote on 2026-03-27 that the results Erdős describes do not really
appear in that paper. No publication of the reported proofs for $\tau$ or
$\omega$ was found on 2026-10-07 in the erdosproblems.com page, remarks and
five-comment thread, the [EPS97] card or the formal-conjectures tree.

Erdős's printed assertion for $\omega$, which the Notes give, follows from the
proof of that Theorem 1. Write $t_x=[\frac15(\log x/\log\log x)^{1/2}]$, as in
the paper's (3.1). The proof finds $n\le x$ and more than $t_x/4$ integers
$i\le t_x$ for which $n+i+\omega(n+i)$ lies in one interval $J$ of length
$2c_4(\log\log x)^{1/2}$ (pp. 235 and 236). Its $n$ is divisible by $t_x$
primes greater than $t_x$, so $n\ge t_x^{t_x}$. Let $u$ be the left end of $J$
and $h(u)=(\log\log u)^2$. Then $u\le2x$ and, for large $x$,
$\log\log u\ge\frac12\log\log x$, so $(u,u+h(u))$ contains $J$ and holds more
than $t_x/4$ values $m+\omega(m)$. The count divided by $h(u)$ is therefore at
least $t_x/(4(\log\log 2x)^2)$, which tends to infinity, while
$h(u)/\log\log u\to\infty$ and $u\to\infty$ with $x$. The same proof gives
intervals narrower than the normal order as well, so it does not choose
between the two directions. This derivation is this corpus's own and has no
filed review; it takes the paper's Lemma 2 as published. It concerns the
source's property and settles no instance of the modified Statement.

The
[[research/leads/exceptional_widths_shifted_omega/_index|exceptional-width construction]]
gives a complete author argument against the $f=\omega$ instance of the
literal modified statement. Its
[[theory/number_theory/L34_exceptional_widths_for_omega/_index|claim L34]]
constructs $F\to\infty$ with $F(n)/\omega(n)\to0$ on a density-one
set while bounding the normalized count by $7$ at every sufficiently
large real location. Enlarging widths on the exceptional set is crucial.
L34 has independently graded tier 1 standing, with the
[[research/leads/exceptional_widths_shifted_omega/evidence/verify/width_counterexample/_index|whole-conclusion review and its limits retained]].
The historical report asserts another property, which the Notes give; this
result does not adjudicate its unpublished proof. No full classification or
whole-problem closure follows.

Plasma AI's Lean development of December 2026
([[problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai|claim page]])
claims more, under the same reading of the modified Statement: real locations,
and one exceptional set of natural density zero. For a nonnegative $f$ it states
a necessary and sufficient criterion: $f$ has the property exactly when, for
every $C\ge2$, some $L,m\ge1$ make the set of integer starts $u$ at which every
integer width $w$ with $L\le w\le f(u)/m$ receives more than $Cw$ values have
positive upper density. It states that $\omega$, $\Omega$, $\phi$, $\sigma$ and
$\tau$ do not have the property, that functions of arbitrarily slow growth do,
and that no nondecreasing positive integer-valued function tending to infinity
does. Its $\omega$ case formalizes L34. Its README states the criterion as new
to its authors' knowledge, after a search of 25 November 2026 whose scope the
claim page gives. The claim is accepted as a partial claim. This corpus read
the Lean statements clause by clause against the claim page and did not read
the proofs;
it built the development and replayed the eight theorems from an empty kernel
environment on 2026-12-02
([[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt|receipt]]),
and a
[[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|graded statement review]]
of the same day, graded on 2026-12-03, found that the Lean statements say what
the claim says. The
claim does not address the erdosproblems.com wording, widths required to be
monotone, or the intervals Erdős reported for $\tau$ and $\omega$, so it does
not adjudicate the 1997 report either. The question asks which functions have
the property. A second graded review, of the claim as an answer to that whole
question, found that it answers it in part; the claim is recorded as partial,
and the standing stays open.

**What a full answer would need.** The Statement asks for which number
theoretic functions $f$ the property holds. The criterion of the December
2026 claim is equivalent to the property and decides no function by itself.
What is decided, in the reading above, are the five functions $\omega$,
$\Omega$, $\tau$, $\sigma$ and $\phi$, the nondecreasing positive
integer-valued functions, the functions with no admissible width, and the
slowly growing examples. A full answer in the same reading would be any one of
the following.

1. A theorem that decides a natural class containing the classical functions,
   for instance every additive and every multiplicative function of a stated
   standard kind. The five functions above are its first cases. The largest
   prime factor, the generalised divisor functions $\tau_k$ and the number of
   representations as a sum of two squares are natural tests, and the results
   on this page decide none of them.
2. A condition on $f$ itself, such as a concentration or a collision
   condition, that can be checked for a given function without redoing the
   count that defines the property.
3. With either of these, at least one function of the classical kind that has
   the property, or a proof that none has it.

A full answer would also state its conventions: that $f$ is nonnegative, and
that "almost all" means natural density. Under logarithmic density the class
of functions with the property is a different one:
[[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/grade|the second review's grade]]
gives a function that has the property under natural density, vacuously,
because it has no admissible width, and does not have it under logarithmic
density. Ideally a full answer treats both.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/erdos_1997_locally_repeated_values_arithmetic_functions_iv/_index|erdos_1997_locally_repeated_values_arithmetic_functions_iv]]
- [[../library/arithmetic_functions/erdos_1997_locally_repeated_values_arithmetic_functions_iv/lemma_1|erdos_1997_locally_repeated_values_arithmetic_functions_iv / lemma_1]]
- [[../library/arithmetic_functions/erdos_1997_locally_repeated_values_arithmetic_functions_iv/theorem_1|erdos_1997_locally_repeated_values_arithmetic_functions_iv / theorem_1]]
- [[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/_index|plasma_ai_2026_density_criterion_growing_interval_widths]]
- [[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/arithmetic_functions_not_clustering|plasma_ai_2026_density_criterion_growing_interval_widths / arithmetic_functions_not_clustering]]
- [[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/review|plasma_ai_2026_density_criterion_growing_interval_widths / evidence/verify/full_scope/review]]
- [[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/slow_growth_and_monotone|plasma_ai_2026_density_criterion_growing_interval_widths / slow_growth_and_monotone]]
- [[../library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/width_classification|plasma_ai_2026_density_criterion_growing_interval_widths / width_classification]]

<!-- END problem library links -->
