---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_second
title: "Grade: statement-fidelity review of the Problem 1163 targets (second grade)"
desc: |
  A second grade, kept beside the grade of record, of the statement-fidelity
  report on the seven Problem 1163 targets: pass, with the verdict
  refutation-failed accepted and the claim found partial; it asks for three
  changes of wording, one of them on a result page.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Grade: statement-fidelity review of the Problem 1163 targets (second grade)

***

## Subject and independence

**Grader.** I am a second grader, in a fresh context, given only the grading
task and five facts about the machine it ran on. I did not write the report,
the pages it reviews, the Lean development or the frozen subject, and I took
no part in preparing any of them. Another grader, the grader of record, grades
the same report separately. I did not read that grade and did not look for it.

**Model and disclosure.** I run on the model Claude Fable 5.2. The external
source's own metadata says that this model, with another, "checked the
statements against the problem and its sources, organized the module layout,
contributed to the README, blueprint, and metadata, and ran the verification"
of the development under review. This context is fresh. It has no access to
that work, to its notes or to its conclusions. I rule on what this means under
"Independence and exposure ruling".

**Date.** Examined on 2026-12-05 UTC.

**What was graded.** The report

- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/review.md`

against the assignment

- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/statement_fidelity/assignment.md`

**The reviewed subject.** Frozen at 2026-12-05T05:47:42Z:

- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/statement_fidelity/Challenge.lean`

**The external source.** The public repository `plasma-ai/erdos-1163` at
commit `80c3d80830119affc30399d66dcc2e5b91eec7b9`, on Lean and Mathlib
`v4.35.0`.

**What I read.** The grading task, the report, the assignment and the two
subject files. The three rule pages as they stood at the freeze:
`docs/verification.md` in full, `docs/anatomy.md` sections "Tiers" and
"Problems and claims", and `docs/lean_authoring.md` sections "Statement
fidelity and data discipline" and "Statement fidelity and validation". The
five pages that `mathematical_subject.md` names in its headings, as they stood
at the freeze, for the check of the subject only. In the external tree:
`Challenge.lean`, `Solution.lean`, `Erdos1163/Statement.lean` and
`Erdos1163/PalomarOrderModel.lean`. In the Mathlib and Lean core sources at
`v4.35.0`: the files listed under "The grader's own finding". The report names
no support file, and I read none.

**Conditions.** The copy of the external tree I was given is extracted and
not built. I ran no Lean command and compiled nothing. The Mathlib source I
read is a separate copy of `v4.35.0`, not a folder of the tree. Every ruling
here is made by reading. The points that only a compile would settle are
listed under "The grader's own finding", each with what one would compile and
what each outcome would mean.

## The assignment

**The seven items of "Independence and the assignment".** All seven are
present.

1. Refutation charge: section 1, with six named ways to break the claim.
2. Claim statement, convention and consumed ledger rows: section 2. The claim
   is the Claim and Covers paragraphs of the subject. A table says which
   target carries which part. The conventions are left to the Lean files. The
   consumed rows are given as none, derived from the frozen bytes, with the
   instruction to disclose an omission. I confirm the list: the two
   paragraphs name no native claim.
3. Exact subject: sections 3.1 to 3.5, with repository-relative paths, the
   freeze time, an extraction built by the commissioner, the read set and the
   exclusions. The assignment names the freeze by its time and gives no
   commit, as a tracked record must. The commit that the `git show` commands
   of section 3.3 need therefore reached the reviewer outside the assignment.
4. Checklist and report contract: sections 4.1 to 4.4, complete.
5. Durable home: section 5.
6. Dependency standing: section 6, which says that no corpus claim is
   consumed.
7. Batch leg and second cycle: section 7, which says that this is neither.

**The exclusions.** The assignment supplies no private plan, no motivating
narrative, no account of why the claim should be true, no sibling verdict and
no approach information. It says that a separate mechanical record covers the
build and the kernel, and gives no result of that record.

**Sections 4.1 to 4.6 against the rule pages.** I compared each section line
by line with the rule page at the freeze.

- 4.1 is the whole of "Report contract — void if any part is missing", 64
  lines, identical.
- 4.2 is the whole of "Audit checklist — the canonical failure modes", 94
  lines, identical.
- 4.3 is the whole of the Erdos-specific "Whole-claim report", 28 lines,
  identical.
- 4.4 is the whole of the Erdos-specific "Audit checklist", 32 lines,
  identical.
- 4.5 is the first paragraph of "Statement fidelity and validation" in
  `docs/lean_authoring.md`, 9 lines, identical, and the section says that it
  copies only that paragraph.
- 4.6 copies three paragraphs word for word: two from "Grading and claim
  standing" and one from "Durable reports and current standing". The first
  two are not adjacent in the rule page. Two paragraphs lie between them, on
  stale standing and on the grading of a refutation, and the assignment runs
  the two copied paragraphs together without marking the gap. Neither omitted
  paragraph bears on the verdict words. The last paragraph of 4.6 is the
  assignment's own and says so ("Here the words mean this").

**Neutrality.** The descriptions of the subject are neutral in substance.
Three places are not fully neutral, and none of them advocates for the claim.

- The opening says that the development "proves them in `Solution.lean`".
  Whether the proofs hold is the mechanical record's subject, and the review
  did not depend on it.
- "What is not the claim" says that no target states the order law for
  randomly generated subgroups. That is a conclusion the reviewer was also
  asked to reach, in question 7. It is easy to check, and the report checked
  it.
- Questions 3 and 5 name particular places to attack: the zeroth power, the
  sequence $r$, the degrees $0$ and $1$, the local instance. This directs the
  attack. It does not tell the reviewer what to conclude.

**Facts stated about the subject.** The mathematical facts are right: the
table rows match the Claim items, `Challenge.lean` imports Mathlib alone, and
`goodOrder` allows the zeroth power. These statements of fact are wrong, or
could not be checked by me:

- Section 3.2 calls the tree "an extracted, built copy", and section 3.5
  offers compiling "against the built tree". The tree was not built. The
  assignment's own opening says so ("the copy of the tree you are given has
  not been built"), so the assignment contradicts itself.
- Section 3.3, item 4, places the Mathlib and Lean core sources "in the
  tree's package folder". The Mathlib source was not there, and the core
  source is never there: it is kept with the toolchain.
- Section 5 tells the reviewer to write the report at its path in the corpus.
  I was told that the reviewer's session could not write in the corpus and
  that the report was copied to that path unchanged.
- The assignment speaks of the separate mechanical record in the present
  tense. I may not read that record, so I cannot say whether it existed when
  the review ran.

## The subject

**Text.** Each of the five sections of `mathematical_subject.md` is the text
of the page it names, at the freeze, unchanged and in one piece. I checked
this by exact comparison of lines.

What was kept and what was left out, page by page:

- `wiki/problems/group_theory/E1163/_index.md`. Kept: the Statement
  paragraph. Left out: the front matter, Status, Source, References,
  Formalization, Current assessment, Scoped deduction and the library links.
- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/_index.md`.
  Kept: the paragraph "Readings of Problem 1163". Left out: the front matter,
  the citation, the authorship and model credits, the licenses and vendoring,
  Results and scope, Who proved what, Method and formal evidence, the read
  status and the two Bears-on items.
