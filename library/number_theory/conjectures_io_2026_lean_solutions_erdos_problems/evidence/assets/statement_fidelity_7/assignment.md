# Assignment: second-cycle statement-fidelity review of a theorem of the Conjectures.io record for Problem 108

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

A record on the bounty site Conjectures.io holds a Lean 4 file that proves a
target, the negation of a formal-conjectures statement of Erdős Problem 108.
The corpus has a claim page for the record. Its Claim section states, in
ordinary mathematical words, a family of graphs that the record is said to
give. The record's file contains a theorem, `arc_counterexample_family`, that
is stated with a definition of the file's own, `FourCycleFree`.

This review asks one thing. Does the type of that theorem, read with that
definition, say what the second sentence of the claim page's Claim section
says?

It is a whole-statement fidelity review under `docs/verification.md` and the
fidelity form of `docs/lean_authoring.md` (section 4.5 below). It compares
statements. The proof is not under review, and nothing is built.

It is a second cycle. An earlier review compared another Lean statement of the
same file with the same page. Section 7 lists the attacks that review made and
requires yours to be structurally different.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the claim page, the problem page, the
Lean file, the formal-conjectures statement or the earlier review, and who has
not seen the context in which they were written. If that is not true of you,
write so in the report file named in section 5 and stop. A grader distinct from
you and from the pages' authors grades your report; you do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. Try to show that the theorem's type does not say what
the sentence says: that it is weaker, stronger or differently conditioned; that
it differs in an object, quantifier, hypothesis, convention, constant,
exceptional case or conclusion; that the file's definition means something
other than "containing no four-cycle"; that a default value, a junk value or a
degenerate case of a Lean definition makes the type say something other than
the mathematics; or that the statement or its reading fails an item of the
audit checklist in section 4. Where the two differ, say whether the difference
can be closed by a standard theorem that neither states, and name the theorem;
the grader rules on what follows for the page.

Agreement is not the goal. A finding that the statement is faithful needs a
report that exhibits serious attempts to break it.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** The claim, called F1 here, is that the type of
`arc_counterexample_family`, read with the file's definition `FourCycleFree`,
says what the second sentence of the Claim section of `01_e0108_claim.txt`
says. That sentence begins "For every $M$ there is a finite graph". The
reading is that sentence, with the first sentence of the same section and the
page's title and description as its context.

| Claim | The Lean statement                                                                         | Reading (extraction file) | Context (extraction file) | What the sentence states                                   |
| ----- | ------------------------------------------------------------------------------------------ | ------------------------- | ------------------------- | ---------------------------------------------------------- |
| F1    | The type of `arc_counterexample_family`, with the definition `FourCycleFree`, in the solution file's lines | `01_e0108_claim.txt`      | `02_e0108_problem.txt`    | A family of graphs, one for every $M$, as the sentence says |

The extraction files are in `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/` of the corpus repository.

**Where the Lean statement is.** The record's file is under reserved terms, so
the library does not hold it. Section 3.3, item 4, names the eleven lines of it
that you may read: its one `open` line, its universe line, the comment and the
three lines of the definition `FourCycleFree`, and the two-line comment and the
three lines of the theorem's statement. In the corpus's replay the file is
compiled between the two small files `SolutionHeader.lean.txt` and
`SolutionFooter.lean.txt` of the task folder, which you may read; the header
imports the formal-conjectures file of Problem 108 and opens the namespace
`Bounty`.

**What is not the claim.** The rest of the Claim section, the section "Formal
statement" and the kept sentence of the Acceptance paragraph concern the
task's target and another lemma of the file. They are in the extraction so
that you can read the sentence in its place. They are not under review here,
and whether the theorem answers the problem's question is not asked. The third
sentence of the Claim section says that the graphs are triangle-free; it is
not part of the claim either.

**Conventions.** The meaning of the Lean statement is fixed by Lean, by the
eleven lines, and by the definitions of Mathlib and Mathlib's dependencies at
the versions section 3.2 names. The reading uses the conventions that the
extraction states. This assignment adds no convention of its own.

