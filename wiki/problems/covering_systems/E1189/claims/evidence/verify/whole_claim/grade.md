---
name: problems/covering_systems/E1189/claims/evidence/verify/whole_claim/grade
title: "Problem 1189 written proof grade"
desc: |
  Grade for Problem 1189. For fixed cardinality the theorem gives a
  logarithmic count asymptotic, the exact maximum modulus, bounds on the
  minimum, the order of the reciprocal sum and an infinite divisor family.
created: 2026-12-22T05:10:00Z
updated: 2026-12-22T05:10:00Z
---

# Problem 1189 written proof grade

***

**PASS** for [report.md](report.md). I accept **refutation-failed** for
the opening assertions, parts (i)–(v) and the stated consequences of
Theorem 1.1 in the size-$k$ formulation, with the independent arguments
in the report and the source limits below.

## Subject and independence

The independent grader (GPT-6) worked in a fresh context, separate from
the authors and the independent reviewer (GPT-6). I had no part in
developing the subject or review. I read only the frozen assignment,
verification contract, report and supplied excerpts. The reviewer records
a fresh refutation charge, no prior participation, the frozen reading set,
the exclusions and no exposure. The assignment contains the mathematical
context needed for the application. I found no excluded advocacy, sibling
verdict or evidence of contamination.

The extraction frozen 2026-12-22 04:56:46 UTC identifies the Statement and
Formulation of `wiki/problems/covering_systems/E1189/_index.md` and the Claim
of `wiki/problems/covering_systems/E1189/claims/2026_07_28_pickhardt.md`.
I checked *Irreducible Covering Sets*, Paratelligent version 1,
pap_N4zQ0x6W, 22 July 2026, pp. 1–17 through §9 excluding §1.1 and Remark
4.1, against the report dated 2026-12-22. I also checked the supplied
arXiv:1904.04806v2 pp. 1–4, 17–21 and arXiv:math/0601017v2 pp. 1–4.

## Contract and external premises

The report restates all quantifiers, the distinction between sets and
systems, and the precision of the estimates. It addresses all ten audit
items, rederives three vulnerable steps, preserves a concrete failed
source estimate and explains why the theorem survives. Its dependency
and verdict sections distinguish claims checked from proofs checked.
There is no native claim, batch ordering, open hypothesis or computational
leg. The decimal bound follows from finite series inequalities. No
executable reproduction is due.

Balister et al. Theorem 1.1 supplies the unrestricted upper count.
Their footnote 2 uses minimality of a fixed collection of progressions.
Their Theorem 2.4 states Simpson's bound including its integer form.
The digit map fixes exactly the initial segments specified by each
modulus, and the lcm ensures that every coordinate is fixed somewhere.
Thus the geometric hypotheses hold for a minimal subcover at **its own**
lcm. I accept those two results as external statements. The full upper
bound proof, Simpson's original paper and the appendix proof were outside
the extracts. Sun's Definitions 1.1 and 1.2 and Theorem 1.4(i) support
primitivity at the stated odd primes. Sun's proof was outside the extract.
The prime number theorem, Bertrand's postulate and the Chinese remainder
theorem suffice in the supplied forms.

## Independent checks

**Frame estimate.** In Balister et al. (20) put $x=2e$. Then
$1<xa_e<2$ eventually, so only $p=2$ contributes. Even just $f=1$ and
the odd primes $q-1<a_1/a_e$ give $\gg e/\log e$ in the inner sum.
The proposed uniform bound is $O(e/\log^2 e)$. The untruncated
substitution in (21) also divides by zero at $x=1/a_e$. The report
correctly bypasses both problems.

For $e\le\sqrt x$, the prime counts and first moments at $xa_e$,
weighted and normalized as in the report, are dominated by $O(a_e^2)$
since $xa_e\ge x/(e+1)$. Above that cut, both normalized tails are
$O(\log x/\sqrt x)$ by summing $e^{-2}$. This proves the two limits for
$A,H$ without a uniform prime number theorem error term. Removing the
same prime costs at most $\log(1+y)$ per tag. Partial summation against
$A$ with weight $y/\log y$ yields coefficient $\tau/2-\tau/6$ before
the factor $\tau$ from $H$. Thus the log count has coefficient
$\tau^2/3$ in units of $x^3/\log^2 x$, while the normalization has
coefficient $\tau^{3/2}/4$. The claimed ratio follows. Equality of two
ordinates would force consecutive positive integers to be perfect
powers of a common degree above one unless the reduced exponents are
both one. Hence a single jump of size $p-1<x=o(n(x))$ suffices even
when the target size is reached exactly.

