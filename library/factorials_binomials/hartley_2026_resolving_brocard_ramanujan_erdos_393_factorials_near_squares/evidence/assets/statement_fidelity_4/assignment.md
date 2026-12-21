# Assignment: statement-fidelity review of the Lean targets of a separate formalization (Problem 393)

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

Erdős Problem 393 defines $f(n)$ as the minimal $m\ge1$ such that $n!=a_1\cdots a_t$ with $a_1<\cdots<a_t=a_1+m$, and asks for the behaviour of $f(n)$. A claim page of the corpus records that J. S. Hartley claims to determine that behaviour in a preprint, through its Theorems D, F, G, H, I and J, and four result pages of the preprint's library card state those theorems. The preprint's repository holds a Lean 4 tree. Its file `Challenge.lean` states 18 theorems from Mathlib alone, each with its proof left as `sorry`, with three definitions of its own (`SpreadProduct`, `IsWindow` and `f393`); ten of the 18 are put forward as statements of results the claim lists. A mechanical record, which is not under review here, shows that the tree's `Solution.lean` proves theorems of the types `Challenge.lean` writes.

This review asks one thing. Do the Lean target statements say what the claim's
sentences say: the same objects, quantifiers, hypotheses, conventions,
constants, exceptional cases and conclusions?

It is a statement-fidelity review under `docs/verification.md` and
`docs/lean_authoring.md`, run with the whole report contract and a charge to
refute. It does not ask whether the proofs are correct: a separate mechanical
record covers the build and the kernel. It does not ask who proved the result
first, whether it is new, or whether the proofs printed in the preprint are
sound.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the claim, the problem page, the library
card or the Lean development, and who has not seen the context in which they
were written. If that is not true of you, write so in the report file named in
section 5 and stop. A grader distinct from you and from the authors grades your
report; you do not grade it.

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
  or product, an index that starts at zero), a truncated subtraction of natural
  numbers, a coercion, the orientation or the endpoints of an interval, a strict
  inequality against a weak one, the order of quantifiers, what a filter or a
  topology means;
- that a hypothesis of a target is unsatisfiable or otherwise makes the target
  empty of content, or that a target omits a hypothesis the claim's sentence
  needs;
- that a target is true only because of such a convention, or only in cases the
  claim's sentence does not concern;
- that the claim's Covers paragraph, or its recorded scope, says the targets
  settle more of the problem's Statement than they do, or less than it should
  say to be accurate;
- or that the subject fails an item of the audit checklist in section 4.

Agreement is not the goal. A finding that the targets are faithful needs a
report that exhibits serious attempts to break them.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** The claim is the text of the claim's Claim and Covers paragraphs reproduced in
`mathematical_subject.md`, read against the problem's Statement and the result
pages' statements reproduced in the same file. The paragraphs themselves are the
claim; this table only says which Lean target is put forward for which part:

| Part of the claim | Lean target |
| --- | --- |
| Theorem D, first level: $f(n)=1$ exactly for $n\in\{2,3\}$ | `BrocardErdos.spread_one` |
| Theorem D, second level: $f(n)=2$ exactly for $n\in\{4,5,6,7\}$ | `BrocardErdos.spread_one` and `BrocardErdos.spread_two`, together |
| Theorems B and C, as the result page for Theorem D states them | `BrocardErdos.factorial_eq_two_consecutive` and `BrocardErdos.factorial_eq_three_consecutive` |
| Theorem F: $f(n)\to\infty$ | `BrocardErdos.spread_eventually_false` |
| Theorem F, the rate $f(n)\ge(1/23-o(1))\log n$ | no target is put forward |
| Theorem I: $f(n)/n\to1$ | `BrocardErdos.f393_div_tendsto_one` |
| Theorem I, the error term and the explicit clause | no target is put forward |
| Proposition 8.3, in the weaker form the result page for Theorem I gives for the Lean target: $b-a\ge n-s_2(n)-\lfloor\log_2 b\rfloor-2$ for integer endpoints $1\le a\le b$ | `BrocardErdos.two_adic_window` |
| Proposition 8.3, the stated bound $b-a\ge n-s_2(n)-\log_2 b$ | no target is put forward |
| Theorem J(a): the bound $f(n)\le n-k$ and the unbounded gap | `BrocardErdos.f393_le_of_dvd` and `BrocardErdos.f393_gap_unbounded` |
| Theorem J(a), the clause on $\log n/\log\log n$, and the density clause on its result page | no target is put forward |
| Theorem J(b), in the weaker form the Covers paragraph gives for the Lean target: for each real $\delta>0$ there is a threshold $N_\delta\ge2$ with $n-f(n)\le(2+\delta)\log_2 n$ for all $n\ge N_\delta$ | `BrocardErdos.f393_gap_upper` |
| Theorem J(b) as stated: the bound $2\log_2n+\log_2\log_2n+1$, and the location $b<n^2/7$ of the windows | no target is put forward |
| Theorems G and H, Proposition 8.1 and Proposition 8.4 | no target is put forward |
| The problem page's Statement, on the reading the Covers paragraph gives | the targets above, together |

