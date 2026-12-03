# Assignment: whole-claim review of L298, Large prime factors in intervals of length k beyond x^(2/3)

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

The corpus records a native claim, L298, with a proof. Its statement
estimates, with an explicit error, the number of integers $m$ in a short
interval $(x,x+k]$ whose largest prime factor exceeds $k$, for $k$ in a stated
range of powers of $x$, and draws two consequences, one for Problem 1184 and
one for Problem 685 of erdosproblems.com. The proof rests on two library
results as external premises. This review asks: does the proof establish the
statement exactly as stated, with every quantifier, range and consequence? It
is a whole-claim review under `docs/verification.md`. It assesses the
statement, the proof, and each premise's interface with the proof; it does
not ask for a proof of the premises themselves.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the claim, its proof, the premise
pages or the problem pages, and who has not seen the context in which they
were written. The reviewer is an instance of Claude Opus 5.5 (model id
`claude-opus-5-5`), and the report discloses that model. If any of this is
not true of you, write so in the report file named in section 5 and stop. A
grader distinct from you and from the claim's author grades your report; you
do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`,
section "Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. Find a real error, a counterexample, an unproved
load-bearing step, or a failure of an item of the audit checklist in
section 4. In particular:

- Attack the displayed estimate of the statement, with each of its
  quantifiers and ranges.
- Attack each consequence sentence of the statement separately: part (a),
  with its sentence that it is the assertion of Problem 1184 for those
  $\alpha$, and part (b), with its sentence that it is the asymptotic of
  Problem 685 in that range of $k$. Check each against the exact question of
  its problem page (files `05_problem.txt` and `06_problem.txt`).
- Attack each external premise's interface: that the source states what the
  proof uses, under the hypothesis that the proof discharges, in the range in
  which the proof uses it. Check each sentence in which the proof or a premise
  page says what a source states against that source, as far as section 3.2
  lets you read it.
- Treat every other step and sentence of the proof, and each sentence of the
  card's kept text (its title and description included) and of the proof's
  title and description, the same way.

Agreement is not the goal. A finding that the proof survives needs a report
that exhibits serious attempts to break it.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** L298's statement is the frontmatter field `statement` and the
section "Statement" of its card, as the extraction file `01_card.txt` gives
them: a displayed estimate, followed by its consequences (a) and (b). Both
forms are part of the subject. The card's title and description, in the same
file, and the proof's title and description, in `02_proof.txt`, are also
part of the subject.

**Conventions.** The statement fixes its own conventions: natural logarithms;
$P(m)$ the largest prime factor of an integer $m\ge1$, with $P(1)=1$; and
$\rho$ Dickman's function. Its consequences use the notation of the two
problem pages, which `05_problem.txt` and `06_problem.txt` give: the count
$f(n,k)$ of Problem 1184, and the number of distinct prime divisors of
$\binom nk$ and the sum over the primes $k<p<n$ of Problem 685. The proof
states its notation at its start (`02_proof.txt`). This assignment adds no
convention of its own.

**Consumed ledger rows: none.** This list was derived from the frozen bytes
of the card and the proof. The card's field `depends_on` is `[]`. Neither the
card nor the proof names a native claim other than L298 itself, which the
proof's first sentence names as the statement it proves. The two premise
pages are library result pages, not native claims, and carry no row of the
claim ledger. If you find that the subject consumes a native claim, disclose
the omission in the report as an assignment defect; the grader resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is the text of these six pages of the corpus repository, as they
stood at its commit of 2026-11-25T13:23:02Z (the freeze), cut on 2026-11-25
(UTC) to a reviewer's subject under `docs/verification.md` "Independence and
the assignment", item 3. That commit, the pinned revision of this commission,
is the commit of 2026-11-25T13:23:02Z in the corpus checkout `.`, the
repository root.

- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index.md`
  (the claim card)
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_proof.md`
  (the proof)
- `library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md`
  (premise page)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
  (premise page)
- `wiki/problems/primes/E1184/_index.md` (problem page)
- `wiki/problems/factorials_binomials/E0685/_index.md` (problem page)

The claim's folder holds only the card and the proof. It has no evidence
folder, so the extraction carries no evidence.

You read this subject only through the frozen extraction. These files are the
only pages you read from the corpus about the subject:

- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/index.txt`,
  which lists each extraction file with the path and commit it was cut from
  and its cut rule
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/01_card.txt`
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/02_proof.txt`
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/03_premises.txt`
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/04_premise_standing.txt`
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/05_problem.txt`
  (Problem 1184)
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/06_problem.txt`
  (Problem 685)

