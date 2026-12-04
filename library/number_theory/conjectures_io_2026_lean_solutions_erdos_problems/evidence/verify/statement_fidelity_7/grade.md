---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/grade
title: "Grade: second-cycle statement-fidelity review of a theorem of the Problem 108 record"
desc: |
  Pass for the second-cycle report on the theorem of the Problem 108 record,
  with the verdict refuted-as-stated accepted at the word "finite" only and no
  correction to any page; the assignment's defect is resolved.
created: 2026-11-29T07:51:26Z
updated: 2026-12-04T01:58:19Z
---

# Grade: second-cycle statement-fidelity review of a theorem of the Problem 108 record

***

## Subject and independence

**Grader.** A fresh-context grader, commissioned only through its own task
text, working in isolation and contacting no one. Disclosed model: Claude Opus
5.5. The grader did not write the report graded here, the claim page, the
problem page, the Lean file, the formal-conjectures statement, the assignment
or the extraction, did not take part in the first-cycle review, and is distinct
from the reviewer, the pages' authors and the preparer. The grader shares a
model family with the reviewer; its independence rests on a separate context,
not on a different model.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/review.md`.
- The assignment it answers:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/assignment.md`.
- The frozen extraction it read, the three files `index.txt`,
  `01_e0108_claim.txt` and `02_e0108_problem.txt` of
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/`.

**Reviewed subject.** The pages
`wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md` (the
claim page) and `wiki/problems/graph_coloring/E0108/_index.md` (Problem 108),
as they stood at the corpus commit of 2026-11-29T06:45:23Z, and lines 13, 15,
60 to 63 and 1763 to 1767 of the solution file of the Conjectures.io record
`8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
<https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
which the library does not hold.
The claim graded is F1 of the assignment: the type of
`arc_counterexample_family`, read with the file's definition `FourCycleFree`,
says what the second sentence of the claim page's Claim section says.