Decide in particular, each from the Lean text and the definitions it unfolds to, and say for each whether it agrees with the claim's words:

1. **The function $f$.** There are three definitions: the problem's Statement, the result pages' (a product of distinct positive integers whose least and greatest differ by $m$, for $n\ge2$), and Lean's `f393`, the `sInf` of the widths `K` with `IsWindow n K`. Unfold `IsWindow`. Whether the three define the same function, and for which $n$: the lower bound `1 ≤ a`, the requirement of at least two elements, containment in a window against a least and a greatest element that differ by exactly $m$, a product with one factor, and factors that are zero or negative.
2. **The default value.** `sInf` of a set of natural numbers has a default value when the set is empty. For which $n$ the set `{K | IsWindow n K}` is empty, what `f393` is there, and whether the truth of any target rests on that default, or whether a target is false or empty of content because of it.
3. **Two predicates.** `SpreadProduct` and `IsWindow` are not the same predicate. Whether `SpreadProduct n.factorial m` says $f(n)\le m$, what difference the missing lower bound and a possible element $0$ make, and whether the targets stated with one predicate and those stated with `f393` are about the same function.
4. **The two levels.** `spread_one` and `spread_two` say when a window of width 1, or of width 2, exists. The claim says where $f(n)=1$ and where $f(n)=2$. Whether each target, alone or with the other, gives the claim's sentence, including at $n=0$ and $n=1$.
5. **Theorems B and C.** The targets are equalities of sets of natural numbers with $x$ ranging over all natural numbers. The result page says $n,x\ge1$ and lists the solutions. Compare, including $n=0,1$ and $x=0$.
6. **Divergence.** `spread_eventually_false` against $f(n)\to\infty$ and against the result page's sentence for Theorem F: the order of the quantifiers, and whether excluding each fixed width from some point on is divergence of $f$ as each page defines $f$.
7. **The limit.** In `f393_div_tendsto_one`: the cast to the reals, the division at $n=0$, and what `Tendsto … atTop (𝓝 1)` says. Whether it is $f(n)/n\to1$.
8. **Theorem J(a).** In `f393_le_of_dvd`: the hypotheses `3 ≤ k`, `n + 1 = k.factorial * r` and `r = 1 ∨ k + 1 ≤ r`, and the conclusion `f393 n ≤ n - k` with subtraction of natural numbers. Whether the hypotheses are the claim's, whether the truncated subtraction or the default value of `f393` can make the target false, empty or weaker, and whether `f393_gap_unbounded` says that $n-f(n)$ is unbounded.
9. **Theorem J(b).** `f393_gap_upper` against the weaker form the Covers paragraph gives, and against the paper's bound $n-f(n)\le2\log_2n+\log_2\log_2n+1$ in the Claim paragraph: whether the target is exactly the weaker form, including the threshold and the order of the quantifiers; what `Real.logb 2 n` is, and whether the casts change the meaning; whether the two-sided display the Covers paragraph draws from the weaker form follows from the targets; and whether any sentence of the subject still credits the Lean target with more than it states.
10. **Proposition 8.3.** `two_adic_window` against the weaker form the result page for Theorem I gives, and against the stated bound: `Nat.log 2 b` against $\lfloor\log_2b\rfloor$, the added 2, `(Nat.digits 2 n).sum` against $s_2(n)$, the subtraction `b - a`, the hypotheses on `a`, `b` and `S`, and a set `S` with fewer than two elements. Whether the target is exactly the weaker form the page gives.
11. **What has no target.** Whether any of the 18 theorems of `Challenge.lean` states a part of the claim for which the table puts forward no target, and whether a target the table names states more or less than its row says.
12. **The statement as a whole.** Which sentences of the Claim paragraph the targets state in full, which in a weaker form (say exactly how), and which not at all.

