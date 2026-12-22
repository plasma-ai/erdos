---
name: integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 361 asymptotic formula"
desc: |
  The grade passes the review and accepts refutation-failed. It replaces one
  sentence of the claim page's Covers and says that the verdict holds once that is
  done.
created: 2026-12-22T04:47:48Z
updated: 2026-12-22T04:47:48Z
---

# Grade: statement-fidelity review of the Problem 361 asymptotic formula

***

## Subject and independence

**Grader.** An independent grader in a fresh context, commissioned for this
grading alone and given only its task. The grader did not write the report, the
assignment, the pages the report reviews or the Lean development, and did not
prepare the subject the reviewer read. The grader is an AI model (Fable 5.2),
the same model the reviewer discloses, run in a separate context. It used no
network, sent and received no message and started no other agent. The reviewer
is known to the grader only through the report: a fresh-context reviewer given
only the assignment.

**Examination date.** 2026-12-22 (UTC).

**What was graded.** The report, its two support programs and the assignment it
answers:

- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/review.md`
- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/util/evaluate_definitions.py`
- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/util/compare_statement_text.py`
- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/assignment.md`

**Reviewed subject.** Frozen at 2026-12-22T03:38:29Z, the text of these two
paths:

- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/Challenge.lean`

Below, a path that starts with `evidence/` is relative to the card folder
`library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/`.

**External source.** The public repository `dyzz/erdos-361` at commit
`a27274845ab5c3d995cc07c37b3219f3b29c5247`, on Lean `v4.36.0` and Mathlib
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag `v4.36.0`). The grader read an
extracted source copy of that tree. The tree was not built and no Lean was run.

**What the grader read.**

- The grading task, the report, its two programs, the assignment and the two
  subject files, each in full.
- `docs/verification.md` in full, `docs/anatomy.md` sections "Tiers" and
  "Problems and claims", and `docs/lean_authoring.md` sections "Statement
  fidelity and data discipline" and "Statement fidelity and validation", all as
  they stood at the freeze.
- The three pages that `mathematical_subject.md` names in its headings, as they
  stood at the freeze, in full, for the subject check only.
- In the external tree: `Challenge.lean`, `CoreJia/Erdos361/Main.lean`,
  `E361/Erdos361/Model/Final/Statement.lean` and
  `E361/Erdos361/W0/Contract.lean`, in full. No other file of the tree.
- In the Mathlib and Lean core sources: the declarations listed under "The
  grader's own finding", as definitions or statements. No proof was read. The
  grader's program also read every Lean file of Mathlib and of Lean core as
  text, for declaration names and scoped notations only.

**Grader's program.** One program, kept beside the report's two:
`evidence/verify/statement_fidelity/util/grader_scope_capture.py`. Its command
and output are under "The grader's own finding".

## The assignment

The assignment was checked against the seven items and the exclusions of
`docs/verification.md` "Independence and the assignment".

1. **Refutation charge.** Present, in section 1. It names six ways to break the
   claim, among them that the Covers paragraph says more than the targets
   settle "or less than it should say to be accurate". It says that agreement
   is not the goal.
2. **Claim, convention, consumed rows.** Present, in section 2. The claim is the
   supplied text. A table says which target carries which part. The assignment
   adds no convention. It states one explicit assumption. It lists no consumed
   ledger row and says the list was derived from the frozen bytes. The grader
   read the frozen bytes and found no native claim named in them.
3. **Exact subject.** Present, in section 3. It gives the two paths and the
   freeze time, says that a preparer built the extraction, gives the read set
   and the exclusions, and has the reviewer read the extraction and never the
   pages. The assignment names the corpus revision by its time only, as tracked
   text must. It does not carry the revision's id. The grader's task supplied
   the id, and the reviewer's operating instructions, which the grader did not
   see, are where the reviewer would have had it.
4. **Complete checklist and contract.** Present, in sections 4.1 to 4.6. The
   grader compared them with the rule pages line by line, in a scratch
   comparison.
   - 4.1 is the whole section "Report contract — void if any part is missing"
     (64 lines), unchanged.
   - 4.2 is the whole section "Audit checklist — the canonical failure modes"
     (94 lines), unchanged.
   - 4.3 is the whole subsection "Whole-claim report" (28 lines), unchanged.
   - 4.4 is the whole Erdos-specific subsection "Audit checklist" (32 lines),
     unchanged.
   - 4.5 is the first paragraph of "Statement fidelity and validation" (9
     lines), unchanged, and the assignment says that it copies that paragraph.
   - 4.6 copies the sixth and the ninth paragraph of "Grading and claim
     standing" and the third paragraph of "Durable reports and current
     standing", each whole and unchanged. Its last paragraph is the
     assignment's own and says what the three verdicts mean here.

   Nothing is shortened and nothing is paraphrased.
5. **Durable home.** Present, in section 5.
6. **Dependency standing.** Present, in section 6: no corpus claim is consumed.
7. **Batch and second cycle.** Present, in section 7: neither applies.

**Exclusions.** The assignment supplies no plan, memory, motivating narrative,
reason why the claim should be true, or sibling verdict.

**Neutrality.** The descriptions of the subject are neutral. The opening
question lists places to look (the range of $j$, the index shift, the
endpoints, the order of the quantifiers). It names places and no outcome.

**Statements of fact.** The grader checked these and found them true: that
`mathematical_subject.md` is the pages' text unchanged; that the subject's
`Challenge.lean` is the tree's file; that the claim names no native corpus
claim; that sections 4.1 to 4.5 are copies without change; and that the rule
pages' other sections hold no text about this subject (no line of the three
pages holds the problem number, the first claimant's name or the words "subset
sum"). Two statements are imprecise, and both are resolved under "Assignment
defects": the table's wording for `exists_nondivisor`, and the phrase "Claim
paragraph" for a section that has two paragraphs. Three statements the grader
could not check and takes as given: that the extracted tree is the external
repository's tree at the named commit, that the tree pins the named Lean and
Mathlib revisions, and that the corpus holds no earlier review of these
targets.

## The subject

**The text is the pages' text.** Each section of `mathematical_subject.md` is
headed by the path of its page. Every paragraph in it is a run of whole lines of
that page as it stood at the freeze, with nothing changed:

- `wiki/problems/integer_sequences/E0361/_index.md`: lines 25 to 27 (Statement)
  and 29 to 36 (Formulation).
- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional.md`:
  lines 15 to 49, the whole Statement section.