- `wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`. Kept:
  Claim and Covers. Left out: the front matter, Who proved what, Argument and
  formalization, Standing and Depends on.
- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws.md`.
  Kept: the statement, the finite law, the scope paragraph and the Lean
  paragraph. Left out: the front matter, Proof pointer, Read status and Bears
  on.
- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/distinct_order_count.md`.
  Kept: the statement, the scope paragraph and the Lean paragraph. Left out:
  the front matter, Proof pointer, Read status and Bears on.

**Was anything left out that the review needed?** No.

- The problem page's own list of the three readings was left out. The source
  card's paragraph, which was kept, gives the same three readings in the same
  words, and says as the problem page does that the page adopts none.
- The claim page's front matter was left out, as the cut requires. The review
  was asked whether the claim is full or partial, and the Covers paragraph
  states the scope. The review was not asked about the claim's front-matter
  value, and this grade does not cover it.
- The proof pointers were left out. A statement review does not need them.
- Nothing left out would have let the reviewer check the clause "no Lean file
  of the repository states it". Only the tree can settle that clause.

**Was anything kept that a reviewer should not have had?** No. Nothing kept is
standing, acceptance or review-report text. Two kinds of kept text deserve a
note. The "Lean." paragraphs of the two result pages are the pages' own
account of how the Lean renders the statements, which is the very
correspondence under review. The "Scope of the statements" paragraph carries
the page's argument that the saddle equation has one positive root. Both are
part of the result pages' statement text, which question 1 compares with the
targets, so the cut admits them. They could anchor a reviewer. I apply the
content test to that risk under "Independence and exposure ruling".

**`Challenge.lean`.** The subject's `Challenge.lean` is byte for byte the
`Challenge.lean` of the external tree I was given.

**My exposure.** To make this check I read the five pages in full. They hold
standing text: that the claim is `claimed`, that no replay and no statement
review was filed, the credits, the models named by the source, the proof
pointers and the pages' own "Bears on" assessments. I record this as my
exposure and use none of it in my finding on the targets.

## Assignment defects

**A. The tree was not built and nothing could be compiled (disclosed).** This
is a defect, and the assignment also contradicts itself on it. The reviewer
disclosed it, reviewed by reading, and said what a compile would check. That
handling is sound, and the assignment's opening asks for exactly it. The
defect does not leave the verdict unsupported. The meaning of each target is
fixed by its text and by the Mathlib definitions it reaches. I found one point
where a compile would confirm what reading already settles (the real division
in the weight of the model), and one point that belongs to the mechanical
record (that the definitions in the proof modules are the definitions of
`Challenge.lean`). Both are set out under "The grader's own finding".

