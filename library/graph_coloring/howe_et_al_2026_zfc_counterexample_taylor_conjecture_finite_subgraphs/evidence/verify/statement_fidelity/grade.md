---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/grade
title: "Problem 736 — grade of the statement review"
desc: |
  Grade for Problem 736. The review finds a full negative answer in each
  arbitrary universe. The stronger target gives a graph of chromatic number
  aleph one. Any graph whose finite subgraphs occur in it has chromatic number
  at most the continuum. This excludes the successor of the continuum. The
  reading uses ordinary subgraphs and makes no claim about retaining a chosen
  witness when moving to a larger universe.
created: 2026-12-22T03:59:19Z
updated: 2026-12-22T03:59:19Z
---

# Problem 736 — grade of the statement review

***

**PASS for both targets.** The independent review in `report.md` meets the
whole-statement fidelity contract in `docs/verification.md` for a separate
Lean formalization. The challenge gives a full negative answer to Problem 736
under the ordinary universe-polymorphic reading. No correction is required.

## Subject and independence

I graded the report on 2026-12-22 at 03:49 UTC as an independent mathematical
grader (GPT-6). I had a fresh, isolated assignment and no part in writing the
statements, proofs or report. I used only the frozen packet and the report.
The independent mathematical reviewer (GPT-6) records a separate fresh
context, a charge to find a mismatch, no role in construction, unchanged
inputs and no excluded exposure. The stated reading matches the supplied
mathematical excerpts, guide and comparison files. I found no indication of
advocacy, prior verdicts or other contamination.

The subject was frozen on 2026-12-22 at 03:43:02 UTC. I checked the locators
in `report.md` against the subject sheet and the two selected declarations
against the supplied comparison files.

- `wiki/problems/graph_coloring/E0736/_index.md`, lines 26–28, and
  `wiki/problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`,
  lines 39–43, supply the question, claim and consequence.
- Under `library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/`
  the relevant passages are `theorem_1_1.md`, lines 17–21,
  `evidence/assets/comparator/Challenge.lean`, lines 18–60, and
  `evidence/assets/comparator/comparator.json`, lines 2–14.

## Grounds

- **PASS — `Erdos736.erdos_736` (49–53).** Negation covers the whole
  assertion. Classically, one graph of chromatic number exactly $\aleph_1$
  and one cardinal $m$ suffice for failure. The candidate graph may depend
  on both and must have chromatic number exactly $m$. The finite graph in
  each implication is the same on both sides. The two injections may differ.
  The host is the first argument of `ContainsCopy`, so the transfer goes
  from the candidate to the original graph.
- **PASS — `Erdos736.full_solution` (55–58).** A single eligible graph
  precedes all candidate vertex types and graphs. The bound is the continuum,
  independent of the candidate. The report correctly proves both directions
  of the transfer equivalence. The restriction of the candidate to any
  finite vertex set embeds there by inclusion. Conversely any finite copy factors
  through the restriction to its image. Preserving every edge of that
  restriction preserves every test edge. Extra edges are allowed and isolated
  vertices must remain distinct. Empty tests and arbitrary finite labelings
  introduce no exception. Thus `FiniteAgeIncluded` uses the stated ordinary
  subgraph convention. At the cardinal successor of the continuum the exact
  chromatic number required in the first target contradicts the bound in the
  second. No continuum hypothesis enters this deduction.

For both targets, `chromaticCardinal` takes an attained minimum. The identity
coloring of a loopless graph supplies a palette, and under choice the
nonempty set of possible cardinalities has a least element. Quotienting
vertices by equality of colors realizes the used colors in the vertex
universe. This also handles zero vertices and rules out an artifact from
oversized palettes.

The report tests the strongest scope objection explicitly. Both headers
use one arbitrary universe. A larger instance need not preserve a previously
chosen witness. The supplementary argument groups witnesses by their sets of
finite graph codes, so one violating candidate per realized set would suffice
to contradict the bound in a common universe containing those candidates.
That argument is conditional on the stated ambient interpretation with full
function spaces and subsets. The grade requires no cross-universe guarantee
for a specified witness.

## Contract and limits

The report restates both targets, covers all ten Erdos checklist items,
rederives the three vulnerable steps and explains the attempted refutation.
The implication between targets is conditional. No ledger row or external
proof is used as a premise. The standard Mathlib meanings and classical
choice are explicit. Computation and reproduction are inapplicable to this
mathematical comparison.

This grade covers statement fidelity alone. The challenge contains proof
placeholders. Its configuration selects the two targets but cannot establish
agreement of the solution's definitions, proof validity or axiom use. I did
not inspect the external solution or imported implementations, build or
replay anything, or establish derivability in ZFC. This grade confers no
tier and makes no determination about the separate replay requirement.
