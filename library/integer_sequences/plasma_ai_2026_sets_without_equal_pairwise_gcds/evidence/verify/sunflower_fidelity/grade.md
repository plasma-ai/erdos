---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/grade
title: "Grade: statement-fidelity review of the fixed-base sunflower theorem (Problem 20)"
desc: |
  Pass for the statement-fidelity report on the fixed-base sunflower theorem,
  with the verdict refutation-failed accepted, the Statement of Problem 20
  found answered in full and no change to a page required.
created: 2026-12-03T09:01:24Z
updated: 2026-12-03T09:01:24Z
---

# Grade: statement-fidelity review of the fixed-base sunflower theorem (Problem 20)

***

## Subject and independence

**Grader.** An independent grader working in a fresh context, given only its
grading task. The grader took no part in writing the claim, the problem page,
the Lean development, the assignment, the frozen subject or the report, and is
distinct from the authors and from the reviewer. The model is Claude Opus 5.5.

**Date of examination.** 2026-12-03 (UTC).

**What was graded.**

- The report:
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/review.md`.
- The support files it names:
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/util/ChallengeMeaning.lean`
  and
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/util/PortedStatement.lean`.
- The assignment it answers:
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/sunflower_fidelity/assignment.md`.

**The reviewed subject.** Frozen at 2026-12-03T08:27:30Z:

- `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/sunflower_fidelity/mathematical_subject.md`;
- `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/sunflower_fidelity/Challenge.lean`.

**The external source.** The theorem is from the public repository
`openai/math` at commit `3344da59991ed94f9ba711217b29c1d760badfa6`: its file
`lean/OAI/Combinatorics/Sunflower/FixedBase.lean`, and its challenge file
`lean/ComparatorChallenges/Sunflower.lean`, which is the `Challenge.lean` of
the subject. The copy that was built is the port of that development to Lean
and Mathlib `v4.35.0`, vendored under `vendor/OAI/` in the public repository
`plasma-ai/erdos-535` at commit `f71f5b894d008b4ddafe13754b350b7fb3417692`.

**What the grader read.** The grading task; the report, its two support files,
the assignment and the two subject files, in full; the rule pages at the
corpus commit of 2026-12-03T08:27:30Z (`docs/verification.md` in full,
`docs/anatomy.md` sections "Tiers" and "Problems and claims", and
`docs/lean_authoring.md` sections "Statement fidelity and data discipline" and
"Statement fidelity and validation", after printing the pages' headings to find
them); for the subject check only, the two pages that the subject's section
headings name, at the same commit; in the external tree,
`vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean` and no other file; and
the Mathlib and Lean core sources listed under "The grader's own finding".

**The grader's exposures.**

1. The working environment placed the repository's root agent-instruction file
   and an organization-wide instruction file into context at the start. Both
   hold general rules and nothing about Problem 20, the claim, the release or
   the port.
2. Check 2 required reading the full problem page and claim page at the
   commit. Beyond the cut, that exposed the pages' front matter (including the
   claim page's description, status and scope), the problem page's Status,
   Source, References, Formalization link and Current assessment paragraphs and
   its generated library list, and the claim page's "Method and read depth",
   "Depends on." and "Standing" paragraphs. None of this text is used in the
   grader's finding; it is used only to say, in "The subject", what the cut
   left out.
3. To find the support files, the grader listed the report's own folder and
   its `util/` folder. The listings showed the report and its two support files
   and nothing else.
4. The grader's Lean check imports the ported module, so Lean loaded the
   compiled modules of the vendored development. Only the target's elaborated
   type, the modules that declare its constants and the source lines the
   compiled module records for it were inspected; no source of any other
   module was opened.

No message was sent or received, no web or repository search was made, and no
other agent was started.

## The assignment

**The seven items of "Independence and the assignment".**

1. *Refutation charge.* Present (section 1). It names concrete attack surfaces
   (weaker or stronger targets, Lean and Mathlib conventions, vacuous
   hypotheses, context capture in the ported file, an overstated Covers
   paragraph, checklist failures) and says that agreement is not the goal.
2. *Claim statement, convention and consumed ledger rows.* Present (section 2).
   The claim is the Claim, Covers and Formalization paragraphs read against the
   Statement, with a one-row table mapping the Formalization sentences to the
   target. No convention is added. The consumed-row list is "none". That is
   correct: the three paragraphs link only the problem page and a library
   card, name no L-number, and the Covers paragraph consumes only the Claim
   paragraph, which is in the subject.
