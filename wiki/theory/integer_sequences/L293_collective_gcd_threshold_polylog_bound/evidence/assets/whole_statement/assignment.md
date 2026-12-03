# Assignment: whole-claim review of L293, A polylogarithmic bound for the collective gcd threshold

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

The corpus records a native claim, L293, on the least integer $M\ge2$ for
which $\gcd(2^n-1,3^n-1,\ldots,M^n-1)=1$, with a proof. The proof cites one
published theorem and two Lean theorems as its inputs, and the claim states a
consequence for the third question of Erdős Problem 770. This review asks:
does the proof establish the statement exactly as stated, with every
quantifier, range and consequence? It is a whole-claim review under
`docs/verification.md`, charged to refute the claim.

## Who reviews

This assignment is for a reviewer that is an instance of Claude Opus 5.5
(model id `claude-opus-5-5`), working in a fresh context, given only this
assignment, who took no part in writing the claim, its proof, the premise
pages or the problem page, and who has not seen the context in which they were
written. If that is not true of you, write so in the report file named in
section 5 and stop. A grader distinct from you, from the claim's author and
from the preparer of this assignment grades your report; you do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute L293: find a real error, a counterexample, an
unproved load-bearing step, or a failure from the audit checklist of section
4. In particular:

- Attack each assertion of the statement:
  - the lower bound: $P(n)\le h(n)$ for every integer $n\ge2$;
  - the upper bound: for every real $A>4$ there is $n_0(A)$ such that
    $h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ for every
    $n\ge n_0(A)$, with natural logarithms.
- Attack each consequence sentence of the statement separately, on its own
  and not only through the display it follows:
  - that for every fixed $\epsilon>0$ there is $n_1(\epsilon)$ such that
    every $n\ge n_1(\epsilon)$ with $P(n)>n^\epsilon$ has $h(n)=P(n)$;
  - the closing sentence of the card's Statement section, that this is the
    answer yes to the third question of Problem 770 as its Formulation
    states it, checked against the problem's exact question and reading in
    `05_problem.txt`.
