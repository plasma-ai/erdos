---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/grade_second
title: "Grade: statement-fidelity review of the Problem 361 targets"
desc: |
  The independent second grade passes the report and accepts
  refutation-failed for all 14 targets. On the stated reading of
  irregularity the targets address both questions. No change is required.
created: 2026-12-17T10:32:55Z
updated: 2026-12-17T11:02:36Z
---

# Grade: statement-fidelity review of the Problem 361 targets

***

## Subject and independence

**Grader.** A grader in a fresh context, given only its grading task. The
grader took no part in writing the report, the claim page, the problem page,
the result pages or the Lean development. It did not prepare the assignment
or the mathematical subject, and it is distinct from the reviewer and from
the authors. Model: Claude Opus 5.5. The report discloses the same model for
the reviewer. The two ran in separate contexts, and nothing from the
reviewer's context reached the grader except the filed report.

**Date of examination.** 2026-12-17 (UTC).

**Graded.** The report

`library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/review.md`

and the assignment it answers,

`library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/assignment.md`.

The report names no support file under `util/`. It says that the environment
refused the writes it attempted, so no support file was graded.

**Reviewed subject**, frozen 2026-12-17T09:47:27Z:

- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/Challenge.lean`

**External source.** The separate repository `plasma-ai/erdos-361` at commit
`8b694c97b1548c8f855ced9965060e7a826b15f6`, on Lean and Mathlib `v4.36.0`.

**Read.** The grading task, the report, the assignment and the two subject
files. At the corpus commit of the freeze time: `docs/verification.md` in
full, `docs/anatomy.md` sections "Tiers" and "Problems and claims", and
`docs/lean_authoring.md` sections "Statement fidelity and data discipline"
and "Statement fidelity and validation". For the subject check only: the six
pages that the subject's headings name, in full, at the same commit. In the
external tree: `Challenge.lean`. The Mathlib and Lean core files are listed
under "The grader's own finding".

This record is filed as `grade_second.md`, the name the grading task gave.
The grader did not list the verification folder and read no other grade or
record in it. Nothing here rests on another grade. The grader wrote no Lean
file, ran no Lean and relies on no computation. Exposures are listed under
"Independence and exposure ruling".

## The assignment

**The seven items** of `docs/verification.md` "Independence and the
assignment":

1. **Refutation charge** (section 1): present. It asks for a real error and
   lists the attack classes: a weaker, stronger or different statement; Lean
   and Mathlib conventions; empty or missing hypotheses; a gap between the
   proved statements and the written ones; overreach or understatement in
   the Covers paragraph; and the checklist. One bullet cannot be carried out
   inside the read set (defect D1 below).
2. **Claim, convention and ledger rows** (section 2): present. The claim is
   the Claim and Covers paragraphs, read against the Statement. I checked
   the table row by row against the result pages' Statements and
   `Challenge.lean`, and each of the 14 targets is mapped to the item it
   states. The assignment adds no convention, which is right, since the
   pages and the file fix their own. "Consumed ledger rows: none" is right.
   No sentence of the subject names a native claim, and the only outside
   matter that a Covers sentence leans on, the Formulation's reading of
   irregularity, is in the subject. The explicit assumption, file identity,
   is stated.
3. **Exact subject** (section 3): present, by repository-relative paths and
   the freeze time, with the external repository and commit. The corpus
   revision is named by its time, as `docs/verification.md` "Exact subjects
   and durable evidence" requires of a tracked record. The cut follows
   item 3: the statement sections travel, and no status, assessment,
   standing, acceptance or review-report sentence does.
4. **Contract and checklist** (section 4): present and exact; see below.
5. **Durable home** (section 5): present.
6. **Dependency standing** (section 6): present. There is none to check.
7. **Batch and second cycle** (section 7): present. This is one claim, not a
   batch, and the review relies on no computation, so no reproduction leg is
   owed. That no earlier review of these targets exists cannot be checked
   inside my read set. Nothing in this grade turns on it.

**Sections 4.1 to 4.6.** I compared each copied section with the rule text
at the corpus commit, line by line. Section 4.1 is the whole body of "Report
contract — void if any part is missing". Section 4.2 is the whole body of
"Audit checklist — the canonical failure modes". Section 4.3 is the whole
body of the Erdos-specific "Whole-claim report", and 4.4 the whole body of
the Erdos-specific "Audit checklist". Section 4.5 is the first paragraph of
the Erdos-specific "Statement fidelity and validation" of
`docs/lean_authoring.md`, as it says. Section 4.6 copies two paragraphs of
"Grading and claim standing", the one beginning "If only the proposed proof
fails" and the one beginning "Write **refutation-failed**". They are not
adjacent there, and 4.6 does not present them as adjacent. It also copies
the verdict paragraph of "Durable reports and current standing". Every
copied text is identical to the rule text: no line is added, dropped or
changed. The last paragraph of 4.6 gives the assignment's own meaning of the
verdict words for this review, and it is marked as such. Section 4.5 copies
one paragraph only. The rest of that section governs the corpus's own Lean
gate and does not bear on this review, and the reviewer was in any case
allowed the whole section.

**Neutrality.** The assignment carries no private plan, memory, motivating
narrative, explanation of why the claim should hold, or sibling verdict.
"The question" directs attacks, among them a sceptical one ("the search it
purports to avoid"). "What is not the claim" says that no explicit threshold
is claimed for the arithmetic count, that no efficient search is asserted,
and that computability on arbitrary real inputs is not asserted. Each is
true of the subject. The Covers paragraph and `exact_counts` say that no
threshold is supplied. No sentence of the subject asserts efficiency.
`gcd_tables` items 4 and 5 assert computability on rational codes only. The
paragraph narrows the attack surface to what the subject asserts, and it
argues for nothing. I find the assignment's descriptions of the subject
neutral.

**Facts stated about the subject.** I checked each of them:

- 14 targets: `Challenge.lean` has exactly 14 theorems whose proof is
  `sorry`. The proved helper `exists_nondivisor` is not a target.
- The subject is the pages' text unchanged: see "The subject".
- `Challenge.lean` in the external tree is the same file: byte comparison.
- The rule pages' other sections hold no text about this subject. A search
  of the three pages at the commit for "361", "plasma" and "subset sum"
  finds a file-naming example in "Problems and claims" and a general rule on
  crediting the project's own results. Neither concerns Problem 361.
- The tree is on Lean and Mathlib `v4.36.0`. This cannot be checked against
  the tree's manifest inside my read set. The Lean core source supplied is
  the `v4.36.0` toolchain, and Mathlib's own `lean-toolchain` in the package
  folder reads `leanprover/lean4:v4.36.0`, which is consistent.

Nothing the assignment states as fact about the subject is wrong.

## The subject

Each section of `mathematical_subject.md` is the text of the page its
heading names, at the commit of the freeze time, with nothing changed. I
compared them line by line: the problem page's Statement and Formulation;
the claim page's Claim and Covers paragraphs; and the Statement section of
each of `exact_counts.md`, `asymptotics.md`, `gcd_tables.md` and
`reciprocals.md`, from its heading to its last line. The preparer added only
the file's title, the freeze line and the path headings, which are not page
text.

**Left out, page by page.**

- Problem page: the front matter (with its status and claim fields), the
  link line, the Status, Source and Formalization paragraphs, Current
  assessment, Known Results, Research and the list of linked material.
- Claim page: the front matter (status, claim, scope, authors and the
  publication fields), and the Source and Standing paragraphs.
- Each result page: the front matter, "Proof and scope", the Read status
  line and "Bears on".

**Was anything left out needed?** No. The left-out statements about the
subject are of three kinds.

- Each result page's "Proof and scope" names that page's targets. The
  assignment's table gives the same mapping, correctly. One of these
  sections names `Counts.directValue` as the arithmetic formula. The
  reviewer found that from `eventual_exact` and then checked it against the
  Statement's selection rule, which is the stronger check. The sections also
  make scope remarks: the computed thresholds give none for the exact
  formula, the error bound is not uniform in the cutoff, and the recurrence
  does not decide where the formula starts. Each remark follows from the
  targets or asserts nothing, and the report derived the first for itself.
  The proof sketches are not under review.
- The claim page's front matter records the page's own scope and claim
  value. The Covers paragraph states the same reach in prose, and the review
  tested it. Whether the claim is full or partial is the review's own
  determination against the Statement, so the field was not needed. Leaving
  it out kept the reviewer blind to the page's own view of its reach.
- Status, assessment, standing and read-status sentences are excluded by the
  cut.

**Was anything kept that should not have been?** No. The kept text carries no
status, standing, acceptance or review-report sentence. The Formulation names
another claimant's note as the source of the reading it adopts. That is part
of the Formulation, which travels, and it carries no verdict. The kept links
were not to be followed.

**`Challenge.lean`.** The subject's file is byte for byte the external tree's
`Challenge.lean`.

Reading the six pages in full exposed me to their standing text. That is
recorded under "Independence and exposure ruling", and none of it is used in
my finding.

## Assignment defects

**D1 (disclosed by the report).** The charge asks the reviewer to try to show
that the statements `Solution.lean` proves are not those `Challenge.lean`
writes, while section 3.3 confines the reviewer to `Challenge.lean` in the
external tree. This is a defect: the charge and the read set disagree.

The reviewer's handling was sound. It disclosed the defect and read nothing
outside the set. Under Premises and the limitations, it recorded that the
question belongs to the mechanical record.

The defect does not leave the verdict unsupported. The verdict concerns what
the targets state, as `Challenge.lean` writes them. That the proof terms
prove exactly those types, with every definition the statements reach
identical in the two modules, is what `docs/verification.md` "A separate
Lean formalization" item 3 requires of the replay. A source reading could
not establish it in any case. I did not read `Solution.lean`: the grading
task forbids it, and resolving the defect does not need it. What follows:
acceptance of the formalization needs the replay receipt to show those
identities. This grade does not supply them.

**D2 (disclosed in substance, as the report's second exposure and fourth
limitation, but not called a defect).** Section 3.3 item 4 sends the reviewer
to Mathlib "at the revisions the tree pins, in the tree's package folder".
The package folder is a symbolic link to a folder outside the extracted
tree. The manifest that fixes the revision is outside the read set, so
neither the reviewer nor I can confirm the pin. This is a minor defect, and
the handling was sound.

It does not leave the verdict unsupported. Every Mathlib name that the
verdict rests on has its standard meaning in the source I read. That source
is in the folder the grading task names as the pinned source, and its
`lean-toolchain` reads `v4.36.0`. The replay checks the types the tree
elaborates.

**D3 (not disclosed).** `docs/verification.md` "A separate Lean
formalization" item 5 has the statement review say, against the Statement,
whether the claim is full or partial. The assignment does not ask this in
those words. Its opening question, what the 14 targets say about the two
questions of the problem, asks it in substance. This is an imprecision.

The report answers the substance. It finds Covers sentence 1 (the size for
every fixed cutoff and all large targets) and sentence 4 (the second
question answered for every $c>0$) true of the targets. It never says "full"
or "partial". The imprecision does not leave the verdict unsupported: I make
the determination under "The grader's own finding", from the report's
findings and my own reading.

I looked for other defects and found none: no consumed row is missing, no
row of the table is mis-mapped, no fact about the subject is wrong, and no
excluded material is supplied. That the environment refused the reviewer's
writes is an operating condition, not a defect of the assignment. Its effect
on the record is ruled on under "Independence and exposure ruling".

## Contract, part by part

**Subject block.** Present and adequate. It gives the reviewer by role and
independence facts, with its model and no name; the examination date; the
subject by path and freeze time; the external source as section 3.2 names
it; the claim scope and convention; and a statement that no computation is
retained, with the reason.

**Independence section.** Present, inside "Subject and independence", and
adequate. It records separation from authorship, and the allowed and the
actually read material. On the frozen subject, the reviewer could not
compare it with the commit, said so, and relied on the assignment and a byte
comparison of `Challenge.lean`. My subject check confirms the subject. Four
exposures are disclosed.

**Restatement.** Present. It unfolds these definitions to imported names:
`Avoids`, `maximumSize`, `maximumSizeReal`, `strictMaximumSize`,
`leastNondivisor`, `reciprocalCoefficient`, `bandDensity`, `rampDensity`,
`constructionDensities`, `constructionCoefficient`, `leadingCoefficient`,
`intervalSlope`, `intervalRoot`, `squareRootCorrection`, the codes and
`computedTableAt`, `Computable`, `Exact.extend`, `Exact.search`,
`Exact.finiteMaximum`, and `Counts.directValue` down to its selection layer.

It does not transcribe the formulas of the tables under `sixthCounts` and
`outerDirectCounts`. Instead it lists every definition they reach and the
imported operations they use. Its reason is that `exact_counts` defines $D$
as those functions, so their formulas are $D$ by definition. I accept this
as what the contract asks. The page asserts nothing about the table formulas
beyond their references, their parameters and their kind, and the report
checked those.

Its list of imported operations leaves out `Nat.Prime` (in `Row.Valid`),
`Odd` (in `complementBonus`) and the `Finset` formers of `outerRowList`. All
are arithmetic tests or finite-set formation, and the omission changes
nothing. Each target is stated in ordinary words. The claim is restated with
the five assertions of the Covers paragraph.

**Checklist.** Present and complete. It gives a verdict on each of the ten
Erdos items, with a reason for each that does not apply, on each of the seven
shared failure modes, and on each of the twelve named patterns. "Verifier
quotations are claims" is rightly left to the grader or integrator; see the
rulings. The two neighbouring disciplines do not apply, since there is no
statistic and no computational check. The contract asks for them only where
they apply.

**Weakest steps.** Present: three, each rederived. Step 1 proves the set of
construction densities nonempty and bounded by $\max(1/2,s)$, so `sSup` is
its least upper bound. It follows the result into $L_c$ and into the test in
$R_c$. Step 2 proves that the profile is unique, including at $n=0$, and
feeds row 3. Step 3 is brief, but it points to row 11 and the strongest
attack, where its checks are carried out.

**Strongest attack.** Present. It makes four attacks on $D$ and gives the
reason each failed. It also attacks the uniqueness of the profile and row 5.

**Premises.** Present: no consumed claim; the explicit assumption, with the
`Solution.lean` question assigned to the mechanical record; the external
declarations with their reading depth; the Mathlib and Lean core files with
theirs; and a list of names taken at their standard meaning. Two names on
that list carry a convention the targets touch. I checked
$\gcd(0,Q)=Q$ in `Init/Data/Nat/Gcd.lean` (`Nat.gcd_zero_left`). Division by
zero giving zero in ℚ and ℝ is the standard convention, and it matters only
at $n=0$ in row 3, where the page says the same.

**Findings on the table and the Covers paragraph.** Present. There is a
finding on each of the 14 rows, on each sentence of the Claim paragraph, on
the defining sentences of `exact_counts`, and on each of the five sentences
of the Covers paragraph, closing with a finding on overreach and omission.

**Verdict and limitations.** Present: refutation-failed, written in full,
with four limitations and the disclosed defect.

Every part of the contract is present and does what the contract asks.

## Independence and exposure ruling

**The reviewer.** The reviewer worked in a fresh context. It was given only
the assignment and operating instructions about where the material lies,
which carry no mathematics. It took no part in the subject, disclosed its
model and named no person, agent, session or tool harness. It qualifies as
independent.

**Exposure 1: the rule pages beyond the allowed sections.** The front
matter, opening paragraphs and headings of two rule pages were displayed.
They are general rules, and my search of the three pages finds no text about
Problem 361. Nothing in the report could only have come from them, and no
attack follows them. Immaterial.

**Exposure 2: listings.** The reviewer listed the top of the tree's `.lake`
folder and Mathlib's `Mathlib/Computability` folder. These are package and
file names with no content about the problem. Immaterial.

**Exposure 3: the module documentation of `Challenge.lean`.** It carries
author prose: a summary of the claim; a preprint and its agreement with the
reciprocal formula; a `formal-conjectures` statement; a statement-check
script; `Solution.lean`; and Comparator. It is part of the frozen subject
file, which travels byte for byte because the replay compares the targets
with it. The commissioner could not cut it, and it is not the commissioner's
advocacy.

By the content test: every finding in the report follows from the
definitions and the statements. The report uses none of the documentation's
assertions. It cites neither the preprint, the statement check nor the
comparison as evidence, and it marks them outside the review. The direction
of the strongest attack follows the assignment's own question, not the
documentation's summary of the claim. Immaterial.

**Exposure 4.** None: no search, no network and no message.

**Custody of the report.** The report says that the environment refused its
write and that the report was delivered as text. The file at its path was
therefore placed there by another hand. The file is complete and internally
consistent, and it keeps the reviewer's own account of the refused writes.
Nothing in it reads as added by anyone with excluded knowledge. I grade the
file as it stands on the examination date. No excluded content reached the
reviewer by this route, so no materiality ruling is needed. I record it as a
limit of the record.

**The grader's own exposures.**

- For the subject check, the six pages in full at the commit. On the problem
  page: the front matter with its status and claim fields; the Status,
  Source and Formalization paragraphs; Current assessment; Known Results,
  with other claimants' results and their standing; Research, the author's
  argument for $c\ge1$; and the link lists. On the claim page: the front
  matter with its status, claim, scope, author and publication fields, and
  the Source and Standing paragraphs. On the result pages: their
  descriptions, "Proof and scope", Read status and "Bears on".
- A search of the rule pages printed lines outside the allowed sections of
  `docs/anatomy.md`, from its Erdos-specific part. They state a general rule
  that the project credits its own results to Plasma AI, the name it uses
  for itself. They say nothing about Problem 361.
- A failed attempt to list the package folder printed an error showing that
  the folder is a symbolic link to a folder outside the extracted tree.
- Mathlib's `lean-toolchain`, one line, read to corroborate the version.
- The module documentation of `Challenge.lean`, as for the reviewer.

No other excluded material reached me. I read no other corpus page, no
history, no other record in the verification folder, no other module of the
external tree, and nothing from the network. None of these exposures is
used in my finding. My rulings on the rows, the Covers sentences and full or
partial rest on the subject files, `Challenge.lean`, and the Mathlib and
Lean sources. The page's scope field appears in this grade only where "The
subject" says what the cut left out.

## The grader's own finding

**Files read.** In the external tree, `Challenge.lean`, in full.

Mathlib, relative to its source root:

- `Mathlib/Data/Finset/Lattice/Fold.lean`: `Finset.sup`, a fold of `⊔` from
  `⊥`.
- `Mathlib/Order/Lattice.lean`: `LinearOrder.toLattice`, with `sup := max`;
  the distributive lattice of a linear order; and
  `instance : DistribLattice ℕ := inferInstance`.
- `Mathlib/Order/Nat.lean`: `Nat.instOrderBot`, by name.
- `Mathlib/Algebra/Order/Floor/Defs.lean`: `FloorSemiring` (`floor_of_neg`,
  `gc_floor`), `Nat.floor` and `Nat.le_floor_iff`.
- `Mathlib/Algebra/Order/Floor/Semiring.lean`: `Nat.floor_of_nonpos`.
- `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the `SupSet ℝ`
  instance (the least upper bound if the set is nonempty and bounded above,
  else `0`), `Real.sSup_def` and `Real.sSup_empty`.
