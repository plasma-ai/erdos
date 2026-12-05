---
name: distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the Lean target that carries the answer to the first question of Problem 604.
created: 2026-12-04T05:50:00Z
updated: 2026-12-05T02:48:17Z
---

# distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/statement_fidelity

[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/_index|..]]

[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the Problem 604 target, with
the verdict refutation-failed accepted, the first question found answered
in full, the partial scope found accurate and no change to a page
required; four points about the assignment are resolved.

[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-04 on whether the Lean target
OAI.WeakPinned.exists_pin_eventually says what the claim page of Problem
604 and the card's result page say: verdict refutation-failed, the target
found faithful on every point, and the problem's first question found
answered in full and its second not stated.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
`Challenge.lean` is this card's own challenge,
[PinsChallenge.lean](../../assets/comparator/PinsChallenge.lean), kept under
that name without change. The release states no challenge for the target: this
one is made of the release's text, as its header says. It holds the statement
of the one target under review, `OAI.WeakPinned.exists_pin_eventually`, with
the definitions `Plane` and `distances` that it uses; it also holds other
definitions and the statement of `OAI.WeakPinned.pins`, which were not under
review. `mathematical_subject.md` holds the Statement of the problem page, the
Claim and Covers paragraphs of the claim page, and the Statement section of the
card's Corollary 1.2 page, cut without change from those pages as they stood at
the freeze time the two records name. The Claim paragraph is cut before its
last sentence, which is about the page's standing; the cut leaves the word
"The" that opens that sentence, and the assignment says so.

The reviewer and the grader also read three files in an extracted copy of the
held
[source archive](../../../../../discrepancy/openai_2026_euclidean_steinitz_bergstrom_theorem/evidence/assets/openai_math_formalization.tar.gz),
the part of the `lean/` folder of the `openai/math` repository at revision
`adc7f1241b42e322a6451854ab7e4b4c146bf78a` that three of its developments
import, with the card's challenge added at its root:

- `PinsChallenge.lean`, the same file as the retained `Challenge.lean`;
- [Model.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Geometry/PinnedDistances/Model.lean),
  the development's own definitions;
- [Pins.lean](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Geometry/PinnedDistances/Pins.lean),
  the development's own statement of the theorem.

They read the definitions the statement reaches in the sources of Mathlib and
of Lean's core library at the revisions the tree pins. The
[replay receipt](../replay_receipt.md) records that the held files are byte for
byte the release's at that revision and that the card's challenge is made of
the release's text, by the outputs of two programs; the grader found the
retained `Challenge.lean` byte for byte the tree's `PinsChallenge.lean`. The
copy the reviewer and the grader read was the built tree of the receipt's run.
Each compiled its own Lean file inside the rebuild's sandbox, importing the
challenge and Mathlib only, never the development.

Both records are filed as returned, except for added page metadata, the
separator after the first heading, and one mark: the report's first line
carried a doubled heading mark, which the reviewer's operating instructions had
asked for by mistake, and the filing removed one, as the grade allows. No
statement, argument, scope or verdict changed. The Lean files under `util/` are
the reviewer's and the grader's own, kept as they wrote them.

## Scope

The claim page records the claim as partial: the first question answered yes,
the second not settled. The assignment placed that scope under review, and the
reviewer and the grader each judged whether the target answers the question as
the problem page poses it. The grade gives the finding in these words: the
target "says what the claim says: for every real $\varepsilon>0$ and all large
$n$, every set of $n$ distinct points of the Euclidean plane has a point with
at least $n^{1-\varepsilon}$ distinct nonzero distances to the other points,
with a threshold that depends on $\varepsilon$ and not on the set", and "the
family of these statements over all $\varepsilon>0$ is the first question of
Problem 604's Statement, in full, and … the claim's partial scope is accurate:
the second question, $\gg n/\sqrt{\log n}$, is neither stated nor implied." The
problem's Statement counts the distances from $x$ to every point of the set,
$x$ included; the Lean count leaves out the zero distance, so its bound is the
stronger by one.

The review read one statement. The grade does not cover
`OAI.WeakPinned.pins` or `OAI.WeakPinned.main`, the Claim paragraph's sentences
that report the manuscript's Theorem 1.1 and the displayed limit of its
Corollary 1.2, or its account of the method. It does not cover the correctness
of the proofs or the identity of the development's theorem with the
challenge's, which are the replay receipt's subject, or any written proof.

## Exposures and rulings

The reviewer disclosed four points: general instruction files for coding
agents that were in its context; the sandbox profile, passed to the compile
command by its path and not read; the header of `Challenge.lean`, which names
the release's challenge, a comparison program on the card, Comparator and a
kernel replay, none of which it read; and the import, in `Pins.lean`, of a
module outside its read set. The grader ruled the first three immaterial by
the content test of `docs/verification.md` "Independence and the assignment",
and the fourth a limit of the read set and not an exposure. It ruled
immaterial two further things the report had not listed: the assignment's
sentences about the mechanical record, and the proof text visible in
`Pins.lean`, which the assignment allowed. The grade also records the grader's
own exposures, among them the three full pages, read for its check of the
subject.

The grader resolved four points about the assignment and found that none
leaves the verdict unsupported. The assignment's sentences about the mechanical
record are no defect: the rules give the identity of the development's theorem
with the challenge's to the replay. The route has a statement review read the
statements of the challenge against the card's result pages, and this
assignment left `pins` and `main` out: for a partial claim the review is of the
result the claim states, which `exists_pin_eventually` alone carries, so this
is a limit of the grade and not a defect. The list of consumed claims is
rightly empty. And the assignment allowed no command by which the reviewer
could confirm the frozen text; the grader compared each section of the subject
with its page and found them the same.

The grade lists five minor points of wording in the report, none of which
bears on a finding; the report is filed with them as written, the heading mark
apart.

The grade calls for no change to a page. The reviewed passages stand on the
problem page, the claim page and the result page as they were reviewed. Outside
those passages, the pages were rewritten after the grade from the two records:
the claim page's description, one clause of its Formalization paragraph, which
said that the statement has no hypothesis and now names its one hypothesis,
$\varepsilon>0$, and its paragraph on acceptance; and the problem page's
sentence on what the acceptance rests on.

The grade names the claim page by its present path,
`wiki/problems/distance_problems/E0604/claims/2026_10_06_openai.md`; at the
review the page was named `2026_09_23_openai.md`. Only the path differs.
