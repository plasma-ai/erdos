---
name: problems/additive_bases/E0870/claims/evidence/verify/whole_claim/grade
title: "Grade of the mathematical review of Problem 870"
desc: |
  Grade for Problem 870. Koch disproves the implication when all
  representations count. The question about a growing disjoint count is
  separate.
created: 2026-12-22T04:13:54Z
updated: 2026-12-22T04:13:54Z
---

# Grade of the mathematical review of Problem 870

***

**PASS** for the whole of Koch's Theorem 1 and **PASS** for its application
to the all-representations question in Problem 870. I accept the verdict
**refutation-failed** on both. The answer to the stated question is **no**.

## Subject and independence

I graded the adjacent `report.md` on 2026-12-22 UTC. The subject frozen at
04:02:09 UTC that day comprises the following sections reproduced in `subject.md`.

- `library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1.md`,
  Statement
- `wiki/problems/additive_bases/E0870/claims/2026_11_30_koch.md`, Claim and
  Depends on
- `wiki/problems/additive_bases/E0870/_index.md`, Statement and Formulation

The proof is Koch, *Polynomially many representations in additive bases
without minimal subbases*, version 2.0, DOI `10.5281/zenodo.24667305`,
through the proof in section 5. The line numbers 1–154 refer to the extract
`koch.tex`. The original source ranges are listed in `subject.md`.

I am the independent GPT-6 grader, distinct from the author and the GPT-6
reviewer. I entered with a fresh context and no role in developing the
argument or writing the review. I read only the complete frozen packet,
including `verification.md`, the proof, all six supplied pages and the final
report. The reviewer's account of a separate fresh refutation assignment,
the recorded reading and the supplied extraction satisfy the exclusions.
I found no evidence of outside advocacy, prior judgments or other exposure.

## Grounds

The report restates all quantifiers and conventions, gives explicit findings
on all ten audit items, rederives three vulnerable deductions, and tests
the strongest attack against the actual random construction. It records the
assumptions, premise boundaries and verdict. I found no computational claim
requiring reproduction and no native L-claim requiring a standing check.
I checked the theorem before its application and found no missing implication.

1. **Initial sample.** For $v\le k-1$, eliminating a largest coordinate
   costs $O(m^{-\alpha})$, leaving expected count
   $O(m^{v\theta-1})=O(m^{-\eta})$. Disjoint tuples give summable
   matching tails. A maximal matching covers all solutions, so the shorter
   equation bounds the total count. Only integer all-ones lists are needed
   for vertex degrees. The report correctly separates its additional
   real-coefficient argument from Koch's finite-list proof. On a dyadic grid,
   a basis of solution vectors determines the affine slice by coefficient
   sum one. The polynomial number of possible slices is absorbed by the
   chosen matching power. No repair of the theorem is required.
   The disjoint interior intervals give distinct subsets, and two different
   equal-sum sets have two private pivots, one per equation. This gives
   $\Delta=O(n^{\beta-\eta})=o(\mu)$ and a summable lower tail.
   The degree bound then gives the claimed matching.

2. **Prescribed sums.** Even with repeated labels the displacement form
   vanishes identically only for a full row. The forbidden forms occupy
   less than the whole grid, including when $k=3$. The size bounds exclude
   both $k$ fresh terms and protected sums with fewer than $k-1$ fresh
   terms. Every nonfull positive residual after $k-1$ fresh terms exceeds
   $D/2$. With fewer fresh terms the deficit forces a mark of at least
   $N/(2k^2)$. These bounds cover short sums and repeated unprotected
   values.

3. **Correlated damage.** I tested whether fixing protected summands could
   remove a random weight or a sum constraint. The protected choices are
   deterministic. Every balanced entry still needs sampling. The two pivots
   are a shared unprotected value and a balanced value outside the unprotected
   list. The second exists because $n\ne N$. Even if fixed protected
   values constrain that pivot, they only restrict the possible assignments.
   For a nonempty core outside the balanced set the exponent is at most
   $(2k-2)\theta-2=-2\eta$. The union over targets and cores precedes
   witness selection. From $K_0+2k$ supports through a vertex with equal
   pairwise intersection, at most $2k-1$ balanced sets meet that intersection.
   The remaining core is entirely unprotected, giving the forbidden disjoint
   remainders. This bounds incidence even after sampling. For disjoint
   supports the $K!$ divisor controls a possibly growing mean since
   $\beta-\eta<\xi<\beta$.

4. **Single unprotected value.** With at most $k-2$ fresh terms the
   expected number of sampled candidates is $O(N^{\beta-\rho})$.
   With $k-1$ fresh terms a dyadic block containing a residual starts
   at $u>D/4$ and contains only $O(u/D)$ distinct candidates by
   the bounded residue count. The expected count relative to $u^\beta$
   is $O(u^\eta/D)=O(N^{-\rho})$. Markov's bound survives the logarithmic
   union over blocks and summation over sites, even for thresholds below one.

5. **Final set.** Every final summand at $N_j$ belongs to $U_j\cup R$.
   Separated edits fix anchor membership before
   activation and prevent restoration of deleted marks. A balanced window
   meets at most one edit interval. The loss bounds therefore leave growing
   matchings at every large integer other than active sites, including
   inactive ones. Non-sites imply infinitude before activation is used.
   Infinitely many anchor sets then activate. Each gives a cover and a
   matching of size $d$, and forces length $k$. Finite deletions leave
   a surviving anchor and an untouched row eventually at active sites.
   Infinite deletions contain whole anchor sets infinitely often. This proves
   the cofinite criterion simultaneously for all subsets and all three
   conventions. Deleting one further point rules out minimality.
   Counting the distinct $k$-element subsets alone gives
   $r(n)/\log n\ge n^\gamma/\log n\to\infty$, independent of ordering.

## Premises and limits

I checked Zhao's Setup 8.1.1 and Theorem 8.2.2 (`zhao-115.png`,
`zhao-121.png`) for unequal independent probabilities, ordered overlaps
and $t=\mu/2$. Erdős–Rado Theorem I(i) (`er-85.png`, `er-86.png`)
directly permits sets of size at most $2k-1$ with $a=K_0+2k-1$.
Both are accepted at **claims checked** depth. Their proofs are outside
this grade. The report justifies Markov and first Borel–Cantelli in the
stated independent Bernoulli model.

The Erdős–Nathanson abstract and Problem 3 (`en-1.png`, `en-8.png`)
support the terminology distinction only. The fixed lower limit $d$
precludes eventual logarithmic growth of the disjoint maximum. This grade
covers the extracted written proof and its stated consequence. It leaves
the growing-disjoint-count question, the endpoint exponent, subsequent
source material and formal verification outside its scope.
