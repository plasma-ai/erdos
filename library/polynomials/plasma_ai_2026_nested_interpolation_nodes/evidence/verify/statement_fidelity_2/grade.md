---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/grade
title: "Grade of the statement-fidelity review of the second-question Lean target for Problem 1132"
desc: |
  Pass for the statement-fidelity report on the Problem 1132 second-question
  theorem, with the verdict refutation-failed accepted and no change to a page
  required; two points about the assignment are resolved.
created: 2026-12-07T21:54:02Z
updated: 2026-12-07T21:54:02Z
---

# Grade of the statement-fidelity review of the second-question Lean target for Problem 1132

***

Grade: **pass**. The accepted verdict on the claim's part (ii) as it bears on
the second question is **refutation-failed**. No sentence of the claim page's
Claim or Covers paragraph must change.

In this grade, `C` stands for the card folder
`library/polynomials/plasma_ai_2026_nested_interpolation_nodes`.

## Subject and independence

**Grader.** The grader is a Claude Opus 5.5 agent, acting as the grader of a
statement-fidelity review. It ran in a fresh context and was given only its
grading task, which names the files below and the rules to apply. It did not
write the claim, the problem page, the Lean development, the corpus's
statement file, the assignment or the report, and it has not seen the context
in which any of them was written. It is distinct from the reviewer and from
the authors. It contacted no one during the grading.

**Date.** 2026-12-07 (UTC).

**What was graded.** The report
`C/evidence/verify/second_question/statement_fidelity/review.md`, with its
support files under `C/evidence/verify/second_question/statement_fidelity/util/`
(`TargetMeaning.lean`, `print_suffix.lean`, `CopyAgreement.lean`,
`CopyAgreementMutant.lean`), written under the assignment
`C/evidence/assets/second_question/assignment.md`. The frozen subject is
`C/evidence/assets/second_question/mathematical_subject.md` and
`C/evidence/assets/second_question/SecondQuestionChallenge.lean`, frozen as of
2026-12-06T06:59:01Z. The external source is the public repository
`plasma-ai/erdos-1132` at commit `62bb47d2a37462e6416a67465f900bfda8cbbb60`, on
Lean and Mathlib `v4.35.0`, read as an extracted, built copy.

**Rules applied.** The corpus rule pages at the corpus commit of
2026-12-06T06:59:01Z: `docs/verification.md` in full; `docs/anatomy.md`,
sections "Tiers" and "Problems and claims"; `docs/lean_authoring.md`, sections
"Statement fidelity and data discipline" and "Statement fidelity and
validation". Each was read with `git show <commit>:<path>`.

**Material read.**

- The grading task, the assignment, the two subject files, the report and the
  four support files of the report, in full.
- `docs/verification.md` in full. For `docs/anatomy.md` and
  `docs/lean_authoring.md`, the list of section headings and the named
  sections only. The whole text of `docs/verification.md` and
  `docs/lean_authoring.md` was also saved to a scratch file so that a script
  could compare the assignment's copied sections with them; the script printed
  only whether each copy matched.
- At the same corpus commit, in full, the two pages the subject's headings
  name: `wiki/problems/polynomials/E1132/_index.md` and
  `wiki/problems/polynomials/E1132/claims/2026_09_05_gu.md`.
- In the external tree: `Erdos1132/SecondQuestionChallenge.lean` (compared
  byte for byte with the corpus file), `Erdos1132/SecondQuestion.lean` and
  `Erdos1132/Statement.lean`, in full.