**Explicit assumptions.** This review takes three things as given, and none is
under review here. First, that the record's file compiles in the corpus's
replay environment with the definition and the theorem as the eleven named lines
state them; the corpus's kernel replay is the check of that. Second, that the
kept text's words "which the kernel replayed with it" refer to that replay and
add nothing to it. Third, a statement of the preparer about the lines of the
solution file that you do not read: the preparer searched the file and found
that it declares no notation, macro, syntax, instance, attribute or option, that
its line 13 is its only `open`, that `FourCycleFree` is defined once, at line
61, outside every section and namespace of the file, and that none of its
declarations is named `Adj`, `Colorable`, `chromaticNumber` or `Nonempty`.
Record all three under the report's Premises part.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the extraction. The extraction names no native corpus claim (no L-number). The
Lean statement belongs to an external development, which carries no row of the
corpus's claim ledger. If you find that the subject consumes a corpus claim,
disclose the omission in the report as an assignment defect; the grader
resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is the text of these two pages of the corpus repository, as they
stood at its commit of 2026-11-29T06:45:23Z, cut on 2026-11-29 (UTC) to a
reviewer's subject under `docs/verification.md` "Independence and the
assignment", item 3, and eleven lines of one Conjectures.io solution file:

- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md`
  (the claim page)
- `wiki/problems/graph_coloring/E0108/_index.md` (Problem 108)
- the solution file of the Conjectures.io record
  `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
  <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
  which the library does not hold, lines 13, 15, 60 to 63 and 1763 to 1767
  only

You read the two pages only through the frozen extraction. These files are the
only pages you read from the corpus about the subject:

- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/index.txt`,
  which lists each extraction file with the path and commit it was cut from
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/01_e0108_claim.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/02_e0108_problem.txt`

Open only these three files of that folder.

Each extraction file is its page's text at the commit, unchanged except where
text was removed. Each removal is marked by a line that begins
`[Extraction cut:` and says why the text was removed. Do not try to recover
removed text.

### 3.2 External revisions

These are the external versions this review relies on. All are public.

