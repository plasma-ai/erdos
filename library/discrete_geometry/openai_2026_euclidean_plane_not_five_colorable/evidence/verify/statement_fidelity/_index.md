---
name: discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the two Lean targets of OpenAI's plane-coloring formalization.
created: 2026-12-04T05:28:13Z
updated: 2026-12-05T02:48:17Z
---

# discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/statement_fidelity

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/_index|..]]

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the Problem 508 targets, with
the verdict refutation-failed accepted, the partial scope found accurate
and no change to a page required; the report's optional rewording of one
Covers sentence is rejected.

[[discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-04 on whether the two Lean targets of
OpenAI's plane-coloring formalization say what the claim page of Problem
508 and the card's result page say: verdict refutation-failed, both
targets found faithful on every point, and the problem found answered in
part, by the bounds six and seven and not the value.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `PlaneColoring.lean`, `mathematical_subject.md` and the
reviewer's `assignment.md`. `Challenge.lean` is the release's statement file
for the first target, `ComparatorChallenges/EuclideanFiveColor.lean`, kept
under that name without change: it holds the definition
`OAI.EuclideanFiveColor.ProperColoring` and the statement of
`OAI.EuclideanFiveColor.no_proper_five_coloring`. `PlaneColoring.lean` is the
release's statement file for the second target,
`ComparatorChallenges/PlaneColoring.lean`: it holds `OAI.Problem160.Plane`, the
definition `OAI.Problem160.ProperColoring` and the statement of
`OAI.Problem160.properColoring_seven`. `mathematical_subject.md` holds the
Statement of the problem page, the Claim and Covers paragraphs of the claim
page, and the Statement section of the card's Theorem 1.1 page, cut without
change from those pages as they stood at the freeze time the two records name.
The Claim paragraph is cut before its last sentence, which is about another
claim on the problem, and the assignment says so.

The reviewer and the grader also read six files in an extracted copy of the
held
[source archive](../../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/assets/openai_math_formalization.tar.gz),
the part of the `lean/` folder of the `openai/math` repository at revision
`adc7f1241b42e322a6451854ab7e4b4c146bf78a` that three of its developments
import:

- [EuclideanFiveColor.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/ComparatorChallenges/EuclideanFiveColor.lean)
  and
  [PlaneColoring.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/ComparatorChallenges/PlaneColoring.lean),
  the two statement files;
- [Coloring.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Geometry/PlaneColoring/Coloring.lean)
  and
  [Basic.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Geometry/PlaneColoring/Basic.lean),
  the development's own definitions;
- [Five.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Geometry/PlaneColoring/Five.lean)
  and
  [Seven.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Geometry/PlaneColoring/Seven.lean),
  the development's own statements of the two theorems.

They read the definitions the two statements reach in the sources of Mathlib
and of Lean's core library at the revisions the tree pins. The
[replay receipt](../replay_receipt.md) records that the held files are byte for
byte the release's at that revision, and the grader found the two retained Lean
files byte for byte the tree's. The copy the reviewer and the grader read was
the built tree of the receipt's run. Each compiled its own Lean file inside the
rebuild's sandbox, importing the two statement files and Mathlib only, never
the development.

Both records are filed as returned, except for added page metadata, the
separator after the first heading, and one mark: the report's first line
carried a doubled heading mark, which the reviewer's operating instructions had
asked for by mistake, and the filing removed one. No statement, argument, scope
or verdict changed. The Lean files under `util/` are the reviewer's and the
grader's own, kept as they wrote them. The grade names the claim page by its
present path, `wiki/problems/discrete_geometry/E0508/claims/2026_10_06_openai.md`;
at the review the page was named `2026_09_23_openai.md`. Only the path differs.

## Scope

The claim page records the claim as partial: bounds only, not the value. The
assignment placed that scope under review, and the reviewer and the grader each
judged whether the two targets answer the question as the problem page poses
it. Both found that they answer it in part. The grade gives the finding in
these words: "The first target states that the plane, as `ℂ` with the modulus,
has no proper coloring with at most five colors and arbitrary color classes.
The second states that $\mathbb R^2$ has a proper seven-coloring. Through
Mathlib's isometry they give $6\le\chi(\mathbb R^2)\le7$, which answers the
problem's Statement in part." The isometry is Mathlib's
`Complex.orthonormalBasisOneI.repr`, between the complex numbers with the
modulus and `EuclideanSpace ℝ (Fin 2)`; the reviewer's Lean file derives the two
bounds for one plane through it.

The grade says what it does not cover: that the proofs are correct, and that
the development's theorems are the statements of the two statement files
beyond the six files read, both of which are the replay receipt's subject; the
Claim paragraph's sentences on the manuscript's other theorems and its method;
and any written proof.

## Exposures and rulings

The reviewer disclosed two exposures: the repository's general instruction file
for coding agents and a general coding-guidance file, both in its context from
the start. The grader ruled each immaterial by the content test of
`docs/verification.md` "Independence and the assignment". The grader also
compared the report with the sections of the three pages that the subject
leaves out and found no sign of undisclosed exposure. The grade records the
grader's own exposures, among them the three full pages, read for its check of
the subject.

The grader found no defect of the assignment in the rules' sense and named one
imprecision. The assignment says that the review takes one thing as given, the
identity of the supplied files with the release; it also gives a second fact,
that a mechanical record shows each theorem of the development to have the
type its statement file writes. The report recorded the second as an explicit
assumption, and the verdict does not rest on it: whether the development
proves exactly those statements is the replay receipt's finding and not the
review's.

The grade rejects the report's optional rewording of the Covers sentence on the
two models of the plane. The replacement said that the release does not state
the isometry between them, and the reviewer had read six of the release's
files. The grade adds that a sharper sentence, if one is wanted, should say
that neither target's statement mentions the isometry.

The grade calls for no change to a page. The reviewed passages stand on the
problem page, the claim page and the result page as they were reviewed. Outside
those passages, the pages were rewritten after the grade from the two records:
the claim page's description, its sentences of Formal verification on the
build and on the isometry, and its paragraph on acceptance; and the problem
page's sentence on what the acceptance rests on.
