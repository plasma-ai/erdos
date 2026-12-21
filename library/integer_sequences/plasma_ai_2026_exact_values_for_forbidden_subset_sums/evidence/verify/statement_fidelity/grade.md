---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 361 targets"
desc: |
  The grade of record passes the report and accepts refutation-failed.
  The 14 statements cover both questions on the stated reading. No
  change to the reviewed pages is required.
created: 2026-12-17T10:32:55Z
updated: 2026-12-17T10:32:55Z
---

# Grade: statement-fidelity review of the Problem 361 targets

***

## Subject and independence

**Grader.** A grader working in a fresh context, given only the grading task.
The grader is distinct from the authors of the claim page, the problem page,
the result pages and the Lean development, from the preparer of the subject,
and from the reviewer. I wrote none of that material, did not prepare the
subject, and have seen neither the context in which it was written nor the
reviewer's working context. Model: Claude Opus 5.5. The report discloses the
same model for the reviewer; the review and this grading ran in separate
contexts.

**Reviewer.** An independent statement-fidelity reviewer in a fresh context,
isolated from authorship, as its report records.

**Date of examination.** 2026-12-17 (UTC).

**Graded.** The report

- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/review.md`

and the assignment it answers,

- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/assignment.md`.

The report names no support file, and the card holds no folder
`evidence/verify/statement_fidelity/util/`. Below, a path that begins with
`evidence/` is relative to the card folder
`library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/`.

**Reviewed subject**, frozen 2026-12-17T09:47:27Z:

- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/Challenge.lean`

**External source**, as the assignment's section 3.2 names it: the separate
repository `plasma-ai/erdos-361` at commit
`8b694c97b1548c8f855ced9965060e7a826b15f6`, on Lean and Mathlib `v4.36.0`.

**Material read.** The grading task; the report; the assignment; the two
subject files; `docs/verification.md` in full, `docs/anatomy.md` sections
"Tiers" and "Problems and claims", and `docs/lean_authoring.md` sections
"Statement fidelity and data discipline" and "Statement fidelity and
validation", at the corpus commit of the freeze time, by `git show` with a
path; for the check of the subject only, the six pages that the subject's
headings name, in full, at the same commit. In the external tree,
`Challenge.lean` and nothing else. In Mathlib, by paths relative to its source
root: `Mathlib/Data/Finset/Lattice/Fold.lean` (`Finset.sup`,
`Finset.sup_empty`, `Finset.sup_le_iff`, `Finset.le_sup`);
`Mathlib/Algebra/Order/Floor/Defs.lean` (`FloorSemiring`, `Nat.floor`,
`Nat.le_floor_iff`); `Mathlib/Algebra/Order/Floor/Semiring.lean`
(`Nat.floor_of_nonpos`, `Nat.floor_lt`, `Nat.lt_floor_add_one`,
`Nat.floor_natCast`); `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`
(the `SupSet ℝ` instance, `Real.sSup_def`, `Real.sSup_empty`);
`Mathlib/Data/Nat/Find.lean` (`Nat.find`, `Nat.find_spec`, `Nat.find_min'`,
`Nat.find_eq_iff`); `Mathlib/Analysis/Real/Sqrt.lean` (`Real.sqrt`,
`Real.sqrt_eq_zero_of_nonpos`, `Real.sq_sqrt`);
`Mathlib/Algebra/GCDMonoid/Finset.lean` (`Finset.lcm`);
`Mathlib/Computability/Partrec.lean` (`Partrec`, `Computable`);
`Mathlib/Computability/Primrec/Basic.lean` (`Primcodable.prod`);
`Mathlib/Computability/Primrec/List.lean` (`Primcodable.list`);
`Mathlib/Basic/ExistsUnique.lean` (`ExistsUnique`);
`Mathlib/Order/Filter/Defs.lean` (`Filter.Tendsto`);
`Mathlib/Order/Filter/AtTopBot/Defs.lean` (`Filter.atTop`);
`Mathlib/Data/Nat/Init.lean` (`Nat.AtLeastTwo`, a `Prop` class); and
`Mathlib/Data/Nat/Cast/Defs.lean` (`instOfNatAtLeastTwo`). In Lean's core
library, by paths relative to its source root: `Init/Data/Nat/Sqrt/Basic.lean`
(`Nat.sqrt`), `Init/Data/Option/Basic.lean` (`Option.getD_none`,
`Option.getD_some`), `Init/Data/List/BasicAux.lean` (`List.getD`) and
`Init/GetElem.lean` (the `GetElem?` instance on `List`). `Nat.gcd`,
`Nat.Prime`, `Nat.ceil`, `Finset.Icc`, `Finset.powerset`, `Finset.filter`,
`Finset.sum`, natural-number division and truncated subtraction, and the casts
are relied on at their standard meaning.

**Not read.** `Solution.lean`, the development's statement module and every
other Lean module of the external tree; its README, `formalization.yaml`,
`blueprint/`, papers, `scripts/`, vendored libraries and Lake files; any other
corpus text, the corpus history, pull requests and issues; the reviewer's
scratch files; anything from outside about the problem or the result. I used
no network and ran no git command on the corpus other than `git show` of the
commit with a path, for the rule pages and the six pages.

