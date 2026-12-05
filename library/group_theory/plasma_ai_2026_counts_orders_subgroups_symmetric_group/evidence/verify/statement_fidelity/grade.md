---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 1162 targets"
desc: |
  The grade of record: pass for the statement-fidelity report on the seven
  Problem 1162 targets, with the verdict refutation-failed and the full scope
  accepted, three Covers sentences of the claim page replaced word for word, and
  five assignment defects resolved.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Grade: statement-fidelity review of the Problem 1162 targets

***

## Subject and independence

**Grader.** A fresh-context grader, given only its own task. It is distinct
from the author of the claim, problem and source pages, from the authors of the
Lean development, from the author of the assignment and from the reviewer. It
took no part in preparing the subject and had not seen the contexts in which
the pages, the assignment or the report were written. Model: Sonnet 5.5. It
ran no `lake` or `lean` command (see "The grader's own finding").

**Date of examination.** 2026-12-05 UTC.

**Graded.**

- The report:
  `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/review.md`.
  It names no support file and the folder `util/` does not exist, so there was
  nothing further to grade.
- The assignment it answers:
  `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/assets/statement_fidelity/assignment.md`.

**Reviewed subject**, frozen 2026-12-05T05:47:42Z:

- `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/assets/statement_fidelity/Challenge.lean`

**External source**, as the assignment's section 3.2 names it: the public
repository `plasma-ai/erdos-1162` at commit
`06da04c85f98077d6ae3e5393f5b7a9915169efa`, on Lean and Mathlib `v4.35.0`. I
read in it `Challenge.lean`, `Solution.lean`, `Erdos1162/Statement.lean`,
`Erdos1162/FinalAssembly.lean`, `comparator.json` and
`scripts/StatementCheck.lean`, and nothing else. I read Mathlib and Lean core
source at the `v4.35.0` pin (the paths below are relative to the `Mathlib/`
root of that source and to the `src/lean/` root of the core library).

**Rules read.** `docs/verification.md` in full, `docs/anatomy.md` "Tiers" and
"Problems and claims", and `docs/lean_authoring.md` "Statement fidelity and
data discipline" and "Statement fidelity and validation", at the corpus commit
of the freeze.

## The assignment

**The seven items.** The assignment holds all seven items of "Independence and
the assignment", in that order, and says so. Item 1 is section 1, a refutation
charge. Item 2 is section 2, with the claim read from the frozen paragraphs, a
table that maps each part of the Claim to a Lean target, the convention left
to the Lean files, and "Consumed ledger rows: none". I checked that last
statement against the frozen bytes: the subject names no native claim (no
L-number), so the empty list is right. Item 3 is section 3, with repository
paths, the freeze time and the external source, and a read of a frozen
extraction. Item 4 is section 4. Item 5 is section 5, the durable home. Item 6
is section 6 and item 7 is section 7. The assignment adds its own six
questions, which section 1 requires to be answered in the report.