Give a finding on each row of the table: whether the target states the sentence
faithfully, and if not, exactly how it differs. Give one verdict on the claim as
a whole. Where a sentence of the claim is wrong or imprecise but a target is
sound, give the exact sentence and an exact replacement; the grader rules on
what follows for the page.

**What is not the claim.** Whether the proofs are correct is not under review: a
separate mechanical record covers the kernel's acceptance of the proof terms.
Who wrote the proofs, and with what tools, is not under review. Proof text is
not audited. The other theorems of `Challenge.lean`, those the table does not
name, are not under review, except where an item above asks about them.

**The scope is under review.** The claim page records the claim as full, on the reading of the question that its Covers paragraph gives. Give a finding on each sentence of the Covers paragraph that asserts something. Then give this finding on scope: do the targets, together, answer the question as the problem page's Statement poses it and as the Covers paragraph reads it, in full, in part, or not, and why. Say which of the three things the Covers paragraph names (the leading asymptotic, when $f(n)=1$, and the bounds on the gap $n-f(n)$ on both sides) the targets give, and in what form. If your answer is "in part", say exactly what is missing.

**Conventions.** `Challenge.lean` fixes its own conventions in its definitions;
part of your task is to decide whether those conventions agree with the claim's
words. The docstrings and the module documentation of `Challenge.lean` are its
author's descriptions and are not the statements: judge each target from its
Lean statement, and say where a docstring claims more or less than the statement
under it. This assignment adds no convention.

**Explicit assumptions.** This review takes two things as given, and neither is
under review here: that the supplied `Challenge.lean` is the file
`palomar/Challenge.lean` of the external repository named in section 3.2 at its
named commit; and that the theorems the tree's `Solution.lean` proves have the
types `Challenge.lean` writes, with every definition those statements reach the
same in both. A separate mechanical record covers both. Record them under the
report's Premises part.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the mathematical subject. Its paragraphs name no native corpus claim (no
L-number). If you find that the subject consumes a corpus claim, disclose the
omission in the report as an assignment defect; the grader resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is two files of the corpus repository, frozen as of 2026-12-20T04:41:32Z:

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_4/mathematical_subject.md`:
  the problem's Statement, the claim's Claim and Covers paragraphs, and the Statement section of each
  result page the claim rests on, cut from the corpus pages `wiki/problems/factorials_binomials/E0393/_index.md`,
  `wiki/problems/factorials_binomials/E0393/claims/2026_12_18_hartley.md` and `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d.md`, `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f.md`, `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i.md`, `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j.md` as they stood at the freeze time, to a
  reviewer's subject under `docs/verification.md` "Independence and the
  assignment", item 3. It is the pages' text unchanged, except that the
  Statement section of the result page for Theorem F stops before its last
  paragraph, which is on priority and on another author's route; each section
  heading names the page it was cut from.
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity/Challenge.lean`:
  the statement file of the external tree, its `palomar/Challenge.lean`, copied
  from the held archive without change. It holds the 18 theorems, each with
  `sorry` for its proof, and the three definitions `SpreadProduct`, `IsWindow`
  and `f393`. It imports Mathlib alone.

These are the only pages you read from the corpus about the subject.

### 3.2 The external source

The Lean development is the public repository `jon-hartley/brocard-ramanujan-erdos393` at commit
`d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`, on Lean `v4.35.0-rc2` with Mathlib at the revision its manifest
pins. The corpus holds that tree as an archive. Of that tree you read one file,
the `Challenge.lean` of section 3.1, at its corpus path.

### 3.3 What you may read

1. This assignment.

2. The two files of section 3.1, in full.

3. The source of Mathlib and of the packages it requires, and of Lean's core
   library, at the revisions the tree pins, for the definitions, notations,
   instances and lemmas that the target statements reach. Your operating
   instructions say where they are. Read what you need to fix the meaning of
   each imported name, and record in the report each file and declaration you
   relied on.