**How the comparisons were made.** By byte comparison of line ranges of the
`git show` output with the corresponding ranges of the assignment and of the
subject, and of the two copies of `Challenge.lean`. The environment refused
writes to my scratch directory, so no program of mine ran and none is
retained. My own finding is a source reading, worked by hand and written out
below.

**The grader's exposures.**

1. The check of the subject required the six pages in full, so I read
   standing and assessment text that a reviewer does not see: the problem
   page's front matter, Status, Current assessment, Known Results (results
   and standing of other claimants' claims) and Research; the claim page's
   front matter and its Source and Standing paragraphs; and the result pages'
   "Proof and scope", "Read status" and "Bears on" sections. I formed my own
   finding, below, from the targets, the subject and the Mathlib and Lean
   sources before I read these pages, and it uses none of their text. The
   rulings under "The subject" and "Assignment defects" name items of these
   pages only as items the subject left out.
2. To test the assignment's statement that the rule pages' other sections
   hold no text about this subject, I searched the three rule pages for the
   problem's number and the claimant's name. The hits outside the allowed
   sections are general rules of `docs/anatomy.md` on the name the project
   uses for itself. They carry no mathematical content.
3. A listing of the external tree's package folder was refused, and the
   refusal showed that the folder is a symbolic link to a build folder outside
   the extracted tree. I read Mathlib through the tree's own path, and only
   the files named above.

## The assignment

**The seven items.** Each item of "Independence and the assignment" is
present.

1. Refutation charge (section 1). It names the failure modes a statement
   review must try: weaker, stronger or different statements; Lean and Mathlib
   defaults and coercions; interval endpoints and quantifier order;
   unsatisfiable or missing hypotheses; a mismatch between `Solution.lean` and
   `Challenge.lean`; the Covers paragraph; and the audit checklist.
2. Claim, convention and consumed rows (section 2). The claim is the Claim
   and Covers paragraphs read against the Statement and the result pages'
   Statements. The table maps the 14 targets to the 14 items of the four
   result pages, and each mapping is right (see my own finding). The
   assignment adds no convention, correctly, since the conventions are in the
   pages and the Lean file. Consumed ledger rows: none. I confirm this from
   the frozen bytes: the Claim and Covers paragraphs link only library result
   pages, which are not ledger rows, and the Formulation's mention of a note
   fixes the reading of a question and is no premise of the targets.
3. Exact subject (sections 3.1 to 3.4): repository-relative paths and the
   freeze time; an extraction built by the commissioner and named by path; the
   external source with its pinned commit; and the rule that the reviewer
   extracts nothing from the repository itself.
4. Complete contract and checklist (section 4). Sections 4.1 to 4.4 are
   byte-identical to the whole bodies of the sections of `docs/verification.md`
   "Report contract — void if any part is missing" and "Audit checklist — the
   canonical failure modes", and, under "Erdos-specific", "Whole-claim report"
   and "Audit checklist". Section 4.5 is byte-identical to the first paragraph
   of `docs/lean_authoring.md` "Statement fidelity and validation", and says
   that it copies that paragraph only. The three copied paragraphs of
   section 4.6 are byte-identical to the paragraphs of "Grading and claim
   standing" that begin "If only the proposed proof fails" and "Write
   **refutation-failed**", and to the paragraph of "Durable reports and current
   standing" that begins "Use **refutation-failed**". Each copy begins and
   ends where its rule text does. The last paragraph of 4.6 is the
   assignment's own and is marked as such ("Here the words mean this"); it
   applies the three verdict words to a fidelity question without changing
   what they mean.
5. Durable home and preservation (section 5): present.
6. Dependency standing (section 6): present; there is nothing to check.
7. Batch leg and second cycle (section 7): present; neither applies.

**Exclusions.** The assignment supplies no private plan, memory, motivating
narrative, sibling verdict or unrelated approach. The only author prose about
the subject that reaches the reviewer arrives inside the frozen
`Challenge.lean`, whose module documentation is part of the file under review
(D4 below).

**Neutrality.** The descriptions of the subject are neutral. "The question"
directs attacks: on the arithmetic function and the recurrence, both
reciprocal conventions, the error terms, the dependence on the target, the
effectivity of the thresholds, and whether the arithmetic rule calls the
extremal function or the search. It says nothing in the claim's favor. "What
is not the claim" states three limits: no explicit threshold for the
arithmetic count, no efficient search, and no computability on arbitrary real
inputs. The subject's own text bears out each one (the Covers paragraph's
second sentence, the Claim's "finite recurrence", and the rational codes of
`gcd_tables` 4 and 5). It removes no sentence of the claim from attack.

**Facts stated about the subject.** I checked each that my read set reaches:
that there are 14 targets; the claim table; that `mathematical_subject.md` is
the pages' text unchanged, with headings naming the pages; that the corpus
`Challenge.lean` is the external tree's file; and that the copies in section 4
are without change. All are true. "On Lean and Mathlib `v4.36.0`" agrees with
the toolchain supplied, and the Mathlib revision cannot be checked within
either read set (D3). That the corpus holds the tree as an archive, and that
no earlier review of these targets exists, lie outside my read set and bear
on no finding. The statement that the rule pages' other sections hold no text
about this subject is true in substance: the only mentions are general rules
on the name the project uses for itself. Nothing the assignment states as
fact about the subject is wrong.