- **The corpus's replay environment.** The corpus replayed the record on
  `leanprover/lean4:v4.34.1` with Mathlib
  (<https://github.com/leanprover-community/mathlib4>) at revision
  `d13f23b723b8a846827a245b89c10fc7d3f11612` and Batteries
  (<https://github.com/leanprover-community/batteries>) at revision
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`. The source of Lean's core library
  is at the tag `v4.34.1` of <https://github.com/leanprover/lean4>. The
  theorem's statement uses notions of Mathlib and of the solution file only.
- **formal-conjectures**, <https://github.com/google-deepmind/formal-conjectures>,
  at commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`, for the one file that
  the solution header imports, `FormalConjectures/ErdosProblems/108.lean`, and
  what it imports. The replay built it with Conjectures.io's audit patch and
  the corpus's port applied; neither is needed to read the theorem's type,
  unless you find that an imported file declares a name or a notation that the
  eleven lines use.
- **The task folder** of <https://github.com/conjectures-io/conjectures-tasks>,
  `pool/tier-1/erdos-108-counterexample` at commit
  `275ef4824c41d41f97ac4e9fff95ca471de9341d`, for the two files
  `SolutionHeader.lean.txt` and `SolutionFooter.lean.txt` only.

Judge the statement as it reads in the corpus's replay environment.

### 3.3 What you may read

1. This assignment.
2. The three extraction files of section 3.1, in full.
3. From conjectures-tasks: the files `SolutionHeader.lean.txt` and
   `SolutionFooter.lean.txt` of the task folder at the commit of section 3.2.
   Fetch a file from
   `https://raw.githubusercontent.com/conjectures-io/conjectures-tasks/<commit>/<path>`.
   Nothing else from that repository.
4. Eleven lines of the solution file of the Conjectures.io record
   `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
   <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
   read from the working tree you are given with exactly this command, and no
   other line of it: `sed -n '13p;15p;60,63p;1763,1767p' <its path there>`.

5. From formal-conjectures at the commit of section 3.2: the file
   `FormalConjectures/ErdosProblems/108.lean`, the two root files
   `FormalConjecturesForMathlib.lean` and `FormalConjecturesUtil.lean`, and any
   file they import that declares a name or a notation the eleven lines use,
   fetched the same way from `google-deepmind/formal-conjectures`. To find a
   file, you may fetch the listing
   `https://api.github.com/repos/google-deepmind/formal-conjectures/git/trees/<commit>?recursive=1`
   once, save it to a scratch file and search it there for file names.
6. Mathlib's source files at the revision of section 3.2, and the source files
   of Lean's core library at the tag `v4.34.1`, through the public
   repositories only, fetched the same way. To find a file, fetch the listing
   `https://api.github.com/repos/leanprover-community/mathlib4/git/trees/<revision>?recursive=1`
   once, save it to a scratch file and search it there.
7. Batteries' source files at the revision of section 3.2, where Batteries
   defines a notion or a notation that the statement reaches.
8. These rule pages of the corpus, at its commit, by exactly these commands:
   - `git -C . show <the commit of 2026-11-29T06:45:23Z>:docs/verification.md`,
     in full;
   - `git -C . show <the commit of 2026-11-29T06:45:23Z>:docs/lean_authoring.md`,
     for its section "Statement fidelity and validation";
   - `git -C . show <the commit of 2026-11-29T06:45:23Z>:docs/anatomy.md`, for
     its section "Tiers".

   Each command prints the whole page. The pages' other sections hold general
   rules and no text about this subject.

Fetch every outside file without credentials. The extraction keeps the links
and URLs that the pages carry. Do not follow them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the claim pages and the problem
  pages themselves, in any checkout or at any commit, since the extraction is
  your only copy; any other page, source card, result page, research note,
  evidence folder, receipt or review record; and the corpus's history. Run no
  git command on the corpus except the three `git show <commit>:<path>`
  commands of section 3.3. Never run `git show` on a commit without a path, and
  run no `git log`, `git blame`, `git branch`, `git grep` or other search of
  the repository.
- The corpus repository's pull requests, issues and their comments.
- Anything in the working storage that holds this assignment other than this
  assignment, the three extraction files of section 3.1, the eleven named lines of
  the solution file and the files you write yourself.

- The record's Lean file, in any copy, beyond the eleven lines that item 4 of
  section 3.3 names. The proof is not under review.
- The earlier review of this claim page, its report, its grade, its assignment
  and its extraction, in any copy. Section 7 gives you all you may know of it.
- Anything else in formal-conjectures, conjectures-tasks or
  conjectures-validator: their other files, commit messages, branches, issues,
  pull requests, discussions and CI logs.
- Anything about who has checked the proofs or the statements, in any form:
  Conjectures.io's pages, records, reports and reviews; erdosproblems.com and
  erdosproblems.ai, their threads and claims; web pages, announcements, forum
  or chat threads, news, social media, papers and preprints. Make no web search
  on the subject.
- The issues, pull requests, discussions and chat of Mathlib, Lean, Batteries
  and the other dependencies. Read only their source files at the stated
  revisions.

### 3.5 How you work

- You read only. You build nothing: no Lean, no `lake`, no compilation, no
  package installation, and no elaboration of any file.
- You contact no one. Send no message, post nothing, and open no issue or
  comment. If something in this assignment blocks you, record it in the report
  as an assignment defect and go as far as the assignment allows.
- You write only the report and the support files named in section 5. You run
  no git command that writes, in any repository.
- If excluded material reaches you, stop reading it. Disclose in the report's
  independence record exactly what you received and how. The grader rules on
  whether it matters.

## 4. Audit checklist and report contract

The complete report contract and audit checklist of `docs/verification.md` at
the corpus commit are copied below without change: the shared report contract
(4.1), the shared audit checklist (4.2), and the Erdos-specific whole-claim
report (4.3) and audit checklist (4.4), which govern the report's part names
and its checklist here. Section 4.5 copies the fidelity form of
`docs/lean_authoring.md`, and section 4.6 copies the verdict words the rules
allow.

The whole-claim checklist governs this fidelity report. For the claim, the
report gives an explicit verdict on every item of the Erdos audit checklist
(4.4), with a reason for each item that does not apply, and marks each shared
canonical failure mode and each named pattern of the shared checklist (4.2).

The report has one Subject and independence part, the mathematical parts
(Restatement, Checklist, Weakest steps, Strongest attack, Premises, and the
verdict and its limitations) for the one claim, and a part that explains how
its attacks differ from the first cycle's, as section 7 asks. Under "Verdict
and grading", give your verdict and limitations only; the grading is the
grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-11-29T06:45:23Z, and say that you read it through the
  supplied extraction, named by its path.
- Name the external revisions as section 3.2 gives them; they are the external
  versions this review relies on. Name no corpus commit, tree or blob id and no
  per-file hash.
- Give the UTC date of your examination, and list the material you were
  allowed and the material you actually read.

### 4.1 Report contract

Copied from `docs/verification.md`, section "Report contract — void if any part
is missing":

This complete contract applies to a report used to warrant tier 1. Focused
reviews retain their stated scope and carry no tier. Tier 2 requires a Lean
proof that passes the tier law's axiom audit and an independent whole-statement
fidelity audit; a compiler-assumed proof records `assumes: compiler` under
[[compiler_trust]].

A report opens with a **subject** block containing the reviewer's role and
independence facts, the frozen subject as its repository-relative paths and the
date it was frozen, the exact claim scope and convention, and the independent
reasoning and, when computational, code location and rerun instructions. Its
**independence** section records how the reviewer was separated from authorship,
which material was allowed and actually read, whether the frozen subject stayed
unchanged (what was read is the frozen text of those paths), and whether any
excluded communication or search exposure occurred. It records relevant facts
and their basis, not a runtime transcript. A reader must be able to resolve what
was assessed and why the review qualifies as independent.

Use identifiable sections for every contract part below; in a batch, file
(a)–(e) for each claim. Equivalent descriptive headings are acceptable when the
parts are unambiguous.

- **(a) Restatement.** Restate the claim in the reviewer's own words, preserving
  all quantifiers, scope conditions, and the convention.
- **(b) Checklist verdicts.** Give an item-by-item verdict against every
  bulleted canonical failure mode and named pattern below. Mark an inapplicable
  mode explicitly; silence is not a verdict. The two disciplines referenced
  after the list are checked under their home pages and reported where they
  apply, rather than counted as additional checklist items.
- **(c) Weakest steps.** Re-derive the weakest steps, up to three, in the
  reviewer's own words.
- **(d) Strongest attack.** Explain the strongest attack attempted and why it
  failed, or exhibit the defect and its exact witness if it succeeded.
- **(e) Dependencies.** Every claim consumed as a premise on which the proof's
  validity rests must stand at tier at least 1, with no `standing: stale` mark,
  in the live claim ledger at verdict filing. A tier-0 load-bearing citation
  fails the audit. Record the dependency reading used; do not silently use the
  frozen ledger when the relevant standing has changed.

A claim mentioned only as the identification or refutation target, as
terminology, or as quoted definitional material is not automatically an (e)
citation. Definitional material is admissible only after the reviewer confirms
it is well-defined without relying on the tier-0 claim's unproved assertions. An
explicit hypothesis of a conditional statement is assumed, not certified: the
audit can warrant the implication while leaving its antecedent unresolved. The
reviewer checks that the statement and standing expose this qualification and
that no conditional conclusion is presented as unconditional. When a dependency
is pending, report (e) under both the current and pending standing if the
verdict cannot wait; the grader identifies the applicable reading rather than
granting the prospective tier.

A batch-internal citation satisfies (e) exactly when the cited claim passes in
the same report and the report records an acyclic verification order, cited
claims before citing claims. External dependencies must already satisfy (e). The
same rule applies to separate reports accepted together: grade and promote the
cited claim first, then the consuming claim, and record that ordering on both
cards. Batch-internal dependencies are declared on claim cards like any other
dependencies. Circular promotion does not establish a foundation.

A conclusion needs more than agreement with an author's output. Preserve the
independent mathematical attacks and reasoning. When verification relies on
computation, retain its independent code under the evidence contract, with exact
arithmetic where required, necessary inputs, and concrete rerun instructions. A
scratch-only implementation cannot satisfy that recomputation requirement; a
purely mathematical verification need not manufacture executable evidence.

### 4.2 Audit checklist

Copied from `docs/verification.md`, section "Audit checklist — the canonical
failure modes":

Every failure mode here is demotion on sight, wherever found, with the finding
filed in the report:

- "almost all" quietly upgraded to "all";
- induction that presupposes termination;
- probabilistic or averaging heuristics presented as proofs;
- circular use of a statement equivalent to the claim;
- exceptional sets dropped from density arguments;
- finite verification cited as more than base-case coverage;
- convergence of a relaxed or averaged system standing in for the actual
  objects.

Named patterns checked explicitly, each an instance of a canonical mode above:

- **Model-class transport instead of entailment** (an instance of circular use
  on the classification side): classify an axiom-system or certificate-class
  extension by the model class it admits — what structures satisfy it — never by
  the syntactic form of its axioms; two syntactically parallel extensions can
  differ wildly in strength. The entailment check is mandatory: before calling
  an extension new, check whether the base system already entails it.
- **Uniformity over an infinite family asserted from finitely many instances**
  (an instance of finite verification overreach): a constant or bound verified
  on finitely many family members quietly claimed uniform in the family
  parameter. Every uniformity claim states whether its constants depend on the
  family parameter.
- **Extremal claims are audited in the claim's own units**: a sharpness,
  inf/sup, or attained/not-attained sentence is checked by computing the
  extremum in exactly the claim's own coordinates (exact-rational ratios for a
  ratio claim), never by re-verifying neighboring absolute quantities — slack
  margins, counts, exit codes — however many independent implementations agree
  on those: redundant re-verification of the same coordinates adds no eyes.
- **Consequence sentences are claim surfaces**: every "hence X" / "so no Y" on a
  claim page is auditable and refutable on its own, independent of the display
  it follows — attack them separately. A stronger reading of your own corollary
  is a NEW claim (its own id, its own verification), never an in-place upgrade.
  Prefer budget phrasing over forcing phrasing for quantitative consequences
  ("depletes at rate r, repaid by Z" over "forces Z"): budget forms state
  exactly what is proved; forcing forms smuggle a quantifier and die under
  attack.
- **Carry hypotheses actually used by a quantified argument**: when an argument
  relies on an inventory's boundedness or realizability, state that hypothesis
  and the family it concerns. Dropping it can turn a true per-inventory result
  into an unsupported global assertion. An infinite family does not itself
  require a boundedness hypothesis; valid nonconstructive arguments remain
  available.
- **A composition inherits its unproved premises**: if a component leaves a
  consumed clause owed or unsupported, the claimed proof lacks that link,
  however sound its arithmetic. The source may stand at any tier without
  asserting the clause consumed. State the missing clause as an explicit
  hypothesis or prove it. Without another complete argument, the conclusion
  remains unresolved; refuting its statement requires a disproof, not merely a
  defect in the proposed proof. Read source statements and standing against the
  actual composition.
- **Reproducibility notes are claims**: rerun instructions, "N/N checks pass"
  lines, and harness-coverage statements are auditable claims — rerun the stated
  line verbatim from committed bytes and refute mismatches exactly like
  mathematical statements.
- **Verifier quotations are claims**: a card sentence characterizing a
  verifier's ruling is checked against the filed report and independent legs; an
  absent or reversed ruling is refuted exactly like a mathematical statement;
  see [[approach_vetting]] for source fidelity. The grader or integrator, who
  are not blind, make this check; the reviewer's subject excludes the card's
  standing text.
- **Verdict words spelled in full**: refutation-failed (the claim survived
  attack) and refuted-as-stated (the pinned statement fell) compress to the same
  abbreviation and are opposites — write the verdict words in full, every time,
  in every surface that carries them.
- **Certified-bracket functions fail loudly**: a numeric routine returning
  brackets or enclosures under a step or iteration cap must raise on cap
  exhaustion, never return the cap artifact as if certified; phase-sensitive
  quantities of periodic data use period-safe windows. The catch pattern:
  hand-derive one instance analytically and refuse to believe the code until
  they agree.
- **A harness leg with no failing input is decoration**: a leg that passes on
  every input whether or not the claim holds checks nothing — for each leg, name
  the input that would make it fail; replace tautological legs with sampled
  checks that can fail on both sides of the claimed boundary.
- **A gate that reads caches instead of re-running is defective**: a final gate
  that parses previously written summaries — return-code green over cached bytes
  — certifies nothing, per [[anatomy]]'s evidence contract. Check explicitly
  that every gate the verdict rides re-executes its generators; re-run them
  yourself where the reading leaves doubt.

Two neighboring disciplines live elsewhere: account for correlated samples
before statistical inference under [[approach_vetting]], and match each proof or
computational check to its actual coverage under
[[anatomy#evidence|the evidence contract]].

State a discovered failure mode in reusable mathematical terms and preserve its
exact witness or argument. The authorized integrator corrects the reviewed
result and reassesses directly affected consumers. Inspect analogous uses when
there is a concrete reason to suspect the same error and the search is worth its
cost. A reviewer stays inside the commissioned read set; wider independent
review follows the commissioning criterion above.

### 4.3 Erdos-specific whole-claim report

Copied from `docs/verification.md`, section "Erdos-specific", subsection
"Whole-claim report":

Erdos reports use the part names below, which filed records cite; this form
governs the report contract here.

A report used for tier 1 contains every part below. Equivalent headings are
acceptable; a batch reports the mathematical parts separately for each claim.

- **Subject and independence.** Identify reviewer, frozen statement and
  conventions, proof/code/input paths, allowed and actual reading, exclusions,
  and any exposure. Give independent code locations and concrete rerun commands
  when computation is used. Record facts supporting independence, not a process
  transcript.
- **Restatement.** Restate the proposition in the reviewer's own words with
  every quantifier, hypothesis, and scope qualification.
- **Checklist.** Give an explicit verdict for each item below, including why an
  item is inapplicable. Silence is not a verdict.
- **Weakest steps.** Identify and independently rederive the weakest steps, up
  to three, including how they compose with their surrounding argument.
- **Strongest attack.** Explain the strongest attempted refutation and why it
  failed, or retain the precise defect and witness if it succeeded.
- **Premises.** Record the consumed local claims' current standing, the exact
  external-source interfaces and reading depth, all explicit assumptions, and
  any batch acceptance order.
- **Verdict and grading.** Give the mathematical verdict and limitations. A
  distinct grader records pass or void for the report contract and independence,
  with reviewer and grader attribution on the claim.

Noncomputational reviews retain the mathematical attacks without artificial
code.

### 4.4 Erdos-specific audit checklist

Copied from `docs/verification.md`, section "Erdos-specific", subsection "Audit
checklist":

Erdos reports give their checklist verdicts against the items below, whose names
filed records cite; this list governs the checklist part here.

Inspect each item against the precise proposition and its proof:

- Quantifiers and scope: almost-all versus all, eventual versus all-order, limit
  inferior versus superior, and exceptional sets or boundary cases.
- Circularity: a target or equivalent statement assumed in its own proof,
  including induction that already presupposes its intended conclusion.
- Model and convention changes: a relaxed, averaged, transformed, or abstract
  system substituted for the actual objects without a proved transfer; compare
  hypotheses and entailment, not similar vocabulary or formula shapes.
- Finite and statistical overreach: finite cases or heuristic averages used as
  universal proofs; correlated samples counted as independent evidence.
- Uniformity: constants, error terms, exchanges of limits or sums, and bounds
  over an infinite family justified at their claimed parameter dependence.
- Extremal conclusions: infima, suprema, attained values, and sharpness checked
  in the proposition's own units, with required existence and boundedness.
- Consequences and composition: each “hence” statement checked separately; every
  consumed clause, inventory property, and interface supplied at its actual
  strength. A sound computation cannot fill an unproved bridge.
- Computation: exact inputs and arithmetic or certified bounds, correct ranges
  and coverage, meaningful failing cases, and nonzero failure exits. Exhausted
  numerical limits must not masquerade as certified enclosures.
- Reproduction: stated rerun commands and coverage claims checked from retained
  inputs; required computations rerun rather than inferred from cached success.
- Source and verdict fidelity: quotations and characterizations checked against
  the exact source or independent report, without strengthening its finding.

Keep findings scoped to the failed statement or argument. A new reusable failure
mode needs its actual witness or derivation, not a ban by analogy. Focused
reviews use the relevant items while retaining their narrower remit.

### 4.5 Fidelity form

Copied from `docs/lean_authoring.md`, section "Statement fidelity and
validation", first paragraph (the rest of that section governs the corpus's own
Lean builds and gate):

Tier 2 requires a kernel proof and an independent audit of the whole intended
mathematical statement, accepted by a grader distinct from author and reviewer.
The report identifies the exact source version and the Lean modules it read, by
path and date, unfolds necessary definitions, and compares objects, quantifiers,
hypotheses, conventions, constants, exceptional cases, and conclusion. It
accounts for every clause and the exact source specialization. A theorem of a
weaker or conditional statement does not verify the original target. Preserve
partial coverage explicitly under [[verification]] without extending a verdict
beyond its reviewed subject or inferring public acceptance.

### 4.6 Verdict words

The rules allow only these verdict words. Copied from `docs/verification.md`,
section "Grading and claim standing":

If only the proposed proof fails, report **proof defective; statement
unresolved**. That is neither a disproof nor a successful verification. Use
**refuted-as-stated** for an actual disproof of the frozen statement, and
**refutation-failed** when the claimed proof survives the commissioned attacks
under the full contract.

Write **refutation-failed** and **refuted-as-stated** in full wherever verdicts
are carried. They are opposites despite sharing initials. Never abbreviate them
into an ambiguous verdict.

Copied from `docs/verification.md`, section "Erdos-specific", subsection
"Durable reports and current standing":

Use **refutation-failed** when a proof survives the commissioned attacks under
the full contract, **refuted-as-stated** for a disproof of the frozen statement,
and **proof defective; statement unresolved** when only its supplied argument
fails. Write the first two in full because their initials coincide. A void
report warrants no tier. An unsound disproof restores only the standing
independently warranted by the record; it does not automatically promote the
claim.

Give one verdict for the claim, written in full. The claim that the verdict
decides is the claim of section 2: that the theorem's type, read with the
file's definition, says what the sentence says. Use **refutation-failed** when the claim survives your attacks,
and **refuted-as-stated** when you exhibit a difference between the Lean
statement and the reading or the question; say exactly where the difference
lies and what each side says.

## 5. Report location and durable home

Write the report to `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/review.md`.

Keep your independent reasoning in the report itself. Record each definition
you rely on by its repository, file path, line and revision; these are the
review's required mathematical inputs. If you use code, or need to keep an
input beside the report, put it in `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/util/`, and give in the report
each file's path, what it does and the exact command that reruns it. Keep
temporary work in your own scratch directory, outside the workspace.

Quote Lean exactly, and name its license beside the quotation.
formal-conjectures, Mathlib and Batteries are published under the Apache
License 2.0, and you may quote the declarations and definitions you compare.
From conjectures-tasks and conjectures-validator quote no more than the one
line that states a target or a declaration's header line, and say the rest in
words. The solution file is under reserved terms: quote from it no more than
the theorem's header line, its line 1765, and say the rest, the definition
included, in words. Cite everything else by repository, commit, path and line.

The record's durable home in the corpus is the card's verification folder,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/`, where the record is filed after grading. You write
nowhere else in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the external interfaces, which
are the formal-conjectures, Mathlib, Batteries and core definitions at the
pinned revisions that the statements reach, with your reading depth for each;
and record every explicit assumption, the three of section 2 among them. If
you find a consumed corpus claim, treat it as section 2 says.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose
verification relies on computation. This review compares statements by reading
and relies on no computation, so it needs no reproduction leg. If you do use a
computation, keep it as section 5 says.

This is a second cycle, so the second-cycle requirement of that section
applies: "A second independent cycle is a fresh adversarial review, not a
countersign of the first. Its assignment identifies the first cycle's attacks
from the frozen report and requires structurally different ones: another
attack surface, reproduction primitive, or refutation strategy. The second
report explains the disjointness."

The first cycle compared another Lean statement of the same file, the lemma
`counterexample_family`, with the same page. This assignment gives you its
attacks and none of its findings or verdicts. Its attacks, identified from
its filed report, were these:

1. It set the type of that lemma beside the Claim section's sentences and
   beside the page's sentence that describes the lemma, and compared them
   clause by clause: the object, the class of subgraphs constrained, and the
   bound on the chromatic number.
2. It derived from that lemma's type what the lemma gives for the problem's
   question.
3. It checked that lemma's statement for capture of a Mathlib name by a
   declaration of the file, for its universe, for the cast of $M$, for the
   value of `girth` on a graph without cycles, and for `Colorable 6` against
   a chromatic number of at most $6$.

Your Lean statement is another one, and it rests on a definition of the
file's own, which the first cycle did not read. Your attacks must be
structurally different from the three above: another attack surface or
another refutation strategy, not the same clause-by-clause comparison made
again on the new statement. You will still need a clause-by-clause reading to
state what each side says; give it in the Restatement, and do not count it as
an attack. In the report, name your attacks and explain, for each, why it is
not one of the three above. If you conclude that no structurally different
attack is possible on some part of the claim, say so and say why; the grader
rules on it.
