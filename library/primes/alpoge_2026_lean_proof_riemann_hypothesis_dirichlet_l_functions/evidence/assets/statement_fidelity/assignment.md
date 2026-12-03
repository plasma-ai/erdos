# Assignment: statement-fidelity review of five Lean theorems on the Riemann zeta function and Dirichlet L-functions

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

A Lean 4 development declares five theorems about the Riemann zeta function and
Dirichlet $L$-functions. The corpus has a source card for the development and
one result page per theorem. Each result page quotes its theorem's Lean header
and the definition that the theorem's type names, and gives a reading of the
statement in ordinary mathematical words. The card says what the five theorems
are and what they cover.

This review asks: do the five Lean statements say what the pages' readings say?
It is a whole-statement fidelity review under `docs/verification.md` and the
fidelity form of `docs/lean_authoring.md` (section 4.5 below). It compares
statements. The proofs of the five theorems are not under review.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the card, the result pages or the Lean
development, and who has not seen the context in which they were written. If
that is not true of you, write so in the report file named in section 5 and
stop. A grader distinct from you and from the pages' author grades your report;
you do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. For each of the five theorems, try to show that the
Lean statement does not say what the page's reading says: that it is weaker,
stronger or differently conditioned than the reading; that it differs from the
reading in an object, quantifier, hypothesis, convention, constant, exceptional
case or conclusion; that the page describes a definition wrongly; that a
consequence or characterization sentence in the subject does not follow from
the Lean statement; or that the statement or its reading fails an item of the
audit checklist in section 4. Treat each sentence of the card's kept text the
same way.

Agreement is not the goal. A finding that a statement is faithful needs a
report that exhibits serious attempts to break it.

## 2. Claim statements, conventions and consumed ledger rows

**The five claims.** Each claim is that the Lean declaration in its row, read
at both commits named in section 3.2, says what the page's reading says. The
page's reading is the page's title, its description and its Statement section,
as the extraction file in the row gives them. Every declaration is in
`src/Main.lean`; the table gives each type as the declaration writes it.

| Claim | Declaration in `src/Main.lean`         | Type as written                     | Page                                       | Extraction file                                |
| ----- | -------------------------------------- | ----------------------------------- | ------------------------------------------ | ---------------------------------------------- |
| F1    | `riemannHypothesis`                    | `RiemannHypothesis`                 | `riemann_hypothesis.md`                    | `01_riemann_hypothesis.txt`                    |
| F2    | `riemannZeta_eq_zero_re`               | `RiemannZetaZerosOnLine`            | `riemann_zeta_eq_zero_re.md`               | `02_riemann_zeta_eq_zero_re.txt`               |
| F3    | `LFunction_ne_zero_of_half_lt_re`      | `DirichletLNonvanishingRightOfHalf` | `l_function_ne_zero_of_half_lt_re.md`      | `03_l_function_ne_zero_of_half_lt_re.txt`      |
| F4    | `LFunction_eq_zero_re`                 | `DirichletLZerosOnLine`             | `l_function_eq_zero_re.md`                 | `04_l_function_eq_zero_re.txt`                 |
| F5    | `LFunction_eq_zero_re_of_isPrimitive`  | `PrimitiveDirichletLZerosOnLine`    | `l_function_eq_zero_re_of_is_primitive.md` | `05_l_function_eq_zero_re_of_is_primitive.txt` |

The pages are in the card's folder,
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/`
of the corpus repository. The extraction files are in
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/`.

**The card's kept text.** The extraction file `00_card.txt` holds the card's
title, its description and the paragraphs that say what the five theorems are
and what they cover. It is part of the subject. Check each of its sentences
against the Lean statements, under the checklist items it engages, and report
each finding with the statement or statements it concerns.

**Conventions.** The meaning of each Lean statement is fixed by Lean and by
Mathlib's definitions at the Mathlib revision that its commit pins (section
3.2). The readings use the conventions that the extraction states. This
assignment adds no convention of its own.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the extraction and of the two Lean files. The extraction names no native corpus
claim (no L-number) and links only to the card and its five result pages. The
Lean files belong to an external development, which carries no row of the
corpus's claim ledger. If you find that the subject consumes a corpus claim,
disclose the omission in the report as an assignment defect; the grader
resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is the text of these six pages of the corpus repository, as they
stood at its commit of 2026-11-25T05:23:37Z, cut on 2026-11-25 (UTC) to a
reviewer's subject under `docs/verification.md` "Independence and the
assignment", item 3:

- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`
  (the source card)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive.md`

You read this subject only through the frozen extraction. These files are the
only pages you read from the corpus about the subject:

- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/index.txt`,
  which lists each extraction file with the path and commit it was cut from
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/00_card.txt`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/01_riemann_hypothesis.txt`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/02_riemann_zeta_eq_zero_re.txt`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/03_l_function_ne_zero_of_half_lt_re.txt`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/04_l_function_eq_zero_re.txt`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/05_l_function_eq_zero_re_of_is_primitive.txt`

Open only these seven files. The extraction folder may hold other files; they
are not part of this assignment, and you do not open them.

Each extraction file is its page's text at the commit, unchanged except where
text was removed. Each removal is marked by a line that begins
`[Extraction cut:` and says why the text was removed. Do not try to recover
removed text.

### 3.2 External revisions

The Lean statements are in the repository
<https://github.com/leanprover-community/riemann-hypothesis>, at two commits.
Both are under review.

- The archive: commit `40e56bab026552e089d7afcfeff08d2defb9c005`, the head of
  the branch `original`, committed 2026-11-20T14:36:09Z. Its `lean-toolchain`
  reads `leanprover/lean4:v4.33.1`. Its `lake-manifest.json` pins Mathlib
  (<https://github.com/leanprover-community/mathlib4>) at revision
  `0df444a360eaa60ab8c11dca51a86af692955474`.
- The cleanup: commit `fcb6eac7534875d32d68030967e2deae6d686151`, committed
  2026-11-25T02:41:16Z. Its `lean-toolchain` reads
  `leanprover/lean4:v4.37.0-rc1`. Its `lake-manifest.json` pins Mathlib at
  revision `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`.

The code under review is `src/Main.lean`, which holds the five declarations,
and `src/Statements.lean`, at each commit. The required inputs are `lean-toolchain` and `lake-manifest.json`
at each commit, which fix the versions; Mathlib's source at the revision each
commit pins; and the source of Lean's core library at the toolchain tag each
commit pins (<https://github.com/leanprover/lean4>, tags `v4.33.1` and
`v4.37.0-rc1`).

### 3.3 What you may read

1. This assignment.
2. The extraction files and the index of section 3.1, in full.
3. From the Lean repository, the four files `src/Main.lean`,
   `src/Statements.lean`, `lean-toolchain` and `lake-manifest.json`, at each of
   the two commits of section 3.2, and nothing else from that repository. Read
   each with
   `git -C <a clone of the development> show <commit>:<path>`, where
   `<commit>` is one of the two full commit ids and `<path>` is one of the four
   paths, or fetch
   `https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/<commit>/<path>`.
4. Mathlib's source files at the two revisions of section 3.2, through the
   public repository only. Fetch a file from
   `https://raw.githubusercontent.com/leanprover-community/mathlib4/<revision>/<path>`.
   To find a file, list the files at a revision with
   `gh api 'repos/leanprover-community/mathlib4/git/trees/<revision>?recursive=1'`,
   save the listing to a scratch file and search it there.
5. The source files of Lean's core library at the tags `v4.33.1` and
   `v4.37.0-rc1`, fetched the same way from `leanprover/lean4`.
6. These rule pages of the corpus, at its commit, by exactly these commands:
   - `git -C . show <the commit of 2026-11-25T05:23:37Z>:docs/verification.md`,
     in full;
   - `git -C . show <the commit of 2026-11-25T05:23:37Z>:docs/lean_authoring.md`,
     for its section "Statement fidelity and validation";
   - `git -C . show <the commit of 2026-11-25T05:23:37Z>:docs/anatomy.md`,
     for its section "Tiers".

   Each command prints the whole page. The pages' other sections hold general
   rules and no text about this subject.

The extraction keeps the links and URLs that the pages carry. Do not follow
them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the card and the result pages
  themselves, in any checkout or at any commit, since the extraction is your
  only copy; any working tree of the corpus; any other page, evidence folder or
  review record; and the corpus's history. Run no git command on the corpus
  except the three `git show <commit>:<path>` commands of section 3.3. Never
  run `git show` on a commit without a path, and run no `git log`,
  `git blame`, `git branch`, `git grep` or other search of the repository.
- Anything in the working storage that holds this assignment other than this
  assignment, the seven extraction files of section 3.1 and the files you
  write yourself.
- Anything else in the Lean repository: its README and other files, its other
  modules, its commit messages, branches, issues, pull requests, discussions
  and CI logs. Do not browse the working tree of
  `<a clone of the development>`, and run no git command there
  except `git show <commit>:<path>` for the files of section 3.3.
- Anything about who has checked the proof or the statements, in any form, and
  anything else written about this development: web pages, announcements, blog
  posts, forum or chat threads, news, social media, papers and preprints. Make
  no web search on the subject.
- Mathlib's and Lean's issues, pull requests, discussions and chat. Read only
  their source files at the stated revisions.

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

The whole-claim checklist governs this fidelity report. For each of the five
statements, the report gives an explicit verdict on every item of the Erdos
audit checklist (4.4), with a reason for each item that does not apply, and
marks each shared canonical failure mode and each named pattern of the shared
checklist (4.2).

The five statements form a batch. The report has one Subject and independence
part for the whole review, and gives the mathematical parts (Restatement,
Checklist, Weakest steps, Strongest attack, Premises, and the verdict and its
limitations) separately for each statement. Under "Verdict and grading", give
your verdicts and limitations only; the grading is the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-11-25T05:23:37Z, and say that you read it through the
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

Give one verdict for each of the five statements, written in full. The claim
that each verdict decides is the claim of its row in section 2: that the Lean
declaration says what the page's reading says.

## 5. Report location and durable home

Write the report to
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/review.md`.

Keep your independent reasoning in the report itself. Record each Mathlib or
core definition you rely on by its file path, line and revision; these are the
review's required mathematical inputs. If you use code, or need to keep an
input beside the report, put it in
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/util/`,
and give in the report each file's path, what it does and the exact command
that reruns it. Quote from the development's files only the declarations and
definitions you compare, and cite the rest by commit, path and line. Keep
temporary work in your own scratch directory, outside the workspace.

The record's durable home in the corpus is the card's verification folder,
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/`,
where the record is filed after grading. You do not write there, or anywhere
else in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the external interfaces, which
are the Mathlib and core definitions at the pinned revisions that the
statements reach, with your reading depth for each; and record every explicit
assumption. If you find a consumed corpus claim, treat it as section 2 says.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose
verification relies on computation. This review compares statements by
reading and relies on no computation, so it needs no reproduction leg. If you
do use a computation, keep it as section 5 says.

This assignment supplies no earlier review's attack routes and asks for no
disjointness from one, so the second-cycle requirement does not apply to it.