- `wiki/problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al.md`:
  lines 42 to 52 (the first paragraph of Claim) and 75 to 80 (the first
  paragraph of Covers).

**`Challenge.lean`.** The subject's file is byte for byte the tree's
`Challenge.lean` (4294 bytes each).

**What was left out.**

- Problem page: the front matter with its status fields; the title and
  navigation lines; the Status, Source and Formalization paragraphs; the
  sections "Current assessment", "Known Results" and "Research"; and the
  generated list of library links.
- Result page: the front matter with its title and description; the sections
  "Relation to the preprint", "Proof pointer" with its read status, and "Bears
  on".
- Claim page: the front matter with its status, claim, scope, dates and links;
  the second paragraph of Claim, on the preprint; the Submission note; the
  second paragraph of Covers, on what else the preprint claims; and the
  Dating, Standing and Depends on paragraphs.

**Did the review lack something it needed?** No. The status fields, the Status
and Standing paragraphs, the "Current assessment", the read status and the
Submission note are standing and acceptance text, which the cut must leave out.
"Known Results" and "Research" describe other claimants' results. The "Proof
pointer" sketches why the theorem holds. The rest relates the theorem to a
preprint that the review could not read. Two left-out sentences speak of the
Lean theorem itself: the result page says that the preprint's lower bound "is
not part of this theorem", and the claim page says of four further things the
preprint claims that "The Lean theorem states none of these". The review did not
have them and its verdict does not cover them. The commissioned question, which
is confined to the supplied sentences, did not need them. The grader records its
own reading of both under "The grader's own finding".

**Did the reviewer have something it should not have had?** No. No standing,
status, acceptance or review sentence was kept. Two things are noted. The Claim
paragraph opens with the claimants' names and the words "prove in Lean", which
the assignment puts outside the review. `Challenge.lean` carries its authors'
comments on their own definitions, for instance that a default value "is
immaterial"; the file is the subject, so they could not be cut, and the report
rederives each point they touch.

## Assignment defects

**D1, disclosed by the report.** The assignment's table calls
`exists_nondivisor` "the existence of the least positive integer not dividing
$n$". The theorem states that some positive integer does not divide $n$. This
is a defect of wording in the assignment. The reviewer's handling is sound: the
finding on that row says what the theorem states and that `Nat.find` then takes
the least. It leaves the verdict supported.

**D2, disclosed by the report.** The read set leaves out the module
`Erdos361.W0.Foundations`, which `Statement.lean` imports and whose namespace it
opens, and the modules between `Main.lean` and `Statement.lean`. So the review
could show that the development's statement files hold the same text as
`Challenge.lean`, and could not show that the text elaborates to the same terms
there. This is a limit of the read set. The reviewer's handling is sound: it
states the limit and rests its verdict on `Challenge.lean`, which imports
Mathlib alone. The verdict stays supported, because the question the rules put
to a statement review is what `Challenge.lean` states. That the proved theorem
has the type `Challenge.lean` writes, with every definition the statement
reaches identical in both, is what `docs/verification.md` "A separate Lean
formalization" asks the mechanical replay to show. The grader did not read the
left-out modules. They are outside its own read set, and resolving this point
does not need them.

**D3, not disclosed, and not visible to the reviewer.** The cut is narrower
than the pages' mathematical text. It leaves out the paragraphs on the
preprint, and with them the two sentences about the Lean theorem quoted under
"The subject". The assignment says in general terms that the text on the
preprint is not supplied. The reviewer could not see what that text held, and
its fourth limitation says that the review covers the supplied text only. This
narrows the verdict and does not leave it unsupported.

**D4, not disclosed.** The assignment speaks of "the claim page's Claim
paragraph". The Claim section has two paragraphs, and the subject holds the
first. The second is part of the text on the preprint, which the assignment
says is not supplied. This is a wording point with no effect on the verdict.

No other defect was found. The reviewer found no omitted ledger row, and the
grader found none.