**B. The location of the Mathlib and core sources (not disclosed).** This is
a defect, and a small one. The report should have said where it read these
sources. It names each file by its path under the source root. I checked that
all 55 Mathlib files and all 5 core files it names exist at `v4.35.0`. By a
search for each name, I checked that each declaration it names occurs in the
file it gives; `Pi.add_apply` occurs as the additive form of `mul_apply`, as
the report says. The defect does not touch the verdict.

**C. The report could not be written at its path (not disclosed).** On what I
was told, this is a defect: the assignment directs an act the session could
not perform. The report does not mention it. It does not touch the
mathematics. It leaves one limit: that the file at the path is the reviewer's
text unchanged rests on the commissioner's statement, which I cannot check.

**D. The read set cannot decide one clause of Covers (disclosed as a limit).**
Section 2 asks for a finding on every asserting sentence of Covers. Sentence
6 says that no Lean file of the repository states the random-generation law.
Section 3.3 allows four of the tree's Lean files. This is a defect. The
reviewer handled it soundly: the report says that the clause is unverified and
proposes a narrower sentence. I did not read the other Lean files to resolve
it, because my own read set excludes them and I kept to it. I resolve it
differently: the clause is narrowed on the page to what was read (see
"Grade"), and the verdict does not cover the wider clause.

**E. Instructions outside the assignment.** The rules give the reviewer only
its assignment. This reviewer also had operating instructions, which the
assignment itself refers to for the tree's location. On what I was told, they
said where the files were and that the tree was not built. I did not see
them. As described, they carry a decision on what the reviewer may read and no
mathematical content, which the rules allow. I rule on that description and
cannot go beyond it.

**F. Smaller points.** The unmarked gap in section 4.6, the words "proves
them", and the conclusion stated in advance in "What is not the claim". Each
is a blemish, and none affects the verdict.

**Consumed rows.** No consumed row is omitted. The report did not need to
disclose one.

## Contract, part by part

- **Subject block.** Present, and it does what is asked: the reviewer's role
  and independence facts, the two frozen paths with the freeze time, the
  external source as section 3.2 names it, the scope and convention, the
  examination date, and the statement that all reasoning is in the report.
- **Independence.** Present inside "Subject and independence". It records the
  fresh context, the allowed and actual reading, that the frozen text stayed
  unchanged, and that no excluded communication or search occurred. It omits
  where the Mathlib sources were read and that the report was written
  elsewhere (defects B and C). It discloses no model, which the rules allow.
- **Restatement.** Present. It unfolds the six definitions and the seven
  targets to imported names and states each target in ordinary words. One
  step is asserted and not examined: that the factor `(1 / 6) ^ p.2.toNat` is
  a real power. I examined it, and the report's formula is right.
- **Checklist.** Present and complete: ten Erdos items, seven shared failure
  modes and twelve named patterns, each with a verdict or a reason for not
  applying. There is no silent item.
- **Weakest steps.** Present: three, each rederived. I checked the three
  derivations and their arithmetic.
- **Strongest attack.** Present, and it is a real attack: it tries to break
  "only item 2 excludes them" from item 4 alone and from item 3 alone, and
  both deductions are correct.
- **Premises.** Present: the explicit assumption of section 2, that no corpus
  claim is consumed, the register of Lean and Mathlib declarations with the
  reading depth, and the literature taken as supplied.
- **Findings on the table rows.** Present: one finding for each of the seven
  rows.
- **Findings on Covers.** Present: one finding for each of the seven
  asserting sentences, with two proposed replacements.
- **Verdict and limitations.** Present: **refutation-failed**, written in
  full, with the limits (no compile, no build, kernel or proof audit, no tier,
  one clause unverified, the literature taken as supplied).

No part is missing.

## Independence and exposure ruling

**The reviewer.** The report states a fresh context, no part in writing the
claim, the problem page or the Lean development, and no sight of their
authors' context. I have no evidence against this and no means to check it
beyond the report and what I was told. The report discloses no exposure to
excluded text. It discloses that proof lines were visible in the permitted
Lean files and played no part.

The content test:

- Nothing in the report could only have come from excluded material. Every
  fact it uses about the source is in the subject, in the four permitted Lean
  files or in the Mathlib and core sources. Its statements about the README
  and about Dixon's theorem repeat the subject and the assignment.
- The direction of its attacks followed the assignment's questions, which is
  proper, and went past them: the example of order $18$ in $S_9$, the values
  of $M_3$ and $M_4$, the labelled count against the conjugacy-class count in
  $S_3$, and the deductions from items 3 and 4 that are its strongest attack.
  None of these is in the subject.
- The kept "Lean." and scope paragraphs did not decide the report's reading.
  The report unfolds below them, to the Mathlib definitions, and it corrects
  the subject on one point the pages get wrong or leave loose (the word
  "only").
- The strength of the charge was not lowered. The report reaches
  **refutation-failed** only after stating two corrections to the page.

Ruling: the reviewer qualifies as independent, and no exposure needs a
materiality ruling. Defect E is the one limit: I rule on the operating
instructions as they were described to me.

**The grader.** My facts are stated at the top. My exposures:

1. The five pages in full, with their standing text, for the check of the
   subject. One left-out paragraph describes $M_n$ by conditioned Poisson
   variables. After reading it I checked, from the formula of `Challenge.lean`
   alone, that the saddle equation of target 3 is the mean constraint of that
   description. That check concerns whether targets 3 and 4 cohere, which is
   outside statement fidelity, and its idea came from excluded text. I count
   it as no attack and rest no ruling on it.
2. The corpus's root instruction file reached my context without my asking,
   when I opened files of the working tree. It holds general rules and
   nothing about this subject.
3. Proof text visible in the permitted Lean files. I did not audit it and
   rest nothing on it.
4. What the commissioner told me about the reviewer's session (defects C and
   E).

**The model disclosure, weighed.** The rules qualify a grader by fresh
context, isolation and the disclosed model. They do not bar a model. The
disclosure is this: the model that grades here is named by the source as one
of two that checked these statements for the source's authors. That is a risk
of shared blind spots, not a breach of context: nothing of that earlier work
reached me. I hold that I qualify under the rule. I cannot be the last judge
of my own independence, so the owner should weigh the overlap, and may want a
grade from a different model. To limit the risk, each ruling below rests on
quoted source text or on a derivation written out here, which a reader can
check.

## The grader's own finding

**What I read for it.** `Challenge.lean` in full. In the tree, the seven
statements of `Solution.lean`, the five definitions of
`Erdos1163/Statement.lean`, and the definition and the lemma statement of
`Erdos1163/PalomarOrderModel.lean`. In Mathlib (paths under `Mathlib/`), the
defining lines and docstrings of:

- `SetTheory/Cardinal/Finite.lean`: `Nat.card`.
- `Data/Set/Card.lean`: `Set.encard`, `Set.ncard`.
- `Data/Nat/PrimeFin.lean`: `Nat.primeFactors`, `mem_primeFactors`,
  `primeFactors_zero`, `primeFactors_one`.
- `Data/Nat/Factorization/Defs.lean`: `Nat.factorization`,
  `primeFactorsList_count_eq`.
- `Analysis/SpecialFunctions/Log/Basic.lean`: `Real.log`, `log_zero`.
- `Analysis/Real/Sqrt.lean`: `Real.sqrt`, `sqrt_eq_zero_of_nonpos`.
- `Probability/Distributions/Gaussian/Real.lean`: `gaussianPDFReal`,
  `gaussianPDF`, `gaussianReal`.
- `Basic/ENNReal/Basic.lean`: `ENNReal.toReal`.
- `LinearAlgebra/Dimension/Finrank.lean`: `Module.finrank`, and
  `LinearAlgebra/Dimension/Basic.lean`: `Module.rank`.
- `Data/ZMod/Defs.lean`: `ZMod`, `ZMod.commRing`, and
  `Algebra/Field/ZMod.lean`: the field instance.
- `Algebra/Ring/Defs.lean`: `Ring`, with its parent `AddCommGroup`.
- `Data/Finset/Prod.lean`: `Finset.product` and its `×ˢ` instance.
- `Order/Filter/AtTopBot/Defs.lean`: `atTop`, and
  `Order/Interval/Set/Defs.lean`: `Set.Iic`.
- `Algebra/Group/Subgroup/Defs.lean`: `Subgroup`, and
  `Algebra/Group/Subgroup/Finite.lean`: the finiteness instance.

In Lean core (paths under the core source root): `Init/Data/Bool.lean`
(`Bool.toNat`), `Init/Notation.lean` (the macros for `*`, `/` and `^`) and
`Lean/Elab/Extra.lean` (the operator elaborator). For `Filter.Tendsto`,
`nhds`, `Equiv.Perm`, `Finset.range`, `Finset.filter` and `Finset.sum` I
relied on their standard meaning and confirmed only that the file and the
declaration exist.

**The definitions.** Write $\mathcal S_n$ for the type
`Subgroup (Equiv.Perm (Fin n))`, a finite type with at least one element.

- `fraction n P` is $\#\{H\in\mathcal S_n:P(H)\}/\#\mathcal S_n$ as a real
  number. The numerator carries the ascription `: ℝ`, so the division is the
  real one and not the natural-number one.
- `goodOrder n m` is $\exists k\in\mathbb N,\ m=c_n2^k$, with $c_n=1$ for
  even $n$ and $3$ for odd $n$, and $k=0$ allowed.
- `exponentCenter n r` is $3R/4+r^2/24-r/8$ with $R=\lfloor n/2\rfloor$: the
  quotient `n / 2` is taken in the naturals and then cast.
- `attainableOrders n` is the set of values of $|H|$, and `logCount n` is the
  real logarithm of its number of elements. The set is finite, so `ncard` is
  its true size.
- `orderModelProbability n A` is the formula of the page. I unfold it under
  row 4.

**Row 1, `uniform_subgroup_order`.** The target says that
$\Pr_n(\exists k\ge0,\ |H|=c_n2^k)\to1$ along all $n$. This is Claim item 1
and order laws item 1. Faithful.

