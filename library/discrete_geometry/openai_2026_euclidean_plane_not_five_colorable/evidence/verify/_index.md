---
name: discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify
desc: Kernel replay and statement-fidelity records for OpenAI's two Lean theorems on the plane-coloring bounds.
created: 2026-12-04T05:25:00Z
updated: 2026-12-04T05:53:04Z
---

# discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/_index|..]]

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/replay_receipt|replay_receipt]]: Pinned build with the Steinitz–Bergström card's declarative configuration,
Comparator checks, empty-environment kernel replays and axiom checks of
OAI.EuclideanFiveColor.no_proper_five_coloring and
OAI.Problem160.properColoring_seven on 2026-12-04, passed at the first run;
the replay also compares the body of the definition Comparator takes as a
hole.

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/statement_fidelity/_index|statement_fidelity/]]: Independent statement-fidelity review and grading for the two Lean targets of OpenAI's plane-coloring formalization.

***

The records here check the part of the release's `lean/` folder held in the
[archive](../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/assets/openai_math_formalization.tar.gz)
on the card of
[[discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/_index|The Euclidean Steinitz–Bergström theorem]]
one step at a time. The replay receipt records its rebuild with that card's
configuration, Comparator's checks of
`OAI.EuclideanFiveColor.no_proper_five_coloring` and
`OAI.Problem160.properColoring_seven` against the release's challenges, their
kernel replays from an empty environment, which also compare the body of the
definition Comparator takes as a hole, and their axioms, on 2026-12-04; it
also records, by the outputs of two programs, that the held files are the
release's and that the imports of the challenges and the solutions stay inside
them and Mathlib. The statement-fidelity review compares the two statements
with Problem 508's Statement, the claim page's Claim and Covers paragraphs and
the card's Theorem 1.1 page.