4. These rule pages of the corpus, at their paths in its working tree:

   - `docs/verification.md`, in full;
   - `docs/anatomy.md`, for its sections "Tiers" and "Problems and claims";
   - `docs/lean_authoring.md`, for its sections "Statement fidelity and data
     discipline" and "Statement fidelity and validation".

   The pages' other sections hold general rules and no text about this subject.

The mathematical subject keeps the links that its pages carry. Do not follow
them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the problem page and the claim
  page themselves, since the mathematical subject is your only copy; the source
  card, its result pages, its evidence folder and its mechanical record; the
  other folders beside this one under the card's `evidence/assets/` and
  `evidence/verify/`, which hold other reviews; any other page, research note,
  evidence folder or review record; and the corpus's history. Run no git command
  on the corpus.
- Anything of the external tree other than the one file of section 3.1: its
  README, its paper, its other Lean modules (`Solution.lean` and the libraries
  among them), its vendored files, its scripts and its configuration.
- The corpus repository's pull requests, issues and their comments.
- Anything in the working storage that holds this assignment other than this
  assignment, the files section 3 names and the files you write yourself.
- Anything about the problem or the result from outside: erdosproblems.com and
  erdosproblems.ai, the external repository's page on its host, the preprint,
  web pages, forum or chat threads, papers. Make no web search on the subject.

### 3.5 How you work

- You read. You compile and run no Lean: no `lake`, no `lean`, and nothing of
  the external tree is built or run. Install nothing. Where a finding turns on
  how Lean elaborates a notation, a coercion or an instance, settle it from the
  Mathlib and core sources and cite the declarations. If reading cannot settle
  it, say so under the verdict's limitations and name the exact check that
  would.
- You may write and run short Python of your own, with `python3 -I`, to test
  small cases by exact integer arithmetic; keep such files as section 5 says.
- You contact no one. Send no message, post nothing, and open no issue or
  comment. If something in this assignment blocks you, record it in the report
  as an assignment defect and go as far as the assignment allows.
- You write only the report and the support files named in section 5. You run no
  git command, in any repository.
- If excluded material reaches you, stop reading it. Disclose in the report's
  independence record exactly what you received and how. The grader rules on
  whether it matters.

## 4. Audit checklist and report contract

The complete report contract and audit checklist of `docs/verification.md` are
copied below without change: the shared report contract (4.1), the shared audit
checklist (4.2), and the Erdos-specific whole-claim report (4.3) and audit
checklist (4.4), which govern the report's part names and its checklist here.
Section 4.5 copies the statement-fidelity rule of `docs/lean_authoring.md`, and
section 4.6 the verdict words the rules allow.

This review seeks no numerical tier: the Lean development is outside the
corpus's own Lean closure. It is nevertheless run under the whole contract. For
the claim, the report gives an explicit verdict on every item of the Erdos audit
checklist (4.4), with a reason for each item that does not apply, and marks each
shared canonical failure mode and each named pattern of the shared checklist
(4.2).

The report has one Subject and independence part, the mathematical parts
(Restatement, Checklist, Weakest steps, Strongest attack, Premises, and the
verdict and its limitations) for the one claim, and a part that gives your
finding on each row of the table of section 2, on each numbered item under it,
and on the scope. In the Restatement, unfold each definition the targets use
down to the imported names, and state each target in ordinary mathematical words
before you compare it with the claim. Under "Verdict and grading", give your
verdict and limitations only; the grading is the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-12-20T04:41:32Z.
- Name the external source as section 3.2 gives it; it is the external version
  this review relies on. Name no corpus commit, tree or blob id and no per-file
  hash, and write no absolute path of the machine you work on.
- Give the UTC date of your examination, and list the material you were allowed
  and the material you actually read, the Mathlib and core files among it by
  their paths relative to the package folder or to Lean's source root.
- Write plain English in short sentences, and use no em dashes.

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
**refutation-failed** when every target the table names states its part of the
claim faithfully, every row that says no target is put forward is right, and the
claim's scope survives your attacks. Use **refuted-as-stated** when you show
that a target does not state what the claim's sentence says, or that a sentence
of the claim or its scope is false of the targets; say exactly which and why.
Use **proof defective; statement unresolved** when the supplied material does
not let you decide whether a target states the claim's sentence, and say what is
missing. A target that states a weaker form than the claim's sentence, where the
table or the claim already says so in the same terms, is not by itself a
refutation: report the exact difference, and give the verdict on whether the
claim's sentences about the targets and its scope are true.