- `Mathlib/Analysis/Real/Sqrt.lean`: `Real.sqrt x = NNReal.sqrt
  (Real.toNNReal x)`, and `Real.sqrt_eq_zero_of_nonpos`.
- `Mathlib/Data/Nat/Find.lean`: `Nat.find`, `Nat.find_spec` and
  `Nat.find_min'`.
- `Mathlib/Computability/Partrec.lean`: `Partrec` and `Computable`.
- `Mathlib/Computability/Primrec/Basic.lean`: `Primcodable.prod`.
- `Mathlib/Computability/Primrec/List.lean`: `Primcodable.list`.
- `Mathlib/Basic/ExistsUnique.lean`: `ExistsUnique`.
- `Mathlib/Order/Filter/Defs.lean`: `Filter.Tendsto`.
- `Mathlib/Order/Filter/AtTopBot/Defs.lean`: `Filter.atTop`.
- `Mathlib/Algebra/GCDMonoid/Finset.lean`: `Finset.lcm`.
- `Mathlib/Data/Nat/Prime/Defs.lean`: `Nat.Prime`, which is `Irreducible`.
- `Mathlib/Algebra/Ring/Parity.lean`: `Odd`.
- `Mathlib/Data/Nat/Init.lean`: `Nat.AtLeastTwo`, a `Prop` class, and its
  instance for `n + 1`.