## Contract, part by part

- **Subject block.** Present. It gives the reviewer's role and independence
  facts, the two frozen paths and the freeze time, the claim's scope with the
  table's mapping, the external source as the assignment names it, the
  examination date, and where the reasoning and the code are. It does what the
  contract asks.
- **Independence section.** Present. It lists the allowed material and the
  material actually read, says that the frozen subject stayed unchanged, and
  records exposures. It records facts and no transcript.
- **Restatement.** Present, in three parts: every declaration of
  `Challenge.lean` unfolded to names of Mathlib or of Lean core; both targets in
  ordinary words with every quantifier; and a comparison with the claim, object
  by object, followed by the list of default values. The assignment's extra
  demand, unfolding before comparing, is met.
- **Checklist.** Present and complete. All ten items of the Erdos audit
  checklist have a verdict. All seven shared failure modes and all twelve named
  patterns have a verdict, each with a reason where it does not apply. The two
  neighboring disciplines are addressed. No item is passed over in silence.
- **Weakest steps.** Present. Three are rederived: the interval score, the
  prime score with the least nondivisor, and the extremal function with the
  limit. A closing paragraph says how they compose.
- **Strongest attack.** Present. Five attacks are given, each with its outcome
  and the reason for it. Four failed. The first succeeded in part, and its
  witness is exact: the third branch of `finalMainTerm`.
- **Premises.** Present. No corpus claim is consumed and the ledger was not
  read, as the assignment directs. The explicit assumption is recorded. The
  premise taken from the mechanical record is named as unread. The files and
  declarations relied on are listed with their reading depth.
- **Findings on the table and the sentences.** Present. Row 1 has a finding on
  each of the nine sentences of the Statement section. Row 2 has a finding on
  each sentence of the Claim paragraph, with the three sentences that define
  $q$ and the two scores referred to Row 1. Row 3 has a finding on each of the
  five sentences of the Covers paragraph. Row 4 has a finding on
  `exists_nondivisor`.
- **Verdict and limitations.** Present. One verdict, written in full, and seven
  limitations. The report grades nothing.
- **Support files.** Present, with exact commands and printed output. The
  grader ran both commands. Each printed, line for line, the output the report
  shows, and exited with status 0.
- **Form.** The report names the reviewer by role and model only, names no
  corpus commit and no file hash, and carries no machine path.

`docs/lean_authoring.md` asks a fidelity report to account for "the exact
source specialization". The report has no sentence on it. There is none to
account for: the target is compared with the page's statement at full
generality, every real $c>0$.

The check that a card sentence quotes a verifier's ruling correctly is the
grader's. At the freeze the two pages characterize no ruling of this review.
The check falls due when a page first cites this review or this grade.

## Independence and exposure ruling

**The reviewer's independence.** The record shows a reviewer in a fresh
context, given only the assignment, with no network, no message and no other
agent. The grader cannot see that context and rules on the record. Nothing in
the report contradicts it: every finding traces to the frozen subject, the four
tree files, the listed Mathlib and core declarations, or the reviewer's own
computation, which the report shows in full. The reviewer qualifies as
independent.

Each ruling below applies the content test: whether anything in the report
could only have come from the exposed material, and whether the direction of an
attack or the strength of the charge followed it.

- **User-level instruction file** (rules for heavy local jobs, version-control
  accounts and commit identity). It holds no mathematics and nothing about the
  subject. Immaterial.
- **Organization-level instruction file for coding agents** (general rules on
  workflow, consistency, scope, communication and testing). Nothing about the
  subject. Immaterial.
- **The corpus repository's root instruction file for coding agents** (the
  repository's layout, commands, binding conventions and repository rules). It
  says nothing about Problem 361, this claim, its source or the Lean
  development. The report follows its general rules, such as naming a subject
  by path and date. Immaterial.
- **The operating instructions.** The grader did not see them. The report says
  that they gave file locations, working rules and the report's first line.
  Nothing in the report needs any other source. Immaterial on the record.
- **The two folder listings.** The reviewer listed the file names of the
  frozen-subject folder and of the card's `evidence/` folder and saw the name
  of an index page, which it did not open. A file name carries no mathematics
  and no standing. Immaterial.
- **Comments in the Lean files.** The report discloses that the tree files'
  comments mention a paper, a progress file and upstream definitions, and that
  none was followed. The files are in the read set. One comment says that the
  index of `gamma` is shifted by one, which the assignment's opening question
  also names. The report proves the shift by a bijection and tests it against
  the unshifted index. Immaterial.

No attack in the report follows exposed material, and none is weakened by it.

**The grader's own context.** The tool the grader ran in placed three general
instruction files in its context, of the same three kinds.

- A user-level instruction file. It holds rules for heavy local jobs and for
  version-control accounts and commit identity. Nothing in it bears on this
  subject. Immaterial.
- An organization-level instruction file for coding agents. It holds general
  rules on workflow, consistency, scope, plain writing, pushing back and
  testing. Nothing in it bears on this subject. Immaterial.
- The corpus repository's root instruction file for coding agents. It describes
  the repository, its commands, its binding conventions and its
  repository-specific rules. It names another problem in an example command and
  says nothing about Problem 361, this claim or the Lean development. This
  record follows its rule on paths and dates. Immaterial.