**Row 2, `uniform_subgroup_prime_factors`.** `Nat.primeFactors m` is the set
of primes dividing $m$ for $m\ne0$, and an order is never $0$. The target
says that the probability that this set equals $\{2\}$ (even $n$) or
$\{2,3\}$ (odd $n$) tends to $1$. This is Claim item 2 and order laws item 2.
Faithful.

**Row 3, `uniform_subgroup_exponent_gaussian`.** The target says: there is a
real sequence $r$ with $r_n>0$ and $R=r_n/2+r_n^2/3+r_n^4/96$ for every
$n\ge2$, such that for every real $t$ the probability of
$(v_2(|H|)-\mu_n)/\sigma_n\le t$ tends to the measure that `gaussianReal 0 1`
gives to $(-\infty,t]$. Here `factorization 2` is the multiplicity of $2$,
$\mu_n$ is `exponentCenter n (r n)`, and $\sigma_n=r_n/\sqrt{24}$.
`gaussianReal 0 1` has mean $0$ and variance $1$, with density
$e^{-x^2/2}/\sqrt{2\pi}$, so the limit is $\Phi(t)$. The sequence is chosen
once, before $t$. This is Claim item 3 and order laws item 3. Faithful.

**Row 4, `uniform_subgroup_order_total_variation_model`.** The target says:
for every $\varepsilon>0$, for all large $n$, for every set $A$ of naturals,
$|\Pr_n(|H|\in A)-M_n(A)|<\varepsilon$. The threshold depends on
$\varepsilon$ alone. In the model:

- A profile is `((((b, v), a), e), s)`. The projections are `p.1.1.1.1` for
  $b$, `p.1.1.1.2` for $v$, `p.1.1.2` for $a$, `p.1.2` for $e$ and `p.2` for
  $s$.
- The filter keeps the profiles with $a+2(b+v)+s+4e=R$ and with $s$ true only
  when $n$ is odd. Each of $b,v,a,e$ ranges over $0,\dots,R$, which the
  equation already forces.
- The weight is the product of $(1/8)^b/b!$, $(1/24)^v/v!$, $(1/2)^a/a!$,
  $(1/384)^e/e!$ and $(1/6)^s$: `w 8` is applied to $b$, `w 24` to $v$,
  `w 2` to $a$ and `w 384` to $e$.
- `U` is the type of submodules of `Fin R → ZMod 2` over `ZMod 2`, that is,
  the linear subspaces of $\mathbb F_2^{\,R}$, and `Module.finrank` is the
  dimension.
- The value is the weighted average, over the profiles, of the share of
  subspaces $u$ with $2^{\dim u+b+e}3^s\in A$, divided by the total weight.

This is Claim item 4 and the finite law of the result page, coordinate for
coordinate. Faithful.

**Rows 5 to 7.** With $f(n)=\sqrt{n/\log n}$, computed in the reals with
`Real.log` of the cast of $n$: row 5 says that for some $N$ and all $n\ge N$,
$\frac{(\log2)^2}{4}f(n)\le\log|D_n|$; row 6 that for some $C>0$ and some $N$,
$\log|D_n|\le Cf(n)$ for all $n\ge N$; row 7 the same with $C=125$. These are
Claim items 5, 6 and 7 and the three distinct-order bounds. Faithful.

**`Solution.lean` against `Challenge.lean`.** The seven statements of
`Solution.lean` are the seven statements of `Challenge.lean`, character for
character once runs of white space are collapsed. So are the five definitions
of
`Erdos1163/Statement.lean` and the model definition of
`Erdos1163/PalomarOrderModel.lean`. `Solution.lean` contains no `sorry`. That
the compiled terms are the same is for the mechanical record (point C3 below).

**The report's account of the definitions.** I checked each convention the
report states against the source: `Nat.card`, `Set.ncard` and
`Module.finrank` give $0$ on infinite inputs; `primeFactors` of $0$ and of $1$
is empty; `Real.log 0 = 0`; `Real.sqrt` is $0$ on nonpositive inputs; real
division by zero is zero; `gaussianReal` with variance $0$ is a point mass
and with variance $1$ has the stated density; `ENNReal.toReal` sends infinity
to $0$; `ZMod 2` is `Fin 2`; `Ring.toAddCommGroup` is a parent projection of
`Ring`. All are as the report says, and none of the junk values is reached by
a target for $n\ge2$.

**The attacks the report says failed.** I redid each one.

- The saddle equation: $F(x)=x/2+x^2/3+x^4/96$ is continuous and strictly
  increasing on $x\ge0$ from $0$ to infinity, so each $R\ge1$ has one positive
  root. Only $r_0$ and $r_1$ are free, and they do not affect a limit.
- $M_3$: the profiles are $(a,s)=(1,0)$ with weight $1/2$ and $(0,1)$ with
  weight $1/6$, and $\mathbb F_2$ has two subspaces, so $M_3$ gives $3/8$ to
  each of $1$ and $2$ and $1/8$ to each of $3$ and $6$. Correct.