## The subject

**Identity.** Each of the six sections of `mathematical_subject.md` is headed
by the path of a page, and each is byte-identical to that page at the commit
of the freeze time: the **Statement.** and **Formulation.** paragraphs of
`wiki/problems/integer_sequences/E0361/_index.md`; the **Claim.** and
**Covers.** paragraphs of
`wiki/problems/integer_sequences/E0361/claims/2026_12_17_plasma_ai.md`; and
the whole "Statement" section of each result page under the card folder,
`exact_counts.md`, `asymptotics.md`, `gcd_tables.md` and `reciprocals.md`.
The file adds only its title, the line "Frozen 2026-12-17T09:47:27Z." and the
headings. The subject's `Challenge.lean` is byte for byte the `Challenge.lean`
of the external tree.

**Left out, page by page.**

- The problem page: the front matter, including its status and claim fields;
  the navigation line to the claim pages; the **Status.**, **Source.** and
  **Formalization.** paragraphs; "Current assessment"; "Known Results";
  "Research"; and the list of linked library pages. The cut of item 3 of
  "Independence and the assignment" excludes the status field, the Status
  paragraph and the Current assessment. Known Results reports other claimants'
  results and their standing, and Research holds the author's argument for
  $c\ge1$ and research guidance: sibling material and explanation, which the
  exclusions keep out. The sentences in these parts that describe this claim
  restate its Claim and Covers paragraphs, and the Formalization paragraph
  points to another formal statement of the problem. The review needed none
  of them.
- The claim page: the front matter (authors, status, the claim value
  `answered`, the scope `full`, dates and links) and the **Source.** and
  **Standing.** paragraphs. The cut excludes the Standing paragraph, and the
  Source paragraph concerns attribution, which this review does not ask about.
  The scope field is the one omitted item that bears on what the review had to
  decide; D2 below resolves it.