**Sections 4.1 to 4.6.** I compared each section with its rule text by program,
passage by passage, against the pages at the commit. The program is
`cmp_rules.py` in my scratch folder, outside the corpus. Section 4.1 equals the
whole of "Report contract — void if any part is missing". Section 4.2 equals
the whole of "Audit checklist — the canonical failure modes", from its first
sentence to its last, including the closing two paragraphs. Section 4.3 equals
"Whole-claim report". Section 4.4 equals the Erdos-specific "Audit checklist".
Section 4.5 equals the first paragraph of "Statement fidelity and validation".
Section 4.6 equals the three passages of verdict words it cites. All eight
comparisons were byte for byte identical. The two source lines the assignment
quotes ("Report contract — void if any part is missing", "Audit checklist —
the canonical failure modes") are the real section titles. Nothing is
shortened and nothing is changed.

**Exclusions.** The assignment supplies no private plan, no memory, no
narrative of why the claim should be true, no sibling verdict and no
unrelated approach information. It names the existence of a separate
mechanical record and of source files outside the seven targets. Both are
facts about what is outside the review, with no content. The six questions
are neutral. Question 4 ("a conditional form?") and the sentence about
`hpos` and `hsaddle` in section 2 point at places to attack and do not say how
they come out. The assignment tells the reviewer it may use the three
`StatementCheck.lean` examples as evidence; those are files it may read.

**Neutrality and facts.** Its descriptions of the subject are neutral. I
found one factual error and one mismatch, and both concern the machine, not
the subject. The error: sections 3.2 and 3.5 call the tree "built" and permit
compiling against it, and section 3.3 item 4 puts the Mathlib source in the
tree's package folder; the extracted tree is not built and holds no package
folder. The mismatch: the assignment's own "The question" section says "You
cannot compile", which contradicts section 3.5. Every statement it makes about
the subject checked out: the problem page lists two parts, `asymptotic_formula`
and `order_statistics`; the claim and the three result pages say what the
assignment says they say; the table's seven rows pair each Claim bullet with
the right target; the three `StatementCheck.lean` examples are as described
(saddle sequence, positivity, value 8 at n = 3); `Challenge.lean` in the tree
is the frozen file.

## The subject

**Whole text, unchanged.** I split `mathematical_subject.md` at its five
path headings and compared every paragraph of each section with the page at
the commit by program (`cmp_subject.py`, scratch). All paragraphs of all five
sections occur verbatim in the page, in page order. The headings are the
paths of the pages the sections were cut from:

- `wiki/problems/group_theory/E1162/_index.md`
- `wiki/problems/group_theory/E1162/claims/2026_12_05_plasma_ai.md`
- `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic.md`
- `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_gaussian_law.md`
- `library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_concentration.md`

**Left out of each page, and whether the review needed it.**

- The problem page keeps its Statement and Formulation. Left out: the
  front matter (including the `parts` list, which the assignment states
  correctly), Status, Source, References, Formalization, Current
  assessment, Scoped deduction and the generated link block. The rule cut
  for a problem page excludes the status field and the Current assessment
  by name. Nothing left out was needed. One sentence kept points outside
  the subject: the Formulation says "Theorem 6 (below)", and the
  theorem is in the Current assessment. The reference is dangling and
  harmless.
- The claim page keeps the Claim and Covers paragraphs. Left out: the
  front matter (scope and claim fields), "Who proved what", "Argument and
  formalization", "Standing" and "Depends on". The rule cut excludes the
  card's own standing and front matter. "Depends on" lists the three
  library result pages and no native claim, so the empty ledger list is
  right. Nothing needed was left out.
- Each result page keeps its Statement section and Source paragraph. Left
  out: the front matter, "Proof pointer", "Read status" and "Bears on".
  "Read status" says the statements were read clause by clause by the
  author's side, which is a review-report sentence the rule excludes.
  "Proof pointer" concerns proofs, which the review does not examine.
  Nothing needed was left out.

**Material kept that a reviewer should not have had.** Only the Claim
paragraph's clause "with proofs that no check here has replayed" is a
status remark. It carries no mathematical content and no verdict. The
report treats it as proof or run history and uses nothing from it. I rule
it immaterial.

**My exposure.** To check the cut I read all five pages in full at the
commit, so I saw their standing text: the claim page's front matter
(`scope: partial`, `claim: answered`), its "Standing" paragraph, "Who proved
what" and "Argument and formalization", the problem page's Status and Current
assessment, and the result pages' "Read status" and "Bears on". I used none of
it in my finding. In particular I did not take the page's `scope: partial` as
evidence for or against the scope I find below.

**`Challenge.lean`.** `cmp` finds the subject's `Challenge.lean` byte for byte
equal to `Challenge.lean` in the external tree.

**Process notes (my own).** The scripts named in this grade (`cmp_rules.py`,
`cmp_subject.py`, `sanity.py`) stayed in my scratch folder outside the corpus.
None is a Lean file and none carries the verdict; the two comparison scripts
only automate a text comparison that anyone can repeat, and `sanity.py` is a
sanity check I do not rely on. I wrote no Lean file, so there is no `util/`
file of mine. I broke the shell rules of this task in small ways, and no
excluded content reached me through them: I listed the report's own folder and the
subject folder once (the listing showed only the report and the subject
files); I ran two empty here-document commands; and I first saved copies of two
rule pages under the harness's temporary folder before moving them into my
scratch folder. The harness also placed the corpus working copy's repository
instruction file in my context; it holds no text about this subject.

## Assignment defects

**D1 (disclosed by the reviewer): "built" tree and compilation.** Sections 3.2
and 3.5 say the extracted tree is built and permit compiling against it. The
tree is unbuilt and the toolchain was not available. This is a defect of the
assignment. The reviewer disclosed it, compared source statements only, and
stated the limit (under "Verdict and grading"). That is sound handling. It
does not leave the verdict unsupported: the review asks what the statements
mean, the assignment assigns the build and the kernel to a separate mechanical
record, and I found no point of meaning that only compiling could settle
beyond the residual elaboration check I name in my own finding.

**D2 (not disclosed by the reviewer): the assignment contradicts itself.** The
question section says "You cannot compile", while sections 3.2 and 3.5 permit
it. The report states only the 3.2 and 3.5 side. The contradiction is a
second assignment defect. Its effect was nil, because the reviewer did not
compile and said so.

**D3 (not disclosed): the Mathlib package folder.** Section 3.3 item 4 puts
the Mathlib and Lean source "in the tree's package folder". An unbuilt tree
has none. The report does not say where its Mathlib root was. I resolved this
by reading the pinned Mathlib source myself: every locator I spot-checked in
the report resolves with the cited line (the `SetLike (Subgroup G)` instance
at `Algebra/Group/Subgroup/Defs.lean` line 317, the `Fintype` and `Finite`
instances at `Data/SetLike/Fintype.lean` lines 24 and 28, the `CoeSort`
instance at `Basic/SetLike/Basic.lean` line 125, the `Field (ZMod p)`
instance at `Algebra/Field/ZMod.lean` line 27, and the binder predicate
lines of `Init/BinderPredicates.lean`). The report's account of the pinned
source is reliable. Not an effect on the verdict.

**D4 (not disclosed): the reviewer's instructions on the unbuilt tree.** The
fact that the reviewer was told in its instructions, outside the assignment,
that the tree is unbuilt is not recorded in the report's independence part.
The message has no mathematical content. The rules allow a decision on what
the reviewer may do to be passed on if it carries no mathematical content. It
is an omission of a fact, not a breach. I rule it immaterial.

**D5 (kept in the subject): the dangling "Theorem 6 (below)"**, and question 3
of the assignment, which states as fact that Sarid's claim counts labeled
subgroups although Sarid's page is outside the subject. The reviewer could
not check the second against the subject; the report says that agreement with
Sarid's count is "as specified in the allowed extract and the challenge's
module description", which is the honest reading. The labeled convention is
the natural meaning of "subgroups of $S_n$" in the Statement, and
`Challenge.lean` fixes it. Immaterial.

None of the defects leaves the verdict unsupported. I read what the defects
left unread (the Mathlib sources) myself.

## Contract, part by part

**Subject and independence.** Present, in one block as the Erdos form has it.
It gives the reviewer's role and facts (fresh context, no part in writing the
page, claim or development, no access to working context), the frozen
subject by repository-relative paths and freeze time, the external source
with its commit and toolchain, the claim's convention (one count per subgroup
of permutations of labeled points), the allowed and the actual reading with
paths, the statement that the frozen files stayed unchanged, and that no
excluded communication or search exposure occurred. It records that name
searches in the pinned libraries showed neighbouring signatures and that the
reviewer stopped at them; that is allowed reading. The model is not
disclosed, which the contract does not require. It adds that no code was
used. It does not record D4, which I rule immaterial.