- $M_4(\{1\})=(1/8+1/24)\cdot\frac15\big/\frac7{24}=4/35$. Correct.
- The single threshold for all $A$ is convergence in total variation, since
  both laws have finite support and the event $\{m:d_m>0\}$ attains the
  maximum. Correct.
- The strongest attack. A model order in $\{1,3\}$ needs $\dim u=0$, so
  $M_n(\{1,3\})\le1/\#U\le1/(R+1)\to0$, and item 4 then gives
  $\Pr_n(|H|\in\{1,3\})\to0$. Also
  $\mu_n/\sigma_n=\sqrt{24}\,(1/4+7r_n/24+r_n^3/128)\to\infty$, so item 3
  gives $\Pr_n(v_2(|H|)=0)\to0$. Both are correct. So items 3 and 4 each
  imply that the orders $1$ and $3$ are rare.
- The example in $S_9$: the group generated by $(1\,2\,3)$, $(4\,5\,6)$ and
  $(7\,8)$ has order $18$, with prime factors $\{2,3\}$, and $18$ is not
  $3\cdot2^k$. Correct.

**Attacks of my own.**

1. *A natural-number division in the model's weight.* The factor
   `(1 / 6) ^ p.2.toNat` carries no cast. If Lean read `1 / 6` in the
   naturals it would be $0$, every profile with $s=1$ would get weight $0$,
   and the model would not be the page's. The report writes $(1/6)^s$ and
   does not examine this. I read the elaborator. In `Init/Notation.lean`,
   `x * y` and `x / y` expand to `binop%` and `x ^ y` to `rightact%`. In
   `Lean/Elab/Extra.lean`, `processBinOp` treats only the exponent of a
   `rightact%` as a leaf: the base joins the tree, parentheses are entered,
   and every leaf is coerced to the tree's maximal type. The product holds
   the real leaves `w 8 …` and its expected type is `ℝ`, so `1` and `6` are
   real. The module's own example is this case: in `2 ^ n + y` with `y`
   real, `2` is elaborated as a real. The attack fails: the weight is
   $(1/6)^s$ in the reals. The same reading shows that every other division
   in the targets is real, and that the two floors `n / 2` are the intended
   natural-number quotients.
2. *The scope in which the model is elaborated in the proof module.*
   `Erdos1163/PalomarOrderModel.lean` repeats the model definition under
   `open Erdos1162` and other imports. An identifier of the definition could
   in principle resolve there to a declaration of that namespace. Reading
   four files cannot exclude this. It does not touch the fidelity of
   `Challenge.lean`, which imports Mathlib alone, and it is what the
   mechanical comparison of the two files is for (point C3).
3. *The constants against the quoted theorem.* If the lower constant were
   above $2\pi/\sqrt6$, or $125$ below it, the targets would contradict the
   comparison the page itself makes. $(\log2)^2/4\approx0.120$,
   $2\pi/\sqrt6\approx2.565$, and $0.120<2.565<125$. No contradiction.
4. *Is $M_n$ a law?* "Total variation" needs $M_n$ to be additive in $A$ with
   total mass $1$. It is: a normalized positive combination of the laws of
   $u\mapsto2^{\dim u+b+e}3^s$ under the uniform choice of $u$. The profile
   $a=R$ exists in every degree, so the total weight is positive.
5. *The orientation in row 3.* A negative $r_n$ would reverse the inequality
   after the division by $\sigma_n$. The positivity clause excludes it for
   $n\ge2$.

**The local instance.** `letI : AddCommGroup (ZMod 2) := Ring.toAddCommGroup`
takes the additive group from the ring structure. In a file that imports
Mathlib alone, every ring instance on `ZMod 2` comes from `ZMod.commRing`,
and the field instance of `Algebra/Field/ZMod.lean` extends it. Whatever path
the elaborator takes, the addition on `Fin R → ZMod 2` is coordinatewise
addition modulo $2$. A module structure over $\mathbb F_2$ on a given additive
group is unique, since $0\cdot x=0$ and $1\cdot x=x$. So `U` is the set of
subspaces of $\mathbb F_2^{\,R}$ on any elaboration.

**Points that a compile would settle.** I compiled nothing. These are the
points, with what one would compile and what each outcome would mean.

- **C1. The type of `1 / 6` in the model.** Compile this file:

  ```lean
  import Challenge

  set_option pp.numericTypes true in
  #print Erdos1163.orderModelProbability
  ```

  If the numerals `1` and `6` of the last factor print as reals, the ruling
  on row 4 stands as written. If they print as naturals, row 4 is
  **refuted-as-stated**: the Lean model would not be the page's formula. I
  settled this by reading the elaborator, so I do not hold the ruling open.

- **C2. The instance arguments of `Submodule` and `Module.finrank`.** Compile
  the report's diagnostic: the `pp.all` print of the model and its `rfl`
  test. No outcome changes my ruling, for the reason given under "The local
  instance". A failed `rfl` would call for reading the printed instances, not
  for a different verdict.