- Mathlib sources, under the tree's `.lake/packages/mathlib/`:
  `Mathlib/LinearAlgebra/Lagrange.lean` (`Lagrange.basisDivisor`,
  `Lagrange.basis`, `Lagrange.sum_basis`, `Lagrange.interpolate` and its
  `@[simps]` lemma `Lagrange.interpolate_apply`,
  `Lagrange.eval_interpolate_at_node`, `Lagrange.degree_interpolate_lt`,
  `Lagrange.eq_interpolate`); `Mathlib/Analysis/SpecialFunctions/Log/Basic.lean`
  (`Real.log`); `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`
  (`Real.pi`); `Mathlib/MeasureTheory/Measure/Haar/OfBasis.lean`
  (`Real.measureSpace`); `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`
  (`Real.volume_eq_stieltjes_id`, `Real.volume_val`, located);
  `Mathlib/Order/LiminfLimsup.lean` (`Filter.limsSup`, `Filter.limsup`,
  `Filter.limsup_eq_iInf_iSup_of_nat`, `Filter.le_limsup_iff`);
  `Mathlib/MeasureTheory/OuterMeasure/AE.lean` (`MeasureTheory.ae`);
  `Mathlib/Order/Filter/ENNReal.lean` (`Real.limsup_of_not_isBoundedUnder`);
  `Mathlib/Data/EReal/Basic.lean` (`EReal.rec`);
  `Mathlib/Algebra/Polynomial/Degree/SmallDegree.lean`
  (`Polynomial.degree_linear_lt`, located);
  `Mathlib/Order/Filter/AtTopBot/Basic.lean` (`Filter.frequently_atTop`,
  located). No Lean core source was read.

**Exposures of the grader.**

1. While printing the toolchain prefix, the grader listed the external tree's
   top folder. It showed file and folder names only (among them
   `Challenge.lean`, `Solution.lean`, `README.md`, `formalization.yaml`,
   `blueprint`, `paper`, `scripts`, `vendor`). No such file was opened.
2. A listing of the card's `evidence/assets/second_question/` folder showed the
   name of a file `comparator.json`. It was not opened.
3. The two pages read in full are allowed reading for the grader, but they
   hold more than the subject: the problem page's Status, Formalization and
   Current assessment, its section "Category, measure, and nested nodes", and
   the claim page's Submission note, Depends on and Standing. Among them is the
   statement that a graded review of the development's first theorem found its
   Lean statement faithful, and the statement that the development's build
   compiles the almost-everywhere bound for sequence prefixes from an array
   theorem of vendored modules. Neither bears on what the second-question
   target says. The grader's own finding below rests on the Lean files, the
   Mathlib sources and the Statement.
4. Incidental lines from unrelated Mathlib files appeared in search output. They
   concern general library facts only.
5. The grader's context carried general writing and workflow instructions that
   say nothing about this subject.
6. **Interruption and resumption.** The grading was interrupted once, by a
   restart of the host process, after the grader's support file and scratch
   files were written and before the grade was written. On resumption the
   grader received an instruction to continue the same task under the same
   task and rules, and to record the interruption here. The instruction
   carried no mathematical content. The grader's support file and the report's
   files were unchanged (same sizes and modification times as before the
   restart). The support file was compiled again before it was relied on.
   After that, the grader added one sentence to the file's module
   documentation and compiled it once more; the output quoted under "The
   grader's own finding" is that of the final file.

No excluded mathematical material reached the grader. No web request was made,
and no git command other than `git show <commit>:<path>` for the five pages
above was run on the corpus. Nothing was written outside the two files this
grade names.

## The assignment

The assignment meets the list of `docs/verification.md` "Independence and the
assignment".

1. **Refutation charge.** Present (section 1), with specific attack
   directions: weaker, stronger or different object; not a special case of
   part (ii); Lean conventions; unsatisfiable or missing hypotheses; a
   different statement in the development; an overreaching or underreaching
   Covers paragraph; the checklist.
2. **Claim, convention and ledger rows.** The claim is the Claim and Covers
   paragraphs, read against the Statement and Formulation, with a table that
   assigns the Lean target to part (ii) for one sequence and to the Covers
   paragraph's first sentence. The conventions are left to the Lean files. The
   consumed ledger rows are none. The grader checked this against the frozen
   bytes: the Claim and Covers paragraphs name no L-numbered claim, the one
   library card the Claim paragraph links concerns the proof of part (i), and
   the target consumes no corpus claim.
3. **Exact subject.** Repository-relative paths and the freeze time
   2026-12-06T06:59:01Z are given. The extraction was built by someone other
   than the reviewer, and the reviewer was told not to read the pages. The
   card's standing and tier did not travel. The external source is named by
   repository and commit.