## 5. Report location and durable home

The report's durable home is `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/review.md`, and that of any support
file is `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/util/`. Your operating instructions say where you write
them; they are filed at these paths as you return them, apart from page
metadata.

Keep your independent reasoning in the report itself. Cite each Lean declaration
you rely on by its file and name. If you write Python or other code, give in the
report each file's name, what it does, the exact command that runs it and what
it printed. Keep temporary work in your own scratch directory.

You write nowhere in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the Mathlib and core
declarations your verdict rests on, with your reading depth for each; and record
the explicit assumptions of section 2.

## 7. Batch reproduction leg and second cycle

This is not a batch. It is a second cycle. An earlier review read these same
Lean targets against an earlier wording of the claim page and of the result
pages for Theorems I and J, and against an earlier table. Its verdict and its
findings are not given to you, and you do not read its report or its grade.
`docs/verification.md`, section "Independent routes and repeated review",
requires this assignment to identify that review's attack routes and to require
structurally different ones.

**The first cycle's attack routes**, from its frozen report:

1. Hand derivation from the unfolded definitions: that a window can be shrunk to
   the least and greatest element of its set and enlarged from the same left
   end, so that the set of admissible widths is a tail; that the set is empty
   exactly at $n=0,1$, where `sInf` takes its default; that `SpreadProduct` and
   `IsWindow` agree on factorials; and that allowing zero or negative factors
   changes nothing, by comparing a signed product with a product of two
   factorials.
2. For the two levels: combining the two width tests by hand, with a direct
   check of the four factorials $4!$ to $7!$ against products of two consecutive
   integers.
3. For Theorem J(b): comparing the order of the quantifiers, and a separating
   sequence of real numbers that satisfies a bound for each fixed $\delta$ and
   fails a bound with a prescribed vanishing remainder.
4. For Proposition 8.3: comparing the integer cutoffs after rounding the
   logarithm, with one numerical example of the cutoffs, and a hand count of the
   powers of 2 in a window.
5. Deriving the leading asymptotic from the gap bound at one fixed $\delta$.
6. Reading the Mathlib and core declarations the targets reach, to fix each
   imported name.

**Required distinct attacks.** Your report must carry all three of the
following, none of which the first cycle used. You may also use the routes
above, but they do not count toward this requirement.

- (a) *A computed reproduction.* Write a program of your own, in Python run
  with `python3 -I`, that computes $f(n)$ for $2\le n\le N$ by exhaustive
  search, straight from the problem's Statement in `mathematical_subject.md` and
  without using the Lean definitions; you choose $N$, at least 10. In a separate
  function written from `Challenge.lean` alone, evaluate the set of widths
  `{K | IsWindow n K}` and the predicate `SpreadProduct n.factorial m` for the
  same $n$, and for $n=0$ and $n=1$. Compare the two computations value by
  value. Then evaluate, as plain arithmetic, every instance of each target that
  falls inside the range your search reaches (the two levels; the two sets of
  consecutive products for bounded $x$; the instances of `f393_le_of_dvd`; and
  `two_adic_window` over all windows $1\le a\le b\le B$ for a $B$ you choose),
  and report any instance where a target is false, or true while the page's
  sentence for it is false. Say what the computation cannot reach: it tests no
  statement about all large $n$.
- (b) *Mutation.* For each target the table names, write down the nearest
  stronger and the nearest weaker statement obtained by a single change (a
  quantifier moved, a bound shifted by one, a constant changed, a hypothesis
  dropped or added), and decide for each mutant whether the page's sentence for
  that row would match the mutant as well as it matches the target. A sentence
  that fits a mutant as well as the target does not pin the target down: report
  it, with the exact wording that would.
- (c) *The scope from the problem's side.* Write at least three precise
  readings of the problem's question other than the leading asymptotic (for
  example an exact formula for $f$, the order of $n-f(n)$, or the set of values
  $f$ takes), and say for each whether the targets answer it. Then judge whether
  the reading the Covers paragraph gives is a fair reading of the Statement, and
  whether "full" is the accurate scope.

Under the report's Strongest attack part, or in a part of its own, explain how
your attacks differ from the six routes above: which attack surface,
reproduction primitive or refutation strategy is new. Keep your program and its
output as section 5 says, with the command that reruns it.