Lean core, relative to its source root:

- `Init/Data/Nat/Gcd.lean`: `Nat.gcd` and `Nat.gcd_zero_left`.
- `Init/Data/Nat/Sqrt/Basic.lean`: `Nat.sqrt`.
- `Init/GetElem.lean`: the `GetElem` and `GetElem?` instances of `List`.
  Indexing is zero-based, and `none` is returned past the end.
- `Init/Prelude.lean`: `Option.getD`.
- `Init/Data/Option/Basic.lean`: `Option.getD_none` and `Option.getD_some`.
- `Init/Data/List/BasicAux.lean`: `List.getD`, whose body is
  `as[i]?.getD fallback`, the pattern of `computedTableAt`.

**The report's account of the definitions.** Each account I checked is
right. `maximumSize` and `maximumSizeReal` take the maximum of the
cardinalities of the subsets of $\{1,\dots,\lfloor cn\rfloor\}$ that avoid
$n$, with $0$ for an empty family. At a rational $c$ the two agree, since
each floor is the greatest natural number at most $cn$. `Avoids` includes
the empty subset, so the value at $n=0$ is $0$, as `exact_counts` says.
`leastNondivisor` is the least $d\ge2$ with $n=0$ or $d\nmid n$, which for
$n\ge1$ is the least positive non-divisor. The real `sSup` is the true
supremum here, by the report's bound. `Real.sqrt` is never given a negative
argument, since $\lfloor1/c\rfloor c\le1$. `Computable` is `Partrec` of the
total function under the standard encodings of products and lists. A code
$(a,b)$ decodes to $a/(b+1)$. Table entries are read from index $0$, and
past the end they read $(0,0)$, which decodes to $0$.