4. **Complete checklist and contract.** The grader compared sections 4.1 to
   4.5 of the assignment with the rule pages by script: the shared report
   contract, the shared checklist, the Erdos whole-claim report, the Erdos
   checklist and the first paragraph of "Statement fidelity and validation"
   are copied without change. Section 4.6 copies two paragraphs of "Grading
   and claim standing" and one of "Durable reports and current standing",
   each without change, and then says what the verdict words mean for this
   review. That last paragraph is the assignment's own; it is consistent with
   the rule pages.
5. **Durable home.** Given (section 5), with instructions to keep reasoning
   and code with the report.
6. **Dependency standing.** Given (section 6): none consumed.
7. **Batch and second cycle.** Stated not to apply (section 7). This is
   correct: one claim, no earlier review of this target.

**Exclusions.** The assignment supplies no private plan, advocacy, motivating
narrative or explanation of why the claim should hold. It mentions that a
review of the development's first theorem exists, only to exclude it, and does
not give that review's verdict. It mentions that a separate mechanical record
covers the build and the kernel, which is process information.

## The subject

**The subject is the pages' text unchanged.** The grader extracted, at the
corpus commit of 2026-12-06T06:59:01Z, the problem page's text from
`**Statement.**` to the line before `**Status.**`, and the claim page's
`**Claim.**` paragraph and `**Covers.**` paragraph. A script compared them with
the two sections of `mathematical_subject.md`. The problem page's part is
identical byte for byte. The claim page's part is identical byte for byte
except that the subject file ends after the Covers paragraph with one newline,
where the page has the blank line that separates Covers from the next
paragraph. The subject leaves out the claim page's Submission note, which sits
between Claim and Covers; that is the cut, not a change. The file's header
(`# Mathematical subject`, `Frozen 2026-12-06T06:59:01Z.` and the two section
headings) is the extraction's own.

**The tree's statement file is the subject's.**
`Erdos1132/SecondQuestionChallenge.lean` of the extracted tree and
`C/evidence/assets/second_question/SecondQuestionChallenge.lean` are identical
byte for byte (`cmp` reported no difference).

## Assignment defects

None that bears on the verdict. Two points, each resolved here.

1. **A mathematical section of the problem page did not travel.**
   `docs/verification.md` item 3 lets a problem page's statement, formulation
   and mathematical sections travel. The extraction carries the Statement and
   Formulation but not the page's section "Category, measure, and nested
   nodes". The grader read that section. It concerns the first question
   (Tao's dense-set result and why a constant cannot simply replace a
   diverging loss), the difference between a comeager set and a set of full
   measure, and the fact that positive results for all triangular arrays apply
   to nested prefixes while counterexamples with unrelated rows need not. None
   of this changes what the second question asks, and what it says agrees with
   the report's reading (measure, not category; arrays transfer to prefixes).
   Ruling: a deviation from the cut, immaterial to this verdict.
2. **The reviewer's observation on "A separate Lean formalization", item 5.**
   That item describes a statement review of `Challenge.lean` against the
   card's result pages. Here the target is in a corpus-held statement file and
   is compared with the problem's Statement and the claim page's paragraphs.
   Ruling: not a defect. The question this review answers is the one
   `docs/verification.md` "Review and acceptance" asks for a claim page that
   rests on an external Lean proof: whether the target is the problem's
   Statement, or for a partial claim the result the claim states. This grade
   does not cover the card's own result page for the theorem, which was
   excluded from the subject.

## Contract, part by part

