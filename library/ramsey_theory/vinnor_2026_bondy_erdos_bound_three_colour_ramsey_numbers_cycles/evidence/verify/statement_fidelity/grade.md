---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/statement_fidelity/grade
title: "Problem 556 — Statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 556.
created: 2026-12-22T04:48:08Z
updated: 2026-12-22T04:48:08Z
---

# Problem 556 — Statement fidelity grade

***

**PASS** for the accompanying `report.md` (examined by the reviewer on
2026-12-22 at 03:55 UTC). The entire type of `Erdos556.erdos_556` matches
the modified Statement, the claim and the result page. Coverage is partial
if the first Statement includes triangles.

## Subject and independence

I graded the report on 2026-12-22 at 03:57 UTC as a separate, fresh-context
grader (GPT-6). I had no part in the source formalization, the preparation
of the challenge or the review. I read only the supplied report, verification
guide, license and frozen subject of 2026-12-22 at 03:51:09 UTC, including
the following extracts and comparator files.

- `wiki/problems/ramsey_theory/E0556/_index.md`, lines 25–38, both statements.
- `wiki/problems/ramsey_theory/E0556/claims/2026_12_14_vinnor.md`, lines 32–34.
- Under `library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/`,
  `theorem_1.md`, lines 19–23, and the full files
  `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json`.

The independent reviewer (GPT-6) records isolation from authorship and
challenge preparation, the unchanged inputs read and no excluded exposure.
The supplied extracts contain the mathematical targets and provenance.
I found no outside advocacy, earlier ruling or other independence defect.

## Grounds

The report restates the quantifiers, checks all ten Erdős checklist items,
derives the three necessary equivalences and gives a counterexample to the
broader reading. I checked each point against the definitions.

- `Statement` and `RamseyCycle` quantify over every natural length at least
  four, then every colouring of exactly `4 * n - 3` vertices. Subtraction
  cannot truncate in this range. The witnesses may depend on the colouring.
  `Vertex` and `Color` provide the required finite sets. Symmetry in
  `Coloring` makes restriction to unordered edges well defined. Every edge
  colouring extends by arbitrary diagonal values, even if it omits colours.
- In `HasMonoCycle`, injectivity excludes repeated vertices, and `next`
  traverses all positions, taking the last to zero. For these lengths every
  tested pair is off the diagonal. One colour must work for every edge.
  There is no test on chords. A simple monochromatic cycle gives the
  required injection by following it once, and any witness gives such a copy.
- For each length, forcing a cycle at the stated size makes the set of
  forcing sizes nonempty, so its least element exists and satisfies the
  bound. Conversely, restriction to a subset of that least size preserves
  admissibility and the resulting cycle persists in the host. This uses no
  Ramsey theorem or other unverified premise.
- At length three the bound gives nine. In the report's five-block example,
  a red triangle cannot fit inside a block. Either other colour would need
  three distinct blocks forming a triangle in a five-cycle. The complement
  of the pentagon is itself a five-cycle, so neither is possible. The
  omitted case is a real obstruction, excluded explicitly by the modified
  Statement and both source extracts describing the claim.

## Limits

The configuration selects this one theorem against `Erdos556.Main`. Its
empty definition list supplies no evidence that the solution uses identical
definitions. The challenge contains a proof placeholder. This grade covers
only statement fidelity. It certifies no proof, build, axiom audit, replay,
or agreement with the solution module and grants no tier.
