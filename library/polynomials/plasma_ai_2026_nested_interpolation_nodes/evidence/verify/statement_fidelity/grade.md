---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 1132 target"
desc: |
  Pass for the statement-fidelity report on the Problem 1132 target, with the
  verdict refutation-failed accepted and no change to a page required; five
  points about the assignment are resolved.
created: 2026-12-02T23:39:55Z
updated: 2026-12-02T23:39:55Z
---

# Grade: statement-fidelity review of the Problem 1132 target

***

## Subject and independence

**Grader.** A grader distinct from the reviewer, from the authors of the claim
page, the problem page and the Lean development, and from whoever prepared the
assignment and the subject. The grader worked in a fresh context, given only its
own task, and took no part in writing any of them or the report. Model: Claude
Opus 5.5. The reviewer discloses the same model; the independence rests on
separate contexts and roles, not on a different model.

**Date of examination.** 2026-12-02 (UTC), after the freeze time.

**Graded.** The report, its support file, and the assignment it answers:

```
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/review.md
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/E1132FidelityProbes.lean
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/statement_fidelity/assignment.md
```

**Reviewed subject**, frozen 2026-12-02T23:09:56Z:

```
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/statement_fidelity/mathematical_subject.md
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/statement_fidelity/Challenge.lean
```

**External source.** The public repository `plasma-ai/erdos-1132` at commit
`62bb47d2a37462e6416a67465f900bfda8cbbb60`, on Lean and Mathlib `v4.35.0`, read
in an extracted, built copy.

**Rules applied**, at the corpus commit of 2026-12-02T23:09:56Z:
`docs/verification.md` in full; `docs/anatomy.md`, sections "Tiers" and
"Problems and claims"; `docs/lean_authoring.md`, sections "Statement fidelity
and data discipline" and "Statement fidelity and validation".

**Material read.** The report, its support file, the assignment and the two
subject files; the rule pages as above; for the subject check only, the two
pages that the subject's section headings name, at the commit, in full; in the
external tree `Challenge.lean`, `Solution.lean`, `Erdos1132/Statement.lean` and
`Erdos1132/FinalAssembly.lean`; and the Mathlib and Lean core declarations
listed under "The grader's own finding". Exposures are listed under the
independence ruling.

**The grader's Lean files**, kept beside the report's and described under "The
grader's own finding":

```
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/grader_comeager_reading.lean
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/grader_elab_challenge.lean
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/grader_elab_solution.lean
```

## The assignment

The assignment meets all seven items of "Independence and the assignment".

1. Refutation charge (its section 1). It asks the reviewer to show that the
   target is weaker, stronger or about another object; that a Lean or Mathlib
   convention changes a word's meaning, naming junk values, coercions,
   interval endpoints, strict against weak inequalities, quantifier order and
   the meaning of a filter or topology on a subtype; that a hypothesis is
   unsatisfiable or missing; that `Solution.lean` proves another statement;
   that the Covers paragraph says too much or too little; or that a checklist
   item fails. It states that agreement is not the goal.
2. Claim statement, convention and consumed rows (section 2). The claim is the
   Claim and Covers paragraphs read against the Statement; a table maps each
   part to the target or to "no target of its own"; no convention is added;
   the consumed list is "none", derived from the frozen bytes, with an
   instruction to disclose an omission. The list is correct. The claim page's
   "Depends on." paragraph, which the subject leaves out, names a library
   result page and no corpus claim, and no sentence of the subject consumes
   one.
3. Exact subject (section 3). The subject is named by repository-relative
   paths and its freeze time. The pinned revision is named by its UTC time, as
   convention 9 requires of tracked text. The external source is named by
   repository and commit, as the external-version case allows. The read set
   and the exclusions are explicit, and the reviewer is told to read the
   supplied extraction and not the pages.
4. Complete checklist and contract (section 4). See below.
5. Durable home (section 5). The report path, the `util/` folder for code, and
   instructions to keep the reasoning in the report, cite each declaration by
   file and name, and keep scratch work outside the workspace.
6. Dependency standing (section 6). No claim is consumed, so no ledger is
   read; the report is told what to record under Premises.