3. *Exact subject.* Present (section 3): repository-relative paths, the freeze
   time, a frozen extraction under `evidence/assets/` supplied to the reviewer
   rather than extracted by it, and the external source with its pinned
   commits. The
   corpus revision is named by its time, not by its id. Convention 9 (Paths and
   dates, not hashes) bars a corpus commit id in a tracked file such as the
   assignment, and the reviewer evidently received the id with its operating
   instructions, since it read the rule pages at that revision. This is not a
   defect.
4. *Complete contract and checklist.* Present (section 4). Each copied section
   was compared byte for byte with the rule pages at the commit, and each is
   identical and complete: 4.1 is the whole of "Report contract — void if any
   part is missing"; 4.2 the whole of "Audit checklist — the canonical failure
   modes"; 4.3 and 4.4 the whole of the Erdos-specific "Whole-claim report" and
   "Audit checklist"; 4.5 the first paragraph of `docs/lean_authoring.md`
   "Statement fidelity and validation", as its heading says; and the three
   quoted paragraphs of 4.6 the verdict paragraphs of "Grading and claim
   standing" and of "Durable reports and current standing". The last paragraph
   of 4.6 is the assignment's own gloss of the verdict words for a fidelity
   review, marked as such ("Here the words mean this"); this grade uses that
   meaning.
5. *Durable home.* Present (section 5): the report path, `util/` for code, and
   the card's `evidence/verify/` as the record's home.
6. *Dependency standing.* Present (section 6): no consumed claim, so no ledger
   reading, with instructions for the Premises part.
7. *Batch leg and second cycle.* Present (section 7): neither applies.

**Exclusions.** The assignment supplies no private plan, motivating narrative,
sibling verdict or explanation of why the claim should hold. Its statement in
section 3.3 that the rule pages' other sections hold no text about this subject
is true: a search of the three pages at the commit for the problem, the
theorem, the release and the port finds nothing.

**Neutrality and facts.** The descriptions of the subject are neutral, with one
small exception. Section 2, under "What is not the claim", states as a fact
that "the Lean theorem states that some base exists and gives no bound on it",
which is word for word a sentence of the Covers paragraph under review. The
statement is true (the only condition on the base is that it is at least 1),
and the reviewer checked it independently, so it did not tilt the review.
Nothing the
assignment states as fact about the subject is wrong: the challenge file does
state the theorem over Mathlib alone, with no definition of its own and a
`sorry`; the ported file is a module of the Lean module system; and the
Covers paragraph says what section 2 says it says.

## The subject

**The cut is the pages' text, unchanged.** Each of the four cut paragraphs of
`mathematical_subject.md` was compared byte for byte with the page its section
heading names, at the commit: the Statement with
`wiki/problems/set_systems/E0020/_index.md`, and the Claim, Covers and
Formalization paragraphs with
`wiki/problems/set_systems/E0020/claims/2026_11_25_openai.md`. All four are
identical, links included. The file ends with a newline.

**What was left out.** From the problem page: the front matter (name, title,
description, tags, status, claim, dates), the navigation links, and the Status,
Source, References, Formalization, Current assessment and generated library
sections. From the claim page: the front matter (name, title, description,
authors, status, claim, scope, publication and submission dates, links,
dates), and the "Method and read depth", "Depends on." and "Standing"
paragraphs.

**Did the review need anything that was left out?** No. The left-out text that
bears on the subject is of three kinds. Standing and status text (both pages'
status fields, the problem page's Status paragraph, the claim page's
description and Standing paragraph) is excluded by the cut rule of
"Independence and the assignment", item 3, and rightly so. The claim page's
"Depends on." paragraph and its scope field restate what the subject already
gives: that no corpus claim is consumed and that the claim is to the whole
Statement. The "Method and read depth" paragraph and the problem page's
Formalization link concern the manuscript's proof and an outside formal
statement, neither of which the review needed. Neither page defines a
sunflower apart from the Claim paragraph's sentence, which was kept.

**Was anything kept that a reviewer should not have had?** No. The kept text is
the claim itself. The Formalization paragraph's "The copy that is built and
checked here is the port ..." reports which copy the corpus built; it gives no
finding on fidelity and is not acceptance text. The Claim paragraph's "The
theorem as stated would answer the Statement yes" is a sentence of the claim,
about the manuscript's theorem.

