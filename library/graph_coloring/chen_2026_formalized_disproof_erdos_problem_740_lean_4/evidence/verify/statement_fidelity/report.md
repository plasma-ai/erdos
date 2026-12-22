---
name: graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/statement_fidelity/report
title: "Problem 740 statement fidelity"
desc: Independent statement review for Problem 740. The negative answer stands. Attribution of the specific witness to the type is refuted-as-stated.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 740 statement fidelity

***

## Subject and independence

I reviewed the type of `Erdos740Challenge.erdos_740` as an independent
statement reviewer (GPT-6). The subject was frozen and examined on
2026-12-21 UTC. The question is whether the type gives the full negative
answer for ordinary simple graphs and whether it states the particular
counterexample described in the result and claim. The mathematical checks
are below. No computation was used.

I read only the supplied assignment with these extracts, the external
challenge module and the review rules in `docs/verification.md`.

- Problem Statement in `wiki/problems/graph_coloring/E0740/_index.md`.
- Claim in `wiki/problems/graph_coloring/E0740/claims/2026_09_06_land.md`.
- Result Statement in `erdos_740.md` under
`library/graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/`
- External repository root file `Challenge.lean`, supplied unchanged for
  PALOMAR-2026-12-07-000014-v1. The external root file `Solution.lean`
  was a locator only.

I had a fresh context, no role in constructing the result and no prior
review material. I used the fixed extraction without changes. I saw the
inline comments and references in the module and disregarded them as
evidence. I received no excluded communications and made no outside search.
No requested statement was missing. Proofs, imported library sources,
toolchain, replay and standing were outside the supplied evidence.

## Restatement

Fix any Lean universe level u. The declaration negates a universal
proposition. In classical terms there are a type V in Type u, a simple
graph G on V with chromatic cardinal m at least aleph-zero, and a natural
number r such that every subgraph H of G satisfies the following implication.
If the graph on H's own vertices has chromatic cardinal m, then at some
vertex it has a closed walk which is a cycle of odd length at most r.
The same r works for every H of this G. Different universes need not share
a witness. There is no condition on the size of V beyond its universe.

Indeed, failure of the implication in the universal requires its infinite
cardinal hypothesis and a failed cutoff. Failure at that cutoff excludes
the conjunction of equality and avoidance for each H. Negating avoidance
gives a start vertex and closed walk satisfying both tests and failing
the strict lower bound. Conversely any such obstruction contradicts the
subgraph promised by the universal at that G and r.

## Weakest steps

1. **Attainment and comparison.** The set in `chromaticCardinal` contains
   precisely the sizes of same-universe palettes admitting a proper vertex
   coloring. A coloring assigns distinct values to adjacent vertices and
   need not use every value. The existential equality fixes the palette's
   cardinal and `Nonempty` requires an actual coloring to exist. The identity
   coloring works by looplessness, even on an empty graph. The cardinal
   order is well ordered, so the nonempty set has a least element equal
   to its infimum. A larger palette in another universe cannot improve
   this minimum. The used colors can be represented by the quotient of
   the vertices by equality of color, in the original universe. Restricting
   a minimum coloring of G gives a coloring of H, so failure of equality
   for an avoiding H means strictly smaller chromatic cardinal.

2. **Subgraphs and cycles.** A subgraph selects vertices and a symmetric
   subrelation of adjacency supported on them. Its coerced graph uses
   those vertices and those edges. Every ordinary subgraph supplies such
   data and conversely. In particular deleting one edge of a triangle
   keeps all three vertices and gives a path, which an induced-only test
   on those vertices would miss. A cycle traverses a nonempty closed trail
   without repeating vertices apart from closure. Starting at any vertex
   of an ordinary cycle gives such a walk, and reading the walk in order
   recovers the cycle. Chords do not invalidate it. Length counts edges.
   Zero is even, length one would require a loop, and going back along
   one edge is no cycle. Thus at r = 3 precisely triangles are forbidden.
   An odd length equal to r violates the strict inequality, as required.

3. **Domain and quantifiers.** In the problem's positive assertion one
   can substitute the chromatic cardinal of G for m. Conversely for each
   infinite m and G of that chromatic number the formal lower bound holds
   and equality with G gives equality with m. At r = 0, 1 or 2 the whole
   graph works. Its vertex subtype is in bijection with V preserving all
   edges, so colorings transport both ways. Adding zero to the domain
   cannot cause the negative answer. Even a real cutoff at least one
   would have the same test as its floor. Thus any formal obstruction
   answers the problem, and any ordinary obstruction in the specified
   universe defeats that universe's universal. A single instance suffices
   to defeat the unrestricted assertion. This does not require fitting
   every set into one fixed universe.

