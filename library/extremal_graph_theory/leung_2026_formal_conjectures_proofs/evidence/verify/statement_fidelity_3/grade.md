---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity_3/grade
title: "Problem 620 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 620. The order of the guaranteed triangle-free set is for
  K₄-free graphs.
created: 2026-12-22T01:08:32Z
updated: 2026-12-22T01:08:32Z
---

# Problem 620 — Grade of the statement fidelity review

***

**PASS**. I sustain the **refutation-failed** verdict in `report.md` for
`Erdos620.erdos_620`. The declaration expresses the two-sided estimate in
the result Statement. It answers the full problem under the Formulation's
order-of-growth convention.

## Subject and independence

Graded 2026-12-22 01:06 UTC by an independent mathematical grader (GPT-6).
The independent reviewer (GPT-6) examined the 2026-12-22 01:01 UTC freeze
at 01:03 UTC that day. I had no part in authorship, preparation of the
subject or writing the review. I graded in a fresh context isolated from
that work. The reviewer records separate authorship, a fixed read set,
unchanged inputs and no excluded exposure. The supplied material gives
no indication of a conflict or contamination.

My allowed and actual reading for this problem was `verification.md`,
`subject.md`, `Challenge.lean` and `report.md`. I checked the comparison file
against the identifier supplied with the extraction. It matched. I used
the Statement and Formulation of
`wiki/problems/extremal_graph_theory/E0620/_index.md` and the Statement of
`library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620.md`
as extracted.

## Grounds for the grade

- **Induced subgraphs.** In `Erdos620.triangleFreeNumber`, the filter tests
  all triples using the original adjacency relation. Every vertex subset
  is eligible for the test, and the empty set passes. The finite supremum
  is an attained vertex count. The report's disjoint triangles distinguish
  this count from the one obtained by allowing edge deletion. The auxiliary
  `Erdos620.card_le_triangleFreeNumber` follows from the same filter and adds
  no hypothesis to the target.
- **The guaranteed size.** Relabeling by `Fin n` preserves cliques and
  cardinalities. The edgeless graph satisfies the four-clique exclusion,
  so `Erdos620.f` takes a minimum of a nonempty subset of $[0,n]$ even at
  $n=0$. For each graph the attainable sizes form the entire integer
  interval from zero to its maximum by vertex deletion. Intersecting
  those intervals gives exactly $[0,f(n)]$. At every sufficiently large
  order, all eligible graphs satisfy the lower bound and a minimizing
  graph witnesses the upper bound. The edgeless family would contradict
  the stronger universal upper estimate.
- **Scale and quantifiers.** `Erdos620.erdos_620.answer` puts the product
  $n\log n$ under the square root. The alternative $\sqrt n\log n$ in
  the contextual quotation differs by an unbounded factor. Both functions
  in the actual comparison are nonnegative on the tail $n\ge2$. The two
  big-O inequalities there admit positive constants on a common tail.
  Taking the reciprocal of the reverse constant gives the lower bound,
  and the same operation recovers the reverse inequality from the result
  Statement. The case $f(1)=1$ against a zero comparison value confirms
  why the threshold matters. No exact value at each order or asymptotic
  leading constant follows.

The report supplies a quantified restatement, explicit checklist findings,
independent derivations and counterexamples to plausible misreadings. Its
examples test the interpretation. The general deductions establish the
comparison without induction, statistical inference or a computational
premise. No local claim, external theorem or pending grade supplies a
missing step.

## Limits

This grade assumes the usual meanings of the imported operations.
The comparison theorem ends in `sorry`. The grade covers statement fidelity
only. It establishes no graph bound independently, verifies no historical
attribution, build, replay or proof, and confers no tier.