**The challenge statement against the ported statement.** The docstring and
statement of `erdosRadoSunflower` occupy lines 11–17 of `Challenge.lean` and
lines 45–51 of `vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean`. These
seven lines are identical byte for byte, so identical token by token, and so
are the `universe u` line and the three namespace lines. The contexts differ:
the challenge file imports Mathlib and opens `Classical` as scoped; the ported
file is a module (`module`, two `public import` lines of the vendored
development, `@[expose] public section`), opens `Classical` and `BigOperators`
as scoped, opens `OAI.LinearAlgebra.SpectralBooks` and
`OAI.LinearAlgebra.SpectralBooks.SiteTensor`, and places the theorem
`fixedBase_words` before `universe u`. They are the same statement: the
elaborated types print identically with every implicit argument, instance,
universe and full name shown, and every constant in the ported type is
declared in Lean's core library or Mathlib ("The grader's own finding").

## Assignment defects

The report names nothing as an assignment defect. It discloses three gaps that
come from the assignment's limits. Each is resolved here.

1. *The subject was not compared with the commit.* The reviewer read the
   subject files in the working tree and, having no git command on them, could
   not compare them with the pages. This is not a defect: the rules have the
   reviewer read the supplied extraction and leave its check to the grader.
   Resolved in "The subject": the cut is the pages' text at the commit,
   unchanged. The verdict is not left unsupported.
2. *The release's own files were not supplied.* The release's `FixedBase.lean`,
   its toolchain file, its Comparator configuration and its family page
   `lean/docs/379.md` were outside the read set, so the Formalization
   paragraph's line range (41–48), toolchain, family-page attribution and
   account of the port went unchecked, together with the reviewer's
   observation that the ported file's third line reads "Modified for the Lean
   module system and toolchain compatibility". This is not a defect. The
   assignment places what the Formalization paragraph says about the release
   outside the verdict, by name or under its general words ("beyond the
   statement of the theorem"), takes the identity of the two given files as an
   explicit assumption covered by a separate mechanical record, and gives the
   reviewer what the statement comparison needs. The grader may not read the
   release either, so the observation stays open, and it belongs to the
   mechanical record. It does not touch the statement: the seven statement
   lines of the ported file are the challenge file's, byte for byte. One
   inference, not a check: the ported file holds the theorem at lines 47–54
   without its docstring, and six of the lines before it (`module`, the
   comment, `@[expose] public section` and three blank lines) are of the kind
   a port to the module system adds; six lines fewer gives the lines 41–48
   that the Formalization paragraph gives for the release's file.
3. *The challenge statement was elaborated against the tree's Mathlib.* By
   the Formalization paragraph the release builds on an earlier toolchain,
   with its own Mathlib pin, which the reviewer did not have. This is not a
   defect: the assignment takes the challenge file as given, and the
   fidelity question for the built copy is its meaning under the tree's pins.
   The meanings of the names the statement uses are stable, as the reviewer
   argues; the one elaboration that may differ, `⊆` on `Finset` as `LE.le`
   rather than `HasSubset.Subset`, has the same meaning under either.

Defects the report should have disclosed and did not: none that bear on the
verdict. Two points are recorded for completeness. First, the non-neutral
sentence of section 2 noted under "The assignment" is true and did not tilt
the review. Second, the Formalization paragraph's sentence "Its proof
transfers to sets the lemma `fixedBase_words`, one base for all sunflower-free
word families over all finite alphabets" is neither in the claim table nor
named in the exclusion list. It falls under the exclusion's general words,
"beyond the statement of the theorem", since it describes the proof. The
visible proof of the ported theorem does call `fixedBase_words`, but the
meaning of `WordFree` lies outside every read set here, so the sentence is not
checked by this grade.

## Contract, part by part

- **Subject block.** Present and complete: the reviewer by role, fresh context
  and model; the date; both subject paths with the freeze time; the external
  source as section 3.2 names it; the claim scope and the statement that the
  assignment adds no convention; and the location of the reasoning and of the
  two Lean files, with rerun commands.
- **Independence section.** Present and complete: separation from authorship,
  allowed material, material read (with the Mathlib and core files listed under
  Premises), the loading of compiled modules, the state of the frozen subject,
  and three exposure events, each described with its basis. It records facts,
  not a transcript.
- **Restatement.** Present. Each name in the target is unfolded to Mathlib or
  core constants (`Finset`, membership, `Finset.card`, `⊆` as `LE.le` of the
  order on `Finset`, `∩` through `Finset.instInter` and `Multiset.ndinter`, the
  classical decision of equality, natural power, the order on `ℕ`, the
  universe), and the target is then stated in ordinary words before the
  comparison. The Statement is restated with its quantifiers, and its two
  readings (the upward closure that makes $f(n,k)<c^n$ an existence statement,
  and $n\ge1$) are argued. `Ne` and the numerals are not unfolded; they are
  core notions whose meaning is not in question. The part does what the
  contract asks.
- **Erdos audit checklist.** Present: all ten items, each with an explicit
  verdict and a reason.
- **Shared canonical failure modes.** Present: all seven, each marked.
- **Named patterns.** Present: all twelve, each marked, and the two
  neighbouring disciplines addressed.
- **Weakest steps.** Present: three steps (the $n\ge1$ reading, the passage
  from "more than $C^n$" to $f(n,k)<c_k^n$ for every $k$, and the sunflower
  encoding and ground set), each rederived and composed with the argument
  around it.
- **Strongest attack.** Present: capture of a name, notation or instance by
  the ported file's context, with the reason it failed (identical full prints
  across the two environments and equal types in the ported one) and five
  further attacks.