- The four result pages: the front-matter descriptions, "Proof and scope",
  "Read status" and "Bears on". "Proof and scope" names each page's targets
  (the assignment's table gives the same mapping), sketches the proofs, which
  are not under review, and adds scope remarks consistent with the
  Statements: that the recurrence does not decide when the eventual formula
  starts; that the bound of `asymptotics` 2 is for a fixed cutoff and that its
  root vanishes at an exact reciprocal; that the computed thresholds of
  `gcd_tables` are not thresholds for the exact formula; and that $q>k$ makes
  $n/k$ integral. The report reached each of these points from the targets
  themselves (Covers sentence 2, the uniformity verdict, row 13 and weakest
  step 1). "Read status" is standing text. The review needed none of it.

**Kept material.** Nothing kept is material a reviewer should not have had.
The Formulation names another claimant's note as the source of the reading
it adopts; that reading is the convention the review must apply. The kept
paragraphs carry wikilinks, which the assignment told the reviewer not to
follow.

## Assignment defects

**D1. The charge on `Solution.lean` cannot be carried out within the read
set.** Disclosed by the report. Section 1 asks the reviewer to try to show
that the statements `Solution.lean` proves are not those `Challenge.lean`
writes, "for instance because a name is defined differently in the
development's own statement module", while sections 3.3 and 3.4 exclude
`Solution.lean` and every other module. This is a defect: the assignment
contradicts itself. The reviewer's handling was sound. It disclosed the
conflict, read nothing excluded, did not claim the attack, and named the
record that covers the question. The defect does not leave the verdict
unsupported. The verdict, as section 4.6 defines it, is about what the
targets as written in `Challenge.lean` state. That `Solution.lean` proves
exactly those types, with every definition the statements reach identical in
the two modules, is what the replay of `docs/verification.md` "A separate
Lean formalization", item 3, must show before any target is accepted. Reading
`Solution.lean` is therefore not what resolution takes, and it is outside my
read set as well. This grade cannot stand in for that check ("Accepted
judgment").

**D2. The assignment does not ask whether the claim is full or partial.** Not
disclosed; the reviewer could not have known of it. `docs/verification.md`
"A separate Lean formalization", item 5, asks the statement review to read the
targets against the problem's Statement "to say whether the claim is full or
partial", and "Review and acceptance" rests the acceptance of a full claim on
a review that finds the target to be the problem's Statement. The assignment
asks what the targets say about the two questions but asks for no finding on
scope, and the claim page's scope field (`full`) did not travel with the
subject. This is a defect of omission. The report answers the substance
(Covers sentences 1 and 4, and its finding that the Covers paragraph claims
no more of the Statement than the targets settle) without saying "full" or
"partial". I resolve it from the Statement, the Formulation and the targets.
The first question asks for the size for a fixed $c>0$ and large $n$;
`eventual_exact` gives it as $D(c,n)$ for every fixed $c>0$ and all $n$ beyond
a threshold that depends on $c$. The second question, on the Formulation's
reading, asks whether $f_c(n)/n$ fails to converge; `maximumSizeReal_no_limit`
says that it fails for $0<c<1$, and `maximumSizeReal_eq_of_one_le` gives
convergence to $c-1/2$ for $c\ge1$. So the targets meet the whole Statement
on that reading, and a filing of the claim as full is consistent with them.
The threshold in the first answer is not numerical, as the Covers paragraph
says. The defect does not leave the verdict unsupported.

**D3. The read set cannot confirm the Mathlib revision.** Disclosed by the
report as a limitation and an exposure. The pin lies in the tree's Lake files,
which neither read set includes, and the package folder resolves to a folder
outside the extracted tree. This is a minor defect of the read set. The
reviewer's handling was sound: it took the revision from its instructions and
said so. The defect is immaterial. Each Mathlib declaration that the
statements reach and the report relies on (`Finset.sup`, `Nat.floor`, the
real `sSup`, `Real.sqrt`, `Nat.find`, `Finset.lcm`, `Computable` with its
`Primcodable` instances, `ExistsUnique`, `Filter.Tendsto`, `Filter.atTop`,
`Nat.AtLeastTwo`) has its standard meaning in the source read, and the replay
binds the statements to the pinned build.

**D4. Author prose inside the subject file.** Disclosed by the report as an
exposure, not as a defect. The module documentation of `Challenge.lean`
carries a summary of the claim; a citation of a preprint, with the sentence
that its subsequence limits agree with the reciprocal formula where both
apply; a claim that a separate script transfers the results to another formal
statement; and remarks on Comparator. The file is the frozen external bytes
and must travel whole, so this is no breach of the exclusions. But the
assignment could have told the reviewer that the documentation is author
prose outside the claim, and did not. The reviewer's handling was sound: it
followed none of it and disclosed it. It is immaterial ("Independence and
exposure ruling").

**Consumed rows.** No consumed row was omitted: the subject consumes no corpus
claim.

## Contract, part by part

- **Subject block.** Present and complete: the reviewer's role and
  independence facts (fresh context, isolation, no part in the material,
  model disclosed); the frozen subject by repository-relative path with the
  freeze time; the external source as section 3.2 names it; the date of
  examination; the claim scope and convention; the reasoning, kept in the
  report; and a statement that no computation is relied on. It names no
  corpus commit and no hash, and no one by name.
- **Independence section.** Present: separation from authorship, allowed and
  actually read material, the state of the frozen subject, and four exposure
  disclosures. By the assignment's own rule the reviewer could not compare
  the subject with the commit, and said so; I made that comparison ("The
  subject"). The section also records that the reviewer's write was refused
  and the report was delivered as text, so the filed file is another hand's
  filing of that text. This grade grades the text as filed; that it is the
  delivered text is a provenance fact the record states and I cannot test.
- **Restatement.** Present. Every target is stated in ordinary words with its
  quantifiers and hypotheses, and every definition the targets use is
  unfolded to imported names, with one stated limit: the case formulas inside
  the tables of $D$ are listed by name, not restated, because the page defines
  $D$ as those functions. I accept that ground. The page asserts nothing about
  the formulas beyond the selection rule and the descriptive sentences, and
  the report checks both. The list of reached names omits `ThirdSideCovered`,
  and the list of imported operations omits the primality tests of
  `Row.Valid`, the parity test of `complementBonus`, and the `Finset.filter`
  and `Finset.image` over the explicit row list. I checked these. None reaches
  $f_c$ or the search, and each is an arithmetic test, so no finding changes.
  The restatement does what the contract asks.
- **Checklist.** Present and complete: an explicit verdict on each of the ten
  Erdos items, on each of the seven shared canonical failure modes and on
  each of the twelve named patterns, with a reason for each that does not
  apply.
- **Weakest steps.** Present: three steps, each rederived in the reviewer's
  words with its composition stated (that $H_s$ is the true supremum, that
  uniqueness in `limiting_profile` is genuine, and that $D$ is the page's
  $D$). The third rederives by reference to row 11 and the strongest attack,
  where the derivation is written out. A slip in the first (Disagreements, 1)
  leaves its conclusion intact.
- **Strongest attack.** Present: four routes against the arithmetic formula
  (it calls the maximum or the search; it takes another column at a boundary;
  a default trivializes it; a default changes $L_c$ or $R_c$), each with the
  reason it failed, and two further attempts (vacuous uniqueness in row 3; the
  list length and quantifier order of row 5). I checked each; each failed for
  the reason given.
- **Premises.** Present: no consumed corpus claim; the explicit assumption of
  section 2; the Lean declarations relied on, with reading depth; and the
  Mathlib and core files and declarations, with reading depth. Every file the
  report cites exists at its stated path and holds the declarations named.
- **Findings on the claim table.** Present for all fourteen rows, each with a
  reason.
- **Findings on the Covers paragraph.** Present for all five asserting
  sentences, each with a reason, together with a finding that the paragraph
  claims no more than the targets settle and omits no limitation that
  accuracy needs. The report also gives a finding on each sentence of the
  Claim paragraph and on the descriptive sentences of `exact_counts` that
  define $D$.
- **Verdict and limitations.** Present: **refutation-failed**, written in
  full, with four limitations and the disclosed assignment defect.

No part of the contract is missing.

## Independence and exposure ruling

**The reviewer's independence.** Accepted. The report records a fresh
context, isolation, no part in the claim, the problem page, the result pages
or the Lean development, and no sight of the context in which they were
written. The reviewer was given the assignment and operating instructions
that say where the material lies. Nothing in the report suggests otherwise.
That the reviewer and this grader share a model does not affect either
party's independence, which rests on separate contexts.

**Exposure 1** (rule pages displayed outside the allowed sections: front
matter, descriptions, opening paragraphs, and the section headings).
Immaterial. The text is general rules. Nothing in the report could only have
come from it, and no attack follows it.

**Exposure 2** (a listing of the top of the tree's `.lake` folder and of
Mathlib's `Mathlib/Computability` folder). Immaterial. A listing carries no
text about the subject, and Mathlib is in the read set.

**Exposure 3** (the module documentation of `Challenge.lean`). Immaterial by
the content test. The documentation summarizes the claim, cites a preprint
and says that its subsequence limits agree with the reciprocal formula where
both apply, mentions another formal statement and a transfer proof, and
refers to `Solution.lean` and Comparator. The report's restatement and
findings are derived from the definitions and statements and from the
subject's pages. No sentence of the report repeats or depends on the
documentation's summary, the preprint, the agreement sentence or the transfer
claim. The direction of attack follows the assignment's question and charge,
not the documentation, and the charge is not softened: the report attacks the
reciprocal rows on their own terms (rows 6, 7 and 13). The disclosure leaves
out the agreement sentence; that omission does not change the ruling.

**Exposure 4** (no search, no network, no message). Nothing to rule.

No other exposure appears in the report or can be inferred from its text. It
names nothing from the problem page's standing text, other claimants'
claims, the result pages' proof sections, the source card or the blueprint.

## The grader's own finding

I read `Challenge.lean` in full, statements and definitions, and the Mathlib
and core definitions listed above. My reading of each definition the report
cites agrees with the report's account of it.

**The maxima.** `Avoids A n` says that no `B ∈ A.powerset`, the empty set
included, has `∑ b ∈ B, b = n`. `maximumSize` and `maximumSizeReal` take
`Finset.sup Finset.card` over the avoiding subsets of `Finset.Icc 1 ⌊c * n⌋₊`.
`Finset.sup` is `fold (· ⊔ ·) ⊥`, so the value is the largest size, or $0$
when no subset avoids $n$, which happens exactly at $n=0$. The local priority
given to `DistribLattice.toLattice` and the `classical` in these definitions
only choose instances; a supremum in ℕ is fixed by the order. For $c>0$,
`⌊c * n⌋₊` is the floor, since `Nat.floor` gives $0$ only at nonpositive
arguments, and at rational $c$ the ℚ and ℝ floors agree.
`strictMaximumSize k n` uses `Finset.Icc 1 ((n - 1) / k)`, the positive
integers below $n/k$ for $n,k\ge1$. These match the pages' $f_c$, the
convention $f_c(0)=0$ of `exact_counts`, and both endpoints of
`reciprocals`.

**Rows 1 to 5 (`gcd_tables`).** Rows 1 and 2 have the page's quantifier
order ($c,\varepsilon$ first; then $Q,N>0$ and a table
$T:\mathbb N\to\mathbb Q$) and the weak inequality for every $n\ge N$. Row 3
is `∃!` over $h:\mathbb N\to\mathbb R$, Mathlib's `ExistsUnique`
(`∃ x, p x ∧ ∀ y, p y → y = x`). Its first clause holds for every $n$, its
second uses a natural $N$, and $0/0=0$ in ℝ, as the page says. I rederived
the report's uniqueness argument (weakest step 2) and agree with it. Rows 4
and 5 use `Computable`, which is `Partrec` of the function's lift through the
standard `Primcodable` instances on products and lists. `decode (a, b)` is
$a/(b+1)$, positive exactly when $a\ge1$, and every nonnegative rational has
a code. `computedTableAt` reads `table[g]?` through the lawful `GetElem?`
instance on `List`, with default `(0, 0)`, that is $0$. Row 5's quantifier
order `∃ run, ∀ c x, …` makes one output serve every real $c>0$ within
$\varepsilon/3$ of $r$. Its extra clause `table.length = Q + 1` does not
change the existential statement, since truncating or padding the list is
computable and changes no entry at the indices $1,\dots,Q$ that are read. The
`let (Q, N, table) := run x` pattern destructures a product and adds no
condition. Faithful.

**Rows 6, 7 and 13 (`reciprocals`).** `leastNondivisor n` is `Nat.find` of
`2 ≤ d ∧ (n = 0 ∨ ¬ d ∣ n)`, the least positive non-divisor $q$ for $n\ge1$,
and `reciprocalCoefficient k n` is $1/(k\min(q,k+1))$. Row 6's endpoint is
`⌊(1 / k) * n⌋₊` in ℚ, that is $\lfloor n/k\rfloor$; row 7's is
$\lfloor(n-1)/k\rfloor$. In row 13, `davisValue k n E` is
$\lfloor n/2\rfloor$ for $k=1$, $\lfloor E/q\rfloor+q-2$ for $q\le k$, and
$n/k-\lfloor(n-k(k+1)/2)/(k+1)\rfloor+k-2$ otherwise, computed in ℕ. The
truncations are exact except at $n<k(k+1)/2$ in the last case, which with
$q>k$ happens only at $k=n=2$; a finite exception cannot separate two
statements whose threshold is existential. One threshold serves both
endpoints, as the page says. Faithful.

**Rows 8, 9 and 12 (`asymptotics`).** `bandDensity`, `rampDensity` and the
three sets of `constructionDensities` are the page's, with the denominator of
`rampDensity` the real $p-1\ge1$. `constructionCoefficient` is `sSup`, which
is the least upper bound when the set is nonempty and bounded above and $0$
otherwise (`Real.sSup_def`). The set contains `bandDensity 1 s` and is bounded
by $\max(1/2,s)$, so it is the page's $H_s(n)$ for every $s>0$.
`leadingCoefficient` is the page's three-case $L_c(n)$. `intervalRoot` is
$\sqrt{2(1-\lfloor1/c\rfloor c)n}$ with a nonnegative argument, and
`squareRootCorrection` applies it exactly when $c<1/2$ and
$L_c(n)=c-1/(\lfloor1/c\rfloor+1)$, as the page puts $R_c$. Row 9 says that
no $L\in\mathbb R$ has $f_c(n)/n\to L$ along `atTop`; since
$0\le f_c(n)/n\le c$ for $n\ge1$, there is no infinite limit either.
Faithful.

**Rows 10, 11 and 14 (`exact_counts`).** Row 10 is
$f_c(n)=\lfloor cn\rfloor-(n+1)/2$ in ℕ for $c\ge1$ and $n\ge1$;
$(n+1)/2=\lceil n/2\rceil$ and nothing truncates. Row 11's
`Counts.directValue` selects as the page says: the outer columns for $c<1/6$
(first entry, at $c$) and $5/6<c<1$ (second entry, at $1-c$); `sixthCounts`
for $1/6\le c\le1/2$ (first entry, at $c$) and $1/2<c\le5/6$ (second entry,
at $1-c$); and the item-2 expression for $c\ge1$. The boundaries $1/6$,
$1/2$, $5/6$ and $1$ fall where the page puts them. The reflected parameter
`n - ⌊(1 - s) * n⌋₊ - 1` equals $\lceil sn\rceil-1$ for $n>0$ without
truncation. Searching the file confirms that no definition in `Reciprocal` or
`Counts` that `directValue` reaches names `maximumSize`, `maximumSizeReal`,
`strictMaximumSize`, `Avoids`, `powerset`, `sSup`, `leadingCoefficient` or
anything in `Exact`. The only `Finset.sup` there runs over `outerRows`, a
filtered finite list of row formulas; the only `Nat.find` is
`leastNondivisor`; and `Exact` is declared after `Counts`. So the page's
sentence that the entries "use cutoffs, arithmetic and divisibility tests,
independently of the finite search" is true, reading the primality and parity
tests as arithmetic tests. Row 14 equates `maximumSizeReal c` with
`fun n => Exact.finiteMaximum ⌊c * n⌋₊ n`, and `search` is the page's
recurrence with the Lean index shifted by one: `extend n (m + 1) S` is
$S\cup\{s+m+1:s\in S,\ s+m+1\le n\}$. I rechecked the report's hand cases
(rows 10 and 14) and they are right. Faithful.

**The Claim and Covers paragraphs.** Each sentence of the Claim paragraph is
carried by the rows the report names. Covers sentence 1 is `eventual_exact`,
with $c$ fixed before $N$. Sentence 2 is true: the threshold of
`eventual_exact` is existential, and the effective cutoffs of rows 4 and 5
bound an approximation, not the exact formula. Sentence 3 follows from
row 10, since $|\lfloor cn\rfloor/n-c|\le1/n$ and
$|\lceil n/2\rceil/n-1/2|\le1/(2n)$. Sentence 4 follows from sentence 3 and
row 9 on the Formulation's reading. Sentence 5 is rows 7 and 13. On that
reading the targets answer both questions of the Statement (D2).

**My own attack: do the targets agree with one another at $c=1/k$?** The
report did not make this attack. At $c=1/k$ four targets speak about the same
numbers: `eventual_exact` and the inclusive half of `reciprocal_exact` both
give the exact value for large $n$, and `leading_term` and
`reciprocal_leading_term` both give the leading coefficient. If either pair
disagreed on an infinite set of targets, one of its targets would misstate
its page, or the targets could not all hold. A transcription error in the
tables of `directValue`, in `davisValue`, `bandDensity` or `rampDensity`, in
the prime-power set or in `reciprocalCoefficient` would show here. Both
inclusive maxima have endpoint $\lfloor n/k\rfloor$, so
`maximumSize (1 / k) n` equals `maximumSizeReal (1 / k) n`.

*Exact values.* I traced `directValue (1 / k) n` through the definitions'
own tests. For $k=1$ the first branch of `sixthValue` gives
$n-(n+1)/2=\lfloor n/2\rfloor$, which is `davisValue 1 n n`. For $k\ge7$,
$1/k<1/6$; `SmallTargets` holds by its first disjunct, since
$\lceil k\rceil_+=k$, and `smallCounts` returns `davisValue k n (n / k)` as
its first entry. For $k=6$, $5$ and $4$, `sixthCounts` and
`middleDirectCounts` reach their branches $s=1/6$, $s=1/5$ and $s=1/4$, which
return the same `davisValue` entry. For $k=3$ the path is
`middleDirectCounts` ($8/27\le1/3<3/8$), `thirdRangeCounts`
(`ThirdSideCovered` holds since $11/36\le1/3$), `thirdSideCounts` (both
guards fail), `thirdBridge` ($1/3<13/36$, and the inner guard fails since
$1/3\ge19/60$), `thirdTable`, `thirdCounts` and `thirdValue`, whose test
$c=1/3$ returns `davisValue 3 n (n / 3)`. For $k=2$ the path ends in
`orderFiveCounts (1 / 2) n` or `centralCounts (1 / 2) n`, and I compared the
cases. For odd $n$ both sides are $\lfloor\lfloor n/2\rfloor/2\rfloor$. For
$n=6m+2$ with $m\ge1$, and for $n=6m+4$, the selected entry is
$(n/2+2)/3+1=m+2$, and `davisValue` gives
$n/2-\lfloor(n-3)/3\rfloor=m+2$. For $n=6m$ the last branch gives
$3m-2m+1+0=m+1$ (`triangularInverse 0` is $0$), and `davisValue` gives
$3m-(2m-1)=m+1$. The one exception is $n=2$, where the truncated subtraction
in `intervalFloor` (the report's row 13 exception) makes `davisValue` give
$1=f_{1/2}(2)$ while `directValue` gives $2$; a single exception does not set
two eventual statements against each other. So
`directValue (1 / k) n = davisValue k n (n / k)` for every $k\ge1$ and
$n\ge1$ apart from $k=n=2$.

*Leading coefficients.* For $k\ge2$, $c=1/k\le1/2$ and
$L_{1/k}(n)=H_{1/k}(n)$. Write $s=1/k$ and $q=q(n)$ for $n\ge1$.

1. `bandDensity k' s` equals $a(a+1)/(2k'(k'+1))$ with $a=\lfloor k'/k\rfloor$:
   the terms with $j\le a$ are $j/(k'(k'+1))$, and those with $j>a$ vanish
   because $(a+1)k\ge k'+1$. For $a\ge1$ it is at most
   $(a+1)/(2k(ak+1))\le1/(k(k+1))$, since $(a-1)(k-1)\ge0$, with equality at
   $k'=k$; for $a=0$ it is $0$.
2. `rampDensity p s` equals $1/(kp)$ for $p\le k$. For $p\ge k+1$ write
   $p-1=kJ+t$ with $J\ge0$ and $1\le t\le k$. The positive terms are
   $j=0,\dots,J$, and the density is $(J+1)(kJ+2t)/(2k(p-1)p)$. Then
   $2(p-1)p-(k+1)(J+1)(kJ+2t)=(k-1)J(kJ+2t-k)+2t(t-k)$, which is $0$ for
   $J=0$ (where $t=k$), $2t(t-1)$ for $J=1$, and at least
   $2k(k-1)+2t(k-1)$ for $J\ge2$. So every ramp with $p\ge k+1$ is at most
   $1/(k(k+1))$.
3. The prime-power terms are $1/(kp^e)$.

If $q>k$, every integer up to $k$ divides $n$, so every prime and every prime
power that does not divide $n$ is at least $k+1$, and the supremum is
$1/(k(k+1))$, attained by the band $k'=k$. If $q\le k$, then $q$ is a prime
power, since two coprime factors below $q$ would both divide $n$; it gives
$1/(kq)$ through its ramp or its prime-power term; every prime and prime
power that does not divide $n$ is at least $q$; and every other term is at
most $1/(kq)$. In both cases $H_{1/k}(n)=1/(k\min(q,k+1))$, which is
`reciprocalCoefficient k n`. For $k=1$, `leadingCoefficient 1 n` is
$1/2=1/\min(q,2)$. So the two leading-term targets assert the same
coefficient at every $n\ge1$. At $c=1/k$, `squareRootCorrection` is $0$: for
$k\le2$ its test fails, since $c$ is not below $1/2$, and for $k\ge3$ its
root vanishes, since $1-kc=0$. This agrees with `reciprocal_exact`, whose
values are $nL_{1/k}(n)+O(1)$ with no $\sqrt n$ term.

The attack failed. At every reciprocal cutoff the targets agree with one
another, exactly for the leading coefficients and for all $n\ge3$ for the
exact values. This is independent evidence that the tables of $D$,
`davisValue` and the three construction families say there what their pages
say.

**Conclusion.** Each of the fourteen targets states its row of the claim
faithfully. Each sentence of the Claim paragraph and each asserting sentence
of the Covers paragraph is true of the targets. No sentence of the claim
needs a change.

## Rulings on the report's findings and limits

**Findings.**

- Rows 1 to 14, each "faithful": upheld, each for the reasons in my own
  finding.
- The six sentences of the Claim paragraph, each "faithful": upheld.
- The descriptive sentences of `exact_counts` that define $D$ (the reflected
  parameter, the difference of one at an integral $sn$, and "cutoffs,
  arithmetic and divisibility tests, independently of the finite search"):
  upheld, reading primality and parity tests as arithmetic tests.
- Covers sentences 1 to 5, each "true", and the finding that the paragraph
  claims no more than the targets settle and omits no limitation accuracy
  needs: upheld.
- The checklist verdicts (ten Erdos items, seven canonical modes, twelve named
  patterns): upheld, including each "not applicable" with its reason.
- Weakest steps 1 to 3: upheld, with the slip in step 1 noted below.
- The strongest attack and the two further attempts failed: upheld.
- No consumed corpus claim: upheld.
- "No sentence of the claim needs a replacement": upheld. The report finds no
  sentence of the claim wrong, imprecise or unsupported, and neither do I, so
  nothing follows for the claim or for any page.
- The disclosed assignment defect (D1): upheld as a defect, immaterial to the
  verdict.

**Limitations.**

- The review is of statements only, not of truth, proofs or whether
  `Solution.lean` proves exactly these types: accepted. The claim's
  acceptance as `formalized` also needs the replay receipt (D1).
- Row 11 checks the selection rule and the descriptive sentences, not the
  table formulas, about which the claim asserts nothing separately: accepted.
  My cross-check at $c=1/k$ adds independent agreement at those cutoffs.
- No computation is retained, and small cases are worked by hand: accepted. A
  purely mathematical review needs no code, and the hand cases are right.
- The Mathlib revision is taken from the instructions: accepted; immaterial
  (D3).

## Disagreements with the report

1. Weakest step 1 writes $c<1/k\le2/(k+1)$; at $c=1/k$ only $c\le1/k$ holds.
   The terms for $j\ge2$ still vanish, since
   $c-j/(k+1)\le1/k-2/(k+1)\le0$, so the step's conclusion stands.
2. The restatement's lists omit `ThirdSideCovered`, the primality and parity
   tests and the filter over the row list, and the premises do not cite the
   core `GetElem?` instance on `List` through which `computedTableAt` reads.
   None of this changes a finding.
3. The report does not say whether the claim is full or partial against the
   Statement. I rule it under D2: the targets meet the whole Statement on the
   Formulation's reading.
4. The report's disclosure of exposure 3 leaves out the documentation's
   sentence that the preprint's limits agree with the reciprocal formula. The
   omission is immaterial.

There is no disagreement on any row, any sentence of the claim, or the
verdict.

## Grade

**Pass.** The report meets every part of the report contract, and its
independence record holds: the reviewer's context was fresh and isolated,
and each exposure it discloses is immaterial under the content test. The
assignment carries the seven items and respects the exclusions, and its
copies of the rules are exact. The subject is the pages' text at the commit
without change, and its `Challenge.lean` is the external tree's file. The
assignment defects D1 to D4 are resolved above, and none leaves the verdict
unsupported.

**Verdict accepted: refutation-failed**, in the meaning the assignment's
section 4.6 gives it here: every target states its part of the claim
faithfully, and the Covers paragraph survives the attacks made on it, the
report's and mine.

**Changes to a page.** None. No sentence of the Claim or Covers paragraphs,
of the problem page's Statement and Formulation, or of the four result pages'
Statements needs a change, and the verdict holds for those pages as they
stood at the freeze.

## Accepted judgment

This grade accepts that the fourteen theorem statements written in
`Challenge.lean`, as frozen at 2026-12-17T09:47:27Z and identical to that file
of the external source named above, state what the claim says, row by row:
the five `gcd_tables` items, the three `asymptotics` items, the three
`exact_counts` items and the three `reciprocals` items. It accepts that each
sentence of the Claim paragraph and each asserting sentence of the Covers
paragraph is true of those statements, and that, on the reading of
irregularity that the problem's Formulation adopts, the statements answer
both questions of the Statement, the first for every fixed $c>0$ beyond a
threshold that depends on $c$ and is not supplied.

It does not cover the following. Whether the statements are true and their
proofs correct, which is a mechanical record's subject. Whether
`Solution.lean` proves exactly these types, with every definition the
statements reach the same as in `Challenge.lean`; that is the replay
receipt's check, which this grade does not supply and which the claim's
acceptance as `formalized` also needs. Whether the case formulas inside the
tables of $D$ are the right formulas, which is the content of
`eventual_exact`. Whether the result is new, or whose it is. Any written
proof, manuscript or blueprint, none of which this grade accepts. The
Formulation's account of its source and of the cited note. The Mathlib
revision the tree pins. This grade asserts no numerical tier.