- **C3. That the proof modules use the definitions of `Challenge.lean`.**
  This is the comparison of the compiled `Challenge` and `Solution`: the
  seven types, and every definition they reach, with implicit arguments. If
  they agree, the proofs are proofs of the statements judged here. If they
  differ, the proofs prove something else, and the claim cannot be accepted
  on them, whatever this grade says of `Challenge.lean`. This point is
  outside the grade. It also covers the bare fact that `Challenge.lean`
  compiles.

**The readings (question 2).** Targets 1 to 4 answer the first reading, each
in part and as a limit law without a rate: target 1 the form of the order,
target 2 its prime factors, target 3 the distribution of its exponent of $2$,
and target 4 its whole law, up to an error tending to $0$ in total variation,
by a finite formula. Targets 5 to 7 only bound the second reading, and only
its size: $\log|D_n|$ lies between two constant multiples of
$\sqrt{n/\log n}$. No target touches the third reading.

**The Covers paragraph, sentence by sentence.**

1. The problem's request, no reading adopted, three readings listed. True of
   the Statement and of the readings paragraph in the subject.
2. Items 1 to 4 on the first reading. True of the targets. "Parity class" is
   a loose label for the form that the parity of $n$ selects. It is also true
   read literally, since item 2 makes the order even with probability tending
   to $1$. I ask for no change.
3. "Item 1 allows the zeroth power of $2$, so its event includes the orders
   $1$ and $3$; only item 2 excludes them." Imprecise in two ways. The event
   of item 1 includes the order $1$ in even degree and the order $3$ in odd
   degree, not both in each. And "only item 2 excludes them" is true of the
   events the items name, and false of what the theorems imply, since items 3
   and 4 each imply that these orders are rare.
4. Items 5 to 7 on the second reading. True: the order of magnitude, two
   separate constants, no sharp constant, nothing on which divisors occur.
5. The comparison with Erdős and Turán. "The repository says" is supported by
   the module documentation of `Challenge.lean` itself. The inclusion of
   element orders among subgroup orders is right, and so is the comparison of
   constants. The year, the theorem and its constant were not checked by the
   review or by me.
6. The third reading. That no item bears on it is true. That the README
   answers it from Dixon's theorem was not read by the review or by me. That
   "no Lean file of the repository states it" is a statement about every Lean
   file of the repository, of which four were read: it is unsupported, and
   not shown false.
7. "The claim is partial …". True. The Statement asks for a description and
   fixes no reading. The targets address two of the three listed readings,
   the second only by bounds, and the first only in the limit.

**Scope.** Against the problem's Statement the claim is **partial**.

## Rulings on the report's findings and limits

Findings:

1. *Rows 1 to 7 are faithful.* Upheld, on my own reading of each.
2. *Targets 1 to 4 answer the first reading, targets 5 to 7 bound the second,
   none bears on the third.* Upheld, with the qualification "each in part,
   and in the limit" for targets 1 to 4.
3. *"Positive power of two" disagrees with `goodOrder` on the usual reading,
   and the difference changes no theorem.* Upheld. The module documentation
   is not a target, and what it says follows from items 1 and 2 together.
4. *Target 5 adds a Lean statement and no numerical improvement on the quoted
   theorem.* Upheld, as a comparison with the theorem as the pages quote it.
5. *No hypothesis or free choice weakens a target.* Upheld. The sequence $r$
   is forced for $n\ge2$, the degrees $0$ and $1$ are harmless, the local
   instance adds no choice, and no target is conditional.
6. *No definition hides an assumption.* Upheld.
7. *Covers sentence 3 is accurate as a comparison of events and wrong as a
   statement of what the theorems imply; replace it.* Upheld. The sentence is
   imprecise, not false on its fair reading. Nothing follows for the targets
   or for the claim's scope. The page takes the report's replacement, word
   for word.
8. *Covers sentence 6 makes a claim about every Lean file that the review
   could not check; replace it.* Upheld as a finding: the clause is
   unsupported. It is not shown wrong, and it does not affect the scope, since
   the claim is the seven targets. The page narrows the clause. I do not take
   the report's replacement (see "Disagreements with the report").
9. *The claim is partial.* Upheld.
10. *Verdict **refutation-failed**.* Accepted (see "Grade").

Limits:

1. *Nothing was compiled; instance arguments and the identity of the two
   copies of each definition are not settled.* Accepted as a limit. It does
   not weaken the verdict on what `Challenge.lean` states. The identity of
   the copies is owed to the mechanical record.
2. *The repository-wide clause of sentence 6 is unverified.* Accepted, and
   resolved by the page change.
3. *The theorem of Erdős and Turán and the README's use of Dixon's theorem
   are taken as supplied.* Accepted. The verdict does not cover them.
4. *No build, kernel or proof audit, and no tier.* Accepted.
5. *The supplied Lean files are taken to be the repository's files at the
   named commit.* Accepted as an explicit assumption, owed to the mechanical
   record. I confirm only that the subject's `Challenge.lean` and the tree's
   are the same bytes.
6. *Proof text visible in the permitted files was not audited.* Accepted.

## Disagreements with the report

