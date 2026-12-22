---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_643/report
title: "Problem 643 · Statement fidelity"
desc: |
  Review for Problem 643. The review covers the asymptotic estimate at each
  fixed positive uniformity with four distinct edges.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 643 · Statement fidelity

***

## Subject and independence

I reviewed the entire target `Erdos643.erdos_643.parts.i` as an
independent mathematical reviewer (GPT-6). This was a fresh, isolated
context. I did not construct the subject or previously build on it.
The subject was frozen on 2026-12-22 at 00:32 UTC and examined on
2026-12-22 UTC. The inputs are `subject.md` (problem, comparison claim
and result statement) and `Challenge.lean` (lines 52–100, registry
PALOMAR-2026-12-03-000039-v1). I tested the fixed positive uniformity
reading with simple hypergraphs and four distinct edges.

My allowed and actual reading was the frozen subjects and challenges for
Problems 569, 620 and 643 and their common `verification.md`. I left the
inputs unchanged. No outside search, author deliberations, other verdicts
or excluded communications entered this review. My independent reasoning
is below. The review covers the statement only, excluding proof validity,
builds and replay.

## Restatement

For natural $n,t$, consider all families of distinct $t$-subsets of an
$n$-element ground set. Exclude families containing four different edges
$A,B,C,D$ with $A\cap B=C\cap D=\emptyset$ and $A\cup B=C\cup D$.
Let $F(n,t)$ equal one plus the largest remaining family size.

For every fixed natural $t\ge1$, as $n$ tends to infinity through the
naturals the target says $F(n,t)/a_t(n)\to1$, where

- $a_1(n)=n$,
- $a_2(n)=n^{3/2}/2$,
- $a_t(n)=\binom{n}{t-1}$ for $t\ge3$.

The ratio is taken where the denominator is eventually positive. The
limit gives a relative error tending to zero separately for each $t$.

## Weakest steps

1. **Which objects count.** In `Challenge.lean` 67–68, `powersetCard`
   selects exactly the $t$-subsets of all $n$ labels. The next powerset
   selects their families. Uniformity follows directly, independently
   of the unused `IsUniform` predicate. Isolated vertices are allowed.
   Relabelling preserves all operations and sizes. Lines 55–58 require
   membership of each edge, disjointness within each pair, equal unions
   and all six inequalities. They impose no cross-pair disjointness.
2. **Forcing versus avoiding.** The filter in lines 68 and 78–79 keeps
   precisely the avoiding families. There are finitely many and the
   empty family always qualifies. If $M$ is their attained maximum edge
   count, a maximizer defeats every proposed threshold $q\le M$ for
   the condition "at least $q$". Every family of size at least $M+1$
   must contain the configuration. Thus $F=M+1$ is the least threshold
   even when it is unreachable. For $n<2t$ there cannot be a disjoint
   pair, so $F=\binom nt+1$, including $F=1$ for $n<t$.
3. **Relative scale.** Lines 83–87 use real division both for the
   coefficient and the exponent. The fallback branch uses ordinary
   $t-1$ on the remaining allowed domain $t\ge3$. The natural binomial
   is cast to the reals. Each scale is positive for all sufficiently
   large $n$ at fixed $t$. Thus the asymptotic equivalence at lines
   98–100, $F-a_t=o(a_t)$, is exactly convergence of the quotient to
   one. Zeros at small orders do not matter. The hypothesis excludes
   $t=0$ even though the answer function is defined there.

## Strongest attack

The opening wording does not spell out distinctness. Allowing repeated
edges would let a single disjoint pair witness the equations by reversal.
For $t=1$ and $n\ge2$ this would give threshold two. In the target every
union of two singleton edges determines its unordered pair uniquely,
so even all $n$ singletons avoid the pattern and $F=n+1\sim n$.
For general $t>0$ two disjoint pairs with the same union that share an
edge must also share its complement within the union. Hence two different
unordered decompositions necessarily use four distinct edges. This is
exactly the convention in `subject.md` 35–38 and 57–60.

For a positive test, take the two pairs $12,34$ and $13,24$ of two-element
edges on four labels. They share vertices across pairs and pass the
predicate. These are two different perfect matchings on four vertices,
whose union as a graph is a four-cycle. Conversely the opposite edges of
any four-cycle supply such pairs, even with extra edges present.

## Checklist

- **Quantifiers and scope.** Match. Every fixed positive $t$ is covered,
  including three. The limit is along all sufficiently large orders,
  without an exceptional subsequence or a one-sided limit.
- **Circularity.** Absent in the translation. The forcing threshold
  follows from a finite maximum without assuming its asymptotic value.
- **Model and convention changes.** Match. Simple families count edges
  once. Both decompositions use the same vertex union and distinct
  edges. Repetition would change the problem.
- **Finite and statistical overreach.** Absent. The concrete matchings
  test the definition only. No sampling or averaging is used.
- **Uniformity.** Match for fixed $t$ only. Cutoffs may depend on $t$
  and the error tolerance. Taking $t=n\ge3$ gives $F=2$ and scale $n$,
  refuting a uniform interpretation as $n$ grows.
- **Extremal conclusions.** Match. The object maximized is edge count
  and the least forcing count is exactly one larger, even at $t=1$.
- **Consequences and composition.** For fixed $t\ge4$ the separate
  exact formula in `subject.md` 32–53 would give the same leading term.
  Its binomial term divided by $\binom n{t-1}$ is $(n-t+1)/n$.
  The floor plus one is $O(n)$ against a polynomial of degree $t-1$.
  This comparison does not cover $t=3$, which the Lean target includes
  directly. Relative equivalence gives neither that exact formula nor
  the classification of extremizers. Even an extra unit is invisible
  on these diverging scales.
- **Computation.** Inapplicable. These are exact hand arguments with no
  numerical limits, enclosures or test harness.
- **Reproduction.** Inapplicable. There is no computational coverage
  claim, cached gate or rerun requirement.
- **Source and verdict fidelity.** Match to `subject.md` 10–28 and 57–70
  under the stated convention. The separate comparison claim is used
  only at its stated scope. No prior ruling is invoked.

## Premises

No local claim, ledger row or sibling result is consumed. There is no
acceptance order. I use the usual Mathlib interpretations of finite sets,
suprema, binomials, real powers and asymptotic equivalence. Imported code
was outside the read set. The comparison theorem is read as extracted in
`subject.md` only. The original source and proof are unread. Its truth
is unnecessary to identify the target or its scope.

## Verdict and grading

**refutation-failed** for statement fidelity. The target gives the full
estimate for each fixed positive $t$. It answers the question for $t\ge3$
and gives the leading terms for $t=1,2$. This verdict does not assess a
proof or imply an exact classification. Grading is left to a distinct
grader.