**Rows.** My own reading agrees with the report on each row.

1. `gcd_table_approximation`: for rational $c,\varepsilon>0$ there are
   $Q,N\ge1$ and $T:\mathbb N\to\mathbb Q$ with
   $|f_c(n)/n-T(\gcd(n,Q))|\le\varepsilon$ for $n\ge N$. That is item 1.
2. `real_gcd_table_approximation`: the same for real $c,\varepsilon$, with
   $T$ still rational. That is item 2.
3. `limiting_profile`: `∃!` is existence with uniqueness of a function. Its
   table clause holds for every $n$, and $\gcd(0,Q)=Q$. The tail clause has
   a natural $N$, with $0/0=0$. I rechecked the report's uniqueness
   argument: the difference of two profiles tends to zero and is within
   $\varepsilon$ of a function of $\gcd(n,\mathrm{lcm}(Q_1,Q_2))$, which is
   periodic on all of ℕ. That is item 3.
4. `computed_gcd_table_approximation`: one computable function from pairs of
   codes, giving $Q,N\ge1$ and a list of length $Q+1$ that works as in
   item 1 whenever both codes decode to positive values. That is item 4.
5. `computed_real_gcd_table_approximation`: the quantifier order is
   `∃ run, ∀ c x`, the bound $|c-r|\le\varepsilon/3$ is weak, and $c>0$ is
   required. The extra length clause is equivalent, by the report's
   truncate-and-pad argument, since only indices $1$ to $Q$ are read. That is
   item 5.
