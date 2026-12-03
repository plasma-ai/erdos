# Assignment: second-cycle review of the corpus's account of a gap in a published proof (Problem 610)

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

A refereed paper of 2021 proves a bound on the clique chromatic number of a
graph (its Theorem 1) by adapting the proof of an earlier theorem on
triangle-free graphs. The corpus's page for Erdős Problem 610 carries three
paragraphs which say that the published proof is incomplete at one step, the
step that reconstructs a run of a recoloring algorithm from a log, and which
describe a run of the algorithm on an explicit graph to show it.

This review asks one thing. Is what those three paragraphs say correct: about
the two papers, about the run, and about what the run does and does not show?

It is a focused review under `docs/verification.md`, run with the whole report
contract and a charge to refute. It reads the two papers at the step in
question. It does not ask whether Theorem 1 is true.

It is a second cycle. An earlier review examined the same step. Section 7
lists the attacks that review made and requires yours to be structurally
different.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the problem page, the two papers or
the earlier review, and who has not seen the context in which the page was
written. If that is not true of you, write so in the report file named in
section 5 and stop. A grader distinct from you and from the page's authors
grades your report; you do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. Try to show that the three paragraphs are wrong. In
particular, try to show any of these:

- that the published proof does justify the step, by something in the paper
  or in the proof it adapts that the paragraphs miss or misread;
- that the paragraphs misstate either paper: a definition, a lemma, a page, a
  remark, or what a proof uses;
- that the run they describe is not a run of the paper's algorithm, or that a
  statement about it is false: the graph, its degrees and cliques, a flaw, a
  list, a coloring, the order in which flaws are taken, or the count of runs;
- that a conclusion does not follow from the run, or that the paragraphs claim
  more than the run supports, or less than they should say to be accurate;
- that a side statement is false: about the two arXiv versions, about the
  graph's clique chromatic number, about what the run leaves untouched, or
  about Corollary 2;
- or that the argument fails an item of the audit checklist in section 4.

Agreement is not the goal. A finding that the paragraphs are correct needs a
report that exhibits serious attempts to break them.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** The claim, called G1 here, is what the three kept paragraphs of
`01_e0610_problem.txt` assert, taken together. They begin "**The gap in the
proof of Theorem 1.**", "A run in which this happens" and "This is a gap in
the proof". In short, and the paragraphs themselves are the claim, not this
summary:

1. The first paragraph gives an account of how the earlier proof records, in
   its log, the coloring that a step erases, and of what its count rests on;
   and it says that the 2021 paper, having changed the lists, checks that the
   lists do not change during a step but not that the erased coloring is an
   assignment from them, and that it need not be.
2. The second paragraph describes a graph and a two-step run, and concludes
   that the reconstruction fails for this run and that the count of the
   paper's Lemma 8 is not justified. Its last sentence is about the two arXiv
   versions of the paper.
3. The third paragraph says what the run shows and does not show.

| Claim | The text under review                                  | Extraction file        | The sources it is checked against                              |
| ----- | ------------------------------------------------------ | ---------------------- | -------------------------------------------------------------- |
| G1    | The three kept paragraphs, every sentence that asserts | `01_e0610_problem.txt` | The 2021 paper in three editions and the earlier proof (3.2)   |

The extraction files are in `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/extraction/` of the corpus repository.

Give a finding on each sentence of the three paragraphs that asserts
something, and one verdict on the claim as a whole. Where a sentence is wrong
but the argument stands without it, say so, and give the exact sentence and
an exact replacement; the grader rules on what follows for the page.

**What is not the claim.** The two reference entries kept in the extraction
are there so that you can read the keys [JMRS21] and [Mo19]. Their
bibliographic details, and their words on what the corpus holds or links, are
not under review. Whether Theorem 1 or Corollary 2 is true is not asked, and
neither is whether the proof can be repaired.

**Conventions.** The paragraphs use the notation of the two papers. Lemma and
page numbers given for [JMRS21] are those of the journal edition; page numbers
given for [Mo19] are those of its second arXiv version. On this page a clique
is an inclusion-maximal complete subgraph with at least two vertices, as the
page's Formulation paragraph, which is not in the extraction, fixes; the
sentence "the cliques are the triangles ... and the edges ..." uses the word
in that sense. This assignment adds no other convention.

