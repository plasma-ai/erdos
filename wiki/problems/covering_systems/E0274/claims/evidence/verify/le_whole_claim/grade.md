---
name: problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/grade
title: "Grade of the independent review of Problem 274, Theorem 1"
desc: |
  PASS for the refutation-failed verdict on Le's bounded theorem with
  the referee's reconstructions. Errors in ancillary claims do not enter
  the proof.
created: 2026-12-23T00:49:42Z
updated: 2026-12-23T00:49:42Z
---

# Grade of the independent review of Problem 274, Theorem 1

***

**PASS** as mathematical review evidence for the bounded outside claim.
My independent verdict is **refutation-failed** for the theorem with the
reconstructions specified below. No native tier is assigned.

## Subject and independence

I graded [review.md](review.md) and its [checker](util/referee/check.py) and
assets, frozen 2026-12-23 UTC, on 2026-12-23 UTC. The [assignment](../../assets/le_whole_claim/assignment.md)
pins the external revision, exact extraction, references and software.
The commissioner confirmed the source cut and identity of the frozen
delivery. I compared both assignment copies and checked my working copy
against the frozen delivery before execution.

The independent referee and the separate grader were both GPT-6, in
distinct fresh contexts, with neither involved in authorship. I used only
the specified packet, submission, governing rules, workflow instructions,
GAP installation, local tools and my own work. The assignment, referee's
disclosure and commissioning record agree. The referee resumed its own
context after interruption without mathematical feedback. I found no
excluded exposure. The expressly included line 66 of
Lemma X in `shell/NONSOLVABLE.md` mentions a negative control. I rule
that incidental detail immaterial even if treated as exposure. It was
part of the lemma's scope warning. No log was supplied, no finding
requires the reported test ratios, and it did not direct the principal
attack on extensions or weaken the charge.

## Independent judgment

The report contains the required restatement, three rederivations,
substantial attempted refutations, source and software limits, ten
verdicts, computation and rerun instructions. I checked the entire
extracted paper and six notes, the cited Lean interfaces selectively as
text, and all referee checker sources. The following are my audit findings.

1. **Quantifiers and scope pass.** For every finite non-solvable group of
   order at most 40319, a partition into at least two left cosets has
   two distinct positions with equal subgroup indices. The residual is
   nontrivial. The 191 cores exclude the trivial perfect group.
2. **Circularity passes.** The derived series stabilizes, quotient
   induction decreases order and the prime-index exclusions use previously
   settled groups of orders 6720 and 10080. No native premise is consumed.
3. **Model and conventions pass.** Universality means containment in the
   subgroup. Local indices multiply by quotient indices. Non-universal
   parts fill entire fibers collectively, giving $|T|=r\nu$. Disjoint
   pieces in a fiber have non-coprime local indices by the subgroup product
   formula. Thus class costs can be summed over fibers. Universal parts
   alone descend with all positions and indices intact.
4. **Finite coverage passes.** All positive multiples of each eligible
   core order give 2596 pairs, 61 below 1440. Maximal-subgroup multiples
   cover every proper index in the 55 enlarged inventories. A certificate
   on an enlarged set restricts to the actual indices. No sampling enters.
5. **Uniformity passes.** Geometric summability permits the shift bounds.
   Multiplying a block with gcd $g$ by $t/\gcd(g,t)$ places it in the
   earlier shift $t$ of the same or encompassing up-set. For the joint
   bound, the overlap contains the lcm times the intersection. In the
   mixed argument the increasing slice cost and decreasing reciprocal
   density factor have nonpositive covariance by conditioning on each
   prime exponent. This proves the divisor factor for all slices.
6. **Extrema pass.** The infinite shell strictly outweighs its finite
   set of distinct indices, including at factor one. The finite criterion
   needs a strict inequality. I independently checked both the upper
   bounds and attainment of all 52 finite maxima and six refined maxima.
