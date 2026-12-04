---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the Lean target of Leshner's Problem 561 formalization.
created: 2026-12-04T05:00:00Z
updated: 2026-12-04T04:56:36Z
---

# ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/_index|..]]

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the Problem 561 target, with the
verdict refutation-failed accepted, the scope found full and no change to
a page required; five points about the assignment are resolved.

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-04 on whether the Lean target of the
Problem 561 formalization says what the claim page, the problem page and
the card's result page say: verdict refutation-failed, the target found
faithful on every point, and the problem found answered in full against
the modified Statement.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
The Challenge holds the one target statement, `Erdos561.erdos_561`, and its
local notation. `mathematical_subject.md` holds the Statement, the modified
Statement, the Notes and the Formulation of the problem page, the Claim
paragraph of the claim page, and the Statement section of the card's result
page, cut without change from those pages as they stood at the freeze time the
two records name.

The reviewer and the grader also read four files in an extracted copy of the
held [source archive](../../assets/erdos_561_formalization.tar.gz), the tree
of the `rleshner/erdos-561` repository at revision
`e295aeb88d59b15a0eeb2036712ea7d074a001fc`, with the packages Lake fetched for
it:

- [Erdos561.lean](https://github.com/rleshner/erdos-561/blob/e295aeb88d59b15a0eeb2036712ea7d074a001fc/Erdos561.lean),
  the development's own statement of the theorem;
- `Solution.lean`, the card's solution module, which only imports the
  development;
- Formal Conjectures'
  [SizeRamsey.lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean),
  which defines the size Ramsey number the statement uses;
- Formal Conjectures'
  [561.lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/561.lean),
  the statement the challenge was made from.

The [replay receipt](../replay_receipt.md) records that the extracted archive
matched the source repository at that revision, and the retained
`Challenge.lean` is byte for byte the one the rebuild added to the tree. The
copy the reviewer and the grader read was the built tree of the receipt's run.
Each compiled its own Lean files inside the rebuild's sandbox, importing the
challenge and library modules only, never the development.

Both records are filed as returned, except for added page metadata and the
separator after the first heading; no statement, argument, scope or verdict
changed. The Lean files under `util/` are the reviewer's and the grader's own,
kept as they wrote them.

## Scope

The claim page has no Covers paragraph: it records the claim as full. The
assignment placed that scope under review, and the reviewer and the grader each
judged whether the target answers the question as the problem page poses it.
Both found that it does, in full, against the modified Statement. The grade
gives the finding in these words: "the Lean target `Erdos561.erdos_561` … says
what the claim page's Claim paragraph says, what the library card's result page
states as the theorem, and what the problem page's modified Statement asks to
prove", and "the claim's scope, full, is accurate." The grader adds that the
problem page's original Statement leaves the two-graph number undefined, so the
scope is judged against the modified Statement, as the problem page does.

## Exposures and rulings

The reviewer disclosed three exposures: general instruction files for coding
agents that were in its context; the entry names of the rebuild's working
folder, none opened; and the names of the two files then in `evidence/verify/`,
neither opened. The grader ruled each immaterial by the content test of
`docs/verification.md` "Independence and the assignment", and ruled the same of
one Lean source file the reviewer read to write a check. The grade also records
the grader's own exposures, among them the three full pages, read for its check
of the subject.

The grader resolved five points about the assignment and found that none leaves
the verdict unsupported. The assignment names a Covers paragraph where the
claim page has none; the reviewer gave the finding on scope instead. It allowed
no command by which the reviewer could confirm the frozen text; the grader
compared each section of the subject with its page, and the subject's
`Challenge.lean` with the tree's, and found them the same. Its read set leaves
out the development's other modules, so that the identity of the development's
theorem with the challenge's is the replay receipt's finding and not the
review's. The Formal Conjectures revision cannot be checked from the read set.
And two paragraphs of the result page were left out of the subject; the grader
read them and found what lies inside its read set true.

The grade calls for no change to a page. The reviewed passages stand on the
problem page, the claim page and the result page as they were reviewed. Outside
those passages, the three pages and the card were rewritten after the grade for
the standing it gives: the problem page's description, Status, Formalization
and Remaining gaps; the claim page's title, description and its paragraph on
acceptance; and the result page's description, Read status and Standing.