The tool's own system text and tool list hold nothing about the subject.

**The grader's exposures.**

- For the subject check the grader read the three pages in full, and with them
  their standing text: the problem page's status fields, Status paragraph,
  "Current assessment", "Known Results" and "Research"; the result page's
  preprint relation, proof pointer and read status; and the claim page's front
  matter, Submission note, second paragraphs, Dating, Standing and Depends on.
  The problem page's text includes other claimants' values of the limit points
  at $c=\frac12$ and a formula for $c\ge1$. None of this is used in the
  grader's finding. Each value the grader states below is derived below from
  `Challenge.lean`.
- The grader listed the file names of the report's folder and of its `util/`
  folder. They showed the report and its two programs.
- The grading task named the freeze revision and the file locations. It held
  no mathematics and no view on the subject.

## The grader's own finding

### The targets

The grader read `Challenge.lean` and unfolded each declaration.

- `AvoidsSubsetSum n A` quantifies every $B$ in `A.powerset`, the empty set and
  the one-element sets included, and asks $n\ne\sum_{a\in B}a$ in the naturals.
- `maxSubsetSumAvoidingCard N n` is `Finset.sup` of `Finset.card` over the
  subsets of `Finset.Icc 1 N` that avoid $n$. `Finset.sup` folds the join from
  the bottom, which is $0$ in the naturals. For $n\ge1$ the empty set avoids
  $n$, so the value is the maximum.
- `subsetSumAvoidanceNumber c n` takes $N=$ `⌊c * n⌋₊`. `Nat.floor` on the
  reals satisfies $m\le\lfloor a\rfloor_+\iff m\le a$ for $a\ge0$, so it is the
  usual floor of $cn$ when $c>0$.
- `fNorm c n` divides the cast of that number by the cast of $n$, in the reals.
- `snd n` is `Nat.find` on the predicate $0<q\wedge\neg(q\mid n)$ for $n>0$:
  the least positive integer that does not divide $n$. The notation `¬q ∣ n`
  is the negation of $q\mid n$: `¬` takes an argument at precedence 40 and `∣`
  is an infix at 50.
- `stair p d` is $\frac1p\sum_{j=0}^{p-2}\max(0,\,d-\frac j{p-1})$ for $p\ge2$.
  The subtraction $p-1$ is taken in the naturals, which is exact for $p\ge1$,
  and then cast.
- `primeValues n d` holds $0$ and every `stair p d` with `Nat.Prime p` and
  $p\nmid n$. `primeEnvelope` is its `sSup`. On the reals `sSup` is the least
  upper bound of a nonempty set that is bounded above, and $0$ otherwise. For
  $n\ge1$ and $d\ge0$ the set is nonempty and lies in $[0,d]$.
- `gamma k` is $\bigcup_{j\ge0}\bigl(\frac{j+1}{k+2},\frac{j+1}{k+1}\bigr)$,
  which with $K=k+1\ge1$ and $J=j+1\ge1$ is
  $\bigcup_{J\ge1}\bigl(\frac J{K+1},\frac JK\bigr)$. `intervalMass` is the
  Lebesgue measure of its part in $[0,d]$, at most $d$ and so finite, sent to
  a real. `envelope d` is the `sSup` over all natural $k$.
- `mPrime n d` is the largest of $d/$`snd n`, `primeEnvelope n d` and
  `envelope d`.
- `finalMainTerm c n` is `mPrime n c` for $c\le\frac12$, is
  $c-\frac12+$ `mPrime n (1 - c)` for $\frac12<c<1$, and is $c-\frac12$ for
  $c\ge1$. The numerals are real, since they are compared with and subtracted
  from the real $c$.
- `Erdos361Asymptotic` says: for every real $c$ with $0<c$, the sequence
  `fNorm c n - finalMainTerm c n` tends to $0$ along `atTop`. By
  `Metric.tendsto_atTop` this is the usual statement with $\varepsilon$ and
  $N_0$, where $N_0$ may depend on $c$.
- `exists_nondivisor` says: every natural $n>0$ has a natural $q>0$ with
  $q\nmid n$.

The report's account of each definition it cites was checked against the
source and is accurate. The files it cites exist at the paths it gives.

### Row by row

- **Row 1, the Statement section.** Each sentence is true of
  `erdos361_unconditional` for $n\ge1$ and $c>0$: the extremal function, the
  limit for every fixed real $c>0$, $M_n(d)$, $q(n)$, $P_p(d)$ over the primes
  not dividing $n$, $S(d)$ over the integers $k\ge1$, the three cases with
  $c=\frac12$ in the first and $c=1$ in the third, the limit taken for each $c$
  separately, and the absence of a rate, of uniformity in $c$ and of an exact
  value.
- **Row 2, the Claim paragraph.** Each sentence is true of the same target.
  For $\frac12<c<1$ the argument $1-c$ lies in $(0,\frac12)$, so the claim
  page's $\Gamma_n(1-c)$ is the result page's $M_n(1-c)$. The words "prove in
  Lean" and the claimants' names were not examined.