## Strongest attack and scope of the result

I tried to extract the second sentence of the result Statement by lowering
the failed cutoff to three. Avoidance gets easier as the cutoff decreases.
A pentagon avoids triangles but fails avoidance at five. Thus a guarantee
about all subgraphs avoiding short odd cycles at five does not by itself
cover all triangle-free subgraphs. The pentagon separates the predicates,
without purporting to be an infinite chromatic counterexample. A failed
cutoff propagates upwards. The declaration supplies no bound of three.

There is a second gap in specializing the conclusion. Strictly below an
unspecified infinite m need not mean countable. For example, at aleph-two
that comparison permits aleph-one. There is no binder fixing m to
aleph-one. The target also gives no continuum vertex count. Even adding
arbitrarily many isolated vertices within the universe preserves an
obstruction. The old graph still embeds, a coloring extends using one
existing color, and a subgraph retaining infinite m must still have m on
the old vertices since the remaining vertices are isolated.

In the other direction, at m equal to aleph-one and r equal to three,
strict decrease for every avoiding H is exactly countable colorability
of all triangle-free subgraphs. Aleph-one is the least uncountable
cardinal. A minimum palette of size at most aleph-zero embeds into the
naturals, and a coloring by naturals witnesses the bound directly. This
includes finite and empty subgraphs. Thus the specific graph described
in the claim would suffice for the result's first sentence and the
problem, irrespective of the continuum's size. Its claimed construction,
vertex count and provability in ZFC alone are separate matters. The type
does not identify a construction or certify a foundational reduction.

## Checklist

- **Quantifiers and scope.** Pass for the negative answer. No almost-all
  qualification or exceptional set is suppressed. Small cutoffs and the
  order of choices are checked above. Density and limits do not arise.
- **Circularity.** Pass for the translation. Neither the proposed graph
  nor the truth of the universal enters the equivalence. No induction or
  termination argument occurs.
- **Model and convention changes.** Pass under the interfaces below.
  The subgraph and cycle translations work both ways. There is no
  relaxation, averaging, convergence argument or axiom extension to
  classify by model class.
- **Finite and statistical overreach.** Inapplicable. No sampling,
  probability, correlated observations or finite extrapolation is used.
  Small graphs test distinctions only.
- **Uniformity and carried hypotheses.** Pass. Restriction and the
  whole-graph choice work at every size. No common bound on graph size,
  uniform cutoff, exchange of sums or finite inventory is assumed.
- **Extremal conclusions.** Pass. Attainment is checked in cardinals
  themselves, including the existence of a same-universe palette.
- **Consequences and composition.** Pass for the problem. Unsupported
  for the extra witness details as a reading of this target. The missing
  specializations and their conditional implications are given above.
- **Computation.** Inapplicable. There is no numerical range, enclosure,
  capped routine, arithmetic check or test harness requiring failure cases.
- **Reproduction.** Inapplicable. No rerun claim, cached gate, independent
  computation or replay result enters this judgment.
- **Source and verdict fidelity.** The first result sentence matches.
  The second goes beyond the type. No verifier quotation was supplied
  for review. Checking standing and quotations belongs to the grader.
  Verdict words below are written in full.

## Premises and limits

I read the statement and both local definitions in the challenge. I assume
the usual Mathlib interfaces for simple graphs, vertex colorings, subgraphs,
walks and cycles, natural parity and cardinal order as spelled out above.
The imports themselves were unavailable for inspection. I use classical
logic and ordinary cardinal arithmetic. There are no consumed ledger rows,
external proof lemmas or batch dependencies. The claim excerpt is a
comparison target only. The challenge body is a placeholder. No judgment
about the solution proof, imported implementation, axiom closure or replay
follows from this review.

## Verdict and grading

**Refutation-failed** for fidelity to the full negative answer to Problem
740 and the first result sentence. **Refuted-as-stated** for the reading
that the registered type itself specifies the second sentence's witness.
The defect concerns attribution to this declaration. The witness claim's
truth remains unassessed. Independent grading and any proof acceptance
remain separate. This review assigns no tier.
