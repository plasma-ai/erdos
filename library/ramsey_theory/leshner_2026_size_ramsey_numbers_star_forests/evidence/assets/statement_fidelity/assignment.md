# Assignment: statement-fidelity review of the Lean targets of a separate formalization (Problem 561)

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

Erdős Problem 561 asks for the size Ramsey number of two star forests. Let $F_1$ be the vertex-disjoint union of the stars $K_{1,n_1},\ldots,K_{1,n_s}$ and $F_2$ that of $K_{1,m_1},\ldots,K_{1,m_t}$, with weakly decreasing leaf counts. The problem asks to prove that the least number of edges of a graph, every red-blue colouring of whose edges has a red copy of $F_1$ or a blue copy of $F_2$, is $\sum_{2\le k\le s+t}\max\{n_i+m_j-1:i+j=k\}$. The corpus's problem page gives the erdosproblems.com wording as its Statement and a modified Statement beside it, with Notes and a Formulation paragraph that say why. A claim page of the corpus records that Robert Leshner claims the full two-graph formula in a Lean 4 proof, and a library card's result page states his theorem in mathematics and quotes the Lean. A separate Lean development proves a theorem named `Erdos561.erdos_561`. The file `Challenge.lean` states a theorem of that name: it is the Formal Conjectures statement of the problem, written from Mathlib and one Formal Conjectures module, with its proof left as `sorry`. A mechanical record, which is not under review here, shows that the development's theorem has the type `Challenge.lean` writes.

This review asks one thing. Do the Lean target statements say what the claim's
sentences say: the same objects, quantifiers, hypotheses, conventions,
constants, exceptional cases and conclusions?

It is a statement-fidelity review under `docs/verification.md` and
`docs/lean_authoring.md`, run with the whole report contract and a charge to
refute. It does not ask whether the proofs are correct: a separate mechanical
record covers the build and the kernel. It does not ask who proved the result
first, whether it is new, or whether the paper proofs that accompany the Lean
development are sound.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the claim, the problem page or the Lean
development, and who has not seen the context in which they were written. If
that is not true of you, write so in the report file named in section 5 and
stop. A grader distinct from you and from the authors grades your report; you do
not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. Try to show that a Lean target does not say what the
claim says. In particular, try to show any of these:

- that a target is weaker than the claim's sentence, stronger than it, or about
  a different object;
- that a definition the targets use does not mean what the claim's words mean,
  through a convention of Lean or Mathlib: a default value where the
  mathematical object is undefined (an infimum or supremum of an empty or
  unbounded set, a division by zero, a logarithm or a root at zero, an empty sum
  or product, an index that starts at zero), a coercion, the orientation or the
  endpoints of an interval, a strict inequality against a weak one, the order of
  quantifiers, what a filter or a topology on a subtype means;
- that a hypothesis of a target is unsatisfiable or otherwise makes the target
  empty of content, or that a target omits a hypothesis the claim's sentence
  needs;
- that the statements `Solution.lean` proves are not the statements
  `Challenge.lean` writes, for instance because a name is defined differently in
  the development's own statement module;
- that the claim's Covers paragraph says the targets settle more of the
  problem's Statement than they do, or less than it should say to be accurate;
- or that the subject fails an item of the audit checklist in section 4.

Agreement is not the goal. A finding that the targets are faithful needs a
report that exhibits serious attempts to break them.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** The claim is the text of the Claim and Covers paragraphs
reproduced in `mathematical_subject.md`, read against the problem's Statement
reproduced in the same file. The paragraphs themselves are the claim; this table
only says which Lean target carries which part:

| Part of the claim | Lean target |
| --- | --- |
| The Claim paragraph: for all $s,t\ge1$ and weakly decreasing leaf counts $n_1\ge\cdots\ge n_s\ge1$, $m_1\ge\cdots\ge m_t\ge1$, the size Ramsey number $\hat R(F_1,F_2)$ equals $\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1)$, stars with one edge included | `Erdos561.erdos_561` in `Challenge.lean`, with its local notation `F(s, n)` and `SimpleGraph.sizeRamsey` |
| The theorem as the library card's result page states it | the same target |
| The problem page's modified Statement | the same target |

The claim page has no Covers paragraph: it records the claim as full. Where this assignment asks for a finding on each sentence of a Covers paragraph, give instead the finding on scope that "What is not the claim" below asks for.

Decide in particular, each from the Lean text and the definitions it unfolds to, and say for each whether it agrees with the claim's words:

1. **The star forests.** What graph the notation `F(s, n)` denotes: its vertex type, which vertices are centres and which are leaves, that each component is a star with $n_i$ leaves, and that the components are vertex-disjoint. What it denotes when a leaf count is 1.
2. **The indexing.** Lean indexes the stars from 0, the claim from 1. Whether the condition `(p.1.val + 1) + (p.2.val + 1) = k` is the claim's $i+j=k$, and whether the range `Finset.Icc 2 (s + t)` is the claim's $2\le k\le s+t$.
3. **The maximum.** Whether `Finset.sup` over the filtered set is the maximum of the claim, including what it gives if the filtered set were empty and whether that can happen for $k$ in the range.
4. **The subtraction.** `n p.1 + m p.2 - 1` is subtraction of natural numbers. Whether it is the claim's $n_i+m_j-1$ under the hypotheses.
5. **The order hypotheses.** Whether `Antitone n` and `Antitone m` are the claim's weakly decreasing leaf counts, and whether `∀ i, 1 ≤ n i` and `∀ j, 1 ≤ m j` put stars with one edge in range and exclude empty stars. Whether `1 ≤ s` and `1 ≤ t` are the claim's $s,t\ge1$.
6. **The size Ramsey number.** What `SimpleGraph.sizeRamsey` is, read in its defining file: which host graphs it ranges over, what a copy is (a subgraph, not necessarily induced, or something else), that it is the two-graph number with one graph for each colour, what a colouring is, and what value the definition takes if no host graph has the property. Say whether the target's equation could hold only through such a default value.
7. **The statement as a whole.** Whether the target, read with these definitions, is the equation the Claim paragraph states, for every pair of star forests the claim covers and no fewer.

Give a finding on each row: whether the target states the sentence faithfully,
and if not, exactly how it differs. Give a finding on each sentence of the
Covers paragraph that asserts something. Give one verdict on the claim as a
whole. Where a sentence of the claim is wrong or imprecise but a target is
sound, give the exact sentence and an exact replacement; the grader rules on
what follows for the page.

**What is not the claim.** Whether the proof is correct is not under review: a separate mechanical record covers the kernel's acceptance of the proof term. Who wrote the proof, and with what tools, is not under review. Proof text is not audited.

**The scope is under review.** The claim page records the claim as full, against the problem page's modified Statement. Beside your other findings, give a finding on this: does the target answer the question as the problem page poses it, in full, in part, or not, and why. Say what the Statement asks for, how the modified Statement differs from it and what the Notes and the Formulation paragraph say about that difference, and whether the target gives the Statement, the modified Statement, both or neither. If your answer is "in part", say exactly what is missing.

**Conventions.** The Lean files fix their own conventions in their module
documentation and definitions; part of your task is to decide whether those
conventions agree with the claim's words. This assignment adds no convention.

**Explicit assumptions.** This review takes one thing as given, and it is not
under review here: that the supplied Lean files are the files of the external
repository named in section 3.2 at its named commit. A separate mechanical
record compares them. Record this under the report's Premises part.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the mathematical subject. The Claim and Covers paragraphs name no native corpus
claim (no L-number). If you find that the subject consumes a corpus claim,
disclose the omission in the report as an assignment defect; the grader resolves
it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is frozen under `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/` of the corpus repository, as of
2026-12-04T04:19:53Z:

- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/mathematical_subject.md`: the problem's Statement, modified Statement, Notes and Formulation, the statement of the theorem on the library card's result page,
  and the claim's Claim and Covers paragraphs, cut from the corpus pages at the
  commit of 2026-12-04T04:19:53Z to a reviewer's subject under `docs/verification.md`
  "Independence and the assignment", item 3. It is the pages' text unchanged;
  each section heading names the page it was cut from.
- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/Challenge.lean`: the statement file that the rebuild compared the
  development against. The external repository has no such file: this one is
  the Formal Conjectures statement of the problem with its imports replaced,
  as its header says. It holds the one target statement and a local notation;
  the size Ramsey number it uses is defined in the Formal Conjectures module
  it imports, which section 3.3 lets you read.

These are the only pages you read from the corpus about the subject.

### 3.2 The external source

The Lean development is the public repository `rleshner/erdos-561` at commit `e295aeb88d59b15a0eeb2036712ea7d074a001fc`,
on Lean and Mathlib `v4.33.1`. The corpus holds that tree as an archive.
You are given an extracted, built copy of it to read; your operating
instructions say where it is. The rebuild added three files to that copy:
`Challenge.lean`, which is the same file as the one in section 3.1,
`Solution.lean`, which only imports the development, and Comparator's
configuration. The development's own statement of the theorem is in
`Erdos561.lean`.

### 3.3 What you may read

1. This assignment.

2. The two files of section 3.1, in full.

3. In the extracted copy of the external tree, these files and no others:
   `Challenge.lean`, `Solution.lean`, `Erdos561.lean`, `.lake/packages/formal_conjectures/FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean` and `.lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/561.lean`. Read the statements and definitions. Proof text that is
   visible in them is not under review and is not audited.

4. The source of Mathlib, and of Lean's core library, at the revisions the tree
   pins, in the tree's package folder, for the definitions and lemmas that the
   target statements reach. Read what you need to fix the meaning of each
   imported name, and record in the report each file and declaration you relied
   on.