**(a) Restatement.** Present and thorough. Every definition is unfolded to
imported names: `Fin`, `Equiv.Perm`, `Subgroup` and `Nat.card` (with the
finiteness argument), `ZMod 2` and `Submodule`, `PowerSeries.C`, `X`,
`coeff`, `exp`, `subst`, `Nat.factorial`, `Real.logb`, `Real.sqrt`,
`gaussianReal`, `ENNReal.toReal`, `Set.Iic`, `atTop`, `Tendsto` and `nhds`.
It states the seven targets in ordinary words and keeps every quantifier and
hypothesis. It unfolds `fraction` to a ratio of cardinalities. Adequate.

**(b) Checklist verdicts.** Present and complete. Ten Erdos items, each with a
verdict and a reason; seven canonical failure modes, each marked absent or
inapplicable with a reason; and twelve named patterns (model-class transport,
uniformity, extremal claims, consequence sentences, carried hypotheses,
composition, reproducibility notes, verifier quotations, verdict words,
certified-bracket functions, harness legs, gates over caches), each with a
verdict. I counted all twelve against the rule text. Silence nowhere.

**(c) Weakest steps.** Present, three. (1) The benchmark: the substitution is
well defined, the coefficient equals the explicit finite sum, and $M_n>0$.
(2) The saddle: existence and uniqueness of the positive root for every
$n\ge2$, and the harmless free values at $n=0,1$. (3) The transformed order:
tightness gives the concentration at $3/8$ from the Gaussian law. Each is
rederived in the reviewer's words and composed with the targets. I checked
the algebra (see my finding) and found no error.

