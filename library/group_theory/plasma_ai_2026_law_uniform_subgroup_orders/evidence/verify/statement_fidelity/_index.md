---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity
desc: |
  Graded statement-fidelity review of the seven Problem 1163 targets, with a
  second grade: verdict refutation-failed, the claim found partial against a
  Statement of which the problem page then adopted no reading.
created: 2026-12-05T06:41:47Z
updated: 2026-12-07T22:30:40Z
---

# group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/_index|..]]

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the seven Problem 1163 targets,
with the verdict refutation-failed accepted and the claim found partial; two
sentences of the claim page's Covers paragraph are to be changed, and two
defects of the assignment are resolved.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_addendum|grade_addendum]]: The grader of record's ruling of 2026-12-05 on one fact it was told after
grading: that the reviewer's model is one of the systems the source names
as contributors to the Lean formalization. The grade stands, with one
stated limit.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_addendum_elaboration|grade_addendum_elaboration]]: The grader of record's ruling of 2026-12-05 on the points its grade said
only compiling would settle: the elaborated definitions of the challenge
file, printed in the built tree, and the cross-module comparison that the
replay makes. Each point is confirmed, with one correction to the
grade's account of a mechanism, and the grade stands.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_second|grade_second]]: A second grade, kept beside the grade of record, of the statement-fidelity
report on the seven Problem 1163 targets: pass, with the verdict
refutation-failed accepted and the claim found partial; it asks for three
changes of wording, one of them on a result page.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-05 on whether the seven Lean targets of the
Problem 1163 formalization say what the claim page and the two result pages
say: verdict refutation-failed, the claim partial, with a finding on each
target and each Covers sentence and two proposed changes to Covers.

***

## Subject custody

The review inputs retained under `evidence/assets/statement_fidelity/` are:

- `mathematical_subject.md`, the subject cut without change from five pages as
  they stood at the freeze, 2026-12-05T05:47:42Z: the Statement paragraph of
  the Problem 1163 page; the paragraph "Readings of Problem 1163" of the source
  card; the Claim and Covers paragraphs of the claim page; and the statement,
  finite-law, scope and Lean paragraphs of
  [[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws|the order laws]]
  and the statement, scope and Lean paragraphs of
  [[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/distinct_order_count|the distinct-order bounds]];
- `Challenge.lean`, the external tree's statement file, with the six
  definitions and the seven target statements;
- `assignment.md`, the reviewer's assignment.

The reviewer read the two subject files in full. It also read four files of an
extracted, unbuilt copy of the tree of the `plasma-ai/erdos-1163` repository at
revision `80c3d80830119affc30399d66dcc2e5b91eec7b9`, the repository's first
commit:

- [Challenge.lean](https://github.com/plasma-ai/erdos-1163/blob/80c3d80830119affc30399d66dcc2e5b91eec7b9/Challenge.lean)
- [Solution.lean](https://github.com/plasma-ai/erdos-1163/blob/80c3d80830119affc30399d66dcc2e5b91eec7b9/Solution.lean)
- [Erdos1163/Statement.lean](https://github.com/plasma-ai/erdos-1163/blob/80c3d80830119affc30399d66dcc2e5b91eec7b9/Erdos1163/Statement.lean)
- [Erdos1163/PalomarOrderModel.lean](https://github.com/plasma-ai/erdos-1163/blob/80c3d80830119affc30399d66dcc2e5b91eec7b9/Erdos1163/PalomarOrderModel.lean)

It read the Mathlib source at `v4.35.0` and Lean's core source from copies
supplied to it, not from the tree's package folder, which an unbuilt tree does
not have; its report lists each file and declaration it relied on. It read the
rule pages at the freeze: `docs/verification.md` in full, `docs/anatomy.md`
"Tiers" and "Problems and claims", and the two statement-fidelity sections of
`docs/lean_authoring.md`.

Both graders read the report, the assignment, the two subject files, the same
four Lean files, the Mathlib and core sources at `v4.35.0` from copies supplied
beside the extracted tree, and the same rule pages at the freeze. For their
check of the subject each also read the five pages in full as they stood at
the freeze. Both found the subject identical to those pages and the subject's
`Challenge.lean` byte for byte the tree's. The assignment takes the identity of
the extracted copy with the source repository as its explicit assumption.

The card holds and replays the tree of the repository's second commit,
`2ab8c143282e1bd8b0487968a7ecc90e951d66dd`, committed on 5 December 2026 at
09:34:52 UTC, whose parent is the reviewed commit, committed at 04:45:13 UTC
that day. The two trees differ in three files, `README.md`, `blueprint/proof.md`
and `formalization.yaml`, and in no Lean source: a comparison of the two trees
path by path on 2026-12-05 found every other one of their 1,214 paths identical,
the four Lean files above among them. The retained `Challenge.lean` is byte for
byte the held tree's. None of the three files that differ is in the read sets
this page lists. The reviewed paragraphs report three things those files say:
that the sharp constant is not determined, that the lower bound is weaker than
the theorem of Erdős and Turán, and that the README answers the third reading
from Dixon's theorem. Each holds of the files at both commits. The card's
[replay receipt](../replay_receipt.md) of 2026-12-05 records that the held tree
matched the source repository at the held commit.

## Who reviewed and who graded

- **The reviewer.** GPT-6.2 Astra at reasoning effort max, in a fresh context
  given only the assignment and operating instructions, from 05:50:38 to
  06:11:35 UTC on 2026-12-05. It could not write in the repository: it wrote
  the report outside it, and the report was copied here byte for byte. It
  could not compile: the tree was not built and no Lean toolchain was
  available to it. Its operating instructions said so, while sections 3.2 and
  3.5 of the assignment say "built". Its model is one of the systems the
  source's `formalization.yaml` names as contributors to the Lean
  formalization. The report does not disclose its
  model, and neither grade as first returned rules on this fact. The grader
  of record, told of it afterwards, ruled on it in an
  [addendum](grade_addendum.md): the rule tests the reviewer's context, not
  its model; nothing in the report could only have come from the authors'
  side; and the grade stands, with one stated limit, that a habit of
  misreading shared with a model that helped write the Lean cannot be
  excluded by that test and is bounded by the grader's own reading of the
  targets on a different model.
- **The grader of record.** Claude Sonnet 5.5 at high effort, in a fresh
  context distinct from the author and the reviewer, on 2026-12-05. Its model
  is not among the systems the source names. Its grade is the one that
  authorizes anything.
- **The second grader.** Claude Fable 5.2 at high effort, in a fresh context
  distinct from the author, the reviewer and the grader of record, on
  2026-12-05. The source's `formalization.yaml` says of that model, with
  another, that it "checked the statements against the problem and its
  sources, organized the module layout, contributed to the README, blueprint,
  and metadata, and ran the verification". The second grade discloses this,
  holds that it qualifies, and leaves the overlap for the owner to weigh. It is
  kept as a second judgment and authorizes nothing by itself.

Neither grader compiled anything. The filled operating instructions and the
graders' tasks name local paths and are kept outside the repository.

## Verdict and scope

The [report](review.md) gives the verdict "**refutation-failed** on statement
fidelity": the seven targets "express their seven Claim items and result-page
statements". It finds "**Partial** is the correct scope against the problem's
Statement". The [grade of record](grade.md) is "**Pass**", with "**Verdict
accepted: refutation-failed**" and "The claim is partial against the
Statement". The [second grade](grade_second.md) is also a pass, accepts
refutation-failed and finds the claim partial.

The three records assign the targets to the readings that the problem page
lists as follows:

- `uniform_subgroup_order`, `uniform_subgroup_prime_factors` and
  `uniform_subgroup_exponent_gaussian` answer parts of the first reading, the
  order of a uniformly random subgroup, as limit laws without rates for the
  form of the order, its prime factors and its exponent of $2$;
- `uniform_subgroup_order_total_variation_model` answers the first reading by
  approximation: in the grade of record's words, "the law of the order is
  within a vanishing total-variation distance of an explicit finite law,
  which has no closed form and no limit";
- `distinct_order_count_lower`, `distinct_order_count_upper` and
  `distinct_order_count_upper_explicit` "only bound" the second reading,
  through the size of the set of orders, and "say nothing about which divisors
  are orders";
- for the third reading, subgroups generated by random permutations, "no
  target answers or bounds it".

## Two findings

**"Positive power of two."** The module documentation of `Challenge.lean`
speaks of a positive power of two, while `goodOrder` allows the zeroth power.
The report finds that on the usual reading the documentation says $k\ge1$ and
the definition $k\ge0$; the trivial subgroup in even degree and the subgroup of
a $3$-cycle in odd degree witness the difference; and the documentation's
statement follows from the first two targets together. "The wording changes no
theorem." Both grades accept this.

**Erdős and Turán, 1968.** Element orders are orders of cyclic subgroups, so
the theorem as the pages state it gives $\log|D_n|\ge c\sqrt{n/\log n}$
eventually for every fixed $c<2\pi/\sqrt6$, and $(\log2)^2/4<2\pi/\sqrt6$. The
report finds that `distinct_order_count_lower` supplies a Lean statement and
"adds no numerical improvement to that consequence". The grade of record
accepts this and adds that the upper bounds are not implied by the theorem.
Neither the reviewer nor the graders read the theorem itself.

## Exposures and rulings

The report discloses no exposure to excluded material; proof text visible in
the four permitted Lean files played no part. The grade of record applies the
content test of `docs/verification.md` "Independence and the assignment" and
rules the reviewer independent: everything the report uses is in the subject,
the permitted files, the pinned library sources or the rule pages, and the one
undisclosed fact, where the library sources were read, is not an exposure.

The grade of record discloses its own exposures: the five pages in full, read
for its check of the subject, with their standing text; the repository's
general instruction file for coding agents, which reached its context while it
worked; and listings of the report's folder, of the top level of the Mathlib
source folder and of the tree, to test for a build folder. It applies the
content test to itself and rests no finding on any of them.

The second grade discloses the five pages in full; one left-out paragraph,
describing the finite law by conditioned Poisson variables, which prompted a
check it counts as no attack and rests no ruling on; the root instruction
file; proof text visible in the permitted Lean files; and what it was told
about the reviewer's session. It rules the reviewer independent and finds that
no exposure needs a materiality ruling. The grade of record did not see the
second grade and rules on none of its exposures.

## Assignment defects

The grade of record resolves these:

- **The tree called built.** Sections 3.2 and 3.5 call the extracted copy
  built and offer compilation against it, while the assignment's question
  section says the toolchain is unavailable and the copy unbuilt. The tree was
  unbuilt. The reviewer disclosed the defect, worked by reading and listed what
  a build would settle. The grade rules the handling sound and the verdict
  supported, since each point a compile would settle has a resolution by
  reading that the grader checked, or does not bear on what the targets state.
- **Where the library sources live.** Section 3.3, item 4, places the Mathlib
  and core sources in the tree's package folder, which an unbuilt tree lacks,
  and the report does not say where it read them. The grade rules this
  without effect on the verdict, after checking twenty of the report's Mathlib
  paths and the statements it relies on.

The grade of record finds no other defect and no omitted consumed row; it
notes as mild that the questions point at places to attack and that the
assignment mentions a separate mechanical record without its result. The
second grade also records that the report could not be written at its path,
that the read set could not decide the repository-wide clause of the sixth
Covers sentence, and that the reviewer had operating instructions outside the
assignment, described to it as carrying no mathematical content.

## Where the two grades differ

The grades agree on the pass, the verdict, the partial scope and the reading
each target answers. They differ in wording and in one change:

- For the third Covers sentence, on the orders $1$ and $3$, the grade of record
  gives its own replacement and allows the report's; the second grade takes the
  report's. The page takes the grade of record's.
- For the clause on Lean files in the sixth Covers sentence, the grade of
  record writes "none of the seven Lean targets states it" and the second
  grade "none of the seven theorems of `Challenge.lean` states it". The page
  takes the grade of record's.
- The second grade adds a change on the result page of the order laws, in its
  paragraph "Scope of the statements", where the same "only" stood. The page
  takes it.
- The second grade examines two points the grade of record does not raise:
  that `1 / 6` in the model's weight is read in the reals, and that the proof
  module repeats the model under `open Erdos1162`, a second reason why the
  identity of the two copies of each definition is left to a compiled
  comparison.

## The checks that only compiling settles

The grade of record names two, under "What only compiling would settle": that
the elaborated types of the seven targets are the same terms in
`Challenge.lean` and in the development, and that `Challenge.lean` elaborates
as read, to be shown by `pp.all` prints of its definitions. The report's
diagnostic prints `orderModelProbability` with `pp.all`, tests its local
instance by `rfl` and asks for the same cross-module comparison. The second
grade names C1, a `pp.numericTypes` print of `orderModelProbability`; C2, the
report's diagnostic; and C3, the cross-module comparison, with the bare fact
that `Challenge.lean` compiles.

The cross-module comparison is what Comparator and the kernel replay check:
each replay that ends `RESULT: PASS` finds the target's type equal to the type
`Challenge.lean` writes and every definition the statement reaches identical in
`Challenge` and `Solution`, and the card's
[replay receipt](../replay_receipt.md) records that result for all seven
targets.

The prints were compiled on 2026-12-05 in the built tree of the commit the
review read ([file](../../util/ElabCheck.lean),
[output](../elaboration_check_output.txt)); the
[receipt](../replay_receipt.md) records the step. The file prints the six
definitions of `Challenge.lean` with `pp.all`, prints
`orderModelProbability` again with `pp.numericTypes`, and states the report's
`rfl` test. The grader of record ruled on the output in a second
[addendum](grade_addendum_elaboration.md). The two coercions in `fraction`
are `Nat.cast` to the reals. The numerals of the last factor of the model are
real. The leaf coercions and the projection chain elaborate as the grade read
them. The local instance is the ring's own; it does not appear in the
`Submodule` type and enters only through the module on the subspace that
`finrank` uses, which corrects the grade's account of the mechanism and
changes no value, by an argument that is the grader's and not a line of the
output. The `rfl` test compiled; the addendum says that this shows only that
the `Submodule` type is the same with and without the local instance, and
that the print decides the rest. The grader took the cross-module comparison
from the statement of the mechanical record, without seeing its logs. Nothing
in the output bears on a ruling of the grade, which stands.

## Changes made in filing

`scripts/review/file_record.py` put page metadata (a `name`, a `title` taken
from the first heading and a `desc`) before the first heading of
`review.md` and `grade.md`, and the separator `***` after it. The same
additions were made to `grade_second.md` by hand, and one blank line was put
before its list item "C2", which followed a wrapped line directly. No other
byte of the three records changed. `grade_addendum.md` and
`grade_addendum_elaboration.md`, written afterwards by the grader of record,
got the same metadata by hand.

## Changes since the freeze

On the reviewed pages, three sentences differ from the reviewed text, each
changed word for word as a grade orders, and one sentence is added:

- In the Covers paragraph of the claim page, the grade of record's first
  change: "Item 1 allows the zeroth power of $2$, so its event includes the
  orders $1$ and $3$; only item 2 excludes them." now reads "Item 1 allows the
  zeroth power of $2$, so its event includes the order $1$ in even degree and
  the order $3$ in odd degree; the event of item 2 excludes both."
- In the same paragraph, the grade of record's second change: the clause "and
  no Lean file of the repository states it" now reads "and none of the seven
  Lean targets states it".
- In the paragraph "Scope of the statements" of the order laws page, the
  second grade's third change: "and the orders $1$ and $3$ are excluded only by
  item 2, whose sets $Q_n$ contain $2$" now reads "and item 2, whose sets $Q_n$
  contain $2$, excludes the orders $1$ and $3$ from its event".
- The Covers paragraph of the claim page gains one sentence, which no grade
  orders: "Item 5 adds a formal proof and no new bound: the repository's
  `formalization.yaml` says that this lower bound is known and that its Lean
  proof formalizes the prime-cycle construction of Beals, Chang, Gasarch and
  Torán." The source's credit for item 5 is that of the held commit: the
  `formalization.yaml` of the reviewed tree listed that work as background and
  said that the Lean proof uses a disjoint prime-cycle construction, and the
  held commit's file says that the Lean theorem formalizes that work's lower
  bound. The review and the grades judged the statement of item 5, which is
  the same in both trees, and not its credit.

Outside the reviewed paragraphs, the claim page's description and Acceptance,
the problem page's account of the claim, and the source card's and result
pages' sentences on review and replay say that this record and the card's
replay receipt are filed; the source card and the claim page name the held
commit, and they and the page of the distinct-order bounds report the credits
that its files give.

Two reviewed paragraphs have since been rewritten, because the problem page now
gives the Statement with a Formulation that reads the question as the first of
the three readings, limit laws for the order of a uniformly random subgroup.
The paragraph "Readings of Problem 1163" of the source card says so. The
Covers paragraph of the claim page is written for that reading and records the
claim as full; it keeps, word for word, the sentence on the orders $1$ and $3$
and the clause on the seven Lean targets, as the grade of record gave them,
and the sentence on item 5. This record examined neither
paragraph as it now stands, and its finding that the claim is partial is a
finding against the Statement as the problem page gave it at the freeze. The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/_index|full-scope record]]
examines both as they now stand. No other reviewed paragraph has changed.

## What the record does not cover

The record compares statements. It checks no proof: the card's
[replay receipt](../replay_receipt.md) of 2026-12-05 checks the proof terms,
and the claim is accepted on the two records together. The record itself does
not cover that the tree builds, that `Solution.lean` proves the statements of
`Challenge.lean`, that the compiled definitions agree across modules, or that
the supplied files are those of the repository at the named commit, all of
which the receipt records. Nor does it cover the theorem of Erdős and Turán,
Dixon's theorem or the README's use of it, any credit the source gives, or
whether the result is new. It asserts no numerical tier.