6. `reciprocal_leading_term`: the endpoint is
   $\lfloor(1/k)n\rfloor=\lfloor n/k\rfloor$, $\varepsilon$ is rational, the
   threshold is positive, and the coefficient is $1/(k\min(q,k+1))$. That is
   item 1 of `reciprocals`.
7. `strict_reciprocal_leading_term`: the endpoint is
   $\lfloor(n-1)/k\rfloor$, and $m<n/k$ exactly when
   $m\le\lfloor(n-1)/k\rfloor$ for $n\ge1$. That is item 2.
8. `leading_term`: $L_c$ has the page's three cases. $H_s$ is the supremum
   of the page's three sets, with the same index ranges and the same
   conditions on $p$, $e$ and $n$. The casts are at the leaves, so in
   `rampDensity` the denominator is the real $p-1\ge1$. That is item 1 of
   `asymptotics`.
9. `maximumSizeReal_no_limit`: no real $L$ is the limit along `atTop`. That
   is item 3.
10. `maximumSizeReal_eq_of_one_le`: for $c\ge1$ and $n\ge1$ the value is
    $\lfloor cn\rfloor-\lfloor(n+1)/2\rfloor$, with no truncation. That is
    item 2 of `exact_counts`.
11. `eventual_exact`: `directValue` agrees with the page's rule in all five
    cases. For $c<1/6$ it takes the first entry of `outerDirectCounts` at
    $c$. For $1/6\le c\le1/2$ it takes the first entry of `sixthCounts` at
    $c$. For $1/2<c\le5/6$ it takes the second entry of `sixthCounts` at
    $1-c$. For $5/6<c<1$ it takes the second entry of `outerDirectCounts` at
    $1-c$. For $c\ge1$ it takes the item 2 expression. In each case the
    argument is $s=\min(c,1-c)$. That is item 1.