| Part | Where in the report | Ruling |
| --- | --- | --- |
| Subject block: role and independence facts | "Reviewer" | Met. Role, fresh context, isolation and model; no name of a person, agent, session or tool harness. |
| Subject block: frozen subject, paths and date | "Subject", "External source" | Met. Repository-relative paths, freeze time, external repository and commit; no corpus commit id or hash (checked by search). |
| Subject block: claim scope and convention | "Claim scope and convention" | Met. Part (ii) for one sequence and the Covers paragraph; the rows without a target are set aside. |
| Subject block: code locations and rerun instructions | "Independent reasoning and code" | Met. Five items with commands and quoted outputs. The grader reran all of them (see below). |
| Independence section | "Allowed material and actual reading", "Exclusions and exposure" | Met. Allowed and actual reading, the unchanged subject, and three disclosed exposures, ruled on below. |
| (a) Restatement | "Restatement" | Met. Each definition is unfolded to imported names with files; the target is stated in ordinary words, then the Statement's question and part (ii) for one sequence, then compared clause by clause. |
| (b) Checklist | "Checklist" | Met. All ten Erdos items, all seven shared failure modes and all twelve named patterns have an explicit verdict with a reason; the two neighbouring disciplines are addressed. |
| (c) Weakest steps | "Weakest steps" | Met. Three steps, re-derived, with how they compose. |
| (d) Strongest attack | "Strongest attack" | Met. Two arms and a link check, each with the reason it failed. |
| (e) Dependencies, Premises | "Premises" | Met. No corpus claim consumed; the external files and Mathlib declarations with reading depth; the two explicit assumptions. |
| Verdict and limitations | "Verdict and limitations" | Met. One verdict, written in full; limits stated. |
| Findings by row and by sentence (assignment section 2) | "Findings by row and by sentence" | Met. All four rows, both asserting sentences of the Covers paragraph, and the Claim sentences that bear on part (ii); one exact replacement offered. |
| Support files: path, purpose, command, output (assignment section 5) | "Independent reasoning and code" | Met. |
| Verdict words in full | throughout | Met. "refutation-failed" appears only in full. |

**Reproduction by the grader.** From the extracted, built tree, the grader ran
each command of the report:

- `lake env lean <util>/TargetMeaning.lean` exited 0 and printed the four
  `#print axioms` lines the report quotes, each `[propext, Classical.choice,
  Quot.sound]`, with no `sorryAx`.
- The two `cat ... print_suffix.lean | lake env lean --stdin` runs exited 0.
  The first line of the corpus file's output was
  ``<stdin>:45:8: warning: declaration uses `sorry` ``; the rest was identical
  to the development's output (`diff` empty). The printed type and definition
  match the report's "Restatement".
- `lake env lean <util>/CopyAgreement.lean` exited 0 and printed the type the
  report quotes.
- `lake env lean <util>/CopyAgreementMutant.lean` exited 1 with the type
  mismatch the report quotes, at line 28, column 2.
- `lake env lean` on `Erdos1132/Statement.lean`, `Erdos1132/SecondQuestion.lean`
  and `Erdos1132/SecondQuestionChallenge.lean` exited 0; only the last printed
  the warning at line 45.

## Independence and exposure ruling

The ruling uses the content test of `docs/verification.md`: whether anything in
the report could only have come from the exposure, or whether the direction of
an attack or the strength of the refutation charge followed it.

1. **Folder listings of the external tree** (file and folder names only).
   Immaterial. No finding of the report uses a file name from the listing. The
   report calls the `Anonymous1132` modules "vendored", a word that may come
   from the folder name `vendor`; it is a description of where the proof's
   inputs live, it concerns only the proof, which is out of scope, and it bears
   on no finding, attack or verdict.
2. **The one-line `lean-toolchain` file.** Immaterial. It states the version
   the assignment already gives.
3. **Two rule pages saved whole to a scratch file, with only their headings and
   named sections read.** Immaterial. The pages hold general rules; the report
   draws on nothing outside the sections it was allowed, and its attacks follow
   the assignment's charge and the Statement.

The report discloses no communication. Nothing in it could only have come from
excluded material: its mention of a forum thread and an archive comes from the
module documentation of `Erdos1132/SecondQuestion.lean`, which it was allowed
to read. The review qualifies as independent.

## The grader's own finding

**The second question, read by the grader.** The Statement fixes an infinite
sequence $x_1,x_2,\ldots$ in $[-1,1]$, defines $l_k$ for the first $n$ terms
by the product formula, and sets $L_n(x)=\sum_{k\le n}|l_k(x)|$. It asks
whether $\limsup_n L_n(x)/\log n\ge\frac2\pi$ for almost all $x\in(-1,1)$.
The sequence is arbitrary, so a yes answer says: for every such sequence, the
set of $x\in(-1,1)$ where the inequality fails is Lebesgue-null. The
denominators of $l_k$ need distinct terms. The logarithm is natural, since
$\frac2\pi\ln n$ is the size the constant refers to.