Open only these seven files.

Each extraction file is its page's text at the commit, unchanged except where
text was removed. Each removal is marked by a line that begins
`[Extraction cut:` and says what was removed. The files `03_premises.txt` and
`04_premise_standing.txt` each hold the two premise pages, each page headed by
a line `==== <its path> ====`. Do not try to recover removed text.

### 3.2 External sources

The proof's external premises are the two library result pages in
`03_premises.txt`. The sources below are those that the proof and the first
premise page cite for the first premise, Schoenfeld's Corollary 1. You may
read them at exactly these versions and locators. Line numbers are those of
the file as the command of section 3.3 prints it, its first line being
line 1.

1. C. Axler, *New estimates for some functions defined over primes*,
   Integers 18 (2018), Paper A52, read in the corpus's held transcription
   `library/primes/axler_2018_new_estimates_some_functions_defined_over_primes/axler_2018_new_estimates_some_functions_defined_over_primes.md`
   at the freeze:
   - line 15: the heading of §1, the introduction;
   - line 62: a long paragraph of §1 that defines $\pi(x)$;
   - lines 70–74: the definition of $\operatorname{li}(x)$;
   - line 207: the heading of §3.1;
   - lines 242–246: display (3.4), with its hypothesis and its range;
   - lines 685 and 733: the heading of the references and the entry [33].
2. B. Chahal, E. Elma, N. Fellini, A. Vatwani and D. N. T. Vo, *On the second
   Hardy–Littlewood conjecture*, arXiv:2503.02766v1, read in a transcription
   of the preprint:
   - line 17: the heading of §1, the introduction;
   - lines 63–69: the definition of $\operatorname{li}(x)$ in §1;
   - lines 127–133: display (1.8) in §1, with its hypothesis, its range and
     its citation;
   - lines 478 and 516: the heading of the references and the entry [19].
3. J. Büthe, *Estimating $\pi(x)$ and related functions under partial RH
   assumptions*, arXiv:1410.7015v4 (the abstract page gives the journal
   reference Math. Comp. 85 (2016), 2483–2498):
   - <https://arxiv.org/abs/1410.7015v4>, the abstract page, for the version
     only;
   - <https://arxiv.org/html/1410.7015v4>, its Section 1, the introduction
     (anchor `#S1`), and its Section 7, "A partial prime number theorem"
     (anchor `#S7`).

Read the listed lines with their surrounding paragraphs, and only the listed
sections of the arXiv page. Schoenfeld's paper, the Lean development and
Mathlib are not among these sources. For the second premise, the Lean
theorem, the premise page in `03_premises.txt` quotes the declaration and the
definition that the proof uses, and `04_premise_standing.txt` gives its
standing.

### 3.3 What you may read

1. This assignment.
2. The extraction files and the index of section 3.1, in full.
3. Axler's transcription, at the lines that section 3.2 lists, only by this
   command:
   - `git -C . show <the commit of 2026-11-25T13:23:02Z>:library/primes/axler_2018_new_estimates_some_functions_defined_over_primes/axler_2018_new_estimates_some_functions_defined_over_primes.md`

   Chahal et al.'s preprint, arXiv:2503.02766v1, only at the passages that
   section 3.2 lists.
4. The two arXiv pages of section 3.2, only at the URLs listed there.
5. These rule pages of the corpus, at the freeze, by exactly these commands:
   - `git -C . show <the commit of 2026-11-25T13:23:02Z>:docs/verification.md`,
     in full;
   - `git -C . show <the commit of 2026-11-25T13:23:02Z>:docs/anatomy.md`,
     for its sections "Tiers" and "Claims".

   Each command prints the whole page. The pages' other sections hold general
   rules and no text about this subject.

The extraction and the transcriptions keep the links and URLs that their
pages carry. Do not follow them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the six pages of section 3.1
  themselves, in any checkout or at any commit, since the extraction is your
  only copy; the problems' claim pages, in each problem's `claims/` folder;
  the library's source cards, among them those of the sources of section 3.2;
  any working tree of the corpus; any other page, evidence folder or
  review record; and the corpus's history. Run no git command on the corpus
  except the four `git show <commit>:<path>` commands of section 3.3. Never
  run `git show` on a commit without a path, and run no `git log`,
  `git blame`, `git branch`, `git grep` or other search of the repository.