**Explicit assumptions.** This review takes one thing as given, and it is not
under review here: that the second arXiv version of the earlier paper may
stand for its journal edition at the pages read. The journal edition of that
paper is not among the sources of section 3.2. Record this under the report's
Premises part, and say there if you find a reason to doubt it.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the extraction. The kept text names no native corpus claim (no L-number). If
you find that the subject consumes a corpus claim, disclose the omission in
the report as an assignment defect; the grader resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is the text of three paragraphs of one page of the corpus
repository, as the page stood at its commit of 2026-11-29T22:02:20Z, cut on 2026-11-29
(UTC) to a reviewer's subject under `docs/verification.md` "Independence and
the assignment", item 3:

- `wiki/problems/extremal_graph_theory/E0610/_index.md` (Problem 610), the
  three paragraphs that begin "**The gap in the proof of Theorem 1.**", "A run
  in which this happens" and "This is a gap in the proof"

You read the page only through the frozen extraction. These files are the
only pages you read from the corpus about the subject:

- `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/extraction/index.txt`, which lists the extraction file with the
  path and commit it was cut from
- `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/extraction/01_e0610_problem.txt`

Open only these two files of that folder.

The extraction file is the page's text at the commit, unchanged except where
text was removed. Each removal is of whole lines and is marked by a line that
begins `[Extraction cut:` and says why the text was removed. Do not try to
recover removed text.

### 3.2 External sources

These are the external versions this review relies on. All are public.

- **The 2021 paper, journal edition.** G. Joret, P. Micek, B. Reed and M.
  Smid, *Tight bounds on the clique chromatic number*, Electronic Journal of
  Combinatorics 28(3) (2021), Paper P3.51, DOI 10.37236/9659, eight pages.
  The journal's PDF is at
  `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p51/pdf/`.
  This is the edition whose lemma and page numbers the paragraphs use.
- **The 2021 paper, arXiv versions 1 and 2.** arXiv:2006.11353v1 (19 June
  2020) and arXiv:2006.11353v2 (25 August 2021), at
  `https://arxiv.org/pdf/2006.11353v1` and
  `https://arxiv.org/pdf/2006.11353v2`. They are needed for the paragraphs'
  sentence about the two arXiv versions.
- **The earlier proof.** M. Molloy, *The list chromatic number of graphs with
  small clique number*, arXiv:1701.09133v2 (29 June 2018), 21 pages, at
  `https://arxiv.org/pdf/1701.09133v2`. The paper appeared in J. Combin.
  Theory Ser. B 134 (2019), 264--284; the journal edition is not a source
  here (section 2, explicit assumptions).

### 3.3 What you may read

1. This assignment.
2. The two extraction files of section 3.1, in full.
3. The four PDF files of section 3.2, each fetched once from the address
   given, without credentials, into your scratch directory, and read there in
   full or in part as you need.
4. These rule pages of the corpus, at its commit, by exactly these commands:
   - `git -C . show <the commit of 2026-11-29T22:02:20Z>:docs/verification.md`, in
     full;
   - `git -C . show <the commit of 2026-11-29T22:02:20Z>:docs/anatomy.md`, for its
     section "Tiers".

   Each command prints the whole page. The pages' other sections hold general
   rules and no text about this subject.

Fetch every outside file without credentials. The extraction keeps the links
and URLs that the page carries. Do not follow them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the problem page itself and
  its claim pages, in any checkout or at any commit, since the extraction is
  your only copy; the corpus's cards and result pages for the two papers, and
  any copy or transcription of either paper that the corpus holds; any other
  page, research note, evidence folder or review record; and the corpus's
  history. Run no git command on the corpus except the two
  `git show <commit>:<path>` commands of section 3.3. Never run `git show` on
  a commit without a path, and run no `git log`, `git blame`, `git branch`,
  `git grep` or other search of the repository.
- The corpus repository's pull requests, issues and their comments.
- Anything in the working storage that holds this assignment other than this
  assignment, the two extraction files of section 3.1 and the files you write
  yourself.
- The earlier review of this step, its report, its assignment and its inputs,
  in any copy, and any note or message about the gap from outside the corpus.
  Section 7 gives you all you may know of the earlier review.
- Anything about who has examined this proof, in any form: erdosproblems.com
  and erdosproblems.ai, their pages, threads and claims; web pages,
  announcements, forum or chat threads, news, social media; and papers and
  preprints other than the four files of section 3.2. Make no web search on
  the subject.

### 3.5 How you work

- You read, and you may compute. You may write and run small programs of your
  own to check a statement about the run; keep them as section 5 says. Install
  nothing.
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
and its checklist here. Section 4.5 copies the verdict words the rules allow.

This is a focused review, and it seeks no tier. It is nevertheless run under
the whole contract. For the claim, the report gives an explicit verdict on
every item of the Erdos audit checklist (4.4), with a reason for each item
that does not apply, and marks each shared canonical failure mode and each
named pattern of the shared checklist (4.2).