7. **Composition passes.** For the centerless core of order 10080 the
   centralizer either supplies a direct complement or gives a faithful
   conjugation action. Pullback from the outer four-group exhausts the
   three other index-two extensions and gives none at index three.
   A transitive image of a perfect group on two or three points is
   impossible. This justifies excluding the unique prime-index class
   after the fiber argument. The 76 ordinary and three refined index
   tests exclude partitions directly. The other 2456 census rows reduce
   to quotients of order at most 671.
8. **Computation passes.** I checked the exact arithmetic, product masks,
   enumeration, pruning and integer limits. In separate tests changing
   the equality control to demand strict inequality under optimized
   Python and raising a deliberate GAP error with its quit-on-break
   option each gave exit 1.
9. **Reproduction passes.** The full replay regenerated the data and
   matched both retained tables. The independent comparison below also
   confirmed every row, including the strict and equality boundaries.
10. **Source and verdict fidelity pass for the theorem.** I compared the
    supplied PDF text extractions with fresh text extraction, without
    visual inspection. Margolis and Schnabel v1, page 1, Theorem A applies
    strictly below 1440, including to the quotients. I rely on its statement.
    Sun v2, pages 4, 6, 8 and 9, gives the stated Theorem 3.1 interface
    with trivial bottom subgroup and solvable quotient. The referee's
    cyclic divisor count and prime-index induction independently prove it.
    Menon v1, pages 3 to 5, 9 and 10 and references 17 and 18, supports
    the cited identities with the qualifications in the report. F1 follows
    directly. Menon's main theorem is unnecessary. I checked the PerfGrp
    chapter 1 coverage and access conventions. Catalogue completeness,
    realizations, GAP routines and ordinary execution remain trusted.

## Replay and independent comparison

From a writable copy of this directory with GAP set to the path of
GAP 4.16.1 including PerfGrp 1.0.0, run the following commands.

~~~sh
export GAP
python3 -I -B util/referee/check.py --quick
python3 -I -B util/referee/check.py
python3 -I -B util/grading/check.py
~~~

I used Python 3.15.3 and Apple Clang 21. The referee commands exited
zero. The full run took about five minutes and returned interval totals
308, 856 and 1371, with 195306405 successful-case triples and maximum
up-set count 887. The supplemental check takes a few minutes. I ran its
[GAP generator](util/grading/orbits.g) and [Python verification](util/grading/check.py)
in two stages, passing the freshly generated lines to the same parser and
verification function. The listed entry point runs both stages together.
It uses the referee's core table after the full regeneration above.

I enumerated ordered blocks by insertion, built all up-sets by unions of
principal filters, and tested the finite ratios by multiplication with
totient counts. Omitting overlap gives an upper bound, so only comparisons
that could tie or beat the target need the exact overlap. The maximum
was $3671/3780$. For the refined test, $HK=G$ exactly when $K$ acts
transitively on the right cosets of $H$. The independent orbit counts
reproduce every forbidden-pair count. I first allowed two indices whenever
some representatives coexist. For the 531-class group this gives
$3659/5040$. Testing simultaneous choices and branching on omissions from
an infeasible subset reduces it to $81/112$. Every feasible selection
must omit such a member. All six exact results match the report.

## Limits

The PASS covers the submitted mathematical route with the referee's
explicit split certificates, extra slice coefficients, independent finite
searches and corrected qualifications. The short paper alone omits those
details. Its count of 21 obstructions is false, with 455 in the two census
intervals through 20000 and another 11 below 1440. Its blanket automorphism
claim fails at the two quotient-order-one entries. The citation, Frattini,
mixed-constant and endpoint caveats in the report do not enter the proof.
The order-40320 diagnostic concerns only the specified screens. This grade
does not certify the author's programs, any Lean build or kernel replay,
solvable groups in general, larger orders or a solution of the full problem.
The report, grade, code and inputs need to remain available together for
durable reliance.
