---
name: problems/integer_sequences/E0538/claims/evidence/verify/whole_claim/grade
title: "Problem 538 — grade of the fixed-cap review"
desc: |
  Grade of the independent review of the fixed-cap argument.
created: 2026-12-22T05:33:48Z
updated: 2026-12-22T05:33:48Z
---

# Problem 538 — grade of the fixed-cap review

***


**PASS.** The whole-claim report in `report.md` supports **refutation-failed**
for the two finite bounds, the complete written derivation and its application
to the fixed-cap claim and modified problem.

## Subject and independence

I graded the report on 2026-12-22 at 05:31:29 UTC as an independent grader
(GPT-6). I had a fresh isolated assignment and no role in the proof or review.
I read only the supplied `subject.md`, `derivation.md`, `report.md` and
`verification.md` (the copy of `docs/verification.md`). These four local names
are relative to this grade. The review identifies its examination as
2026-12-22 05:27:56 UTC.

The packet frozen at 2026-12-22 05:25:53 UTC identifies the Statement and
Statement (modified) in `wiki/problems/integer_sequences/E0538/_index.md`
and the Claim in
`wiki/problems/integer_sequences/E0538/claims/2026_07_15_snyder.md`
as extracts of 2026-12-22 04:57:20 UTC. The proof is the supplied snapshot
proposed for
`wiki/problems/integer_sequences/E0538/claims/evidence/assets/whole_claim/derivation.md`.

The assignment charges refutation of the whole proof and its application.
The reviewer (GPT-6) reports a fresh isolated context, no authorship,
construction or prior use, the unchanged three permitted texts as the entire
reading set, and no excluded exposure. The packet contains the mathematical
target and source identifications without standing prose, private advocacy
or other verdicts. I found no indication of contamination. The extra attacks
and counts can all be derived from the allowed material. This judgment rests
on the supplied texts and the reviewer's disclosure.

## Contract and premises

The report identifies the exact subject, states both inequalities and
preserves the quantifiers, integer product domain, positive primes and
distinct pairs. It gives findings on all ten problem-specific checklist
items. In particular it separates finite from eventual assertions, checks
uniformity in the layer, tests the transfer to pairs and computes bounds in
the normalized reciprocal weight. It addresses circularity, exceptional
sets, correlated events, realizability, composition and source limits.
The inapplicability of computational and reproduction checks is justified.
The three rederivations, concrete attempted refutations, premise accounting,
full verdict and limitations are present. This is one noncomputational review.

I traced the premises through the consequences as well as the main bounds.
There are no native claims to check for standing or ordering. The target
defines a finite maximum using positive integer factorization alone.
The proof uses the stated elementary background. The field, prime estimates
and construction are derived in the text. The report correctly records the
historical paper, outside claim beyond the extract, report and formal archive
as unread. None supplies an inference. There is no unverified antecedent
needed for the fixed-cap conclusion.

## Independent mathematical checks

**Labels and selection.** Adjoining roots by irreducible quotients reduces
the unsplit degree. The derivative of $X^q-X$ is $-1$ in characteristic
three. Its roots are closed under field operations by iterated
cubing. This gives the required $q$ elements for $2k\le q<6k$, $q\ge9$.

I counted maps with a prescribed full-support kernel line. For $d=k-1$
there are $(q-1)^d$ candidate lines. Killing a fixed line costs a factor
$q^{-d}$. The induced uniform map between $d$-dimensional spaces is
invertible with probability $\prod_{j=1}^d(1-q^{-j})$, so the successful
events for distinct lines are disjoint. The independent scalar equation
has $q^d-1$ nonzero solutions out of $q^{d+1}$. This gives exactly the
reviewer's probability. In the row calculation the line fraction is
$(q-1)^k/(q^k-1)$, cancelling the $1-q^{-k}$ factor and giving the same
answer. The lower factors $1/2,3/4,4/5$ suffice for $1/(4q)$.

Given favorable labels, the mixed equation has a nonzero coefficient
$c_i a_i$, hence $q^{d-1}$ solutions, each with one bad scalar. This holds
also for $d=1$. The outside labels are conditionally independent, so the
chance of avoiding all exclusions is
$(1-q^{-2})^{2k^2-k}\ge1-(2k^2-k)/q^2\ge1/2$.
The expected density exceeds $1/(48k)$, sufficient for $1/(64k)$.

**Attack and cap.** The four columns in the report have all pairwise
determinants nonzero. Both proposed relations have square value $3=0$ and
mixed value $1-1=0$. Thus the four quotients of $210$ would all survive
a favorability-only test, but every triple fails selection at the fourth
column. In general three different omissions give three distinct isotropic
lines by full support. In a basis on two such lines the third forces the
mixed entry to vanish since $2ab\ne0$. The resulting zero restriction is
precisely what selection excludes.

For a squarefree support of size $k\ge2$, the retained fraction is
$|\mathcal F|k!/M^k\ge(1-(k-1)/(4k))/(64k)\ge1/(128k)$.
Summing with positive reciprocal weights gives an actual coloring meeting
the bound despite overlaps. In the report's collision example $15$ and
$10$ can both occur at $30$, whereas $6$ repeats a color. Generally a
collision forces deletion from a fixed pair. Distinct colors give injective
deletions. A prime square or a prime above $N$ forces the sole possible
deleted prime. The layers of $1$ and the primes obey the cap directly.
Since $\Omega(pa)=1+\Omega(a)$, layers cannot compete at a product.
Nonpositive products and $1$ have no representations.

**Mass and application.** Truncating each prime exponent at $N$ covers
$[N]$, so $\log\log(N+1)\le\log H_N\le2P_N$. Restricting pairs to
$p\le N$ gives $S(A)P_N\le rH_{N^2}$ and the stated upper bound.
On $(2^j,2^{j+1}]$ the product of the primes divides the central binomial
coefficient with top index $2^{j+1}$. Its binary logarithm is at most
$2^{j+1}$, giving at most $2/j$ in reciprocal weight. Including $2$
and using $H_L\le D$ gives $P_N\le5D/2$, also at $N=2$.

The unique square extraction and telescoping bound give $W\ge H_N/2$.
As a cross-check, multiples of prime squares have weight at most
$H_N\sum_p p^{-2}$. The term for $2$ is $1/4$, and odd primes contribute
at most $\sum_{i\ge1}1/(4i(i+1))=1/4$ since $(2i+1)^2>4i(i+1)$.
Counting multiples of each prime charges the tail above $16D$ at most
$H_NP_N/(16D)\le5H_N/32$. The remaining $11H_N/32$ exceeds the required
quarter. Dividing that quarter by $128\cdot16D$ yields $H_N/(8192D)$,
which also implies the weaker additive-$4$ consequence.

The maximum $V_r(N)$ exists over a finite nonempty family. Integral pair
counts justify flooring $r$. The cap-two construction works for every
$r\ge2$. Eventually $D\le2\log\log N/\log 2$, so the lower bound gives
$V_r(N)\log\log N/\log N\ge\log 2/16384$. The upper bound gives at most
$6r$ in these units because $1+2\log N\le3\log N$ eventually and
$\log\log(N+1)>\log\log N$. This proves the claimed fixed-cap order.

## Limits

This grade covers the supplied mathematics and its fixed-$r$ order
application only. It certifies no exact optimum, leading constant or
matching dependence on varying $r$. It does not assess attribution,
priority, outside acceptance, formal verification, or the filing and
continued identity of any repository copy.