- Attack each external premise's interface: that the source states what the
  proof uses, under the hypotheses the proof discharges, in the range in
  which the proof uses it. This covers the published theorem (its statement,
  its hypotheses on the modulus and the subgroup, its conclusion and its
  logarithm) and the discharge of its hypotheses by the two Lean theorems
  (that each Lean statement gives the hypothesis it discharges in the form
  in which the published theorem's proof uses it).
- Treat every other assertion of the kept card text and of the proof page the
  same way, whether or not the proof of the statement uses it.

Agreement is not the goal. A finding that the claim survives needs a report
that exhibits serious attempts to break it.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** The claim is the card's `statement:` field, which
`01_card.txt` gives together with the card's Statement section. The field
reads, verbatim:

```text
For an integer n >= 2 let h(n) be the least integer M >= 2 such that
gcd(2^n - 1, 3^n - 1, ..., M^n - 1) = 1, the gcd taken over the whole list,
and let P(n) be the largest prime p such that p - 1 divides n. Then
P(n) <= h(n) for every n >= 2, and for every real A > 4 there is n_0(A)
such that h(n) <= max{P(n), floor(A (log n)^2)} for every n >= n_0(A),
with natural logarithms. Consequently, for every fixed eps > 0 there is
n_1(eps) such that every n >= n_1(eps) with P(n) > n^eps has h(n) = P(n).
```

The card's Statement section states the same in mathematical notation and ends
with the consequence sentence on Problem 770 named in section 1; it is part of
the claim. The card's title and description, which `01_card.txt` also keeps,
are part of the subject: check them against the statement.

**Conventions.** Logarithms are natural, as the statement says. $n$ is an
integer with $n\ge2$; $h(n)$ and $P(n)$ are as the statement defines them,
the gcd taken over the whole list. The proof page states its own conventions
in its opening paragraphs (`02_proof.txt`). The third question of Problem 770
and its notation are those of the problem page's Statement, Statement
(modified), Notes and Formulation paragraphs (`05_problem.txt`). This
assignment adds no convention of its own.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the extraction. The card's `depends_on` field is `[]`. Neither the kept card
text nor the proof names any native claim (an `L` number) other than L293
itself: the proof's one link to a native claim is to L293, the claim it
proves. The premise pages' and the problem page's kept text name no native
claim. The proof's three inputs are library result pages (section 3.1), which
record source results, not rows of the claim ledger. If you find that the
subject consumes a native corpus claim, disclose the omission in the report as
an assignment defect; the grader resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is the text of these pages of the corpus repository, as they stood
at its commit of 2026-11-25T19:22:28Z (UTC committer time), the freeze. The
text was cut on 2026-11-25 (UTC) to a reviewer's subject under
`docs/verification.md` "Independence and the assignment", item 3.

- `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index.md`
  (the claim card)
- `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_proof.md`
  (the proof)
- the premise pages, which are the library result pages the proof cites, in
  the order in which the proof cites them:
  - `library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1.md`
    (the published theorem)
  - `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
    (the Lean theorem for Dirichlet $L$-functions)
  - `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
    (the Lean theorem for the Riemann zeta function)
- `wiki/problems/integer_sequences/E0770/_index.md` (the problem page)

The claim has no evidence folder at the freeze, so no evidence is part of the
subject.

You read this subject only through the frozen extraction in
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/assets/whole_statement/extraction/`.
These files are the only pages you read from the corpus about the subject:

- `index.txt`, which lists each extraction file with the path it was cut from,
  the commit, and the file's cut rule
- `01_card.txt`: the card's title, description, `id`, `statement` and
  `depends_on` fields, and its Statement section
- `02_proof.txt`: the proof page's title, description and whole body
- `03_premises.txt`: for each premise page, its title, description, Source
  paragraph and Statement section, and its Proof pointer and Dependencies
  sections where it has them
- `04_premise_standing.txt`: each premise page's Read status paragraph, and
  each Lean result page's Standing section
- `05_problem.txt`: the problem page's Statement, Statement (modified), Notes
  and Formulation paragraphs

Open only these six files. The extraction folder holds nothing else you need.

Each extraction file is its page's text at the freeze (three pages' text in
`03_premises.txt` and `04_premise_standing.txt`, each headed by a line that
gives the page's path), unchanged except where text was removed. Each removal
is marked by one line that begins `[Extraction cut:` and says what was
removed. Do not try to recover removed text. The extraction keeps the links
and URLs that the pages carry. Do not follow them, except where section 3.3
lists the same URL.

### 3.2 External sources

These are the external sources of the subject, at the exact versions this
review uses.

1. **The published theorem.** Y. Lamzouri, X. Li and K. Soundararajan,
   "Conditional bounds for the least quadratic non-residue and related
   problems", arXiv:1309.3595, version 1 (13 September 2013) and version 3
   (8 December 2016). The journal version is Math. Comp. 84 (2015), no. 295,
   2391--2412, doi:10.1090/S0025-5718-2015-02925-1, as the first premise
   page's Source paragraph gives it; the arXiv record carries no journal
   reference, and this review does not use the journal version. The proof
   and the first premise page cite, in the arXiv versions, Theorem 1.1 in
   §1.1 with its part (2), the form of the generalized Riemann hypothesis in
   §2 with Lemmas 2.1 to 2.4, and the proof of part (2) in §3.2; the proof
   also cites the acknowledgments of version 3. Its three pages:
   - <https://arxiv.org/abs/1309.3595v3>, the abstract page of version 3;
   - <https://arxiv.org/html/1309.3595v3>, the HTML text of version 3;
   - <https://arxiv.org/html/1309.3595v1>, the HTML text of version 1.
2. **The Lean theorems and Mathlib's definitions.** The proof cites the Lean
   theorems `LFunction_eq_zero_re` and `riemannHypothesis` and Mathlib's
   `DirichletCharacter.LFunction` and `RiemannHypothesis`; the second and
   third premise pages quote the two declarations, the definition
   `DirichletLZerosOnLine` and Mathlib's `RiemannHypothesis`. The
   development is the repository
   <https://github.com/leanprover-community/riemann-hypothesis>. The premise
   pages refer to "both of the card's commits"; they are these two:
   - the archive: commit `40e56bab026552e089d7afcfeff08d2defb9c005` (20
     November 2026), the head of the branch `original`, pinned to Lean
     `v4.33.1` and to Mathlib (<https://github.com/leanprover-community/mathlib4>)
     at revision `0df444a360eaa60ab8c11dca51a86af692955474`;
   - the cleanup: commit `fcb6eac7534875d32d68030967e2deae6d686151` (25
     November 2026), pinned to Lean `v4.37.0-rc1` and to Mathlib at revision
     `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`.

   The files of this source are, at each of the two commits, `src/Main.lean`,
   which declares both theorems, `src/Statements.lean`, which defines
   `DirichletLZerosOnLine`, and `lean-toolchain` and `lake-manifest.json`,
   which pin Lean and Mathlib; and, at each of the two Mathlib revisions,
   `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, which defines
   `RiemannHypothesis` and `riemannZeta`,
   `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`, which defines
   `DirichletCharacter.LFunction`, and
   `Mathlib/NumberTheory/DirichletCharacter/Basic.lean`, which defines
   `DirichletCharacter`.

### 3.3 What you may read

1. This assignment.
2. The six extraction files of section 3.1, in full.
3. The three arXiv pages of section 3.2, item 1, at exactly the URLs given
   there, and nothing else on arxiv.org: no other version, listing or paper.
4. From the Lean development, the four files of section 3.2, item 2, at each
   of the two commits, at
   `https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/<commit>/<path>`,
   where `<commit>` is one of the two full commit ids and `<path>` one of the
   four paths. From Mathlib, the three files of section 3.2, item 2, at each
   of the two revisions, at
   `https://raw.githubusercontent.com/leanprover-community/mathlib4/<revision>/<path>`,
   where `<revision>` is one of the two full revision ids; and, at the same
   two revisions and at the same form of address, any other Mathlib source
   file (a `.lean` file under `Mathlib/`) that you need in order to resolve a
   name used in a definition or statement you read in those files. Nothing
   else from either repository.
5. These rule pages of the corpus, at the freeze, as exactly these commands
   print them, where `<the commit of 2026-11-25T19:22:28Z>` stands for the
   commit id that you are given separately:
   - `git -C . show <the commit of 2026-11-25T19:22:28Z>:docs/verification.md`,
     in full;
   - `git -C . show <the commit of 2026-11-25T19:22:28Z>:docs/anatomy.md`,
     for its sections "Tiers" and "Claims".

   Each command prints the whole page. You need only the sections named; the
   pages' other sections hold general rules.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the pages of section 3.1
  themselves, in any checkout or at any commit, since the extraction is your
  only copy; any working tree of the corpus; any other page, including the
  claim pages of Problem 770 and the premise pages' source cards; any
  evidence folder or review record; the claim ledger; the corpus's history;
  and any search of the repository. The two commands of section 3.3, item 5,
  are your only reading of the repository.
- Anything in the working storage that holds this assignment other than this
  assignment, the six extraction files of section 3.1 and the files you write
  yourself.
- Any other part of the Lean development's repository or of Mathlib: their
  READMEs, files and modules other than those section 3.3, item 4, allows,
  commit messages, branches, issues, pull requests, discussions and CI logs.
- Any web search, and any other text about Problem 770, about this claim or
  its proof, about the published theorem beyond the three arXiv pages, about
  the Lean development, or about who has checked anything: web pages,
  erdosproblems.com, announcements, blog posts, forum or chat threads, news,
  social media, papers and preprints.
- Any write-up, note collection, forum post, proof claim or repository about
  this problem or about the bound, and any page that credits its argument.

### 3.5 How you work

- You read only. You build nothing and run no Lean: no compilation, no
  package installation and no elaboration of any file.
- You contact no one. Send no message, post nothing, and open no issue or
  comment. If something in this assignment blocks you, record it in the report
  as an assignment defect and go as far as the assignment allows.
- You write only the report and the support files named in section 5. You
  change nothing in the corpus or in any other repository.
- If excluded material reaches you, stop reading it. Disclose in the report's
  independence record exactly what you received and how. The grader rules on
  whether it matters.

## 4. Audit checklist and report contract

The complete report contract and audit checklist of `docs/verification.md` at
the freeze are copied below without change: the shared report contract (4.1),
the shared audit checklist (4.2), and the Erdos-specific whole-claim report
(4.3) and audit checklist (4.4), which govern the report's part names and its
checklist here. Section 4.5 copies the verdict words the rules allow.

The report has one Subject and independence part and, for the claim, the parts
Restatement, Checklist, Weakest steps, Strongest attack, Premises, and Verdict
and limitations, under these headings and in this order:

- `## 1. Subject and independence`
- `## 2. Restatement`
- `## 3. Checklist`
- `## 4. Weakest steps`
- `## 5. Strongest attack`
- `## 6. Premises`
- `## 7. Verdict and limitations`

Under "Verdict and limitations", give your verdict and its limitations only;
the grading is the grader's.

The **Checklist** part gives an explicit verdict, with a reason, on each of the
ten items of the Erdos audit checklist (4.4), and on each of the seven
canonical failure modes and each of the twelve named patterns of the shared
checklist (4.2): 29 rows. Mark an inapplicable item explicitly and say why it
does not apply; silence is not a verdict. A report without this part is void,
and so is a report that leaves any of the 29 rows without a verdict.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-11-25T19:22:28Z, and say that you read it through the
  supplied extraction, named by its path.
- Name the external versions you read as section 3.2 gives them; they are the
  external versions this review relies on. Name no corpus commit, tree or blob
  id and no per-file hash.
- Give the UTC date of your examination, and list the material you were
  allowed and the material you actually read.
- Record any assignment defect you find.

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
decides is the statement of section 2, with its consequence sentences.

## 5. Report location and durable home

Write the report to
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/review.md`.

Keep your independent reasoning in the report itself. Record each external
statement you rely on by its source, version and locator (section, theorem,
lemma or display number for the paper; file path, line and commit or revision
for the Lean and Mathlib files); these are the review's required mathematical
inputs. If you use code, or need to keep an input beside the report, put it in
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/util/`,
and give in the report each file's path, what it does and the exact command
that reruns it. Quote from the external sources only the statements you
compare, and cite the rest by locator. Keep temporary work in your own scratch
directory, outside the working storage that holds this assignment.

The record's durable home in the corpus is the card's verification folder,
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/`,
where the record is filed after grading, in its subfolder `whole_statement/`.
You do not write there, or anywhere else in the corpus.

## 6. Dependency standing at verdict filing

No native corpus claim is consumed (section 2), so there is no dependency
standing to check, and you do not read the claim ledger. Under the report's
Premises part, record:

- that no native corpus claim is consumed;
- for each external premise, its interface: the source and version, the exact
  statement and its locator, its hypotheses and how the proof discharges them,
  the specialization and range in which the proof uses it, and the reading
  depth you reached at the source (unread, claims checked, proof partially
  verified, or proof verified), with the scope of that reading explained;
- the premises' standing as `04_premise_standing.txt` gives it;
- every explicit assumption, including each classical fact and each numerical
  constant that the proof uses without proving it.

If you find a consumed native claim, treat it as section 2 says.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose
verification relies on computation. This review is of one claim, and the
proof it examines relies on no computation and has no program or
computational record to rerun, so no reproduction leg is required. If you do
use a computation, keep it as section 5 says.

This assignment supplies no earlier review's attack routes and asks for no
disjointness from one. It is a first cycle, so the second-cycle requirement
does not apply.