7. Batch and second cycle (section 7). Neither applies, and the section says
   so.

**Exclusions.** The assignment supplies no private plan, memory, motivating
narrative, explanation of why the claim should be true, sibling verdict or
unrelated approach. Its description of the subject is neutral: it says what the
problem asks, what the claim page states, what the development states and in
which files, and asks one question. The phrase "and proves it in
`Solution.lean`" asserts a fact outside the review's question and makes no case
for fidelity. The charge names attack directions, which a charge to refute may
do.

**The copied rule text.** I compared sections 4.1 to 4.6 line by line with the
rule pages at the commit. Section 4.1 is the whole section "Report contract —
void if any part is missing" (64 lines), 4.2 the whole section "Audit checklist
— the canonical failure modes" (94 lines), 4.3 the whole Erdos subsection
"Whole-claim report" (28 lines) and 4.4 the whole Erdos subsection "Audit
checklist" (32 lines). Section 4.5 is the first paragraph of the Erdos
subsection "Statement fidelity and validation" of `docs/lean_authoring.md` (9
lines), as its heading says. Section 4.6 copies the two verdict paragraphs of
"Grading and claim standing" ("If only the proposed proof fails ..." and "Write
**refutation-failed** ...") and the verdict paragraph of "Durable reports and
current standing". Every copied block is identical to the rule text, with no
line added, dropped or changed. The rest of 4.6 is the assignment's own text and
is marked as such: a lead-in, and a paragraph that gives the three verdict words
their meaning for a statement review. That paragraph reads "proof defective;
statement unresolved" as "the supplied material does not decide", which the
rule pages do not define for a fidelity review. It is labelled as the
assignment's ("Here the words mean this") and changes no rule text.

**Facts the assignment states about the subject.** None is wrong.
`Challenge.lean` imports four Mathlib modules and nothing else. The tree's
`Challenge.lean` is byte for byte the subject's. The subject is the pages' text
unchanged (next section). There is one target. The development's
almost-everywhere theorem appears in none of the four files the reviewer may
read. A search of the three rule pages for "1132", "Lebesgue", "interpolation"
and "nested_unbounded" found nothing, which supports the statement that their
other sections hold no text about this subject. Two statements lie outside what
my read set can check: that the corpus holds the tree as an archive, and that
no earlier review of the target exists. The verdict rests on neither.

## The subject

`mathematical_subject.md` has a title, a freeze line and two sections, each
headed by the path of the page it was cut from. The section headed
`wiki/problems/polynomials/E1132/_index.md` is lines 26 to 68 of that page at
the commit, the Statement and the Formulation, as one contiguous run identical
line for line. The section headed
`wiki/problems/polynomials/E1132/claims/2026_12_01_plasma_ai.md` is lines 26 to
48 of that page at the commit: the Claim paragraph, its display, its
consequence paragraph and the Covers paragraph, identical line for line. Nothing
is changed. The subject's `Challenge.lean` is byte for byte the external tree's
`Challenge.lean`.

**Left out of the problem page:** its front matter, including `status`,
`claim` and `desc`; its navigation links; the Status paragraph; Source;
References; the Formalization paragraph; the Current assessment section; the
section "Category, measure, and nested nodes"; and the generated list of linked
library material. **Left out of the claim page:** its front matter, including
`status`, `scope`, `desc` and `links`; and the paragraphs "Who proved what",
"Argument and formalization", "Standing" and "Depends on.".

**Nothing left out carries a statement the review needed.** The Status,
Current assessment and Standing text, and the status and scope fields, are
standing text that the cut excludes. The claim page's `desc` restates the Claim
and Covers paragraphs; its one addition, that the theorem is Lean-checked, is
standing text. The References are bibliographic
entries for the Formulation's citations, and the kept Formulation states its
reading in full. The Formalization paragraph and "Argument and formalization"
describe the development and its checking, partly as standing, and outline its
proof, which is not under review; the target's identity is in the
assignment's table. "Who proved what" concerns attribution and novelty, which
are not under review. "Depends on." names no corpus claim, so leaving it out
hides no consumed row. The section "Category, measure, and nested nodes" is a
mathematical section, which the cut allows to travel. It states two facts that
bear on Covers sentences 3 and 4: a comeager subset of $(-1,1)$ can be null,
and results for independently chosen rows do not transfer to nested prefixes.
The review derived both on its own, so the omission withheld nothing it needed.

**Nothing kept should have been withheld.** The Statement and the Formulation
are the context the claim names; the Formulation's mention of another
claimant's note on non-nested arrays is part of the problem's formulation, not
a verdict on this claim. The module documentation of `Challenge.lean` carries
its own "Claim." paragraph, links, and two sentences that describe checkers'
rulings ("Comparator checks that it proves this exact statement";
`scripts/StatementCheck.lean` "verifies that Mathlib's `Lagrange.basis` gives
the same function as the explicit product formula"). They are part of the
external statement file, which must stay byte exact, and they are not the
corpus author's advocacy.

## Assignment defects

The report discloses no assignment defect as such. I resolve the one item it
discloses that bears on the assignment, and the items I considered that it did
not disclose. None leaves the verdict unsupported.

1. **Disclosed (as an exposure): the read set includes
   `Erdos1132/FinalAssembly.lean`, which states and proves the Row 2
   consequence as `Erdos1132.exists_frequently_above_log`.** Not a defect. The
   file belongs to the development under review, and the rule's exclusions
   concern the author's private material, not the development's own files. The
   reviewer's handling was sound: the file was read at statement depth, not
   relied on, and the consequence was derived independently in P8.
2. **Not disclosed: the subject leaves out the problem page's section
   "Category, measure, and nested nodes".** Not a defect, for the reasons under
   "The subject". The reviewer could not have known of it.
3. **Not disclosed: `Solution.lean` elaborates in an environment that loads
   modules the reviewer may not read.** An instance declared in one of them
   could make the same text elaborate to a different statement. The report's
   P1 and P2 run inside that environment, so they compare `Challenge.lean`'s
   text with `Solution.lean`'s theorem there and would not see such an
   instance; only the topology is pinned separately, by P2'. This is not an
   assignment defect, since the assignment allowed compiling files that import
   `Challenge` or `Solution`, which is enough to test it. It left one
   sub-finding resting on narrower support than the report states. My twin
   elaboration probes close it: the statement and the definition elaborate
   identically in both environments (see "The grader's own finding").
4. **Not disclosed: the assignment does not give the toolchain selector that
   the rerun needs.** An operating detail, not a defect; the reviewer found it
   and recorded it in the rerun line.
5. **Section 4.6 gives the verdict words a local meaning.** Not a defect, as
   explained under "The assignment".

## Contract, part by part

**Subject block.** Present and complete. It gives the reviewer's role and
independence facts and model, the frozen subject by its paths and freeze time,
the external source as section 3.2 names it, the claim scope and the
conventions the Lean files fix (row indexing, the value at $n=0$,
`Real.log 0 = 0`, the subspace topology), the probe file's location, a rerun
command with the tree as a placeholder and the toolchain selector, and the
output.

**Independence section.** Present and complete. It records the separation from
authorship, the allowed material and what was actually read (including which
rule-page sections were not read), whether the subject stayed unchanged, three
disclosed exposures, and that no search or contact took place. It states facts,
not a transcript.

**Restatement.** Present. Every definition the target reaches is unfolded to
imported names: `lebesgue` to `Finset.sum`, `abs`, `Polynomial.eval` and
`Lagrange.basis`; `Lagrange.basis` to `basisDivisor` and that to
`C (x - y)⁻¹ * (X - C y)`; `Real.log`, `Real.pi`, `Set.Ioo`, `Set.Icc` and
`Function.Injective`; `residual` to `Filter.countableGenerate` of the open
dense sets, with `IsMeagre` and the comeager reading; the subtype topology; and
`∀ᶠ`. I checked each account against the source (next sections), and each is
accurate. The cast of `n` into $\mathbb R$ is not named, but the report treats
`Real.log n` as the logarithm of the real number $n$, which is what the
elaboration shows. The target, the claim, its consequence, the Covers paragraph
and the Formulation's reading are each stated in ordinary words with every
quantifier kept.

**Checklist.** Present and complete. All ten items of the Erdos audit
checklist carry a verdict, with a reason for each of the three marked not
applicable (Circularity, Finite and statistical overreach, Computation). All
seven shared failure modes and all twelve named patterns are marked. I agree
with every verdict. One stated reason is wrong (see "Disagreements"); its
verdict stands.

**Weakest steps.** Present: three steps, rederived in the reviewer's own
words, each with how it composes: the predicate is $\limsup=+\infty$ with the
row $n=0$ included; the filter is the comeager filter of $(-1,1)$ and is
proper; `lebesgue` of row $n$ is the Statement's $L_n$. I rederived each and
found them correct.

**Strongest attack.** Present. It states the vacuous-filter attack with an
exact success condition, and shows why it failed (P2', P6, P8, and the remark on
a discrete topology). Seven further attacks are listed with reasons.

**Premises.** Present and complete: no consumed corpus claim, with the reason;
the explicit assumption of section 2 and a second, narrower one for P1 and P2;
the external declarations read at statement depth; the Mathlib and core
declarations by file and name; no batch order.

**Findings on the table and the Covers paragraph.** Present. Row 1 is examined
by objects, hypotheses, quantifiers, set and topology, conclusion and
exceptional cases. Row 2 is split into its three sentences, each attacked on its
own. Each of the four asserting sentences of the Covers paragraph has a finding.

**Verdict and limitations.** Present: **refutation-failed**, written in full,
with five limitations and no grading text.

**Form.** The reviewer is named by role and independence facts only. No
person, agent, session or harness is named, no corpus commit or per-file hash
appears, the external commit appears as the external-version case allows, and
no machine path appears. The probe file is retained under `util/` with its
rerun line and output. I compiled it against the tree, naming the file by its
location on disk, since my shell rules did not let me run from the corpus root.
It printed exactly the four lines the report quotes, with no warning or error,
and exited 0. I did not test the report's remark that the command without the
toolchain selector stops with "incompatible header".

No part of the contract is missing.

## Independence and exposure ruling

**The reviewer qualifies as independent** on the record: fresh context,
isolated, given only the assignment, and no part in writing the claim, the
pages or the development. The report uses only the subject, the allowed Lean
and Mathlib files, the rule pages and its own reasoning. Having read the full
pages myself, I find nothing in the report that echoes their excluded text. For
example, its null comeager set is built from scratch, and no finding leans on
the pages' standing or checking claims.

Each disclosed exposure, by the content test:

1. **The links and named checkers in `Challenge.lean`'s module
   documentation.** Part of the subject; the links were not followed and the
   checkers not opened. The report's P1 and P3 test what the documentation says
   Comparator and the statement-check script test, but the assignment's charge
   names both directions: a definition differing in the statement module, and a
   definition not meaning the claim's words. Immaterial.
2. **A directory listing of the card's `evidence/` and `evidence/verify/`
   folders.** In form this breaks the read rules, which allow no other file of
   the working storage and no search. Its content is names only. The name
   `replay_receipt.md` tells that a replay record exists, which the assignment
   already says ("a separate mechanical record covers the build and the
   kernel"). Nothing in the report could only have come from these names, no
   attack concerns the build, and the strength of the charge is unchanged.
   Immaterial.
3. **`Erdos1132/FinalAssembly.lean`.** Allowed material, not excluded. Its
   consequence theorem follows the same route as the report's Row 2 and P8: a
   Baire open interval, a nonempty residual set, the threshold $0$. The
   assignment itself asks that question, the route is the evident one, and P8
   is the reviewer's own kernel-checked derivation from its own lemma P6.
   Neither the direction of an attack nor the strength of the charge followed
   the file. Immaterial.
4. **Compiled modules loaded by importing `Solution`.** No text was read.
   Immaterial, and my twin probes show that these modules do not change the
   statement.

I found no undisclosed exposure in the report.

**The grader's own exposures.** (a) For the subject check I read both pages at
the commit in full, including their standing text: on the problem page its
front matter, Status, Formalization, Current assessment, the section
"Category, measure, and nested nodes", References and the list of linked
library material; on the claim page its front matter, "Who proved what",
"Argument and formalization", "Standing" and "Depends on.". I used this text
for the subject check and the content test above, and none of it in my own
finding. (b) I saw the heading lists of `docs/anatomy.md` and
`docs/lean_authoring.md`, and searched the three rule pages for four subject
terms to check an assignment statement; there were no matches, and I read no
other section. (c) I read the external tree's one-line `lean-toolchain` file,
which is outside the section 3.3 list. It names the toolchain the task already
gave. Immaterial. (d) My compiles import `Challenge` and `Solution`, which loads
compiled forms of the development's modules; I read no source outside the
list, and I checked only that Mathlib's compiled modules were present. (e) I
listed the report's folder and its `util/` folder. I made no web search and
contacted no one.

## The grader's own finding

**Sources read.** In the external tree, `Challenge.lean`, `Solution.lean`,
`Erdos1132/Statement.lean` and `Erdos1132/FinalAssembly.lean`, at statement
depth. In Mathlib, definitions and statements, proofs not audited:
`Mathlib/LinearAlgebra/Lagrange.lean` (`Lagrange.basisDivisor`,
`Lagrange.basis`); `Mathlib/Topology/GDelta/Basic.lean` (`residual`,
`mem_residual_iff`, `IsNowhereDense`, `IsMeagre`,
`isMeagre_iff_countable_union_isNowhereDense`,
`Topology.IsInducing.isMeagre_image`, `IsMeagre.image_val`);
`Mathlib/Topology/Baire/Lemmas.lean` (`IsOpen.baireSpace`, `mem_residual`,
`eventually_residual`, `dense_of_mem_residual`);
`Mathlib/Topology/Baire/BaireMeasurable.lean`
(`tendsto_residual_of_isOpenMap`, `IsMeagre.preimage_of_isOpenMap`);
`Mathlib/Topology/Defs/Induced.lean` (`instTopologicalSpaceSubtype`);
`Mathlib/Topology/Constructions.lean` (`IsOpen.isOpenMap_subtype_val`);
`Mathlib/Order/Filter/CountableInter.lean` (`eventually_countable_forall`);
`Mathlib/Analysis/SpecialFunctions/Log/Basic.lean` (`Real.log`,
`Real.log_zero`); `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`
(`Real.pi`, `Real.exists_cos_eq_zero`); `Mathlib/Order/Interval/Set/Defs.lean`
(`Set.Ioo`, `Set.Icc`); `Mathlib/Order/LiminfLimsup.lean` (`Filter.limsSup`,
`Filter.limsup`); `Mathlib/Algebra/Order/Floor/Semiring.lean`
(`Nat.le_ceil`). In Lean core, `Init/Data/Function.lean`
(`Function.Injective`).

**The report's account of each definition is accurate.** `basisDivisor x y` is
`C (x - y)⁻¹ * (X - C y)`, and `Lagrange.basis s v i` is
`∏ j ∈ s.erase i, basisDivisor (v i) (v j)`. `residual X` is
`Filter.countableGenerate {t | IsOpen t ∧ Dense t}`, and `IsMeagre s` is
`sᶜ ∈ residual X`. `instTopologicalSpaceSubtype` is `induced (↑) t`.
`Real.log x` is `0` at `0` and otherwise `expOrderIso.symm` at $|x|$.
`Real.pi` is `2 * Classical.choose exists_cos_eq_zero`, where the lemma gives
a zero of `cos` in $[1,2]$. `Filter.limsup u f` is the infimum of the $a$ with
`u n ≤ a` eventually. `Function.Injective f` says
`f a₁ = f a₂ → a₁ = a₂`.

**Row 1.** The target says: for every injective `nodes : ℕ → ℝ` with values in
$[-1,1]$, the set of points $x$ of the subspace $(-1,1)$ at which, for every
real $M$ and every $N$, some $n\ge N$ has $M<L_n(x)-\frac2\pi\log n$ belongs to
the residual filter of that subspace. Here $L_n$ is the sum over the nodes
$\mathrm{nodes}(0),\dots,\mathrm{nodes}(n-1)$ of the absolute values of their
Lagrange basis polynomials at $x$. This is the claim's sentence: "distinct" is
injectivity; "of $[-1,1]$" is `Set.Icc`; "the first $n$ terms" is the row of
$n$ nodes, and the logarithm's argument is that same $n$; "comeager subset of
$(-1,1)$" is the residual filter of the subspace; and $\limsup=+\infty$ is the
predicate "for every $M$ and $N$ some $n\ge N$ exceeds $M$", since the limsup
is the infimum over $N$ of the tail suprema and equals $+\infty$ exactly when
every tail supremum does. The junk row $n=0$ changes one term. The junk
$0^{-1}=0$ is never reached under injectivity. **The target states Row 1
faithfully.** `Solution.lean` states the same theorem: its text equals that of
`Challenge.lean` apart from the proof, `Erdos1132/Statement.lean` defines
`lebesgue` with the same text, and my twin probes show that both elaborate
identically.

**Row 2.** The consequence follows from the target as Lean states it. The
interval $(-1,1)$ is open in $\mathbb R$, which is a Baire space, so the
subspace is Baire (`IsOpen.baireSpace`). A residual set of a Baire space is
dense (`dense_of_mem_residual`), so in the nonempty subspace it is nonempty.
Taking a point $x$ of it and $M=0$ gives, for every $N$, some $n\ge N$ with
$L_n(x)>\frac2\pi\log n$, which is infinitely many $n$. The constant $0$ is
fixed before the sequence, so this is the first question's bound in the
Formulation's reading. The report's P8 is a kernel-checked form of this
derivation, which I reran. **The three Row 2 sentences are true of the
target.**

**Covers paragraph.** Sentence 1 is true: the Formulation's reading puts one
constant before every sequence, and $c=0$ serves. That the target asks for
distinct terms restricts nothing the question asks about. The Statement says
$l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\ne k$, which cannot both hold when
$x_i=x_k$, so it presupposes distinct nodes. A repeat at positions $i<j$ also
makes a denominator of $l_i$ vanish for every $n\ge j$. Sentence 2 is true: the
rows are prefixes of the one sequence `nodes`, as in the Statement. Sentence 3
is true: the target quantifies over sequences only. Sentence 4 is true: the
target has no measure conclusion. The report's comeager null set is correct:
each $U_k$ is open and contains every rational of $(-1,1)$, its measure is at
most a constant times $2^{-k}$, and $\bigcap_kU_k$ is a dense $G_\delta$ of
measure $0$.

**The attacks the report says failed.** I checked each one. The filter is not
vacuous: the elaborated statement uses `instTopologicalSpaceSubtype` over the
metric topology of $\mathbb R$, and P6 is kernel-checked. `Solution.lean` and
`Challenge.lean` agree (above). The junk values do not matter: the row
$n=0$ gives an empty sum and `Real.log_zero`, and changes one term. The
constant is read correctly: the elaboration is
`HMul.hMul (HDiv.hDiv 2 Real.pi) (Real.log (Nat.cast n))`. The quantifier
order matches. The endpoints match: `Set.Ioo` for $x$, `Set.Icc` for the nodes,
and a strict `<` as in the question's $>$. The hypotheses are satisfiable (P7,
with nodes $1/(i+2)$). The Covers paragraph does not overstate (above).

**My own attacks**, none of which the report made, all failed:

1. *Another reading of "comeager subset $G$ of $(-1,1)$": $G\subseteq(-1,1)$
   with $(-1,1)\setminus G$ meagre in $\mathbb R$.* This is the same as the
   target's residual filter of the subspace, proved in Lean
   (`GraderProbe.preimage_mem_residual_iff`,
   `GraderProbe.target_iff_relative_reading`), and the proved theorem gives
   it directly (`GraderProbe.relative_reading`). With the report's own checks
   on comeager in $[-1,1]$ and in $\mathbb R$, no reading of the word changes
   the target's content.
2. *Quantifier order between $G$ and the pair $M,N$.* Choosing the comeager set
   after a natural threshold $M$ and the tail start $N$ gives the same
   statement as choosing it first, since the residual filter is closed under
   countable intersections and a real threshold is dominated by its natural
   ceiling (`GraderProbe.target_iff_set_after_thresholds`). So the order
   neither strengthens nor weakens the target.
3. *Unread modules change how `Solution.lean`'s text elaborates.* They do not.
   The elaborated type of `Erdos1132.nested_unbounded_excess` and the body of
   `Erdos1132.lebesgue`, printed with every argument and instance shown, are
   identical in the environment of `Challenge.lean` alone and in that of
   `Solution.lean`. Every instance is Mathlib's standard one: `Real.instLT`,
   `Real.instSub`, `Real.instMul`, `DivInvMonoid.toDiv Real.instDivInvMonoid`,
   `Real.instNatCast`, `instTopologicalSpaceSubtype` over
   `PseudoMetricSpace.toUniformSpace Real.pseudoMetricSpace`,
   `Real.instAddCommMonoid`, `Fin.fintype`, `abs` with `Real.lattice`,
   `Lagrange.basis` with `Real.instField` and `instDecidableEqFin`.
4. *An index shift between the row's size and the logarithm's argument.* There
   is none: row $n$ is `fun i : Fin n => nodes i.val` and the logarithm is
   `Real.log (Nat.cast n)`. A shift would not have mattered either, since
   $\frac2\pi\log\frac{n+1}n\to0$ leaves both $\limsup=+\infty$ and the
   consequence with constant $0$ intact.
5. *The Formulation's "every sequence" includes sequences with repeated terms,
   on which the target says nothing.* This failed for the reasons given under
   Covers sentence 1.

**The grader's Lean files.** Each is compiled from the corpus root, with
`<tree>` a built checkout of the external source at the commit above, by:

```
nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/grader_comeager_reading.lean
nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/grader_elab_challenge.lean
nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/grader_elab_solution.lean
```

I ran each with the file named by its location on disk.

- `util/grader_comeager_reading.lean` imports `Solution` and Mathlib's
  `Mathlib.Topology.Baire.BaireMeasurable` and proves attacks 1 and 2 above.
  Run from its place beside the report, it printed exactly these three lines
  and exited 0:

  ```
  'GraderProbe.target_iff_relative_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
  'GraderProbe.relative_reading' depends on axioms: [propext, Classical.choice, Quot.sound]
  'GraderProbe.target_iff_set_after_thresholds' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```

- `util/grader_elab_challenge.lean` imports only `Challenge`, and
  `util/grader_elab_solution.lean` only `Solution`. Each sets `pp.all` and
  prints the type of `Erdos1132.nested_unbounded_excess` and the definition of
  `Erdos1132.lebesgue`. I ran them on byte-identical copies in scratch storage
  before placing them. Each printed the same 67 lines, with no warning or
  error, and exited 0, and the two outputs were identical line for line. That
  is attack 3.

As an aside, the axiom line for `GraderProbe.relative_reading`, which uses the
compiled `Erdos1132.nested_unbounded_excess`, lists only the three standard
axioms. This grade does not rely on that and says nothing about the proof.

## Rulings on the report's findings and limits

**Findings.**

1. Row 1, the target states the sentence faithfully: upheld.
2. `Solution.lean` proves the statement `Challenge.lean` writes: upheld. My
   twin probes give it support that does not depend on the elaboration
   environment.
3. Row 2, each of the three consequence sentences follows from the target and
   is the first question's bound in the Formulation's reading: upheld.
4. Covers sentences 1 to 4, each true of the target: upheld. Sentence 1 also
   has the further reason given above.
5. No sentence of the Claim or Covers paragraph needs changing: upheld. No
   change to the page follows.
6. No corpus claim is consumed, and the assignment's list is correct: upheld.
7. The checklist verdicts: upheld. The reason given under "Verifier quotations
   are claims" is corrected below; the verdict stands.
8. Each probe has an input that would make it fail: upheld, except that P1 and
   P2 fail on a difference of text, not on a difference that unread modules
   could make in elaboration. That gap is closed by my twin probes.
9. The rerun line and its output: upheld; reproduced exactly.
10. The frozen subject was unchanged: upheld by the subject check.

**Limitations.**

1. The review does not judge the proof, the build, the kernel replay or
   novelty: accepted, and correct under the assignment.
2. Comparator and the statement-check script were not read or rerun: accepted.
   Both are outside the read set, and what they are said to check (the same
   statement; the product formula) is covered by P1, P2, P3 and my twin
   probes. The verdict does not need them.
3. The almost-everywhere theorem is not reviewed: accepted. It is not this
   claim, and Covers sentence 4 disclaims it.
4. P1 and P2 rely on the tree's compiled modules: accepted. My probes rely on
   them too. The statement-level verdict rests on reading `Challenge.lean`
   against Mathlib's source, which needs no build.
5. The command needs the pinned toolchain selector: accepted. I confirmed that
   the command works with it.

No finding or limitation finds a sentence of the claim wrong, imprecise or
unsupported, so nothing follows for the claim or the page.

## Disagreements with the report

1. Under "Verifier quotations are claims" the report gives as its reason that
   "the subject quotes no verifier". That is not so. The module documentation
   of `Challenge.lean`, part of the frozen subject, says that "Comparator
   checks that it proves this exact statement", and that
   `scripts/StatementCheck.lean` "verifies that Mathlib's `Lagrange.basis`
   gives the same function as the explicit product formula". The verdict "not
   applicable" is still right for the claim, because the Claim and Covers
   paragraphs, which are the claim, quote no verifier. Those two sentences are
   not claim sentences. I cannot check them against the mechanical record,
   which is outside my read set; P1 to P3 and my twin probes confirm their
   substance.
2. The report says P1 and P2 "fail if `Solution.lean` or
   `Erdos1132/Statement.lean` stated or defined anything else". They fail for a
   different text. They would not fail if the same text elaborated differently
   because of an instance in a module the reviewer could not read, since both
   sides elaborate in that environment. My twin probes show that no such
   difference exists. The finding stands.

Neither disagreement changes a finding or the verdict.

## Grade

**Pass.** Every part of the report contract is present and does what the
contract asks. The independence record is complete, and each disclosed
exposure is immaterial by the content test. The assignment meets the seven
items and the exclusions, with no defect that leaves the verdict unsupported.
Its copied rule text is complete and unchanged. The subject is the pages' text
at the freeze.

**Verdict accepted: refutation-failed.** In the meaning that the assignment's
section 4.6 gives it here: the one target, `Erdos1132.nested_unbounded_excess`
of `Challenge.lean`, states its part of the claim faithfully, and the Covers
paragraph survives the attacks. The grade calls for no change to the claim
page.

## Accepted judgment

This grade accepts the following. Read against the pinned Mathlib,
`Erdos1132.nested_unbounded_excess` in `Challenge.lean` of the external source
states the first part of the Claim paragraph exactly: for every sequence of
distinct points of $[-1,1]$, the excess $L_n(x)-\frac2\pi\log n$ has limsup
$+\infty$ at every point of a comeager subset of $(-1,1)$. `Solution.lean`
states the same theorem. The paragraph's consequence follows from that
statement by a short kernel-checked derivation kept with the report (P8): some
$x\in(-1,1)$ has $L_n(x)>\frac2\pi\log n$ for infinitely many $n$, which is the
first question's bound with the absolute constant $0$ in the Formulation's
reading. Each asserting sentence of the Covers paragraph is true of the target.

It covers only what the Lean target states. It does not say that the proof in
`Solution.lean` or in the modules behind it is correct; that is the subject of
a mechanical record, which this grade did not read. It does not check the
rebuild, the kernel replay or the Comparator run. It does not say that the
result is new or whose it is. It accepts no written proof, including the
external project's `blueprint/` and `paper/`. It does not cover the
development's almost-everywhere theorem, or the claim page's other paragraphs
and front matter. It asserts no numerical tier.