**(d) Strongest attack.** Present. It tests whether the difference between
the denominators $M_n$ and $s_n$ breaks a Covers sentence, with witnesses
showing that a lower count does not give a probability limit and that a
shifted CDF satisfies the Gaussian lower inequality. It then tests whether
the proved statements differ from the challenge statements, through the
canonical-family declaration in `FinalAssembly.lean` and the comparator
list. It fails, with reasons. I regard these as serious attempts, though the
first is an attack on the reading of Covers more than on a Lean statement;
the second and the junk-value tests in step (c) cover the Lean side.

**(e) Dependencies, under Premises.** Present. It records that no native
claim is consumed, that there is no pending dependency, batch order or prior
cycle, the explicit assumption of section 2, and the Lean and Mathlib
declarations relied on, by file, with the reading depth (definitions by body,
lemmas by statement, library proofs not audited). The depth is stated once for
all entries, not per entry, which is acceptable.

**Finding on each row and each Covers sentence.** Present: seven rows in
"Seven targets" and seven Covers sentences in "Covers, sentence by sentence",
plus three proposed replacements. Each finding is short. The six questions of
the assignment are answered in substance but not under their own headings:
Q1 in Covers sentence 2 and the closing paragraph of the targets, Q2 in target
3, Q3 in the restatement and the $S_3$ example, Q4 in weakest step 2, Q5 in
the restatement and weakest steps, Q6 in "Seven targets". I take it as a
weakness of form that does not void.

**Verdict and grading.** Present, with the verdict word in full
(**refutation-failed**), limitations, and a statement of what only a compile
could settle. It gives no grading, as the assignment asked.

**Form.** The report names no corpus commit or hash and no machine path, and
names the external commit, as allowed. It is wrapped to about 80 columns.

## Independence and exposure ruling

The reviewer was independent. It reports no excluded communication, and I
found nothing in the report that could only have come from excluded material.
Every fact the report uses comes from the subject, the allowed tree files,
the pinned sources or the rule pages. The content test: the direction of
its attacks (denominator confusion, canonical family, junk values, labeled
count, saddle existence) is the set the assignment's section 1 and six
questions already direct; the strength of its charge does not follow any
verdict, since none was supplied. The only outside input is D4, which is an
instruction without mathematical content. I rule that no exposure is
material. The reviewer used no model-specific or author-specific information.

## The grader's own finding

**Reading depth.** I read `Challenge.lean` (all of it),
`Erdos1162/Statement.lean`, `Solution.lean`, the statements and application
lines of `Erdos1162/FinalAssembly.lean`, `comparator.json` and
`scripts/StatementCheck.lean`. In the Mathlib pin I read
`RingTheory/PowerSeries/Basic.lean` (`PowerSeries` is an `abbrev` for
`MvPowerSeries Unit R`; `coeff`, `C`, `X`, `constantCoeff`),
`RingTheory/PowerSeries/Exp.lean` (`exp A` has coefficient
`algebraMap ℚ A (1 / n !)`),
`RingTheory/PowerSeries/Substitution.lean` (`HasSubst` as nilpotent constant
coefficient, `HasSubst.of_constantCoeff_zero'`, `subst`, `coeff_subst'`),
`RingTheory/MvPowerSeries/Substitution.lean` (`subst` is `eval₂` over the
discrete uniformity, with the dummy value `0` off `HasSubst`),
`Probability/Distributions/Gaussian/Real.lean` (`gaussianReal μ v` is the
density measure for `v ≠ 0`), `Analysis/SpecialFunctions/Log/Base.lean`
(`logb b x := log x / log b`), `Data/SetLike/Fintype.lean`,
`Algebra/Group/Subgroup/Defs.lean`, `Algebra/Field/ZMod.lean` and
`Init/BinderPredicates.lean`. I did not read the definitions of `ZMod`,
`Nat.card` or the filter basics; for those I relied on the report's account
after the locator checks above.