**The target, read by the grader.** The support file below proves, from the
corpus statement file's type alone (no use of its proof), that the target is
equivalent to: for every injective sequence `nodes : ℕ → ℝ` with values in
$[-1,1]$, for almost every $x\in(-1,1)$ with respect to Lebesgue measure, for
every $\varepsilon>0$ and every $N$ there is $n\ge N$ with
$L_n(x)/\log n>\frac2\pi-\varepsilon$ (`target_iff_eps`), where $L_n$ is
`Erdos1132.lebesgue` of the first $n$ terms. The right side is the textbook
meaning of "the limit superior of a real sequence is at least $\frac2\pi$",
and it holds for unbounded sequences without any special case. Since $n$ can
always be taken at least $2$, the junk values of rows $0$ and $1$ do not enter.

**Attacks the report did not make.**

1. *Is `Erdos1132.lebesgue` the Lebesgue function by its defining property,
   not only by its formula?* The report unfolds the definition to the product
   formula. The grader instead characterized it as the norm of pointwise
   interpolation, the classical definition of the Lebesgue function: for
   distinct nodes $v_1,\ldots,v_n$, `lebesgue v t` is the greatest value of
   $|p(t)|$ over polynomials $p$ of degree below $n$ with $|p(v_i)|\le1$ at
   every node (`lebesgue_isGreatest`, through `abs_eval_le_lebesgue` and
   `exists_abs_eval_eq_lebesgue`). The proof goes through Mathlib's
   interpolation theorem (`Lagrange.eq_interpolate`), not through the product
   formula. The characterization has a failing input: without the absolute
   values, the sum at nodes $0,\frac12$ and $t=-1$ is $1$, while the polynomial
   $1-4x$ is bounded by $1$ at both nodes and equals $5$ at $-1$
   (`no_abs_variant_fails`). The attack failed: the definition is right.
2. *Do the `EReal` order and limit superior mean what the classical words
   mean?* The target compares in `EReal` using two instance paths (the partial
   order for `≤`, the complete linear order for `limsup`). The grader proved
   that $c\le\limsup_n u_n$ in `EReal`, for a real sequence $u$ and real $c$,
   holds exactly when every $\varepsilon>0$ has $u_n>c-\varepsilon$ for
   arbitrarily large $n$ (`coe_le_limsup_iff`). The right side compares real
   numbers only, so any mismatch of instances or any junk value would have
   broken the proof. The failing input: in `ℝ`, the limit superior of the
   unbounded sequence $u_n=n$ is the junk value $0$, so the real form of
   "$1\le\limsup$" is false, while the `EReal` form is true
   (`real_limsup_junk`). The attack failed.
3. *Could the injectivity hypothesis narrow the question?* The report argued
   that a repeated term leaves $L_n$ undefined. The grader tried the other
   reading, in which a repeated term is allowed and $L_n$ is the Lebesgue
   function of the set of distinct values among $x_1,\ldots,x_n$. Under that
   reading a constant sequence has $L_n\equiv1$ (for one node, the polynomials
   of degree $0$ bounded by $1$ at the node are bounded by $1$ everywhere), so
   $L_n(x)/\log n\to0$ at every $x$ and the answer to the question would be a
   trivial no. So the only reading under which the question has content
   requires distinct terms, and the target's hypothesis states it. The attack
   failed.
4. *Could an off-by-one between the row size and the normalization matter?*
   Some texts index rows by polynomial degree, so that row $n$ has $n+1$
   nodes. The Lean row $n$ has $n$ nodes and is divided by $\log n$, as in the
   Statement and in the claim's arrays. Even a shift would not matter:
   $\log(n+1)/\log n\to1$, so the limit superiors of $L_{n+1}(x)/\log n$ and
   $L_{n+1}(x)/\log(n+1)$ are equal, finite or infinite. The attack failed.
5. *Does part (ii) for arrays with increasing rows reach the unordered prefix
   rows?* The grader derived order-independence from the characterization of
   attack 1, by a route other than the report's: the constraint "$|p(v_i)|\le1$
   for every $i$" depends only on the set of nodes, so permuting the row does
   not change `lebesgue` (`lebesgue_comp_perm`). Any $n$ distinct reals can be
   listed in increasing order, so the sorted prefix rows form a triangular
   array of distinct nodes in $[-1,1]$ in the claim's sense, with
   $\lambda_n=L_n$. Part (ii) for that array is the target for that sequence,
   and conversely the target is exactly that instance. The attack failed.