1. **The replacement for Covers sentence 6.** The report rewrites the whole
   sentence, including the README clause, which it had not read, and drops
   the words "the third reading". I change only the unsupported clause.
2. **The same "only" on the result page.** The report cites the result
   page's scope paragraph in support of the event reading. That paragraph
   says that the orders $1$ and $3$ "are excluded only by item 2", which has
   the same fault. The report proposes no change there.
3. **The cast in the model.** The report states the weight $(1/6)^s$ without
   examining whether Lean reads `1 / 6` in the reals, and its list of what a
   compile would check omits it. The report's formula is right. The
   examination was missing.
4. **The scope of the proof module.** The report's account of the
   cross-module risk speaks of instance arguments only. The model is also
   elaborated under `open Erdos1162`, which is a second reason why textual
   identity is not enough.
5. **Undisclosed conditions.** The report does not say where it read the
   Mathlib and core sources, or that it could not write at its path (defects
   B and C).
6. **Covers sentence 5.** The report treats the whole sentence as external
   context. Its first clause, "the repository says", can be checked in the
   module documentation of `Challenge.lean`.

None of these changes the verdict.

## Grade

**Pass.** The report meets the whole contract, its attacks are serious, the
reviewer qualifies as independent, and each assignment defect is resolved
above without leaving the verdict unsupported.

**The verdict I accept is refutation-failed**, in the meaning of the
assignment's section 4.6: every target states its part of the claim
faithfully, and the Covers paragraph survives the attacks, with the
corrections below. Against the problem's Statement the claim is partial.

The grade calls for three changes of wording. The findings on rows 1 to 7 do
not depend on any of them.

**Change 1.** In the Covers paragraph of
`wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`, the
sentence

> Item 1 allows the zeroth power of $2$, so its event includes the orders $1$
> and $3$; only item 2 excludes them.

becomes

> Item 1's order predicate allows $1$ in even degree and $3$ in odd degree,
> and item 2 explicitly excludes both from its event of probability tending
> to $1$.

This is the report's replacement, and I checked it against the targets.

**Change 2.** In the same paragraph, the sentence

> No item bears on the third reading, the order of the subgroup generated by
> a few random permutations: the repository's README answers it from Dixon's
> theorem of 1969, and no Lean file of the repository states it.

becomes

> No item bears on the third reading, the order of the subgroup generated by
> a few random permutations: the repository's README answers it from Dixon's
> theorem of 1969, and none of the seven theorems of `Challenge.lean` states
> it.

If the page keeps the wider clause instead, the clause needs a basis of its
own, such as a recorded search of the Lean sources, and the verdict does not
cover it.

**Change 3.** In the paragraph "Scope of the statements" of
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws.md`,
the sentence

> The module documentation of `Challenge.lean` speaks of a "positive power of
> two"; the statement of item 1 does not say so, and the orders $1$ and $3$
> are excluded only by item 2, whose sets $Q_n$ contain $2$.

becomes

> The module documentation of `Challenge.lean` speaks of a "positive power of
> two"; the statement of item 1 does not say so, and item 2, whose sets $Q_n$
> contain $2$, excludes the orders $1$ and $3$ from its event.

**The verdict holds for the pages once these three changes are made.** Until
they are made it holds with two limits: sentence 3 of Covers is read as a
comparison of the events of items 1 and 2, and the Lean-file clause of
sentence 6 is outside the verdict.

## Accepted judgment

This grade accepts that the seven theorem statements of `Challenge.lean`, at
the named commit of the external source, say what the seven items of the
Claim paragraph and the two result pages say: the same objects, quantifiers,
hypotheses, conventions, constants, exceptional cases and conclusions. It
accepts that the claim is partial against the problem's Statement: targets 1
to 4 give limit laws for the order of a uniformly random subgroup, targets 5
to 7 bound the number of distinct subgroup orders, and no target concerns
subgroups generated by random permutations. It accepts the Covers paragraph
with the three corrections of wording above.

It does not cover the following.

- That the proofs are correct, that `Challenge.lean` compiles, or that
  `Solution.lean` proves the statements of `Challenge.lean`. These are the
  mechanical record's subject.
- That the supplied files are the repository's files at the named commit,
  beyond the identity of the two copies of `Challenge.lean`.
- That the result is new, or whose it is, or any credit the source gives.
- Any written proof, in the source's `blueprint/` or elsewhere.
- The theorem of Erdős and Turán, Dixon's theorem, what the README says, and
  what Lean files other than the four read here contain. This includes the
  Claim paragraph's remark that the development has conditional upper bounds.
- The claim's front-matter value and the problem's standing.
- Any numerical tier. The Lean development is outside the corpus's own Lean
  closure, and this grade asserts none.

This is a second grade. It is one grader's judgment, on the model disclosed at
the top, and it does not by itself authorize a standing. The comparisons of
text that it reports (the assignment against the rule pages, the subject
against its pages, the declarations across the four Lean files, the report's
source register) were made by small scripts kept in the grader's scratch
storage and are not filed. Each can be repeated by comparing the named texts.