12. `square_root_bound`: $|f_c(n)-(L_c(n)n+R_c(n))|\le C$ for $n\ge N$. Here
    $R_c$ is $\sqrt{2(1-kc)n}$ with $k=\lfloor1/c\rfloor$ exactly when
    $c<1/2$ and $L_c(n)=c-1/(k+1)$, and $0$ otherwise. That is item 2 of
    `asymptotics`.
13. `reciprocal_exact`: one threshold serves both endpoints. `davisValue`
    tests the page's three cases in the page's order. Its ℕ arithmetic
    agrees with the page for every $n\ge k(k+1)/2$, so the two existential
    statements are equivalent. That is item 3 of `reciprocals`.
14. `all_targets`: `search` is the page's recurrence, with the successor
    index shifted by one, and the equality is between functions on all of
    ℕ. That is item 3 of `exact_counts`.

**The Covers paragraph.** Each sentence is true of the targets. Sentence 1
is `eventual_exact`, with $c$ fixed before $N$. Sentence 2 holds because no
target gives a value for the threshold of the exact formula; the computable
thresholds of rows 4 and 5 bound approximations only. Sentence 3 follows
from row 10, since $|\lfloor cn\rfloor/n-c|\le1/n$ and
$|\lceil n/2\rceil/n-1/2|\le1/(2n)$. Sentence 4 follows from row 9 together
with sentence 3. Sentence 5 is rows 7 and 13.