The grader also accepts, after checking them, the report's proofs that the
measure is Lebesgue measure on the open interval, that "almost every" cannot be
upgraded to "every" (the limit superior is $0$ at every node), that the
quantifier order cannot be swapped, and that the hypotheses can be met.

**Conclusion of the grader's check.** The target states the second question as
the Statement poses it: the same objects, quantifiers, hypotheses, conventions,
constant, exceptional set and conclusion. It is part (ii) of the claim for the
rows of one sequence. It answers the second question with nothing left over,
and it neither states nor implies anything about the first question.

**Support file.**
`C/evidence/verify/second_question/statement_fidelity/util/grader_ClassicalReading.lean`
imports the corpus statement module `Erdos1132.SecondQuestionChallenge` from
the built tree and `Mathlib.Order.Filter.ENNReal`. It proves the results named
above (`abs_eval_le_lebesgue`, `exists_abs_eval_eq_lebesgue`,
`lebesgue_isGreatest`, `lebesgue_comp_perm`, `no_abs_variant_fails`,
`coe_le_limsup_iff`, `real_limsup_junk`, `target_iff_eps`) and prints the
axioms of six of them. It reads the target's type through `type_of%` and never
uses the target's proof. The command, run from the folder of the extracted,
built tree, with `<util>` the absolute path of the folder just named:

```text
lake env lean <util>/grader_ClassicalReading.lean
```

It exited 0 and printed:

```text
'E1132Q2Grader.lebesgue_isGreatest' depends on axioms: [propext, Classical.choice, Quot.sound]
'E1132Q2Grader.lebesgue_comp_perm' depends on axioms: [propext, Classical.choice, Quot.sound]
'E1132Q2Grader.no_abs_variant_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
'E1132Q2Grader.coe_le_limsup_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'E1132Q2Grader.real_limsup_junk' depends on axioms: [propext, Classical.choice, Quot.sound]
'E1132Q2Grader.target_iff_eps' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorryAx` appears, so nothing here depends on the statement file's proof
hole. The command builds, fetches and changes nothing.

## Rulings on the report's findings and limits

- **Row 1** (part (ii) for one sequence, target `Erdos1132.nested_sharp_limsup`):
  faithful. Upheld; the grader's own check reaches the same finding by other
  routes.
- **Rows 2 and 3** (part (ii) for non-nested arrays; part (i), the dense set
  and the companion note): no Lean statement carries them. Upheld. They are
  outside this review and outside the acceptance it informs.
- **Row 4** (Covers, first sentence, against the second question): faithful,
  with nothing left over. Upheld.
- **Covers, sentence 1**: accurate of the target. Upheld.
- **Covers, sentence 2, first clause** (the claim does not cover the first
  question with one absolute constant): accurate, and not too weak. Upheld. The
  report's witness shows only that the target does not imply the first
  question in either reading; it rightly claims no such sequence exists.
- **Covers, sentence 2, second clause** (Theorem 1(i) gives only the
  point-dependent variant): outside the target. Upheld. Its "the sequence"
  and the Claim paragraph's "the array" agree in the Statement's setting.
- **Claim sentences bearing on part (ii)**: upheld as accurate, with the one
  sentence "Part (ii) is the second question of the problem as asked." ruled
  below.
- **Checklist verdicts**: each upheld. The grader's attacks 1 and 2 add a
  failing input to the convention items, and attack 3 adds one to the
  hypothesis item.