- **Premises.** Present: no consumed corpus claim; the external interface with
  its reading depth ("claims checked"); the Mathlib and core declarations
  relied on, by file; the two explicit assumptions; no batch order. The list
  omits three Mathlib files that the elaborated type reaches
  (`Mathlib/Basic/SetLike/Basic.lean` for `SetLike.instMembership` and
  `PartialOrder.ofSetLike`, `Mathlib/Algebra/Group/Monoid.lean` for
  `Monoid.toNPow`, and `Mathlib/Order/Defs/PartialOrder.lean`). The meanings
  they carry are fixed by the lemmas the report does cite (`Finset.mem_def`,
  `Finset.subset_iff`, and `npow` on `ℕ`), so the omission does not weaken the
  part.
- **Finding on the claim table's row.** Present: "faithful", clause by clause,
  with two remarks on precision.
- **Finding on each asserting sentence of the Covers paragraph.** Present: five
  findings, one for each of the paragraph's four sentences with the second
  split at its semicolon.
- **Scope finding.** Present: what the Statement asks, with its quantifiers;
  what a sunflower is on each side; and "in full", with the derivation checked
  in Lean.
- **Verdict and limitations.** Present under "Verdict and limitations":
  **refutation-failed**, written in full, with five limitations and one
  optional replacement sentence. No grading is attempted.
- **Retained checks.** Present: both files, what each does, exact commands
  with placeholders for the tree and the folder, and the printed output. The
  rerun of `util/ChallengeMeaning.lean` is recorded under "The grader's own
  finding".

No part is missing, and each part does what the contract asks.

## Independence and exposure ruling

**The reviewer is independent.** It worked in a fresh context, from the
assignment and operating instructions only, took no part in authorship, and
neither sent nor received any message. Nothing in the report draws on
material outside its read set.

Each disclosed exposure, by the content test of "Independence and the
assignment":

1. *Instruction files in context.* Immaterial. They hold general repository
   rules and nothing about this subject; no finding, attack or reading in the
   report depends on them.
2. *A listing of the card's `evidence/verify/` folder.* Immaterial. The
   reviewer saw four entry names (`_index.md`, `comparator_record.md`,
   `statement_fidelity`, `sunflower_target.md`) and opened none. Names carry
   no verdict. Nothing in the report could only have come from them: its
   references to a separate mechanical record come from the assignment, its
   strongest attack is the context-capture attack that the assignment's section
   1 names, and its other attacks follow the same list. The listing did not
   blunt the charge: the report attacks every row and sentence and proves its
   derivations in Lean. Listing a corpus folder outside the subject was more
   than the work needed, but it was disclosed and it exposed no text.
3. *A failed open of a wrongly named file.* Immaterial: nothing was read.

The loading of the vendored development's compiled modules through an import
was allowed by the assignment's section 3.5 and disclosed. Immaterial: only
the target's elaborated type entered the report.

## The grader's own finding

**Definitions checked.** The report's account of each definition it cites was
checked against the pinned sources:

- `Mathlib/Data/Finset/Defs.lean`: `Finset` is a multiset with no duplicates;
  its `SetLike` instance makes `a ∈ s` membership in the underlying multiset
  (`Finset.mem_def`); its partial order is `PartialOrder.ofSetLike`;
  `Finset.subset_iff`.
- `Mathlib/Basic/SetLike/Basic.lean`: `PartialOrder.ofSetLike`,
  `Preorder.ofMembership` and `LE.ofMembership`, under which `s ≤ t` is
  `∀ x, x ∈ s → x ∈ t`; `SetLike.instMembership`.
- `Mathlib/Tactic/SetNotationForOrder.lean`: `⊆` on a type tagged
  `use_set_notation_for_order`, as `Finset` is, elaborates to `LE.le`.
- `Mathlib/Data/Finset/Card.lean`: `Finset.card` is the multiset cardinality.
- `Mathlib/Data/Finset/Lattice/Basic.lean`: the `Inter (Finset α)` instance is
  `Multiset.ndinter` under `[DecidableEq α]`; `Finset.mem_inter`.
- `Mathlib/Data/Multiset/FinsetOps.lean`: `Multiset.ndinter` is a filter by
  membership; `Multiset.mem_ndinter`.
- `Mathlib/Algebra/Group/Nat/Defs.lean`: `Nat.instCommMonoid` has
  `npow m n := n ^ m`, and `Nat.instMonoid` is inferred from it.
- `Init/Classical.lean`: `Classical.propDecidable` is a scoped instance of low
  priority.
- `Lean/Expr.lean`: `BEq Expr` is `Expr.eqv`, alpha-equivalence ignoring
  binder annotations.

Each account in the report is accurate. Its account of `npow` is accurate in
effect: the field is set on `Nat.instCommMonoid`, from which `Nat.instMonoid`
is inferred.

**The target in ordinary words.** For every natural number $r\ge3$ there is a
natural number $C\ge1$ such that, for every natural number $k$, every type
$\alpha$ (of a fixed universe level) and every finite set $F$ of finite subsets
of $\alpha$: if every member of $F$ has exactly $k$ elements and $F$ has more
than $C^k$ members, then some $r$ members of $F$, distinct, and some finite
set $K$ satisfy $A\cap B=K$ for every two distinct members $A,B$ among them.

