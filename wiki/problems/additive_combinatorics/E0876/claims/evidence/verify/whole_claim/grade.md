---
name: problems/additive_combinatorics/E0876/claims/evidence/verify/whole_claim/grade
title: "Problem 876 — grade of the written proof review"
desc: |
  Grade for Problem 876. The two integral cases and the sharp power for recurring bounded gaps
  include both readings of the strict inequality and finite patterns.
created: 2026-12-22T05:14:56Z
updated: 2026-12-22T05:14:56Z
---

# Problem 876 — grade of the written proof review

***

**PASS.** I accept the verdict **refutation-failed** in [the whole-claim
report](report.md), including each conclusion below.

Graded 2026-12-22 05:09:07 UTC by an independent grader (GPT-6). I had a fresh,
isolated assignment and no part in authorship, review or prior use of the
result. The reviewer (GPT-6) records a separate fresh context, a fixed read
set, no author role and no excluded exposure. I checked the supplied subject
against the exclusions. It contains the mathematical questions, claim and
source boundaries, with no status, advocacy or prior verdict. I found no
evidence of contamination or unresolved conflict.

## Subject and contract

I read only the supplied contract, extraction, report and three source
excerpts. The freeze at 2026-12-22 05:02:10 UTC covers the Statement and
Formulation in
`wiki/problems/additive_combinatorics/E0876/_index.md` and the Claim in
`wiki/problems/additive_combinatorics/E0876/claims/2026_09_22_korsky.md`. The proof is
Korsky, Hexagon 2612.00286v1, pp. 1–7, Theorems 1.1–1.2 and §§2–4.
The report identifies the exact sources, conventions, examination date and
reading limits. Its restatement retains strict increase, positivity and
distinct earlier summands. It keeps slow variation explicit, as required by
the frozen claim and used in (1).

All ten checklist items have reasoned dispositions. The report rederives
three vulnerable steps, tests both constructions and checks the consequences
separately. Its strongest attack correctly distinguishes residue coverage of
a set from coverage of a subsequence and tests simultaneous repair for every
modulus. I found no consumed native claim, pending dependency or computational
step requiring reproduction.

## Checks of the conclusions

- **PASS — divergence.** For consecutive denominators $q<Q$, the small
  signed errors force each permitted step to be a positive multiple of $q$.
  The resulting monotone drift gives at least
  $\lfloor L^2/4\rfloor/(2Q)\ge1/(16q)$ per block of
  $L=\lceil\sqrt{Q/q}\rceil$ terms. The large-error case is stronger.
  Maximal dyadic choice gives enough blocks even for unbounded $Q/q$.
  Their total controls the integral over $[q,Q]$, and five successive
  denominators span a factor at least four, bounding repeated use of each
  dyadic interval.
- **PASS — the completeness step.** Disjoint translates give (2). With
  at most $d$ omissions, the scaled sequence satisfies
  $w_d=O(d^{11/10})$ and $w_{4w_d}=O(d^{131/100})$, contradicting
  $w_{4w_d}\ge2d^2$ for large $d$. Factoring by the stabilizer turns
  any residue failure into a divisor with at most $d-2$ exceptions.
  Maximality of $D$ excludes this for $W$. For $Y$ the finite list of
  possible divisors suffices because adjoining a prefix cannot decrease
  exception counts. Nonempty zero representatives follow from repeated
  prefix residues. The three remaining classes still have gaps $o(j^2)$,
  and $C$ retains $Y$ for all irrational rotations. Thus the same partition
  meets all three external hypotheses. Scaling back and adjoining the
  smaller odd-indexed term gives a forbidden sum of distinct earlier terms.
- **PASS — convergence.** The translated grid has a point within
  $1/(2u)$ of the target midpoint, and the rotation moves it less than
  $1/u$. The half-width is $2/u$. The summable tail precludes wraparound
  for any finite subset, and a fixed index shift preserves both gap bounds.
- **PASS — recurring bounded gaps.** Under the proposed little-oh bound,
  (2) gives $a_n\gg n^{\gamma-1}$. Disjoint groups from the unused index
  class yield integer averages whose prior sum dominates their next gap.
  Overlap of the translated subset-sum intervals then bounds successive
  subset-sum gaps. The selected pairs fill those gaps in the required
  residue class even for $d=1$. The lifts use disjoint terms, and positivity
  forces them all below the represented endpoint.
- **PASS — attainment.** The initial minimum exceeds the pattern diameter.
  In the following block any nonsingleton representation would need over
  $2m$ block terms, already too large by the cutoff $T$. The fill has
  order $m^{\gamma+1}$ terms and the total is $O(m^{2\gamma+3})$.
  Since $2\gamma+3=\gamma(\gamma+1)$, the bound on the total renews with
  a constant independent of the stage. The first large step occurs by
  index $2m$, giving a positive normalized limsup even for a singleton.
  The choice $P=\{0,1\}$ gives the unit gaps.
- **PASS — application.** Taking $F=1$ rules out $\Delta_n<n$ eventually,
  so no sequence meets it at every index. Infinitely many individual instances are
  possible. The logarithmic examples follow by substitution in the integral.

## Limits

I checked Bergelson and Simmons, arXiv:1507.02208v2, Definition 1.1 and
Main Theorem 2.1 (pp. 1, 9–10), at statement and application depth only.
Completeness for nonempty finite sums remains an external theorem. I checked
Cameron, *A Course on Number Theory*, supplied 20 April 2009 edition,
pp. 24–25, 31–32 and 34–36. The determinant and complete-quotient formula
give $1/(Q+q)<|q\theta-p|<1/Q$ independently of the erroneous strict
inequality for adjacent convergents on p. 35. This grade covers the supplied
written argument and exact problem readings. It makes no finding on arbitrary
irregular gap bounds, the reciprocal-sum question, historical priority,
formal verification or changes after the freeze.