**Full or partial.** On the Formulation's reading, the targets together
answer both questions of the Statement. The first asks for the size for
large $n$ at a fixed $c>0$. `eventual_exact` gives it, for every fixed $c>0$
and all $n\ge N(c)$, as the arithmetic function $D$, and `all_targets`
gives it for every $n$ by the recurrence. The second asks whether
$f_c(n)/n$ fails to converge. `maximumSizeReal_no_limit` and
`maximumSizeReal_eq_of_one_le` show that it fails exactly for $0<c<1$. On
what the targets state, the claim therefore reaches the whole Statement on
that reading, as a full claim.

Whether $D$, defined by reference to the tables of the held file and with
no threshold supplied, is an acceptable form of answer is not a question of
statement fidelity, and this grade does not decide it. The Covers paragraph
discloses the missing threshold.

**Attacks that the report says failed, rechecked.**

- (a) Within the `Reciprocal` and `Counts` namespaces, a search for
  `maximumSize`, `strictMaximumSize`, `finiteMaximum`, `search`, `Exact.`,
  `sSup`, `leadingCoefficient`, `constructionCoefficient`, `choose`,
  `Avoids`, `powerset`, `find`, `sInf` and `iSup` finds only one hit:
  `squareRootCorrection`'s use of `leadingCoefficient`.
  `squareRootCorrection` is declared after `directValue` and is not reached
  by it. `Exact` is declared after `Counts`.
- (b) The selection is as in row 11.
- (c) `Nat.floor` is applied only to nonnegative arguments. For
  $0<s\le1/2$ and $n\ge1$, $(1-s)n<n$ gives $\lfloor(1-s)n\rfloor\le n-1$, so
  the reflected parameter is computed in ℕ without truncation.
- (d) The bound of weakest step 1 holds, and so does the square-root
  argument.
- The uniqueness argument and the list-length argument hold, as rechecked
  under the rows.

**Attacks of my own, which the report did not make.**

1. *The reflected-parameter sentence of `exact_counts`.* The sentence is
   "The reflected counts use $n-\lfloor(1-s)n\rfloor-1=\lceil sn\rceil-1$ for
   $n>0$". Several second entries take $\lfloor(1-s)n\rfloor$ itself, not
   that parameter: the `finalRampCount` terms in `thirdSideCounts`,
   `tenSideRealHigh`, `eighthCounts`, `finalSwitchCounts` and
   `fifthsBridgeCounts`. Others take neither, such as $n/4+1$,
   $3n/10+1$ and $n/6+1$. I tried to show the sentence false. It is not.
   For $n\ge1$ and $0<s\le1/2$, $\lfloor(1-s)n\rfloor=n-1-N$, where
   $N=n-\lfloor(1-s)n\rfloor-1$ is computed in ℕ without truncation, so every
   reflected count is a function of $N$ and $n$. The sentence fixes the
   reflected parameter and its value $\lceil sn\rceil-1$, and both are right.
   $D$ is in any case defined by the file. The attack failed, and no change
   is needed.
2. *Instances.* `Counts` opens the classical scope and declares a local
   `Nat.AtLeastTwo 2` instance, and the three maxima raise
   `DistribLattice.toLattice` locally. I tried to show that any of these
   changes a value. `Nat.AtLeastTwo` is a `Prop` class. A `Decidable`
   instance cannot change the value of an `if`. The lattice on ℕ reached by
   any of these routes has `⊔ = max` and `⊥ = 0`. The attack failed.
3. *The pair as a function of $(s,n)$.* The page says that $D$ for $0<c<1$
   is read from functions of $(s,n)$. I checked that `directValue` never
   passes $c$ where the page has $s$. It passes $c$ only when $c\le1/2$,
   where $c=s$, and $1-c$ only when $c>1/2$, where $1-c=s$. At $c=1/2$ both
   coincide. The attack failed.

My own finding agrees with the report: every target states its part of the
claim, and every sentence of the Claim and Covers paragraphs is true of the
targets.

## Rulings on the report's findings and limits

**Findings.**

- Rows 1 to 14, each "faithful": upheld, each for the reason given under
  "The grader's own finding".
- The six findings on the Claim paragraph: upheld.
- The finding that the defining sentences of `exact_counts` hold: upheld.
  The identity for the reflected parameter is right, and own attack 1 adds
  that the sentence survives the entries that take the floor itself.
- Covers sentences 1 to 5, each "true": upheld. The report's added remark
  under sentence 5, that for $k\ge2$ the strict maximum divided by $n$ has
  no limit, is correct ($1/(2k)$ along odd $n$, and $1/(k(k+1))$ along
  multiples of $\mathrm{lcm}(1,\dots,k)$), but nothing rests on it.