**The four definitions.** `fraction n P` is the number of subgroups of
`Equiv.Perm (Fin n)` with `P`, divided by the number of subgroups, with each
subgroup counted once (the type `Subgroup _` is extensional); the empty
event gives 0. `center n r` is $3\lfloor n/2\rfloor/4+r^2/24-r/8$, with the
floor taken in the naturals and then cast, and every other operation in the
reals. `subgroupCountBenchmark n` is $n!\,G_R\,[y^R]\,(1+y/6)^{\varepsilon}\,
\exp(Q(y))$, with $R=\lfloor n/2\rfloor$, $\varepsilon=n\bmod2$, $G_R$ the
number of all subspaces of $(\mathbb Z/2)^R$ and $Q=y/2+y^2/6+y^4/384$; the
substitution is a genuine composition because $Q$ has zero constant term, so
the dummy value `0` of `subst` is not reached and `coeff_subst'` gives the
finite sum $\sum_{k\le R}\frac1{k!}[y^R]Q^k$. `SubgroupCountingAsymptotic` is
$s_n/M_n\to1$. The four bodies in `Erdos1162/Statement.lean` are identical to
those in `Challenge.lean` (`diff` of the two line ranges prints nothing).

**Numbers.** I computed $M_n$ exactly for $n\le 8$ with a small script
(`sanity.py`, scratch, not relied on, no Lean): 1, 1, 2, 8, 35, 225, 1200,
12320, 107870. $M_3=8$ agrees with my hand computation and with the
`StatementCheck.lean` example. The same script counted the labeled subgroups
of $S_n$ for $n\le5$ by brute force: 1, 1, 2, 6, 30, 156. So $M_n$ is
the right size against the labeled count and far from a count of conjugacy
classes ($S_5$ has 19 classes of subgroups against 156 subgroups and
$M_5=225$). Small $n$ prove nothing about the limit; they test the
convention and the reading of the coefficient.

**Attacks I made that the report did not.**

1. *Truncating division.* The risk: `1 / n !` in `exp` or the numerals
   `1/6`, `1/2`, `1/384`, `3/8`, `3 * … / 4` could elaborate as natural
   division and become 0. `exp A` sets `algebraMap ℚ A (1 / n !)`, a rational
   argument, so the division is rational. In `Challenge.lean` each constant
   is either ascribed `: ℝ` or sits beside a real leaf in an arithmetic
   expression, which Lean elaborates by coercing the leaves into the real
   numbers. The one natural division, `n / 2`, is ascribed `: ℕ` on purpose.
   Result: no truncation. Failed.
2. *Name capture by the extra `open`.* `Challenge.lean` opens
   `ProbabilityTheory`, while `Statement.lean` does not. I searched the 107
   Mathlib files that open `namespace ProbabilityTheory` for a declaration
   named `exp`, `C`, `X`, `coeff`, `center`, `fraction`, `subst` or `logb`
   and found none (only binder names such as `X`). Failed. This was asserted
   but not shown in the report.
3. *The dummy value of `subst`.* If the substituent failed `HasSubst`, the
   benchmark would be 0 and the ratio would be junk. `HasSubst` is
   `IsNilpotent (constantCoeff a)`; $Q$ has constant coefficient 0. Failed.
4. *Vacuous hypotheses.* `hpos` and `hsaddle` are satisfiable: with
   $F(x)=x/2+x^2/3+x^4/96$ we have $F(0)=0<R<F(2R)$ for $R\ge1$, $F$ is
   continuous and strictly increasing on $x\ge0$, so a unique positive root
   exists for every $n\ge2$; the values at $n=0,1$ are free and the
   statements impose nothing there. The conditional targets take
   `hcount : SubgroupCountingAsymptotic`, which is the type of the first
   target; the conditional forms are therefore not vacuous and are
   discharged by the count target. Failed.