- **Row 3, the Covers paragraph.** The five sentences are ruled on in the next
  section.
- **Row 4.** `exists_nondivisor` states the existence that the least
  nondivisor needs. It does not state that $q$ is least, and the claim does not
  need it to.

### The attacks the report says failed

- **Default values.** The grader listed every total operation in the
  definitions: the divisions in `fNorm` and `mPrime`, the two divisions in
  `stair`, the natural subtraction, the two `sSup`, `toReal`, `Nat.floor` and
  `Finset.sup`. None takes its default for $n\ge1$, $c>0$ and a prime $p$. The
  divisions, the subtraction and `Finset.sup` do so only at $n=0$ or at
  $p\le1$, where the sum in `stair` is empty. The two `sSup`, `toReal` and
  `Nat.floor` do not do so at all for $d\ge0$ and $c>0$. The report's list is
  complete.
- **The added declaration.** `finalMainTerm._proof_1` has the type
  `Nat.AtLeastTwo (1 + 1)`. `Nat.AtLeastTwo` is a class in `Prop`, and
  `instOfNatAtLeastTwo` sets the numeral to the cast of the natural whatever
  the evidence is. So the added lines cannot change a value.
- **Numerals and casts.** The module documentation of `Lean/Elab/Extra.lean`
  says that coercions are inserted at the leaves, as the report states.
- **The object.** The target reaches `AvoidsSubsetSum`. The variant with
  repeated summands in `Statement.lean` is a separate definition that no
  declaration of the target reaches.
- **The main term at $c\ge1$ and at $c=\frac12$.** For $c\ge1$ both conditions
  of `finalMainTerm` fail and the term is $c-\frac12$. At $d=\frac12$ the
  grader rederived the report's values. $P_2(\frac12)=\frac14$. For an odd
  prime $p$ the positive terms are $j<\frac{p-1}2$ and
  $P_p(\frac12)=\frac{p+1}{8p}\le\frac16$. At index $K$ the interval score is
  $\frac{L(L+1)}{2K(K+1)}$ with $L=\lfloor K/2\rfloor$, which is $\frac16$ at
  $K=2$ and at most $\frac3{20}$ from $K=4$ on. So $\Gamma_n(\frac12)$ is
  $\frac14$ for odd $n$ and $\frac16$ for even $n$. The grader also rederived
  by hand the four values $\frac18,\frac1{12},\frac1{16},\frac1{20}$ that the
  program prints at $c=\frac14$.

### The report's programs

`evaluate_definitions.py` mirrors the Lean definitions with Lean's conventions
written out and compares them with closed forms and with a separate search. The
grader checked the two closed forms and both tail bounds by hand. The program
shows what the report says: on its grids the reviewer's reading of the Lean
text and the claim's formulas agree, and each named wrong reading is detected.
It is no evidence for the limit, as the report says.

`compare_statement_text.py` compares tokens after removing comments. The grader
also compared the eighteen shared declarations by eye and found them the same
text. It shows identity of text and nothing about elaboration, as its own
header says. It needs the external tree, which the corpus does not hold.

### Attacks of the grader's own

**Scope capture.** No Lean was run, so the reading above assumes that each name
in `Challenge.lean` reaches the constant a reader expects. The file opens
`MeasureTheory`, `Filter`, `Set` and `Erdos361.W0Contract`. Lean resolves a
name that the current namespace does not declare against the root and every
opened namespace together, and an `open` also switches on a namespace's scoped
notations and instances. A declaration such as `Set.max` would compete with
`max` in `stair` and `mPrime`. The report compares the `open` lines of the two
files and does not make this attack. The grader's program scans the Mathlib and
Lean core sources for it. It finds exactly one candidate for each of the six
names the targets use without their namespace (`volume`, `sSup`, `max`,
`Tendsto`, `atTop`, `envelope`), no declaration of a qualified name beneath an
opened namespace, no scoped notation of the opened namespaces that starts with
a token of the target's terms other than `𝓝`, and no scoped instance. The one
near miss, `Filter.sInf`, is protected, and the sources declare no
`Filter.sSup`. The `∑` notation expands to `Finset.sum` and `⌊ ⌋₊` to
`Nat.floor` by names fixed where the notations are declared. The attack fails.
Its limits: the scan finds a scoped notation or instance only when its
declaration starts on one line; it reads names that source text declares, not
names that only a macro generates, apart from order duals; and it reads Mathlib
and Lean core, not Mathlib's other dependencies.

**The reading of "subset".** The problem's "a sum of a subset of $A$" could be
read to exclude one-element subsets. Lean includes them, so no avoiding set
contains $n$. The two readings give maxima that differ by at most one: removing
$n$ from a set that avoids $n$ in the narrower sense gives a set that avoids it
in Lean's sense. A difference of one does not move $f_c(n)/n$ in the limit. The
attack fails.

**The scope from the other side.** The target gives the size to leading order
with an error $o(n)$ and no exact value, and it states neither convergence nor
divergence of $f_c(n)/n$ for $0<c<1$. So it does not answer the Statement in
full on the Formulation's reading. It is about the Statement's own maximum, so
it is not an answer to a variant. "Partial" stands.