**External revisions.** As the assignment names them: Lean
`leanprover/lean4:v4.34.1` (core source at the tag `v4.34.1` of
<https://github.com/leanprover/lean4>); Mathlib
(<https://github.com/leanprover-community/mathlib4>) at revision
`d13f23b723b8a846827a245b89c10fc7d3f11612`; Batteries
(<https://github.com/leanprover-community/batteries>) at revision
`f2effa3d803fda822b1f97b806c47cf2adfbcbc2` (not reached by the statement, not
read); formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`; conjectures-tasks
(<https://github.com/conjectures-io/conjectures-tasks>) at commit
`275ef4824c41d41f97ac4e9fff95ca471de9341d`, folder
`pool/tier-1/erdos-108-counterexample`. To resolve the assignment defect below,
the grader also relied on conjectures-validator
(<https://github.com/conjectures-io/conjectures-validator>) at commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`, files `lean/TaskSupport.lean` and
`lakefile.toml`.

**What the grader read.** The rule pages `docs/verification.md` (in full),
`docs/lean_authoring.md` (section "Statement fidelity and validation") and
`docs/anatomy.md` (section "Tiers") at the commit of 2026-11-29T06:45:23Z; the
report, the assignment and the three extraction files; for the extraction check
only, the two full pages at that commit; for the assignment check only, the
section "F3: the lemma `counterexample_family`" of the first cycle's report,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/review.md`,
as filed; the eleven lines of the solution file, by the assignment's `sed`
command;
the task header and footer; formal-conjectures
`FormalConjectures/ErdosProblems/108.lean`, `FormalConjecturesForMathlib.lean`,
`FormalConjecturesUtil.lean`, the 37 files
`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/**.lean` and
`FormalConjecturesForMathlib/SetTheory/Cardinal/SimpleGraph.lean` (searched,
not printed whole); the 89 Mathlib files under
`Mathlib/Combinatorics/SimpleGraph/` (searched, with `Basic.lean`,
`Coloring/Vertex.lean`, `Maps.lean` and `Finsubgraph.lean` read at the cited
lines); Lean core `src/Lean/ResolveName.lean`; conjectures-validator
`lean/TaskSupport.lean` and `lakefile.toml`; and one tree listing each of
Mathlib, formal-conjectures and conjectures-validator, searched for file names.
The grader's exposures are recorded under "Independence and exposure ruling".

## The assignment

**The seven items.** All seven are present.

1. The refutation charge (section 1) asks for a real difference of object,
   quantifier, hypothesis, convention, constant, exceptional case or
   conclusion, and for the closing standard theorem where one exists.
2. The claim, its reading and context, the conventions, the explicit
   assumptions and the consumed ledger rows (section 2). "None" is correct:
   the extraction names no L-claim, and its two links to other claim pages
   (Rödl, Nguyen–Walczak) are context of sentences outside F1.
3. The exact subject (section 3): paths, the freeze time, the extraction by
   path, the external pins, and a read set. The filed copy names the corpus
   commit by its time only, as the record rules require.
4. The complete contract and checklist (section 4).
5. The durable home and the instructions for code and inputs (section 5).
6. Dependency standing (section 6): no corpus claim is consumed.
7. The second-cycle material (section 7); no reproduction leg is needed, since
   the review is by reading.

**Exclusions.** The assignment carries no private plan, motivating narrative,
explanation of why the claim should hold, sibling verdict or unrelated approach
information. Its one piece of preparer testimony, the search of the solution
file's unread lines, is stated as an assumption for the report to record, not
as advocacy.

**Sections 4.1 to 4.5.** The grader compared each copied block with the rule
pages at the commit line by line: 4.1 with "Report contract — void if any part
is missing", 4.2 with "Audit checklist — the canonical failure modes", 4.3 and
4.4 with the Erdos-specific "Whole-claim report" and "Audit checklist", and 4.5
with the first paragraph of `docs/lean_authoring.md` "Statement fidelity and
validation". All five are identical to the rule text. The two passages of 4.6
match their sources; 4.6 is a selection, and says so.

**Neutrality and facts about the subject.** The descriptions are neutral. The
counts and roles of the eleven lines are correct (one `open` line, the
universe line, the comment and three lines of the definition, the two-line
comment and three lines of the theorem), and line 1765 is the theorem's header
line. Two statements of fact are incomplete, neither wrong in a way that
matters:

- Section 2 says that the header "imports the formal-conjectures file of
  Problem 108 and opens the namespace `Bounty`". The header also imports a
  module `TaskSupport`. This is the defect the report discloses; it is
  resolved below.
- Section 3.2 says that the statement "uses notions of Mathlib and of the
  solution file only". The statement also uses Lean core (`Nonempty`, `Type`,
  the connectives), which Mathlib re-exports and which section 3.3 lets the
  reviewer read. Harmless.

**Section 7.** Compared with the first cycle's section F3, the three attacks
are identified faithfully: the clause-by-clause comparison of the lemma's type
with the Claim section's sentences and with the sentence that describes the
lemma, over the object, the class of subgraphs and the bound on the chromatic
number; the derivation of what the lemma gives for the problem; and the checks
of name capture, universe, the cast of $M$, `girth` on acyclic graphs and
`Colorable 6`. Section 7 states no finding or verdict of the first cycle and
words the attacks neutrally. Its remark that the new statement rests on a
definition the first cycle did not read is a fact about the read sets, not a
finding.

## The extraction

The grader compared each extraction file, with its marker lines removed, with
its page at the commit.

**`01_e0108_claim.txt`.** Every kept line is the page's line unchanged, except
at the three places where a cut begins or ends inside a line: there the kept
part lost its leading or trailing blank (" gives finite graphs …", " The file
derives …") and, in the description, its two-space indentation. The index says
that such a kept part is printed unchanged; the deviation is whitespace only
and changes no word. The cuts removed:

- the front matter other than `title` and `desc` (name, authors, status, claim,
  scope, evidence, dates and links);
- from the description, the words "kernel-checked Lean counterexample family,
  certified by Conjectures.io in September 2026,";
- the Submission note (a forum post quoted in full);
- the Construction paragraph (a sketch of the arc-graph construction and of
  the six-coloring argument);
- the Claimant and postings paragraph;
- the Acceptance paragraph except one sentence, and the certification, forum
  and replay-record paragraphs.

**`02_e0108_problem.txt`.** Kept: the title, the description up to its
semicolon, the heading, the rule line and the Statement. Cut: the front matter
other than `title` and `desc`, the description's standing clause, the
navigation links, the Status, Source, References and Formalization paragraphs,
and the Current assessment and every later section.

**Cut text the review needed.** None. F1 is about what a Lean type says. No cut
passage states anything about the type of `arc_counterexample_family` or about
`FourCycleFree`. The Construction paragraph is a mathematical section that the
rule's cut would normally carry; it describes the proof's graphs, which the
review rightly treats as outside a statement comparison, so its removal took
nothing the verdict needs. The Formalization paragraph of the problem page only
links the formal-conjectures file, which the reviewer could read at its pin.

**Kept text a reviewer should not have had.** One kept sentence comes from the
claim page's Acceptance paragraph, "The file derives the target from the lemma
`Bounty.counterexample_family`, which the kernel replayed with it: …". Its
words on the kernel replay are verification-record text, which the rule's cut
places outside a reviewer's subject. The assignment kept it on purpose as
context for the reading, said so, and neutralized it as explicit assumption 2.
It concerns another lemma and a replay the review assumes anyway; nothing in
the report follows from it. The kept Formal statement paragraph says that the
target's counterexamples "are finite graphs lifted to every universe"; that is
the page's own statement text, and the report correctly declined to read it as
a property of the type. Nothing else kept is standing, acceptance or review
text.

## Assignment defects

**Disclosed: the header imports an unread module.** It is a defect: the
assignment's account of the header omits `import TaskSupport`, and its read set
did not include the module, so the reviewer could not exclude a `Bounty`
declaration, instance or notation from it. The reviewer's handling was sound:
it disclosed the gap, recorded the missing fact as explicit assumption 4 and
limited its verdict by it. The grader read `lean/TaskSupport.lean` at the
pinned conjectures-validator commit, the module that the validator's
`lakefile.toml` builds as the library `TaskSupport`. It imports `Lean` and
`FormalConjecturesUtil.Answer`, declares everything inside the namespace
`FormalConjecturesVerifier`, opens namespaces only for its own file, and adds
four term syntaxes whose leading tokens end in `%` (`fcTypeOfName%`,
`fcAnswerType%`, `fcValueAnswerTargetName%`, `fcValueAnswerTarget%`) with
their elaborators. It declares nothing in `Bounty`, no instance and no notation
touching `≤`, `Nonempty`, `SimpleGraph`, `Colorable` or `chromaticNumber`, and
none of its tokens occurs in the eleven lines. Assumption 4 holds, and the
defect leaves no verdict unsupported.

**Not disclosed, and resolved here.**

- The kept Acceptance sentence departs from the rule's cut. The assignment
  itself discloses and neutralizes it (assumption 2), so the reviewer had
  nothing to add. Immaterial, as ruled under "The extraction".
- The Construction paragraph was cut although the rule's cut for a problem's
  pages carries mathematical sections. For a statement-only comparison this
  narrows the subject without removing anything about the type. Immaterial.
- The whitespace at the cut boundaries departs from the index's description.
  Immaterial.

No other defect was found. In particular, no corpus claim is consumed.

## Contract, part by part

**Subject block.** Present and adequate: role and independence facts (fresh
context, isolation, model), the three subject paths and the freeze time, the
extraction by path, the claim scope and the reading, the conventions, the
external pins and the UTC date of examination. It states that no computation
was used.

**Independence section.** Present and adequate: separation from authorship,
the allowed material, the material actually read (by file, with how it was
searched), the statement that what was read is the frozen text, and the one
exposure, the automatically loaded root instruction file.

**Restatement.** Present. It restates the sentence with its quantifier, its
three conditions and the meaning of "subgraph" and "four-cycle", restates the
Lean type and the definition in words, quotes the Mathlib definitions with
their license and lines, and gives a clause table. The grader checked every
cited Mathlib line at the pin: `SimpleGraph` (`Basic.lean` 95 to 99),
`irrefl` (166 to 167), `≤` (222 to 223), `⊤` (312), `completeGraph` (332),
`Coloring` (`Coloring/Vertex.lean` 74), `Colorable` (163), `chromaticNumber`
(212), `le_chromaticNumber_iff_colorable` (214), `Hom` and `→g`
(`Maps.lean` 293 and 310). All are as quoted.

**Checklist.** Present and complete: an explicit verdict on each of the ten
Erdos items, the seven shared failure modes and the twelve named patterns, with
a reason for each inapplicable item. The verdicts are sound. The "fails" marks
on "Model and convention changes" and "Source and verdict fidelity", and the
"applies" mark on "Model-class transport instead of entailment", all point to
the one finiteness finding, which is the right place for it.

**Weakest steps.** Present: three, each rederived. Steps 2 (spanning
subgraphs suffice) and 3 (closing finiteness by de Bruijn–Erdős) are correct
and compose as stated. Step 1 is correct in its conclusion but contains a wrong
side remark, recorded under "Disagreements with the report".

**Strongest attack.** Present: A2, with an exact witness ($V=\mathbb{N}$,
$G=\bot$ at $M=0$, and padding by isolated vertices at every $M$) and the
closing theorem. The grader checked the witness and the closure.

**Premises.** Present: no consumed corpus claim; each external interface with
its file, lines and reading depth; the three assumptions of the assignment and
the review's own assumption 4; no batch order.

**Verdict and limitations.** Present, with the verdict written in full as
refuted-as-stated, the exact place of the difference, what each side says, the
closing theorem, and four limitations.

**Disjointness part.** Present. It names five attacks and says for each why it
is not one of the first cycle's. The grader's ruling on structural difference,
grounded on the attacks as section 7 of the assignment describes them:

- A1 (vertex coincidences and rival readings of the file's definition) attacks
  a surface the first cycle did not have. Structurally different.
- A3 (whether an opened namespace captures the file's own identifier, settled
  from the resolver's source) reverses the direction of the first cycle's
  capture check and uses a different primitive. Structurally different.
- A5 (a transport proof between spanning and arbitrary subgraphs) is a
  constructive transfer, not a comparison of wording. Structurally different.
- A4 (the value `⊤` of `chromaticNumber` and the empty infimum) overlaps the
  first cycle's cast check on the cast and is new on `⊤`. Partly different.
- A2 is not structurally different on the clause it decides. Section 7 says
  that the first cycle compared "the object" clause by clause, and whether the
  graph is finite is a property of the object. Reading the existential binder
  for a finiteness condition and then naming a structure that lacks it is that
  comparison recast as a model search. The report's sentence that a
  clause-by-clause pass over the object "does not address" finiteness is wrong.

The second-cycle rule asks for distinct coverage so that two cycles do not miss
the same defect. Here the repeated route found the defect, and the verdict
rests on an exact witness that the grader checked, not on the number of
routes. The report's attacks are structurally different on every part of the
claim where a different attack was possible (the definition, name resolution,
the subgraph class, the junk value). Its decision to make no new attack on
"$6$-colorable" and on the universe is acceptable: `Colorable 6` unfolds in one
step to a map into `Fin 6`, and a finite graph can always be placed on a type
of universe `0`. Its appeal to the first cycle's coverage of a different lemma
for these two clauses covers nothing for this theorem, but the grader's own
check below covers both. The disjointness part therefore does what the
contract asks, with the one error recorded.

**Assignment defects and exposures.** Both parts are present and adequate.

No contract part is missing, and none fails its purpose.

## Independence and exposure ruling

**Reviewer.** Independent. The report records a fresh context, isolation, no
part in writing the subject or the first-cycle review, and a read set that
stays inside the assignment's allowance. The one disclosed exposure is the
repository's root agent-instruction file, loaded automatically. By the content
test, nothing in the report could only have come from it: that file holds
general working rules and no text about Problem 108, this claim page or any
review of it. The direction of A2 and the strength of the charge follow from
the Lean binder `∃ (V : Type)` and the reading's word "finite", both in the
allowed material. The report's closing theorem is cited by its Mathlib name and
lines, which the reviewer read at the pin. Ruling: immaterial.

**Grader's own exposures.** The grader read, under its task's allowance and
for its checks 1 and 2 only:

- the two full pages at the commit, including the claim page's status,
  acceptance, certification and forum text, and the problem page's Status and
  Current assessment sections;
- the first cycle's section F3, including its verdict and findings.

The harness also loaded the organization's and the repository's
agent-instruction files, which hold general rules and no text about this
subject. The conjectures-validator tree listing was searched for file names;
the grader printed only the names of Lean source files and the lakefile, none
of which concerns Problem 108, and counted five other names that mention
`108` or `erdos` without viewing them. None of this material is used in "The
grader's own finding". The disjointness ruling above rests on section 7 of the
assignment, which the grader found faithful to section F3.

## The grader's own finding

### Shared facts

The task header (conjectures-tasks, `SolutionHeader.lean.txt`) imports
`FormalConjectures.ErdosProblems.«108»` and `TaskSupport` and opens
`namespace Bounty`; the footer closes it. The formal-conjectures file of
Problem 108 imports `FormalConjecturesUtil`, which imports all of Mathlib and
`FormalConjecturesForMathlib`; the file itself declares only the universe `u`
and `Erdos108.erdos_108`. `TaskSupport` is as described under "Assignment
defects".

The eleven lines, read with the assignment's `sed` command: line 13 opens
`SimpleGraph`; line 15 declares a universe `u`; line 60 is the definition's
doc comment; lines 61 to 63 define `FourCycleFree`; lines 1763 and 1764 are the
theorem's doc comment; lines 1765 to 1767 state the theorem. The solution file
is under reserved terms, so only its header line is quoted:

```lean
theorem arc_counterexample_family (M : ℕ) :
```

In words, the definition says: for a simple graph `H` on a type `V` of any
universe, `FourCycleFree H` holds when there are no `a b x y` with `a ≠ b`,
`x ≠ y` and `H.Adj a x`, `H.Adj a y`, `H.Adj b x`, `H.Adj b y`. The binders
`a b x y` carry no written type; `H.Adj a x` and `H.Adj b y` force all four to
have type `V`, so `≠` is inequality in `V`. Its doc comment calls it the
absence of a four-cycle, allowing arbitrary deletions of edges.

The theorem's type, in words: for every natural number `M` there are a type
`V` in universe `0` and a simple graph `G` on `V` with `Nonempty V`,
`(M : ℕ∞) ≤ G.chromaticNumber`, and, for every simple graph `J` on `V` with
`J ≤ G` and `FourCycleFree J`, `J.Colorable 6`.

The definitions it reaches are Mathlib's at the pin (Apache License 2.0), as
the report quotes them; the grader checked each line. `J.Colorable 6` is the
existence of a graph homomorphism to `completeGraph (Fin 6)`, that is a proper
coloring with at most six colors. `G.chromaticNumber` is the infimum in `ℕ∞` of
the `n` for which `G` is `n`-colorable, with `⊤` when there is none. The
coercion of `M` is the order embedding `ℕ → ℕ∞`.

**What each target's type is.** The report's account holds. The theorem is not
the task's target and contains no `answer(…)`, so the answer option that the
validator's lakefile sets and the task's term elaborators in `TaskSupport` do
not touch it. The audit patch and the port act on formal-conjectures and on
proofs; the eleven lines reach no formal-conjectures declaration, and their
meaning is fixed by the lines, Mathlib and Lean core.

**Name resolution.** The grader read `resolveGlobalName` and
`resolveUsingNamespace` in Lean core `src/Lean/ResolveName.lean` at `v4.34.1`
(Apache License 2.0). The resolver first tries the current namespace and its
parents; only when that finds nothing does it try the root name and the open
namespaces together:

```lean
      match resolveUsingNamespace env opts id ns with
      | resolvedIds@(_ :: _) => resolvedIds.eraseDups.map fun id => (id, projs)
```

So `FourCycleFree` resolves to `Bounty.FourCycleFree`. `Adj`, `Colorable` and
`chromaticNumber` are reached by dot notation on `SimpleGraph`. The bare name
`Nonempty` is not in `Bounty` (the preparer's search and `TaskSupport`), so it
is resolved at the root together with the open namespace `SimpleGraph`; the
grader's search of the 89 Mathlib and 38 formal-conjectures SimpleGraph files
at the pins found no declaration `SimpleGraph.Nonempty`, so it is core
`Nonempty`.

### F1

**Comparison.** The sentence says: for every $M$ there is a finite graph $G$
with $\chi(G)>M$ such that every subgraph of $G$ containing no four-cycle is
$6$-colorable. Against the type:

- Quantifier order, the class of subgraphs (spanning `J ≤ G` against all
  subgraphs, by restriction of colorings), the meaning of `FourCycleFree` (no
  four-cycle as a subgraph, not necessarily induced), `Colorable 6`, and
  `Nonempty V` (implied by $\chi(G)>M\ge0$) all agree, as the report says. The
  grader rederived each.
- The bound: at one $M$, `↑M ≤ χ` is weaker than $\chi>M$; over all $M$ the
  two are equivalent, since the type at $M+1$ gives $\chi>M$. The report's
  witness at $M=1$ (one vertex, no edges) is correct.
- Finiteness: the type does not say that `V` is finite. At $M=0$,
  $V=\mathbb{N}$ with the empty graph satisfies the body. The sentence's body
  requires a finite graph. This is a real difference of object.
- The difference closes through the de Bruijn–Erdős theorem. Mathlib states it
  as `SimpleGraph.nonempty_hom_of_forall_finite_subgraph_hom`
  (`Mathlib/Combinatorics/SimpleGraph/Finsubgraph.lean`, line 154, Apache
  License 2.0); the grader checked that the section with `[Finite V]` closes at
  line 120, so the theorem's only finiteness hypothesis is `[Finite W]` on the
  target graph, as the closure needs. Applied with the target
  `completeGraph (Fin M)`, the type at $M+1$ yields a finite induced subgraph
  of chromatic number above $M$ whose four-cycle-free subgraphs are
  $6$-colorable. Neither the sentence nor the type states this theorem.

**The grader's own attacks.** Three attacks the report did not make:

1. *Scoped-notation and open-namespace capture.* Line 13 opens `SimpleGraph`,
   which activates every notation scoped to that namespace. At the pins these
   include `χ(` (formal-conjectures `Coloring/Vertex.lean`, line 30), `α(`
   (`Clique.lean`, line 29), `J(` (`Johnson.lean`, line 38), and Mathlib's
   `⊑` and `⊴` (`Copy.lean`, lines 241 and 411). None of these tokens occurs in
   the eleven lines; the identifier `J` in `∀ J : SimpleGraph V` is never
   followed by `(`, so the `J(` token cannot fire. The open namespace also
   could capture the bare `Nonempty`; no `SimpleGraph.Nonempty` exists in the
   searched files. The attack fails.
2. *Binder inference in the definition.* The four binders of `FourCycleFree`
   are untyped. If elaboration gave `a b` and `x y` different types, the
   inequalities could be about something other than vertices of `H`. The
   adjacency hypotheses force all four into `V`, and the file compiles
   (assumption 1). The attack fails.
3. *Vacuity through an infinite witness.* If some infinite graph with
   chromatic number `⊤` satisfied the body for a reason unrelated to the
   mathematics, the type would be cheaply true and carry less content than the
   sentence beyond finiteness. It cannot. The complete graph on $\mathbb{N}$
   fails: by Erdős's theorem on graphs of large girth and large chromatic
   number, there is a finite graph of girth at least $5$ that is not
   $6$-colorable, and a copy of it on finitely many vertices of $\mathbb{N}$,
   with the other vertices isolated, is a four-cycle-free `J ≤ ⊤`. More
   generally, by the closure above, any witness at $M+1$ yields a finite
   witness at $M$. The
   type has exactly the content of the sentence once finiteness is supplied by
   compactness. The attack fails.

The grader also checked the two clauses on which the report made no new
attack. `Colorable 6` unfolds at `Coloring/Vertex.lean` line 163 to the
existence of a coloring into `Fin 6`, which is $6$-colorability. The universe:
the type fixes `V : Type`, and a finite graph is isomorphic to one on `Fin n`,
so universe `0` loses no witness of the sentence.

**Finding.** The type of `arc_counterexample_family`, read with
`FourCycleFree`, does not say what the sentence says: it asserts a graph on an
arbitrary nonempty type, not a finite graph. Every other clause matches,
exactly or by the reindexing of the bound. The gap is closed by the de
Bruijn–Erdős compactness theorem, which neither side states. Under the charge
of section 1 and the verdict rule of section 4.6 of the assignment, this is a
difference between the Lean statement and the reading, and the verdict is
refuted-as-stated.

## Rulings on the report's findings and limits

**Findings.**

- The type omits finiteness, with the witness $V=\mathbb{N}$, $G=\bot$ and the
  padding construction: upheld.
- The gap closes by de Bruijn–Erdős,
  `nonempty_hom_of_forall_finite_subgraph_hom` at the cited lines, and the
  type and the sentence are then equivalent: upheld. Its precise force: the
  per-$M$ body of the type is strictly weaker; as whole propositions, the two
  are equivalent given that proved theorem.
- `FourCycleFree` means "containing no four-cycle" (A1): upheld.
- Spanning subgraphs are equivalent to arbitrary subgraphs (A5, step 2):
  upheld.
- `↑M ≤ χ` against $\chi>M$, weaker at one $M$, equivalent over all $M$:
  upheld.
- `Nonempty V` is implied by the sentence: upheld.
- `Colorable 6` is $6$-colorability: upheld.
- `FourCycleFree` resolves to `Bounty.FourCycleFree`, and the dot-notation
  names cannot be captured by a file declaration (A3): upheld.
- The only formal-conjectures notations touching coloring are scoped "and the
  eleven lines do not open them": rejected as stated. Line 13's
  `open SimpleGraph` opens them. The finding survives on another ground: none
  of their tokens occurs in the eleven lines.
- `⊤` arises only for infinite `V` and is not junk (A4): upheld.
- The induced reading of "four-cycle" is set aside on standard terminology:
  upheld. The report's added support, that the page equates four-cycle-free
  subgraphs with girth-at-least-$5$ subgraphs of a triangle-free graph, does
  not discriminate: in a triangle-free graph every four-cycle is induced, so
  the two readings coincide there. Standard usage carries the ruling alone.

**Limitations.**

- The verdict rests on the assignment's three assumptions and on assumption
  4: upheld for the first three; assumption 4 is now discharged by the
  grader's reading of `TaskSupport`.
- The proof was not reviewed, and whether the record's graphs are finite is a
  fact about the proof: upheld. It does not change what the type says.
- Whether the theorem answers Problem 108, and the triangle-freeness sentence,
  were not assessed: upheld; both are outside F1 by the assignment.
- The dismissal of the induced reading is a judgment of terminology: upheld,
  with the remark above.

**Sentences of the reading outside a verdict.** The reading is the Claim
section's second sentence, and the verdict covers all of it. Its context is the
first sentence ("The answer is no."), the title and the description. The
description's "gives finite graphs of arbitrarily large chromatic number whose
four-cycle-free subgraphs are $6$-colorable" restates the second sentence and
carries the same finiteness gap if read as the type; it is context, not a
separate claim, and needs no separate verdict. "The answer is no", "Hence no
$f(7,5)$ exists" and the title concern the problem, which the assignment puts
outside F1; this grade decides nothing about them.

**What follows for the claim and for the page.** F1 is refuted as stated:
`arc_counterexample_family`'s type is not, by itself, a formal statement of the
second sentence; with Mathlib's de Bruijn–Erdős theorem it implies it. The
kept text of the claim page does not attribute the second sentence to this
theorem's type, so nothing on the page is refuted and the grade asks for no
change to the page. Any record that cites this theorem as the formal statement
of the second sentence must also cite the de Bruijn–Erdős theorem for
finiteness.

## Disagreements with the report

1. Disjointness of A2. The report says that a clause-by-clause pass over the
   object does not address finiteness. It does: finiteness is a property of
   the object. A2 is the first cycle's object comparison recast as a model
   search, not a structurally different route for that clause. This does not
   void the report, for the reasons under "Contract, part by part".
2. Scoped notations. The report says the eleven lines do not open the scoped
   coloring notations. Line 13 opens them. Immaterial, since no such token
   occurs in the lines.
3. Weakest step 1, side remark. The report says that if either inequality were
   missing from `FourCycleFree`, the definition would forbid every edge. With
   only one inequality missing, it forbids every vertex with two neighbours,
   so `FourCycleFree J` would hold exactly for graphs of maximum degree at most
   one; only with both missing does it forbid every edge. The step's
   conclusion, that the definition as written is the four-cycle reading, is
   unaffected.
4. Support for the subgraph reading. The page's equation of four-cycle-free
   and girth-at-least-$5$ subgraphs in a triangle-free graph is consistent
   with both the subgraph and the induced reading, so it does not support one
   over the other.
5. Two clauses without a new attack. The report leans on the first cycle's
   checks of `Colorable 6` and the universe for a different lemma. That
   covers nothing for this theorem; the grader's own check covers both.

## Grade

**F1: pass.** Accepted verdict: **refuted-as-stated**. The type of
`arc_counterexample_family`, read with the file's definition `FourCycleFree`,
omits that the graph is finite, which the second sentence of the Claim section
states; every other clause matches. The pass depends on no correction to a
page.

## Accepted judgment

For F1, this grade accepts that the Lean type of `arc_counterexample_family`,
as fixed by the eleven named lines, Mathlib at the pinned revision and Lean
core at `v4.34.1`, asserts for every natural $M$ a nonempty graph on some type
of universe `0` with chromatic number at least $M$ all of whose four-cycle-free
spanning subgraphs are $6$-colorable; that this is the claim page's second
sentence except that it does not say the graph is finite; and that the de
Bruijn–Erdős theorem, which Mathlib proves and neither side states, closes that
gap.

The grade concerns statements only. It does not say that any theorem is
proved, that the record's graphs are finite or triangle-free, or that the
theorem or the file answers Problem 108. It assesses no build, kernel check or
axiom report, and it relies on the assignment's explicit assumptions 1 to 3
and on the grader's reading of `TaskSupport` at the pinned
conjectures-validator commit.