5. *Challenge against Solution.* I read the seven headers of `Solution.lean`
   against `Challenge.lean`: they are the same text, except for the lack of
   `open PowerSeries` in `Solution.lean`, which none of the seven headers uses
   (they reach `exp`, `C`, `X` and `coeff` only through the shared
   `subgroupCountBenchmark`). `Solution.lean` imports `FinalAssembly`, whose
   `_proved` theorems have the same types. The `canonical_` Gaussian
   theorem restricts to the image of an embedding; it is not in
   `comparator.json`, which lists exactly the seven targets, so it is not a
   target. Failed. This agrees with the report's attack.
6. *Order of the limit and the eventual quantifier.* Each limit and each
   eventual statement fixes $t$, $\delta$ or $\eta$ first, as the claim says,
   and `∀ᶠ n in atTop` is "for all $n\ge N$". Failed.

**The report's attacks that it says failed.** I checked each: the
lower-count-versus-probability witnesses are correct (a population of $2m$
with $m$ good meets every lower bound $(1-\delta)m$ while the fraction is
$1/2$; $t\mapsto\Phi(t+1)$ satisfies the Gaussian lower inequality); the
canonical-family declaration does restrict the population and is not
listed; the definitions agree. The algebra of the weakest steps is right:
the term formula $1/(2^a6^{b+j}384^c\,a!\,b!\,c!)$ for $j+a+2b+4c=R$, the
count $\prod_{i<d}(2^R-2^i)/(2^d-2^i)$ of $d$-dimensional subspaces, the
bound $r_n^4\le96R\le48n$ giving $r_n/n\to0$ and $\sigma_n/n\to0$, and
$\mu_n/n\to3/8$.

**Row by row.** Each of the seven targets states its row of the claim
faithfully: same objects (subgroups of the labeled symmetric group, each
once), same quantifiers (limit in $n$ for fixed $t$, $\delta$, $\eta$), same
hypotheses (`hpos` and `hsaddle` on $n\ge2$ only for the three Gaussian
targets; `hcount` for rows 5 and 7), same constants ($1/6$, $1/2$, $1/384$,
$3/4$, $1/24$, $1/8$, $\sqrt{24}$, $3/8$), same exceptional cases (free
values at $n=0,1$, which cannot affect an eventual or limit statement), and
the same direction of every inequality (non-strict in the Gaussian event,
strict in the concentration event).

**Covers sentence by sentence.**

1. First-question sentence: true.
2. "The two count theorems bear on it: they state $s_n\sim M_n$ ...": true of
   the first count theorem; the second states only the lower half. As a
   statement about the pair it is imprecise.
3. The exclusions of Sarid's rate and approximations: true; no target states
   them.
4. Second-question sentence and its reading: true to the page's Formulation.
5. "the three order-law theorems ... state that the standardized ... converges
   in distribution": true of the first, true of the third as an implication
   whose hypothesis is the first count target, and not true of the second
   (a lower count). Imprecise for the triple.
6. Concentration sentence: accurate with its own qualifier "in the conditional
   and lower-count forms above"; only the conditional target has a probability
   limit as its conclusion.
7. Exclusions (no rate, no local limit theorem, no counts up to conjugacy or
   isomorphism): true of the seven targets.

No sentence is false of the targets. Sentences 2 and 5 are imprecise as
written because "they state" attaches the full limit to a group that holds a
lower-count theorem.

**Scope against the problem's Statement.** I find the claim **full**, under
the readings stated here, and the parts are settled as follows.

- `asymptotic_formula`: settled by `Erdos1162.subgroup_count_asymptotic`
  alone. It gives $s_n/M_n\to1$ with $M_n$ an explicit finite expression, a
  function of $n$ alone that is defined without reference to $s_n$ and is
  computable (an exact finite sum, as the report and my numbers show). That is
  an asymptotic formula in the literal sense of the problem's wording. It is
  not a closed form in elementary functions of $n$, and it has no error term;
  the problem's Statement asks for neither. If a reader required a closed
  form, the part would be partial; the Statement does not. `…_benchmark_lower`
  is the lower half of this limit and settles nothing alone.