**The row of the claim table: faithful.** Each clause of the Formalization
sentence ("for every $r\ge3$ there is a natural number $C\ge1$ such that, for
every $k$, every type $\alpha$ and every finite family $F$ of $k$-element
finite subsets of $\alpha$ with more than $C^k$ members, some $r$ distinct
members of $F$ have one common pairwise intersection") has its counterpart in
the type, with the strict inequality and with the existential over the base
outside the universal over $k$, $\alpha$ and $F$. "Every type $\alpha$" is
read per universe level, as Lean's universe polymorphism gives it; the base
found at level zero also serves every level, since a finite family of finite
sets has a finite union that relabels injectively into $\mathbb{N}$, keeping
sizes, distinctness and intersections. The next sentence is true:
the base precedes $k$ and the ground type; $f(n,k)\le C^n+1$ for every $n$,
including $n=0$, where for $k\ge2$ no family of $0$-element sets has two
members, so $f(0,k)=2=C^0+1$; the Statement is answered for $k\ge3$; and the
target does not state the manuscript's bound on $\log B_r$. The challenge
file's statement and the ported file's statement are the same statement.

**The Covers paragraph, sentence by sentence.**

1. "The whole Statement, through the Lean theorem that the Formalization
   paragraph describes." True, with the Statement read for $n\ge1$, the only
   range in which it can hold.
2. "For each $k\ge3$ that theorem gives a natural number $C$ such that every
   family of more than $C^n$ distinct $n$-element sets contains a
   $k$-sunflower, so $f(n,k)\le C^n+1<(C+2)^n$ for every $n\ge1$, and
   $c_k=C+2$ answers the question; the cases $k\le2$ are trivial, as the Claim
   paragraph says." True. The theorem at $r=k$ and uniformity $n$ covers finite
   families over any type; an infinite family, or one over any ground set,
   contains a finite subfamily of $C^n+1$ members, which relabels into
   $\mathbb{N}$. For $n=j+1$ and $C\ge1$,
   $C^{j+1}+1<C^j(C+2)\le(C+2)^{j+1}$. For $k\le2$ any $k$ distinct members
   form a $k$-sunflower, so $f(n,k)\le k<3\le3^n$.
3. "The Lean theorem states that some base exists and gives no bound on it."
   True; see the second attack below.
4. "The manuscript's bound on $\log B_r$ goes beyond the Statement, is not
   formalized, and is not covered by the Lean theorem." True of the target:
   the Statement asks only that some $c_k$ exist, and the target asserts only
   existence. "Is not formalized" speaks of the whole release, which no read
   set here reaches; the sentence narrows the claim rather than widening it,
   so it cannot overstate what the targets settle.

**The report's failed attacks, checked.** The context-capture attack fails, by
the grader's own check below. Vacuity fails: `hypothesis_satisfiable` and
`triangle_no_sunflower` compile with the standard axioms only, and the
triangle forces $C\ge2$ when $r=3$. Default values fail: the constants of the
type, listed below, include no infimum, supremum, division, logarithm or root.
Quantifier order fails: the full print puts the existential over the base
outside the universal over $k$, $\alpha$ and $F$. Strictness and distinctness
fail as the report says.

**The grader's own attacks.**

1. *A definition or instance of the vendored development hidden in the
   ported type.* The report compares the ported type with the challenge
   statement elaborated in the ported environment, which a global instance of
   the vendored closure would affect on both sides alike, and separately
   compares printed text across environments. The grader attacked the point
   directly: every constant in the ported theorem's elaborated type was listed
   with the module that declares it. All 27 are declared in `Init` or
   `Mathlib`; none is declared in the vendored development. The theorem is
   declared in `OAI.Combinatorics.Sunflower.FixedBase`, its universe
   parameters are `[u]`, and the compiled module records it at source lines
   45–54, which are the docstring, statement and proof of the file read. Its
   full print is identical to the challenge statement's full print over
   Mathlib alone. The attack failed.
2. *"Gives no bound on it" against the condition $1\le C$.* The type does
   bound the base below. The attack fails: raising the base only weakens the
   hypothesis, so any working base can be raised to at least 1, and the
   condition carries no information about sunflower-free families. In its
   evident sense, no upper bound and no value, the sentence is right.
3. *"One common pairwise intersection" read as a nonempty common intersection
   of all $r$ sets.* That reading would be a different notion. The attack
   fails: the sentence says "pairwise", the type requires every two distinct
   members to meet in the same $K$, and the common intersection of all members
   is then $K$, which may be empty, as the Claim paragraph's definition says.

**The grader's Lean file.**
`library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/util/grader_constant_origins.lean`
imports `OAI.Combinatorics.Sunflower.FixedBase`. It prints the ported
theorem's type with `pp.all`; prints the module that declares the theorem, the
source lines the compiled module records and the universe parameters; lists
every constant in the type with its declaring module; and fails if any
constant is declared outside `Init` and `Mathlib`. In the command, `<tree>` is
a built copy of `plasma-ai/erdos-535` at commit
`f71f5b894d008b4ddafe13754b350b7fb3417692` and `<util>` is the `util/` folder
beside the report:

```sh
nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean --root=<util> <util>/grader_constant_origins.lean
```

It exits 0. It prints the 41-line `pp.all` block, identical line for line to
the block that `util/ChallengeMeaning.lean` prints over Mathlib alone and to
the block in the report, and then:

```text
theorem declared in: OAI.Combinatorics.Sunflower.FixedBase
recorded source lines: 45-54
universe parameters: [u]
  And : Init.Prelude
  Classical.propDecidable : Init.Classical
  Eq : Init.Prelude
  Exists : Init.Core
  Finset : Mathlib.Data.Finset.Defs
  Finset.card : Mathlib.Data.Finset.Card
  Finset.instInter : Mathlib.Data.Finset.Lattice.Basic
  Finset.instPartialOrder : Mathlib.Data.Finset.Defs
  Finset.instSetLike : Mathlib.Data.Finset.Defs
  HPow.hPow : Init.Prelude
  Inter.inter : Init.Core
  LE.le : Init.Prelude
  LT.lt : Init.Prelude
  Membership.mem : Init.Prelude
  Monoid.toNPow : Mathlib.Algebra.Group.Monoid
  NPow.toPow : Mathlib.Algebra.Group.Monoid
  Nat : Init.Prelude
  Nat.instMonoid : Mathlib.Algebra.Group.Nat.Defs
  Ne : Init.Core
  OfNat.ofNat : Init.Prelude
  PartialOrder.toPreorder : Mathlib.Order.Defs.PartialOrder
  Preorder.toLE : Mathlib.Order.Defs.PartialOrder
  SetLike.instMembership : Mathlib.Basic.SetLike.Basic
  instHPow : Init.Prelude
  instLENat : Init.Prelude
  instLTNat : Init.Prelude
  instOfNatNat : Init.Prelude
all 27 constants are declared in Init or Mathlib
```

It was compiled twice, from a scratch copy and at its retained path, with the
same output. The file fails on any constant from another module, so it has a
failing input. It names the theorem and does not quote the release's Lean.

**Reproduction of the report's checks.** A byte-identical copy of
`util/ChallengeMeaning.lean` was compiled with the report's command (with the
copy's folder as `--root`). It exits 0 and prints the copied-`sorry` warning,
the six axiom lines exactly as the report gives them, and a 41-line `pp.all`
block identical to the report's. `util/PortedStatement.lean` was not rerun
verbatim, to limit the heavy compiles; its textual half is reproduced by the
grader's file, whose print of the ported type matches the challenge print.

**The scope.** The Statement defines $f(n,k)$ as the least $m$ such that every
family of $m$ or more distinct $n$-element sets contains a $k$-sunflower, and
asks whether for each $k$ there is a constant $c_k>0$, depending on $k$ alone,
with $f(n,k)<c_k^n$ for every $n$. At $n=0$ no constant can work for $k\ge1$,
since $c^0=1$ and the empty family has no $k$-sunflower; so the question is
for every $n\ge1$, and it would be answered as well by any reading that asks
only for large $n$. The Statement does not define a sunflower; the standard
meaning, and the Claim paragraph's, is $k$ distinct sets whose pairwise
intersections all equal one set, possibly empty. In the theorem a sunflower is
a subfamily of exactly $r$ members, distinct because a finite set of sets has
no repeats, with one set $K$ equal to the intersection of every two distinct
members. The two notions agree, and the variant that also asks for nonempty
petals agrees for distinct sets of equal size. The theorem gives what is
asked, in full: for $k\ge3$, $c_k=C+2$ with $C$ the theorem's base at $r=k$;
for $k\le2$, $c_k=3$ trivially. The report's finding, "in full", is correct,
and no sentence of the Covers paragraph needs changing.

The finding the page reports

The Statement asks whether for each $k$ there is a constant $c_k>0$,
depending on $k$ alone, with $f(n,k)<c_k^n$ for every $n\ge1$ (at $n=0$ no
constant works for $k\ge1$, since $c^0=1$), where a $k$-sunflower is $k$
distinct sets whose pairwise intersections all equal one set, which may be
empty. For each $k\ge3$ the Lean theorem gives a natural number $C$, chosen
before $n$ and the ground set, such that every finite family of more than
$C^n$ distinct $n$-element sets contains $k$ distinct members whose pairwise
intersections all equal one set, which is a $k$-sunflower in the Statement's
sense. Since every larger or infinite family contains such a finite family,
this gives $f(n,k)\le C^n+1<(C+2)^n$ for every $n\ge1$, and with the trivial
cases $k\le2$ the theorem answers the Statement in full. It states only that
the base exists and gives no bound on it, so it does not contain the
manuscript's bound on $\log B_r$, which goes beyond the Statement.

## Rulings on the report's findings and limits

**Findings.**

1. *The row is faithful.* Upheld.
2. *Precision remark 1: "every type $\alpha$" means every type of one universe
   level, which is immaterial.* Upheld; the relabeling argument is sound.
3. *Precision remark 2 and the offered replacement: the second Formalization
   sentence uses $k$ for both the theorem's uniformity and the problem's
   number of petals.* The sentence is true as written, since the Claim
   paragraph has already set the dictionary between the two notations. It is a
   matter of notation, not content. This grade does not require the change.
   The reviewer's replacement is accurate, and a page that adopts it changes
   no claim; the verdict holds for the page with or without it.
4. *The ported statement is the challenge statement.* Upheld, and confirmed by
   the grader's own check.
5. *Observation on the ported file's third line against "only in the lines
   that the Lean module system needs".* Unresolved and outside the verdict; it
   does not touch the statement. It belongs to the mechanical record, which
   can compare the two files; the grader may not read the release.
6. *Covers sentence 1, correct for $n\ge1$.* Upheld.
7. *Covers sentence 2 (first part), correct.* Upheld.
8. *Covers sentence 2 (after the semicolon), correct; the Claim paragraph's
   reason speaks to $k=2$, and $k\le1$ is as trivial.* Upheld. No change is
   needed: "trivial" covers all three cases.
9. *Covers sentence 3, correct.* Upheld.
10. *Covers sentence 4, "correct as far as the reviewed material reaches".*
    Upheld. The unverified clause narrows the claim and cannot overstate it.
11. *The scope: in full.* Upheld.
12. *Checklist, failure modes and named patterns.* Upheld, item by item. Under
    "Reproduction", the reviewer's rerun statement is borne out for
    `util/ChallengeMeaning.lean`. Under "Verifier quotations are claims",
    "not applicable" is right: the subject characterizes a configuration and
    the port's own record, not a verifier's ruling.
13. *Weakest steps.* Upheld; each rederivation was checked, and the arithmetic
    of step 2 is proved in Lean.
14. *Strongest attack failed.* Upheld.
15. *Verdict: refutation-failed.* Upheld.

**Limitations.**

1. *Proofs not reviewed; that the compiled module comes from the source read
   is for the mechanical record.* Accepted. The recorded source lines 45–54
   are consistent with the source read but do not prove the module was built
   from it.
2. *The challenge statement elaborated against the tree's Mathlib, not the
   release's.* Accepted; see "Assignment defects", item 3.
3. *The release's files not given; the Formalization paragraph's sentences on
   them unchecked.* Accepted; they are outside the verdict.
4. *"Not formalized" checked only against the target and the ported file.*
   Accepted.
5. *The license of the release's Lean is unknown, and the report and
   `util/ChallengeMeaning.lean` quote the statement in full.* Not a verdict
   matter. Before filing, the integrator should check the release's license:
   "Durable reports and current standing" provides how a filed record leaves
   out a quotation of Lean published without a license. This grade and the
   grader's file name the declaration and do not quote it.

## Disagreements with the report

There is no disagreement on any finding, the scope, any limitation or the
verdict. Minor points:

1. The report gives the ported file 59 lines; it has 58.
2. Its Premises omit three Mathlib files that the elaborated type reaches
   (listed under "Contract, part by part"); the cited lemmas fix the same
   meanings, so nothing depends on it.
3. It offers its replacement sentence as a change it "would" make; this grade
   rules the change optional.
4. To check that its own folder existed, it listed the card's
   `evidence/verify/` folder, which exposed the names of other records. A
   check of its own folder alone would have done. The exposure is immaterial,
   but a reviewer should not list folders outside its read set.

## Grade

**Pass.** The assignment meets the seven items and the exclusions, and its
copied rule text is complete and unchanged. The subject is the pages' text at
the commit, unchanged. Every part of the report contract is present and does
what the contract asks. The reviewer is independent, and every disclosed
exposure is immaterial.

**Verdict accepted: refutation-failed.** In the meaning that the assignment's
section 4.6 gives it here: the target
`OAI.Combinatorics.Sunflower.erdosRadoSunflower`, as `Challenge.lean` states
it and as the ported file states it, states its row of the claim faithfully;
the two copies are the same statement; and every asserting sentence of the
Covers paragraph survives attack, including its scope: the theorem answers the
Statement in full.

**Changes to a page.** This grade calls for none. If the claim page adopts the
reviewer's optional replacement of the second Formalization sentence, the
verdict holds for the changed page.

## Accepted judgment

This grade accepts that the Lean theorem
`OAI.Combinatorics.Sunflower.erdosRadoSunflower`, in the release's challenge
file and in the ported copy that was built, says what the claim page's
Formalization paragraph says it states. The two copies are the same statement.
The theorem answers Problem 20's Statement in full, as the Covers paragraph
says, for every $n\ge1$, the only range in which the Statement can hold.

It does not cover whether the proofs are correct, which is the mechanical
record's subject, nor whether the compiled copy was built from the source
read. It does not cover the release's own files beyond its challenge file, nor
the Formalization paragraph's sentences on the toolchain, the line range, the
family page, the Comparator configuration, the module count, the keyword
search, the proof's transfer from `fixedBase_words`, or the account of the
port. It does not cover the manuscript's theorem or its bound on $\log B_r$,
whether the result is new, or whose it is. It accepts no written proof, and it
asserts no numerical tier.