**Distinct sets.** In Lemma 5.3 the fixed nonzero digit identifies the
tag. The greatest fixed coordinate is recoverable even from its modulus.
Bertrand gives enough profiles within each coordinate, and at the last
one $2^{\pi(P)-1}\ge P$ for $P\ge7$ leaves room to exclude the center.
The falling factorial and center exclusion lose $O(k\log k)$ in the
log count. The new binary tags in (8.6) split the uncovered multiples
of $N$ by valuation. They differ from the progressions in the proof of
Proposition 5.1, but old private points lift with all new digits zero.
The odd part ensures the largest modulus recovers the old center for
fixed padding length. Lemma 6.2 costs at most another $2\log(k!)$ by
the reverse choice on one period. Both losses are lower order. For
irreducibility the number of tags at prime $q$ is bounded by
$(q-1)v_q(L)$ for subset lcm $L$. With the full center, properness
supplies the bound directly. This rules out all reassigned subcovers.
In the opposite direction, one minimal system per irreducible set
injects into the unrestricted count.

**Small moduli and reciprocal sum.** The consecutive prime weights
leave no gap in the subset sums by Bertrand. The available extra weight
is asymptotic to $9P$, exceeding the deficit below $2P$. The squarefree
count follows by summing over square divisors with total floor and tail
errors $O(\sqrt X)$. The sine product calculation gives the stated
density, and even the weaker bound above one half suffices after
discarding at most $4\pi(4q)$ candidates. Each prescribed prime power
uses one terminal slot and excludes at most one candidate. Their lcm
is $N/P$. With center $P$, either a terminal slot is unused or the
subset has full lcm. This supplies the needed capacity in both cases.
The $O(P^2)$ first-level estimate applies only off the terminal block.
A selected $q\asymp B$ can force $Pq^2\asymp P^2\log P$. The combined
bound still gives $O(k\log^2 k)$ and the power estimate follows with
the elementary lower bound. Including all squarefree $d<q$ in the
indicated blocks retains distinctness and gives mass $\gg\log P$.
The factorial argument for (7.3) controls higher powers and floor
losses separately by $O(m)$. The harmonic upper bound has the same
order.

**Boundaries.** For $F(L)\le3$ the six listed lcms exhaust the
possibilities and none has $F(L)+1$ nonunit divisors. A pure power
of two fails the same test at any size. An odd prime factor forces
$L/2^{F(L)}\le3/4$, giving $n_k\le3\cdot2^{k-3}$. The equality
family leaves three residues after its binary classes, covered by the
three extra moduli in the specified parity cases, including $k=5$.
The subset counts at $a\le r-2$, $a=r-1$ and $a=r$ verify
Simpson's obstruction. This proves attainment and
finiteness and allows the minimum bound to absorb finitely many small
sizes. The introduction's necessity assertion fails on the full
five-element example, but Lemma 3.1 uses only sufficiency for proper
subsets.

For $2^{p-1}p$, primitivity forces full lcm, then Simpson forces
$2p-1$ classes, the entire divisor inventory. The direct construction
also works since the $p$ mixed moduli cover every residue modulo $p$
on the surviving multiples. At a smaller mixed lcm,
$2a+1\le a+p-1$ for $a\le p-2$. The odd part distinguishes infinitely
many examples.

## Wording and scope

The theorem on p. 2 explicitly requires an odd prime. The extracted
Claim leaves $p$ unqualified, and Sun's cited theorem states primitivity.
At $p=2$ the proposed family would be $\{2,4\}$ and would fail. The
judgment above covers the theorem as printed. It applies to the page
summary once the semicolon before “the fifth part” becomes a period,
the last clause becomes the following sentence and the clarification is
disclosed.

> The fifth part deduces from Sun's primitivity theorem and Simpson's
> bound that for every odd prime $p$, the divisors greater than one of
> $2^{p-1}p$ form an irreducible covering set.

This is a correction to the description of the cited theorem. A changed
formal statement would require a fresh review. The result gives a
logarithmic count asymptotic and bounds on the minimum. It leaves exact
enumeration and the general exact minimum open here. The grade covers
neither a cutoff formulation of the reciprocal maximum nor historical
attribution beyond the supplied results.

Graded 2026-12-22 05:06:36 UTC.