- `order_statistics`: settled by `Erdos1162.subgroup_order_gaussian` alone,
  under the page's Formulation: a limit law, in distribution, for the order of
  a uniformly random subgroup, with the centering $\mu_n$ and scale $\sigma_n$
  determined by the positive root of the stated quartic. Under the bare
  wording ("any statistical theorem on their order") the same theorem answers
  yes. `…_gaussian_of_counting_asymptotic` is the same limit given the first
  count target, which is itself a target, so it settles the part by that
  composition and is no further statement. `…_order_count_lower` and
  `…_concentration_count_lower` are lower counts and settle neither part
  alone. `…_concentration_of_counting_asymptotic` gives $\log_2|H|/n\to3/8$ in
  probability, given the first count target. It would answer the bare
  wording, and under the Formulation it is a degenerate limit and is weaker
  than the Gaussian law; the unconditional concentration is not a target.

**The one point only compiling could settle.** The meaning of every target
follows from reading, but the elaborated terms (the coercion placement and
the implicit arguments of `PowerSeries.subst` and `exp`) are facts the Lean
elaborator fixes. One would compile `Challenge.lean` and run, in a file that
imports it, `set_option pp.explicit true in #print
Erdos1162.subgroupCountBenchmark` and `set_option pp.explicit true in #check
@Erdos1162.subgroup_order_concentration_count_lower`, and
`example : Erdos1162.subgroupCountBenchmark 3 = 8` as `StatementCheck.lean`
does. If the output shows rational division in `exp`, real division for the
numerals, natural division only for `n / 2` and `n % 2`, `subst` at
`τ := Unit`, `S := ℝ`, and the example holds, my reading is confirmed. A
natural-number `3 / 8` or `1 / 6` would refute row 6 or the benchmark; a
non-computing example would show the dummy value of `subst`. I have given
reasons above why neither can occur; I could not confirm them mechanically.
The mechanical equality of the elaborated challenge and solution statements is
the mechanical record's matter, as the assignment says.

## Rulings on the report's findings and limits

- **F1, each of the seven targets is faithful to its row.** Accepted, per the
  row-by-row finding above.
- **F2, full scope against the Statement on either reading.** Accepted, with
  the qualification in my scope finding: "asymptotic formula" is read as a
  relative limit against an explicit, non-closed-form leading term with no
  rate. The report's wording "No assumption about a preferred elementary
  expression ... occurs in the question" is accepted as the report's own
  answer to question 1.
- **F3, Covers is supported collectively, with three sentences to sharpen.**
  Accepted. I find sentences 2 and 5 imprecise as written, and the report's
  third replacement correct in substance. I give my own replacements below.
- **F4, $M_n>0$, saddle uniqueness, concentration consequence.** Accepted; I
  rechecked each.
- **F5, the strongest attack failed.** Accepted. The attack is on Covers
  more than on a Lean statement; the report's other attacks cover the Lean
  side.
- **F6, the canonical-family declaration is not a target.** Accepted.
- **L1, mechanical equality of challenge and solution is not decided by
  reading.** Accepted as a limit, and it is the mechanical record's matter.
- **L2, proofs, replay, priority, numerical tiers and public acceptance are
  outside the review.** Accepted.
- **L3, the check against Sarid's count is against the supplied
  specification only.** Accepted.
- **The statement that no remaining question requires evaluating a Lean
  term.** Accepted for the verdict; I would put it as "none that could change
  a finding", since elaboration facts are in the end a compiler's. See the
  residual check above.

**What follows for the page.** The imprecision in Covers sentences 2 and 5
should be corrected, and sentence 6 is sharpened to match. The replacements
below are word for word. I have written them in the Covers paragraph's own
wording and chosen "answers it" only where the target alone, as I find above,
settles the part. Sentence 6 is accurate as written; its replacement only
makes the order of the two theorems explicit.

Sentence 2 now reads:

> The two count theorems bear on it: they state $s_n\sim M_n$, a relative
> limit against a leading term defined by a coefficient extraction, with no
> rate of convergence.

Replace it with:

> The first count theorem answers it in the sense of a relative limit: it
> states $s_n\sim M_n$ against a leading term defined by a coefficient
> extraction, with no rate of convergence, and the second states the lower
> half of that limit.

Sentence 5 now reads:

> Under that reading the three order-law theorems bear on it: they state that
> the standardized $\log_2|H|$ converges in distribution to the standard
> normal law, as convergence of the distribution function at every real
> threshold, with an explicit centering and scale.

Replace it with:

> Under that reading the first order-law theorem answers it: it states that
> the standardized $\log_2|H|$ converges in distribution to the standard
> normal law, as convergence of the distribution function at every real
> threshold, with an explicit centering and scale. The second states a lower
> count at each threshold, and the third states the same limit with
> $s_n/M_n\to1$ as a hypothesis.

Sentence 6 now reads:

> The two concentration theorems state the weaker law $\log_2|H|/n\to3/8$ in
> probability, in the conditional and lower-count forms above.

Replace it with:

> The first concentration theorem states a lower count, and the second states
> the weaker law $\log_2|H|/n\to3/8$ in probability, given $s_n/M_n\to1$.

I do not adopt the report's first replacement as written ("gives the requested
asymptotic formula"), because it drops the reading under which the relative
limit is the asked-for formula. I do not require the report's other two
wordings.

The front matter of the claim page reads `scope: partial`. This grade finds
the scope full under the readings above. The line should become
`scope: full` only when the claim is accepted, which this grade does not do:
acceptance also needs the replay receipt and sits with the claim card, under
"A separate Lean formalization". I make no change to the front matter a
condition of the verdict.

## Disagreements with the report

1. **Covers sentences 2 and 5.** The report finds them correct "collectively";
   I find them imprecise as written (a lower-count theorem is grouped under
   "they state"). We agree that none is false of the targets.
2. **The first proposed replacement.** The report's wording says the limit
   "gives the requested asymptotic formula" with no reading attached. I keep
   the reading in the sentence.
3. **Completeness of the assignment-defect disclosure.** The report discloses
   the built-tree defect and omits the contradiction with "You cannot
   compile" (D2), the package-folder defect (D3) and the instruction on the
   unbuilt tree (D4). All are immaterial.
4. **The six questions.** The report answers them in substance but gives no
   headed answer to each. Question 1 gets a brief answer. I do not void on
   form.
5. **The extra `open`.** The report says `open ProbabilityTheory` changes none
   of the four definitions without showing it. I checked and agree.
6. **Confidence on compiling.** The report says no question requires evaluating
   a Lean term. I would say none that could change a finding; the elaboration
   check I name is a residual confirmation.

I otherwise agree with the report's findings, checklist, derivations and
verdict.

## Grade

**Pass.** The report meets the whole contract: every part is present and does
what the contract asks, the checklist is explicit on all items, the attacks
are serious, and there is no contamination. The assignment defects are
resolved and none leaves the verdict unsupported.

**Verdict accepted: refutation-failed.** In the words of the assignment's
section 4.6: every target states its part of the claim faithfully, and the
Covers paragraph survives the attacks, subject to the wording corrections
above, which fix imprecision and not falsehood.

**The correction.** The three Covers replacements above, made word for word,
leave this verdict in force: they change no Lean statement and no Claim
paragraph. The claim page keeps its own standing; this grade is the graded
statement review that "A separate Lean formalization" asks for, and the
replay receipt remains a separate requirement.

## Accepted judgment

This grade accepts that each of the seven Lean targets in `Challenge.lean`
states what its row of the claim says: the objects are the labeled
subgroups of $S_n$ each counted once; the benchmark $M_n$ is the stated
coefficient expression; the Gaussian event, the concentration event and the
saddle conditions are as the Claim writes them; and the conditional targets
take a hypothesis that another target proves. It accepts that the claim is
**full** against the problem's Statement: `subgroup_count_asymptotic` settles
`asymptotic_formula`, read as a relative limit against an explicit finite
leading term, and `subgroup_order_gaussian` settles `order_statistics`, under
the page's Formulation and under the bare wording. The lower-count targets
settle neither part alone; the two conditional targets add the same limit and
the weaker concentration given the count target.

It does not say that any proof is correct, which is the mechanical record's
subject. It does not say the result is new or whose it is, accepts no written
proof, asserts no numerical tier, and does not accept the claim: the claim
stays `claimed` until its replay receipt is filed. It does not cover the
elaboration check named above, which I could not run. It covers the claim text
as frozen, and the Covers wording as corrected above.