- Anything in the working storage that holds this assignment, the batch's
  folder there and everything under it, other than this assignment, the seven extraction
  files of section 3.1 and the files you write yourself (section 5).
- Anything about who has checked the claim, its proof, its premises or the
  Lean development, in any form, and anything else written about the claim,
  the two problems or the Lean development: the problems' pages and forum
  threads on erdosproblems.com, other web pages, announcements, posts, papers
  and preprints. Make no web search on the subject.
- Any other version, page or file of the three sources of section 3.2 than
  those listed there.

### 3.5 How you work

- You read only. You build nothing: no Lean, no `lake`, no compilation and no
  package installation.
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
the freeze are copied below without change: the shared report contract (4.1),
the shared audit checklist (4.2), and the Erdos-specific whole-claim report
(4.3) and audit checklist (4.4), which govern the report's part names and its
checklist here. Section 4.5 copies the verdict words the rules allow.

The report has one Subject and independence part and, for the claim, the
parts Restatement, Checklist, Weakest steps, Strongest attack, Premises, and
Verdict and limitations. Use these headings:

- `## 1. Subject and independence`: your role, independence facts and model;
  the frozen subject's paths and the freeze time; the external versions you
  read; the UTC date of your examination; the material you were allowed and
  the material you actually read; exclusions and any exposure; any code you
  kept; any assignment defect.
- `## 2. Restatement`: part (a) of the shared contract.
- `## 3. Checklist`: part (b). It gives an explicit verdict, with a reason, on
  each of the ten items of the Erdos audit checklist (4.4) and on each of the
  seven canonical failure modes and twelve named patterns of the shared
  checklist (4.2), twenty-nine rows in all, and marks an inapplicable item
  explicitly with the reason. Silence is not a verdict; a report without this
  part is void.
- `## 4. Weakest steps`: part (c), up to three, each re-derived.
- `## 5. Strongest attack`: part (d).
- `## 6. Premises`: part (e), as section 6 below says.
- `## 7. Verdict and limitations`: your verdict, written in full as section
  4.5 requires, and its limitations. The grading is the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model), never by the name of a person,
  agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-11-25T13:23:02Z, and say that you read it through the
  supplied extraction, named by its path.
- Name the external sources as section 3.2 gives them, with their versions
  (the journal edition, the arXiv versions) and the locators you read. Name no
  corpus commit, tree or blob id and no per-file hash.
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

### 4.5 Verdict words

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
decides is the statement of section 2: the displayed estimate with its
consequences (a) and (b).

## 5. Report location and durable home

Write the report to
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/review.md`.

Keep your independent reasoning in the report itself. Record each external
source you rely on by its version and locator (the transcription's path and
lines, or the URL and section); these are the review's required mathematical
inputs. Quote from the sources only what you compare, and cite the rest by
locator. If you use code, or need to keep an input beside the report, put it
in
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/util/`,
and give in the report each file's path, what it does and the exact command
that reruns it. Keep temporary work in your own scratch directory, outside
that working storage and outside the corpus.

The record's durable home in the corpus is the card's verification folder,
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/`,
where the record is filed after grading. You do not write there, or anywhere
else in the corpus.

## 6. Dependency standing at verdict filing

No native claim is consumed (section 2), so there is no ledger standing to
check, and you do not read the claim ledger. Under the report's Premises
part, record:

- that no native claim is consumed;
- each external premise's interface: what the proof uses from it, under which
  hypothesis, in which range;
- the reading depth you reached at each premise's source (unread, claims
  checked, proof partially verified, or proof verified, with the scope
  explained);
- the premises' standing, as `04_premise_standing.txt` gives it;
- every explicit assumption, including the classical facts that the proof
  names under "Classical inputs" in its Section 1.

If you find a consumed native claim, treat it as section 2 says.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose
verification relies on computation. This review is of one claim, and its
subject holds no code and cites no computer calculation, so it needs no
reproduction leg. If you do use a computation, keep it as section 5 says.

This assignment supplies no earlier review's attack routes and asks for no
disjointness from one, so the second-cycle requirement does not apply to it.