5. These rule pages of the corpus, at its commit of 2026-12-04T04:19:53Z, by
   `git show <that commit>:<path>`:

   - `docs/verification.md`, in full;
   - `docs/anatomy.md`, for its sections "Tiers" and "Problems and claims";
   - `docs/lean_authoring.md`, for its sections "Statement fidelity and data
     discipline" and "Statement fidelity and validation".

   Each command prints the whole page. The pages' other sections hold general
   rules and no text about this subject.

The mathematical subject keeps the links that its pages carry. Do not follow
them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the problem page and the claim
  page themselves, in any checkout or at any commit, since the mathematical
  subject is your only copy; the source card, its result pages and its
  mechanical record; any other page, research note, evidence folder or review
  record; and the corpus's history. Run no git command on the corpus except the
  `git show <commit>:<path>` commands of section 3.3. Never run `git show` on a
  commit without a path, and run no `git log`, `git blame`, `git branch`,
  `git grep` or other search of the repository.
- Anything else in the external tree: its README, its `formalization.yaml`, its
  `blueprint/` and any paper, its `scripts/`, its vendored libraries, and every
  Lean module other than those section 3.3 lists.
- The corpus repository's pull requests, issues and their comments.
- Anything in the working storage that holds this assignment other than this
  assignment, the files section 3 names and the files you write yourself.
- Anything about the problem or the result from outside: erdosproblems.com and
  erdosproblems.ai, the external repository's page on its host, web pages, forum
  or chat threads, papers and preprints. Make no web search on the subject.

### 3.5 How you work

- You read, and you may compute. You may write small Lean files of your own and
  compile them against the built tree, to test what a definition evaluates to or
  whether a small statement about it holds; keep them as section 5 says. Do not
  rebuild the tree, and install nothing.
- You contact no one. Send no message, post nothing, and open no issue or
  comment. If something in this assignment blocks you, record it in the report
  as an assignment defect and go as far as the assignment allows.
- You write only the report and the support files named in section 5. You run no
  git command that writes, in any repository.
- If excluded material reaches you, stop reading it. Disclose in the report's
  independence record exactly what you received and how. The grader rules on
  whether it matters.

## 4. Audit checklist and report contract

The complete report contract and audit checklist of `docs/verification.md` at
the corpus commit are copied below without change: the shared report contract
(4.1), the shared audit checklist (4.2), and the Erdos-specific whole-claim
report (4.3) and audit checklist (4.4), which govern the report's part names and
its checklist here. Section 4.5 copies the statement-fidelity rule of
`docs/lean_authoring.md`, and section 4.6 the verdict words the rules allow.

This review seeks no numerical tier: the Lean development is outside the
corpus's own Lean closure. It is nevertheless run under the whole contract. For
the claim, the report gives an explicit verdict on every item of the Erdos audit
checklist (4.4), with a reason for each item that does not apply, and marks each
shared canonical failure mode and each named pattern of the shared checklist
(4.2).

The report has one Subject and independence part, the mathematical parts
(Restatement, Checklist, Weakest steps, Strongest attack, Premises, and the
verdict and its limitations) for the one claim, and a part that gives your
finding on each row of the table of section 2 and on each asserting sentence of
the Covers paragraph. In the Restatement, unfold each definition the targets use
down to the imported names, and state each target in ordinary mathematical words
before you compare it with the claim. Under "Verdict and grading", give your
verdict and limitations only; the grading is the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-12-04T04:19:53Z.
- Name the external source as section 3.2 gives it; it is the external version
  this review relies on. Name no corpus commit, tree or blob id and no per-file
  hash.
- Give the UTC date of your examination, and list the material you were allowed
  and the material you actually read, the Lean and Mathlib files among it by
  their paths relative to the tree or its package folder.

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

### 4.5 Statement fidelity

Copied from `docs/lean_authoring.md`, section "Erdos-specific", subsection
"Statement fidelity and validation", its first paragraph:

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

Give one verdict for the claim, written in full. Here the words mean this. Use
**refutation-failed** when every target states its part of the claim faithfully
and the Covers paragraph survives your attacks. Use **refuted-as-stated** when
you show that a target does not state what the claim's sentence says, or that a
sentence of the claim is false of the targets; say exactly which and why. Use
**proof defective; statement unresolved** when the supplied material does not
let you decide whether a target states the claim's sentence, and say what is
missing.

## 5. Report location and durable home

Write the report to `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/review.md`.

Keep your independent reasoning in the report itself. Cite each Lean declaration
you rely on by its file and name. If you write Lean files or other code, put
them in `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/util/`, and give in the report each file's path, what it
does, the exact command that compiles or runs it and what it printed. Keep
temporary work in your own scratch directory, outside the working tree.

The record's durable home in the corpus is the card's verification folder,
`library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/`, where the record is filed after grading. You write
nowhere else in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the Lean and Mathlib
declarations your verdict rests on, with your reading depth for each; and record
the explicit assumption of section 2.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose verification
relies on computation. This is not a batch, and it is not a second cycle: no
earlier review of these targets exists. If your verdict relies on a Lean file of
your own, keep it as section 5 says.