**The two left-out sentences.** Read against the target, both are true: the
target asserts a limit and nothing at any fixed $n$, so it states no bound
$f_c(n)\ge n\Gamma_n(c)-2$, no period of $\Gamma_n(c)$, no limit points and no
limiting distribution. This is the grader's reading alone. The review did not
examine these sentences.

### The grader's program

`evidence/verify/statement_fidelity/util/grader_scope_capture.py` reads Lean
source as text and runs nothing from it. With `--self-test` it plants three
clashes in memory and requires each to be reported. `<mathlib>` is the root of
the Mathlib source at the pinned revision, the folder that holds `Mathlib`, and
`<lean>` is the folder `src/lean` of the Lean `v4.36.0` toolchain. Neither is
held in the corpus. The command is written from the repository root. It ran
with Python 3.9.6 on 2026-12-22 (UTC) in about six seconds.

```sh
python3 -I library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/util/grader_scope_capture.py --self-test library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/Challenge.lean <mathlib> <lean>
```

It exited with status 0 and printed:

```text
scanned 11128 files, 3071537 lines
1. candidates for each name the target uses without its namespace:
   ONLY      volume    reaches MeasureTheory.volume
             MeasureTheory.volume  <-  Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean:369  export of MeasureSpace
   ONLY      sSup      reaches sSup
             sSup  <-  Mathlib/Order/Bounds/Defs.lean:79  export of SupSet
             dual Filter.sInf  <-  Mathlib/Order/Filter/Defs.lean:199  def (protected: no candidate)
   ONLY      max       reaches max
             max  <-  Init/Prelude.lean:1434  export of Max
             dual min under an opened namespace: none
   ONLY      Tendsto   reaches Filter.Tendsto
             Filter.Tendsto  <-  Mathlib/Order/Filter/Defs.lean:415  def
   ONLY      atTop     reaches Filter.atTop
             Filter.atTop  <-  Mathlib/Order/Filter/AtTopBot/Defs.lean:40  def
             dual atBot under an opened namespace: none
   ONLY      envelope  reaches Erdos361.W0Contract.envelope
             Erdos361.W0Contract.envelope  <-  the statement file:0  def
2. names the target writes with a namespace, redeclared under an opened namespace:
   ONLY      Set.Icc  <-  Mathlib/Order/Interval/Set/Defs.lean:80
   ONLY      Set.Ioo  <-  Mathlib/Order/Interval/Set/Defs.lean:54
   ONLY      Set.range  <-  Mathlib/Data/Set/Operations.lean:168
   ONLY      Finset.Icc  <-  Mathlib/Order/Interval/Finset/Defs.lean:273
   ONLY      Finset.range  <-  Mathlib/Data/Finset/Range.lean:52
   ONLY      Finset.card  <-  Mathlib/Data/Finset/Card.lean:47
   ONLY      Nat.find  <-  Mathlib/Data/Nat/Find.lean:67
   ONLY      Nat.floor  <-  Mathlib/Algebra/Order/Floor/Defs.lean:125
   ONLY      Nat.AtLeastTwo  <-  Mathlib/Data/Nat/Init.lean:441
   ONLY      Nat.instAtLeastTwoHAddOfNat (the name Lean gives an anonymous instance; not searched at the root)
   ONLY      Nat.instNeZeroSucc  <-  Init/Data/Nat/Basic.lean:741
   ONLY      Nat.not_dvd_of_pos_of_lt  <-  Init/Data/Nat/Lemmas.lean:1506
3. scoped notations of MeasureTheory, Filter, Set, Erdos361.W0Contract, BigOperators, Topology: 46 found
   EXPECTED  [Topology] Mathlib/Topology/Defs/Filter.lean:137  notation "𝓝" => nhds
4. scoped instances of the opened namespaces: 0 found
names with an unexpected candidate, and captured notations: 0
self-test: three planted clashes (Set.max, Filter.Finset.card, a scoped ⌊ ⌋₊): detected
```

### Declarations the grader relied on

Paths are relative to the Mathlib source root. Each was read as a definition or
a statement.

- `Mathlib/Data/Finset/Lattice/Fold.lean`: `Finset.sup`, `Finset.sup_empty`,
  `Finset.exists_mem_eq_sup`. `Mathlib/Order/Nat.lean`: `Nat.instOrderBot`.
- `Mathlib/Order/Interval/Finset/Defs.lean`: `Finset.Icc`, `Finset.mem_Icc`.
  `Mathlib/Order/Interval/Finset/Nat.lean`: `Nat.instLocallyFiniteOrder`.
- `Mathlib/Data/Finset/Powerset.lean`: `Finset.powerset`,
  `Finset.mem_powerset`. `Mathlib/Data/Finset/Filter.lean`: `Finset.filter`.
  `Mathlib/Data/Finset/Card.lean`: `Finset.card`.
  `Mathlib/Data/Finset/Range.lean`: `Finset.range`.
- `Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`: `Finset.prod`, whose
  additive form is `Finset.sum`, and the `∑ x ∈ s, f` syntax with its expansion.
- `Mathlib/Algebra/Order/Floor/Defs.lean`: `FloorSemiring`, `Nat.floor`, the
  notation `⌊a⌋₊`, `Nat.le_floor_iff`, `FloorRing.toFloorSemiring`.
  `Mathlib/Algebra/Order/Floor/Semiring.lean`: `Nat.floor_of_nonpos`.