- "The Covers paragraph claims no more of the Statement than the targets
  settle" and omits no needed limitation: upheld. The determination that the
  claim is full on the Formulation's reading is added by this grade.
- The checklist verdicts: upheld, each. On "Verifier quotations are claims",
  the report rightly leaves the check to the grader or integrator. The
  grading task bars me from using the pages' standing text in my finding,
  so this grade makes no finding on it. The check passes to the integrator
  who applies this grade to the claim page.
- Weakest steps 1 to 3: upheld, with the slip noted under "Disagreements
  with the report".
- The strongest attack and its four routes, and the further attacks on row 3
  and row 5: each failed, as the report says. Upheld.
- Premises: upheld.
- The verdict refutation-failed, with no replacement sentence needed:
  upheld.

**Limitations.**

- *Statement review only; the truth of the targets, the soundness of the
  proofs and whether `Solution.lean` proves these types are not assessed.*
  Sound and rightly scoped. These are the mechanical record's matters.
- *Row 11 checks the selection rule and the page's descriptive sentences,
  not the table formulas.* Sound. The page defines $D$ by the file and makes
  no separate assertion about the formulas.
- *No computation retained, because the writes were refused.* Sound. The
  verdict needs no computation, and a noncomputational review owes no
  artificial code.
- *The Mathlib revision is taken from the operating instructions.* Sound.
  This is defect D2, and it is resolved there.
- *The disclosed assignment defect.* This is D1, resolved above.

What follows for the claim and the page: no sentence of the claim, of the
Covers paragraph or of the result pages' Statements is wrong, imprecise or
unsupported. No page needs a change.

## Disagreements with the report

1. Weakest step 1 says the band terms for $j\ge2$ vanish because
   $c<1/k\le2/(k+1)$. The hypothesis should be $c\le1/k$: $c=1/k$ occurs, for
   instance $c=1/3$. The conclusion is unaffected, since
   $1/k\le2/(k+1)$ for $k\ge1$.
2. The report's list of the imported operations that $D$ uses omits
   `Nat.Prime`, `Odd` and the `Finset` formers of `outerRowList`. This is
   immaterial: all are arithmetic tests or finite-set formation.
3. The report does not say whether the claim is full or partial. This grade
   says so; see D3.
4. For the lookup in `computedTableAt`, the report cites `List.getD`. The
   file writes `table[g]?.getD (0, 0)`, which is `List.getD`'s body. The
   instance that fixes zero-based indexing is `List`'s `GetElem?` instance in
   `Init/GetElem.lean`, which the report does not cite. Its account is right.

I disagree with no finding, verdict or limitation of the report.

## Grade

**Pass.** The report meets the whole contract, the reviewer is independent,
each disclosed exposure is immaterial, and each assignment defect is
resolved without leaving the verdict unsupported.

**Verdict accepted: refutation-failed.** In the meaning of the assignment's
section 4.6, every target states its part of the claim faithfully, and the
Covers paragraph survives attack.

No page needs a change.

## Accepted judgment

This grade accepts that the 14 target statements in `Challenge.lean` of the
external source say what the claim says. They state the same objects,
quantifiers, hypotheses, conventions, constants, exceptional cases and
conclusions as the Claim and Covers paragraphs and the Statements of the
four result pages:

- an eventually exact arithmetic count at every fixed real $c>0$, with no
  threshold supplied;
- the exact value $\lfloor cn\rfloor-\lceil n/2\rceil$ for $c\ge1$ and every
  positive $n$;
- a finite recurrence that gives the maximum at every target;
- no limit of $f_c(n)/n$ for $0<c<1$;
- the leading coefficient, and a bounded error after the square-root
  correction at fixed $c$;
- rational gcd-table approximations, a unique limiting profile, and
  computable tables from rational codes;
- at $c=1/k$, the leading term and the exact count at both the inclusive
  and the strict endpoint.

On the Formulation's reading, the targets together answer both questions of
the Statement, so the claim's reach is that of a full claim.

It concerns what the Lean targets state. It does not cover:

- whether the targets are true or their proofs correct;
- whether `Solution.lean` proves exactly these types, with every definition
  they reach identical in both modules. That is a mechanical record's
  subject, and acceptance of the formalization also needs the replay receipt
  to show it;
- whether the result is new, or whose it is;
- any written proof, paper or blueprint, or the prose of the module
  documentation;
- whether the form of $D$ is an acceptable answer beyond what the targets
  state;
- the standing text of the pages, including any verifier quotation, which
  the integrator checks.

It asserts no numerical tier.