The report has one Subject and independence part, the mathematical parts
(Restatement, Checklist, Weakest steps, Strongest attack, Premises, and the
verdict and its limitations) for the one claim, a part that gives your finding
on each asserting sentence of the three paragraphs, and a part that explains
how your attacks differ from the first cycle's, as section 7 asks. Under
"Verdict and grading", give your verdict and limitations only; the grading is
the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative path of section 3.1 and
  its freeze time, 2026-11-29T22:02:20Z, and say that you read it through the supplied
  extraction, named by its path.
- Name the external sources as section 3.2 gives them; they are the external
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
decides is the claim of section 2: what the three paragraphs assert. Here the
words mean this. Use **refutation-failed** when the paragraphs survive your
attacks. Use **refuted-as-stated** when you show that a statement of the
paragraphs is false, or that the published proof does justify the step; say
exactly which sentence fails and why. Use **proof defective; statement
unresolved** when the run or the reasoning that the paragraphs give does not
establish what they conclude, although you have not shown the conclusion
false.

## 5. Report location and durable home

Write the report to `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/review.md`.

Keep your independent reasoning in the report itself. Cite each passage of a
paper that you rely on by its edition, page and lemma or remark; these are the
review's required mathematical inputs. If you use code, or need to keep an
input beside the report, put it in `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/`, and give in the report
each file's path, what it does and the exact command that reruns it. Keep
temporary work, the fetched PDF files among it, in your own scratch directory,
outside the workspace.

Quote sparingly. The 2021 paper is published under the Creative Commons
Attribution-NoDerivatives 4.0 license: you may quote short passages of it,
each marked as a quotation and attributed to its edition and page. The earlier
paper's arXiv version is under arXiv's non-exclusive distribution license,
which is not an open license: quote from it only a short phrase where the
exact wording matters, attributed to its page, and say the rest in your own
words.

The record's durable home in the corpus is the card's verification folder,
`library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/`, where the record is filed after grading. You write
nowhere else in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the external sources of
section 3.2 that your verdict rests on, with your reading depth for each; and
record every explicit assumption, the one of section 2 among them. If you find
a consumed corpus claim, treat it as section 2 says.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose
verification relies on computation. This is not a batch. If your verdict
relies on a computation, keep the program as section 5 says, and say in the
report how its route differs from the first cycle's computation, which item 6
below describes.

This is a second cycle, so the second-cycle requirement of that section
applies: "A second independent cycle is a fresh adversarial review, not a
countersign of the first. Its assignment identifies the first cycle's attacks
from the frozen report and requires structurally different ones: another
attack surface, reproduction primitive, or refutation strategy. The second
report explains the disjointness."

The first cycle was a focused review of the same step of the 2021 paper,
commissioned with a charge to defend the paper before judging. It read the
journal edition and the second arXiv version of that paper and the second
arXiv version of the earlier proof, and it had the run in a statement written
outside the corpus, not in the page's wording. It was not graded, and its
report is not filed with the corpus. This assignment gives you its attacks and
none of its findings or verdicts. Its attacks, identified from its report,
were these:

1. It looked in both papers for an invariant of the algorithm that would make
   the coloring a step erases an assignment from the step's lists.
2. It examined the order in which the algorithm takes flaws, trying each
   choice of which vertex of the run's graph has the least label.
3. It tried another reading of the lists at the step: the lists $L_u$ of the
   earlier proof in place of the lists $L^v_u$.
4. It looked in the 2021 paper for another definition of the log.
5. It asked whether lines written to the log after the second step could tell
   apart runs that agree up to that step.
6. It recomputed the run step by step from the paper's definitions (the
   degrees, the cliques, the first flaw, the lists at each step, whether the
   coloring after the first step is a partial clique coloring, the second
   flaw, the erased coloring and the number of runs), and it repeated the
   computation by a program that enumerates the first-step outcomes on three
   small instances of the graph.
7. It assessed three ways one might try to repair the proof.

Your attacks must be structurally different from these seven: another attack
surface or another refutation strategy, not the same checks made again. The
first cycle did not have the page's wording, so every statement the paragraphs
make in their own words about the two papers and about what the run shows is
a surface it did not attack. You will still need to follow the run and the
two proofs to state what each side says; give that in the Restatement, and do
not count it as an attack. In the report, name your attacks and explain, for
each, why it is not one of the seven above. If you conclude that no
structurally different attack is possible on some part of the claim, say so
and say why; the grader rules on it.