- `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the instances
  `FloorRing ℝ` and `SupSet ℝ`, `Real.sSup_def`, `Real.isLUB_sSup`,
  `Real.sSup_empty`, `Real.sSup_of_not_bddAbove`.
- `Mathlib/Data/Nat/Find.lean`: `Nat.findX`, `Nat.find`, `Nat.find_spec`,
  `Nat.find_min`, `Nat.find_min'`. `Mathlib/Data/Nat/Prime/Defs.lean`:
  `Nat.Prime`, `Nat.prime_def`.
- `Mathlib/Data/Nat/Init.lean`: `Nat.AtLeastTwo` and its instance for $n+1$.
  `Mathlib/Data/Nat/Cast/Defs.lean`: `instOfNatAtLeastTwo`.
- `Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean`: `MeasureSpace` and the
  export of `volume`. `Mathlib/MeasureTheory/Measure/Haar/OfBasis.lean`:
  `measureSpaceOfInnerProductSpace`, `Real.measureSpace`.
  `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`:
  `Real.volume_eq_stieltjes_id`, `Real.volume_val`, `Real.volume_Icc`,
  `Real.volume_Ioo`.
- `Mathlib/Basic/ENNReal/Basic.lean`: `ENNReal.toNNReal`, `ENNReal.toReal`,
  `ENNReal.toReal_top`. `Mathlib/Basic/Real/Basic.lean`: the instance `Max ℝ`
  and `Real.linearOrder`, located.
- `Mathlib/Order/Interval/Set/Defs.lean`: `Set.Ioo`, `Set.Icc`.
  `Mathlib/Order/SetNotation.lean`: `Set.iUnion` and the notation `⋃`.
  `Mathlib/Data/Set/Operations.lean`: `Set.range`.
  `Mathlib/Order/Bounds/Defs.lean`: `SupSet` and the export of `sSup`.
- `Mathlib/Order/Filter/Defs.lean`: `Filter.Tendsto`, `Filter.sInf`.
  `Mathlib/Order/Filter/AtTopBot/Defs.lean`: `Filter.atTop`.
  `Mathlib/Topology/MetricSpace/Pseudo/Defs.lean`: `Metric.tendsto_atTop`.
  `Mathlib/Topology/Defs/Filter.lean`: the notation `𝓝`.
- `Mathlib/Algebra/GroupWithZero/Basic.lean`: `div_zero`.
- `Mathlib/MeasureTheory/Function/ConditionalExpectation/Basic.lean`: the one
  scoped macro whose first atom is a bracket, read to see that no term of the
  target matches it.

Paths relative to the Lean source root `src/lean`:

- `Init/Prelude.lean`: `Max` and the export of `max`.
- `Init/Notation.lean`: the notations `¬`, `∣` and `∧` with their precedences.
- `Init/Data/Nat/Div/Basic.lean`: the instance `Dvd Nat`.
- `Init/Data/Nat/Basic.lean`: `Nat.instNeZeroSucc`.
  `Init/Data/Nat/Lemmas.lean`: `Nat.not_dvd_of_pos_of_lt`.
- `Lean/Elab/Extra.lean`: the module documentation of the elaborator for
  arithmetic operators.

## Rulings on the report's findings and limits

**Findings.**

- **Row 1 is faithful.** Upheld.
- **Row 2 is faithful.** Upheld.
- **C1, "A partial answer to Problem 361."** Upheld. The scope survives from
  both sides, for the reasons under "The scope from the other side".
- **C2, the leading term.** Upheld. For fixed $c$ the coefficient is bounded
  below by a positive number free of $n$: by $S(c)>0$ for $0<c\le\frac12$, since
  some interval $(\frac1{K+1},\frac1K)$ meets $[0,c]$ in positive length, and
  by $c-\frac12$ for $c>\frac12$.
- **C3, the error and the exact value.** Upheld.
- **C4, convergence exactly when $\Gamma_n(c)$ converges.** Upheld. It follows
  from the target for each fixed $c>0$.
- **C5 is not false and is imprecise at $c\ge1$.** Upheld. "Does not itself say
  for which $c$" is an indirect question, and its plain sense is that the
  theorem does not give the set of such $c$. That is true of the target, which
  is silent on $0<c<1$. But for $c\ge1$ the main term is $c-\frac12$ for every
  $n$, and the target then reads $f_c(n)/n\to c-\frac12$. The sentence passes
  over this, and a reader can take it to deny it. A Covers paragraph says what
  the claim settles and what it leaves, and this one says less than the target
  settles. The reviewer's replacement was checked clause by clause and both
  halves are true of the target. The grade calls for it, as "Grade" states.
- **Row 4 is faithful to its use.** Upheld, with the wording point D1.
- **The remark on $c=\frac12$.** The arithmetic is right. The conclusion that
  $f_{1/2}(n)/n$ does not converge follows from the target and those values.
  It is the reviewer's consequence and no part of this claim. The claim's scope
  does not change, and this grade accepts no such result.