- **Weakest steps and strongest attack**: upheld.
- **Premises**: upheld. No corpus claim is consumed. The two explicit
  assumptions (the supplied Lean files are those of the named commit; the
  tree's copy of the statement file is the corpus file) stay assumptions; the
  second was also confirmed byte for byte by the grader.
- **Limitations**: upheld. This is a statement-fidelity review only; the
  target's proof, the build and the kernel replay belong to the separate
  mechanical record, which neither the reviewer nor the grader read.
- **The reviewer's wording note.** The sentence "Part (ii) is the second
  question of the problem as asked." is loose, because part (ii) is a theorem
  about all triangular arrays, more general than the question. It is not false
  in context: it follows "Both parts apply to the Statement's setting, since a
  sequence is a special array", and it contrasts part (ii), which answers the
  question as asked, with part (i), which answers only a variant. Ruling: no
  change is required. The reviewer's replacement, "Part (ii), read for the rows
  of one sequence, answers the second question of the problem as asked, in the
  affirmative.", is accurate. The verdict holds with either wording.

## Disagreements with the report

No disagreement affects the verdict. Two small points.

1. **A rerun instruction writes into the tree's folder.** Support item 2 runs
   `cd <tree>` and then redirects output to `challenge_print.txt` and
   `tree_print.txt`, which creates those two files in the tree's folder, while
   the report says that no command changes the tree. The files are not build
   inputs, so the build and the comparison are unaffected; the grader reran
   the comparison with the output written to a scratch folder and got the
   report's result. A rerun should write its output outside the tree.
2. **The subject's relation to the pages.** The report took the subject files
   as the frozen extraction without comparing them with the pages, because its
   assignment did not allow that read. The grader made the comparison (see
   "The subject") and found the text unchanged.

## Grade

**pass.** The report meets the whole report contract and the assignment's own
requirements. Its independence record is complete, and each disclosed exposure
is immaterial under the content test. Its findings survived the grader's own
attacks, and its rerun instructions reproduce.

The accepted verdict on the claim's part (ii) as it bears on the second
question is **refutation-failed**: the Lean target
`Erdos1132.nested_sharp_limsup`, as the corpus statement file
`C/evidence/assets/second_question/SecondQuestionChallenge.lean` writes it and
as `Erdos1132/SecondQuestion.lean` of `plasma-ai/erdos-1132` at commit
`62bb47d2a37462e6416a67465f900bfda8cbbb60` proves it, states the second
question of Problem 1132 as the Statement poses it, is the claim's part (ii)
read for the rows of one sequence, and the Covers paragraph survives every
attack made on it.

This grade asserts no tier. The claim is a claim page on an external result,
not an L-numbered claim, and the Lean development is outside the corpus's own
Lean closure.

## Accepted judgment

**Verdict-bearing content a claim page may cite.** A fresh-context
statement-fidelity review
(`C/evidence/verify/second_question/statement_fidelity/review.md`, 2026-12-07),
graded **pass** by a distinct fresh-context grader
(`C/evidence/verify/second_question/statement_fidelity/grade.md`, 2026-12-07),
found the verdict **refutation-failed**: the Lean theorem
`Erdos1132.nested_sharp_limsup` states that for every sequence of distinct
nodes in $[-1,1]$, for Lebesgue almost every $x\in(-1,1)$,
$\limsup_n L_n(x)/\log n\ge\frac2\pi$, where $L_n$ is the Lebesgue function of
the first $n$ nodes. This is the second question of Problem 1132 as its
Statement poses it, and it is part (ii) of the claim's Theorem 1 read for the
rows of one sequence. The theorem the corpus statement file states and the
theorem the development proves are the same term.

**Scope that a citing page must keep.**

- The review and this grade cover the statement only. Whether the theorem is
  proved rests on the separate mechanical record of the build and the kernel
  replay, which this grade did not read.
- The Lean theorem does not formalize part (ii) for triangular arrays whose
  rows are not nested, part (i), the dense-set result with a point-dependent
  constant, or the companion note. It covers the part of the claim that the
  Covers paragraph says bears on the problem, and not the whole result the
  Claim paragraph states. A page that cites this grade names that covered
  scope.
- The grade does not cover the card's result page for the theorem, which was
  outside the reviewed subject.

**Page change.** No sentence of the claim page's Claim or Covers paragraph must
change. The page may, if it chooses, replace the Claim paragraph's sentence

> Part (ii) is the second question of the problem as asked.

with

> Part (ii), read for the rows of one sequence, answers the second question of the problem as asked, in the affirmative.

The verdict holds with either sentence. If the page makes the replacement, it
makes it word for word and discloses it as the place where the current text
differs from the reviewed text.