- **The statement files hold the same text.** Upheld as identity of text, with
  the limit D2.
- **No consumed ledger row.** Upheld.

**Limitations.**

- **The proofs were not reviewed.** Accepted. That is the mechanical record's
  subject.
- **No Lean was run.** Accepted. The grader's scan narrows this limit and does
  not remove it. What would remove it is an elaboration of `Challenge.lean`.
- **For the development's files the finding is identity of text.** Accepted,
  as under D2.
- **The review covers the supplied text only.** Accepted. "The subject" lists
  what was left out.
- **The Formulation is taken as given.** Accepted. What the Formulation says
  about Erdős and Graham, about erdosproblems.com and about a note is checked
  neither by the review nor by this grade.
- **The values of $\Gamma_n(\frac12)$ are the reviewer's own.** Accepted.
- **The finite computations are no evidence for the limit.** Accepted. The
  positive gaps at small $n$ are explained correctly: at $c=\frac13$ and $n=48$
  the set $\{1,\ldots,9\}$ has sum $45$ and nine elements, against
  $n\Gamma_n(c)=4$.

## Disagreements with the report

The grader disagrees with no finding and with no step of the report's
reasoning. Three points are recorded.

- The report leaves the reading of C5 to the grader. The grader takes the
  reading the reviewer took, and for the reason given above calls for the
  replacement instead of leaving it optional.
- The report does not attack name resolution inside `Challenge.lean`. Its
  second limitation covers the ground in general terms. A review that runs no
  Lean should make that attack. The grader made it, and it fails.
- `compare_statement_text.py` cannot be rerun from the corpus alone, since the
  corpus does not hold the external tree. The report says so. The record's
  index page should say it too, and the same holds for the grader's program,
  which needs the Mathlib and Lean sources.

## Grade

**Pass.** The report meets the whole contract. Its independence record
qualifies the reviewer. Every disclosed exposure is immaterial. The assignment
defects are resolved above and none leaves the verdict unsupported.

**Verdict accepted: refutation-failed.** In the sense the assignment's section
4.6 gives the words here: each of the two targets states its part of the claim
faithfully, and the Covers paragraph survived the attacks. No sentence of the
claim was shown false of the targets. One sentence is imprecise.

**Change called for.** On the claim page
`wiki/problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al.md`, in
the first paragraph of **Covers.**, change the sentence

> The theorem does not itself say for which $c$ that happens.

to

> For $c\ge1$ the theorem itself gives $f_c(n)/n\to c-1/2$, since
> $\Gamma_n(c)=c-1/2$ does not depend on $n$; for $0<c<1$ it does not itself
> say whether $\Gamma_n(c)$ converges.

The verdict holds for the page once this change is made, word for word. The
change touches the Covers paragraph alone. It changes no sentence of the result
page's Statement section, none of the Claim paragraph and nothing in the Lean
statement. The replacement was examined in the review and by the grader against
the target, so the corrected sentence needs no second review. No other change
is called for, on either page.

The index page of the filed record and the page's standing text are to state
the exposures above and these rulings, as `docs/verification.md` "Independence
and the assignment" requires.

## Accepted judgment

This grade accepts the following, and nothing more.

- `Erdos361.Final.erdos361_unconditional`, as `Challenge.lean` writes it at the
  named commit, states what the result page's Statement section and the first
  paragraph of the claim page's Claim say: for every fixed real $c>0$, the
  largest size of a subset of $\{1,\ldots,\lfloor cn\rfloor\}$ with no subset
  summing to $n$, divided by $n$, minus the explicit $\Gamma_n(c)$, tends to
  zero as $n\to\infty$. The extremal function is the maximum of the problem's
  Statement. The least nondivisor, the prime score, the interval score, the
  three ranges of $c$ with their endpoints, the order of the quantifiers and
  the limit are those of the pages.
- `Erdos361.Final.exists_nondivisor` states that every positive integer has a
  positive integer that does not divide it, which is what the least nondivisor
  needs.
- The first paragraph of Covers is true of the target, with its last sentence
  to be replaced as above. The claim is a partial answer to Problem 361: it
  gives the leading term at every fixed real $c>0$; it gives convergence of
  $f_c(n)/n$ for $c\ge1$; and it states nothing about convergence for $0<c<1$.

It does not cover the following.

- **The proofs.** It does not say that the kernel accepts a proof of these
  statements, or that the development proves the type `Challenge.lean` writes.
  Those are a separate mechanical record's subject, and this grade read no such
  record.
- **The source's identity.** That the files read are the external repository's
  files at the named commit is taken as given.
- **Elaboration.** No Lean was run. The meaning of the text was read from the
  sources.
- **Novelty and authorship.** It does not say that the result is new, who
  proved it first or whose it is.
- **Written proofs.** It accepts no paper proof and nothing about the preprint.
- **The rest of the pages.** It covers the supplied sentences only. The text on
  the preprint, the Submission note, the Dating and the Formulation's
  statements about its sources are not accepted here.
- **A tier.** It asserts no numerical tier. The Lean development is outside the
  corpus's own Lean closure. Under `docs/verification.md` "A separate Lean
  formalization", acceptance of the claim also needs the replay receipt, and
  this grade does not stand in for it.
