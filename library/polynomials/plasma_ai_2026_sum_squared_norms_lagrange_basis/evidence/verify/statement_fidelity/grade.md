---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 1131 targets"
desc: |
  Pass for the statement-fidelity report on the five Problem 1131 targets,
  with the verdict refutation-failed accepted and no change to a page
  required; four points about the assignment are resolved.
created: 2026-12-02T23:36:59Z
updated: 2026-12-02T23:36:59Z
---

# Grade: statement-fidelity review of the Problem 1131 targets

***

## Subject and independence

**Grader.** An independent grader, working in a fresh context and given only
the grading task. The grader took no part in writing the claim page, the
problem page, the Lean development, the assignment, the subject extraction or
the report, and had not seen the context in which any of them was written.
The grader is distinct from the authors and from the reviewer. Model: Claude
Opus 5.5. The report discloses the same model for the reviewer; the two ran in
separate fresh contexts, each given only its own task. The rules do not ask
for different models, and this record treats the shared model as a fact to
disclose, not as a breach.

**Date of examination.** 2026-12-02 (UTC), after the freeze time below and
after the report was written.

**What was graded.** Below, `<card>` stands for the folder
`library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis`.

- The report: `<card>/evidence/verify/statement_fidelity/review.md`.
- The assignment it answers:
  `<card>/evidence/assets/statement_fidelity/assignment.md`.
- The support files the report names, under
  `<card>/evidence/verify/statement_fidelity/util/`: `ChallengeFidelity.lean`,
  `SolutionStatements.lean` and `constant_decimal.py`.

**Reviewed subject**, frozen 2026-12-02T23:01:52Z:

- `<card>/evidence/assets/statement_fidelity/mathematical_subject.md`
- `<card>/evidence/assets/statement_fidelity/Challenge.lean`

**External source.** The public repository `plasma-ai/erdos-1131` at commit
`45f16ed254bd0fc300f94413458a817bf5aa706c`, on Lean and Mathlib
`v4.35.0-rc4`, read in an extracted, built copy. Modules read, by paths
relative to that tree, in full: `Challenge.lean`, `Solution.lean`,
`Erdos1131/Statement.lean` and `Erdos1131/FinalAssembly.lean`.

**Rule pages read**, at the corpus commit of 2026-12-02T23:01:52Z:
`docs/verification.md` in full; `docs/anatomy.md`, sections "Tiers" and
"Problems and claims"; `docs/lean_authoring.md`, sections "Statement fidelity
and data discipline" and, under "Erdos-specific", "Statement fidelity and
validation". To find the sections I listed the heading lines of the last two
pages.

**Pages read for the subject check only**, at the same commit and in full:
`wiki/problems/polynomials/E1131/_index.md` and
`wiki/problems/polynomials/E1131/claims/2026_12_01_plasma_ai.md`.

**Mathlib and Lean sources read**, by paths relative to the Mathlib package
root and the Lean source root:

- `Mathlib/LinearAlgebra/Lagrange.lean`: `Lagrange.basisDivisor` and
  `Lagrange.basis` (definitions); `basisDivisor_self`, `basis_singleton`,
  `basis_pair_left`, `basis_pair_right`, `eval_basis_self`,
  `eval_basis_of_ne`, `sum_basis` (statements).
- `Mathlib/MeasureTheory/Integral/IntervalIntegral/Basic.lean`:
  `intervalIntegral` and its two `∫ … in a..b` notations (definitions);
  `integral_const`, `integral_div`, `integral_add`, `integral_nonneg`,
  `intervalIntegrable_const`, `Continuous.intervalIntegrable` (statements).
- `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the `SupSet ℝ` and
  `InfSet ℝ` instances, `Real.sSup_def`, `Real.sInf_def`, `Real.isGLB_sInf`,
  and the names of `Real.sInf_empty` and `Real.sInf_of_not_bddBelow`.
- `Mathlib/Analysis/SpecialFunctions/Gamma/Basic.lean`: `Real.Gamma`
  (definition), `Real.Gamma_eq_integral`, and the names of `Complex.Gamma` and
  `Real.Gamma_zero`.
- `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`: `Real.pi` and
  `Real.exists_cos_eq_zero`. `Mathlib/Analysis/Real/Pi/Bounds.lean`: the names
  of the bounds on π only.
- `Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`: the `∑` syntax.
  `Mathlib/Order/Interval/Set/Defs.lean`: `Set.Icc`.
  `Mathlib/Order/Filter/AtTopBot/Defs.lean`: `Filter.atTop`.
- `Mathlib/Analysis/SpecialFunctions/Integrals/Basic.lean`: `integral_pow`,
  `integral_one` (statements).
- `Mathlib/Data/Set/Image.lean`: `Set.Nonempty.image_const`.
- `Mathlib/Order/ConditionallyCompleteLattice/Basic.lean`: uses of
  `csInf_le`.
- `Mathlib/Topology/MetricSpace/Pseudo/Defs.lean`: `Metric.tendsto_atTop`
  (location).
- `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`: `Real.volume_Icc`,
  `Real.volume_Ioc` (statements).
- Lean core, `Init/Data/Function.lean`: `Function.Injective`.

**Reruns of the report's files.** With `<tree>` the extracted, built external
tree and `<util>` the absolute path of
`<card>/evidence/verify/statement_fidelity/util`:

```sh
nice -n 19 lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/ChallengeFidelity.lean > challenge.txt
nice -n 19 lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/SolutionStatements.lean > solution.txt
diff challenge.txt solution.txt
python3 -I <util>/constant_decimal.py
```

Both Lean runs exited 0 with 35 lines each and no error or warning. The `diff`
shows 16 changed lines on each side: the 8 `module:` lines and the 8
`constant:` lines, which name module `Erdos1131.Statement` (definitions) or
`Solution` (theorems) in place of `Challenge`. No `type:` or `value:` line
differs. `constant_decimal.py` exited 0 and printed, digit for digit, the six
lines the report quotes, ending `routes agree: True; value begins
1.0942198076: True`.

**Grader's own code.**
`<card>/evidence/verify/statement_fidelity/util/grader_concrete_instances.lean`
imports `Challenge` and `Mathlib.Analysis.SpecialFunctions.Integrals.Basic`.
In namespace `Erdos1131.GraderChecks` it proves, from the definitions of
`Challenge.lean`:

- `lagrangeIntegral_fin_one`: for every `x : Fin 1 → ℝ`, `I(x) = 2`;
- `minI_one`: `minI 1 = 2`;
- `pm_one_mem`: the nodes `-1, 1` form a node set of size 2;
- `lagrangeIntegral_pm_one`: on the nodes `-1, 1`, `I = 4/3`;
- `minI_two_le`: `minI 2 ≤ 4/3`;

and prints the axioms of `minI_one` and `minI_two_le`. Command, with `<tree>`
and `<util>` as above:

```sh
nice -n 19 lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/grader_concrete_instances.lean
```

It exited 0 with no error or warning and printed:

```text
'Erdos1131.GraderChecks.minI_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Erdos1131.GraderChecks.minI_two_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## The assignment

**The seven items.** The assignment meets each item of "Independence and the
assignment".

1. Refutation charge: section 1 charges the reviewer to refute and names the
   attack families that fit a statement-fidelity question (weaker, stronger or
   different object; Lean and Mathlib default values, coercions, interval
   endpoints, quantifier order, filters; vacuous or missing hypotheses;
   `Solution.lean` proving other statements; an inaccurate Covers paragraph;
   the checklist). It says that agreement is not the goal.
2. Claim, convention and consumed rows: section 2 makes the Claim and Covers
   paragraphs the claim, read against the problem's Statement, maps each part
   to a target, says that the assignment adds no convention, states the one
   explicit assumption and lists the consumed ledger rows as none. I checked
   the list against the full claim page at the commit: its premise paragraph
   links two library result pages and no native claim, and no sentence of the
   page names an L-claim. "None" is right on the whole page, not only on the
   cut.
3. Exact subject: section 3.1 gives the two repository-relative paths and the
   freeze time; section 3.2 names the external version; sections 3.3 and 3.4
   give the read set and its exclusions. The filed assignment names the corpus
   revision by its time, as convention 9 requires of a tracked file; the
   report shows that the reviewer could read the rule pages at that revision.
   The extraction is ruled on under "The subject".
4. Checklist and contract: I compared sections 4.1 to 4.6 line by line with
   the rule pages at the commit. Sections 4.1 ("Report contract — void if any
   part is missing"), 4.2 ("Audit checklist — the canonical failure modes"),
   4.3 ("Whole-claim report") and 4.4 ("Audit checklist", Erdos-specific) are
   each the whole section, from the line after its heading to the line before
   the next heading, with no change. Section 4.5 is the first paragraph of
   "Statement fidelity and validation" with no change, and says that it is the
   first paragraph. Section 4.6 copies the two verdict paragraphs of "Grading
   and claim standing" and the verdict paragraph of "Durable reports and
   current standing", each whole and unchanged, and says where each comes
   from. Item 4 asks for the complete checklist and contract, and both are
   there in full; 4.5 and 4.6 are labelled excerpts added to them.
5. Durable home: section 5 names the report path, the `util/` folder for code,
   the filing folder, and keeps temporary work in scratch.
6. Dependency standing: section 6 says that no corpus claim is consumed and
   what to record instead.
7. Batch and second cycle: section 7 correctly says that neither applies.

**Exclusions.** The assignment supplies no private plan, memory, motivating
narrative, argument for faithfulness or sibling verdict. It mentions that a
separate mechanical record covers the build and the kernel and compares the
files, but gives none of its content or findings; that supports the explicit
assumption and carries no verdict on the question under review.

**Neutrality.** The descriptions of the subject are neutral, with one mildly
leading sentence in section 2: "the two bound targets are the form in which
the Lean file writes that second way". It pairs the bound targets with the
$o(1/n)$ sentence before asking the reviewer to decide. It is a mapping of
the same kind as the table, it is followed by an explicit instruction to
decide, and the reviewer decided it by kernel-checked proofs of its own
(`bounds_iff_tendsto`, `littleO_form_iff`, `bound_targets_iff`). It had no
effect on the verdict.

**Facts the assignment states.** None is wrong. `Challenge.lean` in the tree
is the same file as the frozen copy (byte comparison). It imports only three
Mathlib modules, so "written from Mathlib alone" holds. The claim page's
formalization paragraph says that the Lean project "supplies" the five named
theorems, which section 2's "these five theorems are its claim" fairly
summarizes. Each `git show` of a rule page prints the whole page, and a count
of the three pages for the problem number, the word "Lagrange" and the card's
folder name finds no match, so their other sections carry no text about this
subject. Section 7's "no earlier review of these targets exists" is not
contradicted by anything in my read set. The toolchain `v4.35.0-rc4` is the
one every compile here used; the Mathlib revision is taken under the
assignment's explicit assumption.

## The subject

**Text.** Each section of `mathematical_subject.md` is the text of the page
its heading names, at the commit, unchanged. A line-by-line comparison finds
the "Statement" paragraph identical to that paragraph of
`wiki/problems/polynomials/E1131/_index.md`, and the "Claim" and "Covers"
paragraphs identical to those of
`wiki/problems/polynomials/E1131/claims/2026_12_01_plasma_ai.md`. The file's
title, its freeze line and its two section headings are framing that says
what it is, not page text.

**Left out of the problem page:** the front matter, the navigation lines, the
Status paragraph, Source, References, the Formalization paragraph, the whole
Current assessment section and the generated list of linked library
material. None carries anything the review needed. The claim is read against
the Statement alone. The status field and Current assessment are outside the
cut by item 3. The Formalization paragraph describes the Lean development,
not the claim, and the reviewer read the development itself. The References
and the earlier bounds are context that a statement-fidelity question does
not use.

**Left out of the claim page:** the front matter (title, description,
authors, status, claim value, scope, dates and links), "Who proved what",
"Argument and formalization", "Standing" and "Depends on". "Who proved what"
is attribution, outside the question. "Standing" is outside the cut by
item 3. "Depends on" links library result pages and no ledger row, so the
consumed-row list stays "none". The front matter's claim value and scope are
metadata whose substance the Covers paragraph states in prose. "Argument and
formalization" names the five theorems, which section 2 of the assignment
carries, and has one mathematical sentence: the upper bound takes the nodes
$\pm1$ with the zeros of the Jacobi polynomial $P_{n-2}^{(5/4,5/4)}$, and the
lower bound holds for every node set. That sentence is a statement about the
subject that left the cut; it is ruled on as defect A3 below. It did not
leave the reviewer without it: the module documentation of `Challenge.lean`,
which the reviewer read, carries the same sentence, and no target states
which nodes the upper bound uses.

**Kept material.** Nothing kept is material a reviewer should not have had:
the cut keeps only the Statement, the Claim and the Covers paragraphs, and
the wikilink it keeps was not to be followed. `Challenge.lean` is the subject
itself. Its module documentation carries attribution history, outside links,
the authors' remarks that the bound targets together are equivalent to
`erdos_1131` and that $\min I=2-(1+o(1))/n$ is equivalent to
$n(2-\min I)\to1$, and a remark that a blueprint argues attainment. These
belong to the external file under review and cannot be cut without changing
it. The reviewer tested the two equivalence remarks by kernel proofs of its
own and did not rely on the attainment remark.

**`Challenge.lean`.** The frozen
`<card>/evidence/assets/statement_fidelity/Challenge.lean` is byte for byte
the `Challenge.lean` of the external tree (`cmp` reports no difference).

**My exposure.** Reading the two pages in full exposed me to their standing
text, including the claim page's front matter and its Standing and Depends on
paragraphs, and the problem page's Status and Current assessment. I used that
text only for this check, and none of it in my own finding.

## Assignment defects

**A1. The compile command (disclosed by the report).** The report says that
the compile command of its operating instructions lacked the toolchain
selector, that Lean then took the toolchain of the current directory and
refused the tree's `.olean` files, and that it added
`+leanprover/lean4:v4.35.0-rc4`. The operating instructions are not part of
the filed assignment, so I cannot read them and cannot confirm the account.
Ruling: if it happened, it is an operational defect of the instructions, not
a defect of any of the seven items. The reviewer's handling was sound: the
selector names exactly the toolchain the assignment pins, nothing in the tree
was changed, and my reruns with the same selector reproduce the report's
output line for line. It does not leave the verdict unsupported.

**A2. No comparison of the frozen files with the commit (disclosed by the
report as a limitation).** Ruling: not a defect. By item 3 the reviewer reads
the supplied extraction and never extracts from the repository; checking the
extraction is the grader's task. I made the check (see "The subject"): the
text is unchanged. Resolved.

**A3. The cut leaves out the claim page's "Argument and formalization"
paragraph (not disclosed; the reviewer could not see it).** Item 3 states the
cut for a claim card, a problem page, a source card and a lead page, not for
a claim page. Read by analogy with the problem-page cut, whose mathematical
sections travel, the one mathematical sentence of that paragraph (the nodes
of the upper bound, and the lower bound holding for every node set) arguably
should have travelled. Ruling: a minor defect of the extraction that leaves
the verdict supported. The reviewer had the same sentence from the module
documentation of `Challenge.lean`. No target states which nodes the upper
bound uses, so the sentence bears on no row of the claim table and no
sentence of the Covers paragraph; checking it would mean reading the proof
modules, which the question excludes. The clause "the lower bound holds for
every node set" is true of the targets, since $m_n\le I(x)$ for every node
set $x$. This grade accepts nothing about the sentence on the upper bound's
nodes.

**A4. The mildly leading sentence of section 2 (not disclosed).** Ruled on
under "Neutrality" above: not a defect that needs repair, and without effect
on the verdict.

**Considered and not defects.** The consumed-row list "none" (correct on the
whole page); the excerpted sections 4.5 and 4.6 (labelled, whole paragraphs,
added to the complete contract and checklist); the corpus revision named by
its time in the filed assignment (convention 9).

## Contract, part by part

**Subject block.** Present and complete. It gives the reviewer by role and
independence facts and the disclosed model, the UTC date of examination, the
two frozen paths and the freeze time, the external version and the modules
read by tree-relative path, the claim scope and conventions, and the
independent code with its location, rerun commands and printed output. The
rerun commands work as written; I ran them.

**Independence section.** Present. It records the separation from
authorship, the allowed material and the material actually read (the Mathlib
list is in Premises), the frozen-subject position, and the exposures. Two
small items of reading lie outside the letter of the read set and are listed
openly; they are ruled on below.

**Restatement.** Present and doing what the contract asks. It restates the
Statement and the Claim and Covers in the reviewer's words with every
quantifier and scope condition, unfolds `nodeSets`, `lagrangeIntegral` (down
to `Lagrange.basis`, `Lagrange.basisDivisor`, `Polynomial.eval`,
`intervalIntegral` and `MeasureSpace.volume`), `minI` (down to the real
`sSup`), the constant (down to `Real.Gamma`, `Complex.Gamma` and `Real.pi`),
`Nat.cast`, `Filter.atTop` and `𝓝`, and states each of the five targets in
ordinary words before comparing them. I checked each account of a definition
against the source; each is correct (see "The grader's own finding").

**Checklist.** Present. Each of the ten Erdos items has an explicit verdict
with a reason; "Finite and statistical overreach" is marked not applicable
with its reason. Each of the seven shared canonical failure modes and each of
the twelve named patterns has an explicit mark. No item is passed over in
silence.

**Weakest steps.** Present: three steps, each rederived in the reviewer's own
words and tied to the part it supports (the bound shapes and the limit for
rows 2 and 3; `minI` as the true infimum and the non-vacuity of the explicit
bound for every row; the reading of "min" for the Covers paragraph's first
sentence). The derivations are correct.

**Strongest attack.** Present: the attack that `Solution.lean` proves other
statements than `Challenge.lean` writes, through shadowing names, instances
or a different `Erdos1131/Statement.lean`, with why it failed, and eight
further attacks, each with why it failed.

**Premises.** Present: no corpus claim consumed, with the reason; the explicit
assumption of the assignment and one more the reviewer added (that the
`.olean` files were built from the sources read), both placed under the
separate mechanical record; the Lean, Mathlib and Lean-core declarations
relied on, each with its reading depth; and the batch order (not a batch).

**Findings on the claim table.** Present: a finding on each of the five rows,
on the "that is" sentence, on "since $c^*\ne1$" and "is false", and on the
decimal.

**Findings on the Covers paragraph.** Present: a finding on each of its three
asserting sentences, and on whether it says more or less than it should.

**Verdict and limitations.** Present: **refutation-failed**, written in full,
with five limitations. Grading is left to the grader.

## Independence and exposure ruling

The reviewer qualifies. The report records a fresh context, isolation from
the authors and their context, no outside reading, and only read-only git
commands on the corpus. Each disclosed exposure, by the content test of
"Independence and the assignment":

- **General instruction files.** They state working rules and nothing about
  Problem 1131, the claim or the Lean development; my own context held the
  same kind of files and I confirm that they carry no such text. Nothing in
  the report could only have come from them. Immaterial.
- **The listing of the card's `evidence/` and `evidence/verify/` folders.**
  It showed file and folder names, among them a replay receipt, and no
  content. Section 3.4 of the assignment excludes evidence folders, so the
  listing is a small breach of the read set in form. The report's mention of
  a separate mechanical record comes from the assignment, not from the
  listing; no finding, attack or charge strength follows the names.
  Immaterial.
- **The module documentation of `Challenge.lean` and
  `Erdos1131/FinalAssembly.lean`.** Allowed reading. Its attribution history
  appears nowhere in the report's reasoning. Its equivalence remarks were
  proved independently, and its proof outline is not relied on. The direction
  of the strongest attack follows the charge of section 1 (fourth bullet), not
  the documentation. Immaterial.
- **Lean core files `Lean/Environment.lean` and `Lean/Util/FoldConsts.lean`.**
  Read for the metaprogramming of `#dump_targets`, not for a definition the
  targets reach, so outside the letter of section 3.3, item 4. They carry
  nothing about the subject. Immaterial.

**My own exposures.** The full text of the two pages for the subject check,
standing text included, as recorded under "The subject". A listing of the
external tree's top folder and of its `Erdos1131/` folder, which showed the
names of their files and folders, among them the README, the
`formalization.yaml`, the blueprint and scripts folders, the Lake files and
the proof module folders; I opened none of them. One file outside
my read set, the tree's one-line `lean-toolchain`, which names
`leanprover/lean4:v4.35.0-rc4` and nothing else. A count of the three rule
pages for mentions of the subject (none). My context also held the
organization's and the repository's general instruction files for coding
agents, which say nothing about this subject. None of this entered my own
finding.

## The grader's own finding

**Definitions.** I read each definition the targets reach and confirm the
report's account of it.

- `nodeSets n` is
  `{x | Function.Injective x ∧ ∀ k, x k ∈ Set.Icc (-1 : ℝ) 1}`;
  `Function.Injective f` is `∀ a₁ a₂, f a₁ = f a₂ → a₁ = a₂` and
  `Set.Icc a b` is `{x | a ≤ x ∧ x ≤ b}`. So a node set is an ordered tuple of
  distinct points of the closed interval $[-1,1]$.
- `lagrangeIntegral x` is `intervalIntegral (fun t => ∑ k, (eval t (basis
  univ x k)) ^ 2) (-1) 1 volume`, with `Lagrange.basis s v i =
  ∏ j ∈ s.erase i, basisDivisor (v i) (v j)` and `basisDivisor x y =
  C (x - y)⁻¹ * (X - C y)`. With `s = univ` this is
  $l_k(t)=\prod_{j\ne k}(t-x_j)/(x_k-x_j)$. `intervalIntegral f a b μ` is
  $\int_{(a,b]}f\,d\mu-\int_{(b,a]}f\,d\mu$, and `volume` is Lebesgue
  measure. The `∑` syntax takes its body at precedence 67, below `^` at 75,
  and the `pp.all` value I printed puts `HPow.hPow … 2` inside the
  `Finset.sum` body.
- `minI n` is `sInf (lagrangeIntegral '' nodeSets n)`, and the real `sInf s`
  is `-sSup (-s)`, where `sSup s` is a chosen least upper bound when `s` is
  nonempty and bounded above and `0` otherwise.
- The constant is `Real.Gamma (1 / 4) ^ 4 / (16 * Real.pi ^ 2)`. The printed
  type shows `Real.Gamma` applied to real division of `1` by `4`.
  `Real.Gamma s` is `(Complex.Gamma s).re` and equals
  $\int_0^\infty e^{-x}x^{s-1}\,dx$ for $s>0$; `Real.pi` is twice the chosen
  zero of $\cos$ in $[1,2]$.
- `Filter.atTop` on `ℕ` is `⨅ a, 𝓟 (Ici a)`, and the printed types take `𝓝`
  in the topology of `Real.pseudoMetricSpace`.

**The targets against the claim.**

- `Erdos1131.erdos_1131` states $n(2-m_n)\to c^*$ with
  $c^*=\Gamma(1/4)^4/(16\pi^2)$ and $m_n$ the infimum of $I$ over $n$ distinct
  nodes of $[-1,1]$: the claim's limit. Faithful.
- `Erdos1131.minI_upper_bound` and `Erdos1131.minI_lower_bound` state, for
  every real $\varepsilon>0$, an $N$ with $m_n\le2-(c^*-\varepsilon)/n$, and
  an $N$ with $2-(c^*+\varepsilon)/n\le m_n$, for all $n\ge N$. Each says
  what its row says. Together they are equivalent to the limit, and the limit
  is equivalent to $m_n=2-c^*/n+o(1/n)$: for $n\ge1$ the bounds read
  $c^*-\varepsilon\le n(2-m_n)\le c^*+\varepsilon$, and
  $m_n=2-c^*/n+r_n$ with $nr_n\to0$ is the same as $n(2-m_n)\to c^*$. The
  report's kernel proofs of both equivalences compile on my rerun. Faithful.
- `Erdos1131.not_tendsto_one` states that $n(2-m_n)$ does not tend to $1$:
  the claim's sentence. Faithful. The problem's $\min I=2-(1+o(1))/n$ is
  $n(2-\min I)\to1$, so the clause "is false" follows, with $\min I$ read as
  $m_n$ as the report's third weakest step argues.
- `Erdos1131.lagrangeIntegral_explicit_lower_bound` states, for every
  $n\ge1$ and every injective $x$ with values in $[-1,1]$,
  $2-807/n\le I(x)$ with real division: the claim's last sentence, whose
  nodes lie in $[-1,1]$ by the Claim's first sentence. Faithful.
- The decimal $1.0942198076\ldots$ is a correct rendering; the report's
  program gives two 60-digit routes that agree to 35 significant digits.

**The Covers paragraph.** Each asserting sentence is true of the targets.
"The answer is no" to the second question follows from `not_tendsto_one`.
The claim gives the first-order asymptotic of $m_n$ and states no exact value
for any fixed $n$: no target states $m_n$ for a fixed $n$. No target asserts
that the infimum is attained, no target names a node set, and the bound
targets give $N$ for each $\varepsilon$ with no bound on $N$, so they give no
rate; the explicit bound bounds $n(2-m_n)$ by $807$ and is no rate for the
limit. The paragraph claims no more than the targets give, and it omits
nothing it needs.

**Checks of the report's evidence.** I reran the three files and got the
outputs the report quotes. `ChallengeFidelity.lean` shows what the report
says: `minI_isGLB` shows that `minI n` is the greatest lower bound of the
values for every $n$; `bounds_iff_tendsto` and `littleO_form_iff` prove the
two equivalences for any sequence and constant; and `bound_targets_iff` is
the term `bounds_iff_tendsto minI _` checked against
`type_of% @Erdos1131.minI_upper_bound ∧ type_of% @Erdos1131.minI_lower_bound
↔ type_of% @Erdos1131.erdos_1131`, so the kernel itself matches the declared
types to the general shape. The `pp.all` comparison prints full names,
instances and universes. Since no `type:` or `value:` line differs, and the
only `Erdos1131` constants reached are the three definitions, whose values
also agree, the statements `Solution.lean` proves are the statements
`Challenge.lean` writes. I also compared the source text: the three
definitions of `Erdos1131/Statement.lean` are identical to those of
`Challenge.lean`, and the five statements of `Solution.lean` and of the
`_proved` theorems of `Erdos1131/FinalAssembly.lean` differ from those of
`Challenge.lean` only where a proof begins. Each attack the report lists as
failed (square of the sum, natural-number $1/4$, junk infimum, junk division
at $n=0$, empty hypotheses, weakened bound shapes, an overclaiming Covers, a
wrong decimal) failed on my reading too.

**Attacks of my own.**

1. *The definitions on concrete node sets.* The report never evaluates $I$ on
   any node set; its pins fix shapes and bounds. A wrong integrand, interval,
   measure or basis could pass those pins. I worked two instances by hand and
   had the kernel check them against the Lean definitions
   (`grader_concrete_instances.lean`). With one node, $l_1=1$ and $I=2$, and
   `minI 1 = 2`. With the nodes $-1,1$, $l_1(t)=(1-t)/2$ and
   $l_2(t)=(1+t)/2$, so $l_1^2+l_2^2=(1+t^2)/2$ and
   $I=\int_{-1}^1(1+t^2)/2\,dt=4/3$; the kernel proves
   `lagrangeIntegral ![-1, 1] = 4 / 3` and hence `minI 2 ≤ 4 / 3`. The square
   of the sum would give $2$, the interval $[0,1]$ would give $2/3$, and a
   different basis or measure another value. The attack failed: the Lean
   integral is the problem's integral on these instances, and `minI` takes
   the problem's value at $n=1$.
2. *"Since $c^*\ne1$" from the targets alone.* The report checks $c^*\ne1$
   by its decimal. The targets carry it without any numerics: if $c^*=1$,
   `erdos_1131` would say that $n(2-m_n)\to1$, which `not_tendsto_one`
   denies. So the claim's "since" clause and its conclusion are consistent
   with, and entailed by, the targets taken together. The attack, that the
   claim's reason might not match its targets, failed.
3. *Ordered tuples against sets of nodes.* The claim itself indexes its nodes
   $x_1,\dots,x_n$, so a tuple is its own object; and $I$ is symmetric under
   relabelling, since permuting the nodes permutes the family $(l_k)$. The
   infimum over injective tuples is the infimum over sets of $n$ distinct
   nodes. No difference.

**My finding.** Each of the five targets states its row of the claim
faithfully, the two bound targets together say what the "that is" sentence
says, and each asserting sentence of the Covers paragraph is true of the
targets. I agree with the report's verdict, **refutation-failed**.

## Rulings on the report's findings and limits

**Findings.**

- Rows 1 to 5 faithful: upheld.
- The two bound targets together equivalent to the limit and to
  $m_n=2-c^*/n+o(1/n)$: upheld, and kernel-checked on my rerun.
- "Since $c^*\ne1$", "does not tend to $1$" and "is false": upheld; my second
  attack adds that the targets themselves entail $c^*\ne1$.
- The explicit bound has content only for $n\ge404$, and that is a property
  of the bound, not a difference between claim and target: upheld
  ($807/403>2>807/404$).
- The decimal $1.0942198076\ldots$ correct: upheld.
- Covers sentences 1 to 3 accurate, and the paragraph neither overclaims nor
  omits: upheld.
- No sentence of the claim needs to change: upheld.
- The optional rewording of the Covers paragraph's last sentence: the report
  rightly calls it optional and not a finding against the claim. The
  sentence is true as it stands; this grade does not call for the change.
- The checklist verdicts, the three weakest steps and the strongest attack:
  upheld as stated.
- No consumed corpus claim: upheld, on the whole claim page as well as the
  cut.

**Limitations.**

- Statement fidelity only; proofs, axioms, build and kernel under a separate
  record: upheld; this grade has the same limit.
- The comparison of proved and written statements reads the built `.olean`
  files, under an explicit assumption: upheld. My own reruns read the same
  files, so this grade shares the limit. The assumption is properly placed
  under the separate mechanical record.
- No comparison of the frozen files with the commit: resolved by my subject
  check; the limitation no longer applies to the accepted judgment.
- Weakest step 3 reads "min" as the infimum without establishing
  attainment: upheld. The reading is sound either way, and the claim does
  not assert attainment.
- The optional wording is not a correction the verdict depends on: upheld.

**The reported compile-command defect.** Ruled on as A1: immaterial.

## Disagreements with the report

1. Under the checklist item "Computation" the report says that the subject
   makes no computational claim. The Claim paragraph does print one numerical
   value, $1.0942198076\ldots$, and the report checks it elsewhere (the
   decimal finding and `constant_decimal.py`). The disagreement is about
   wording only; the value was checked.
2. The independence section says that nothing was read beyond the allowed
   material, while the report's own lists include two Lean core files read
   for metaprogramming and a listing of the card's evidence folders. Both are
   disclosed in the report, and both are immaterial (see the ruling above).
   The disagreement is that they are small excursions from the read set,
   which the report could have called so.
3. The report calls the compile-command problem a defect of its operating
   instructions. I cannot see those instructions, so I neither confirm nor
   deny it; it is not a defect of the filed assignment.

On every mathematical point I agree with the report.

## Grade

**Pass.** The report meets the whole contract: every part is present and does
what the contract asks, every checklist item has an explicit verdict, and its
attacks are serious and preserved with runnable code. The reviewer is
independent, and each disclosed exposure is immaterial by the content test.
The assignment's one extraction defect (A3) leaves the verdict supported.

**Verdict accepted: refutation-failed.** In the meaning that section 4.6 of
the assignment gives it here: every target states its part of the claim
faithfully, and the Covers paragraph survives the attacks.

**Changes to a page.** None. No sentence of the Claim or Covers paragraphs
needs a change, and the verdict holds for the claim page as it stood at the
freeze. Any sentence that a page adds to characterize this review or this
grade must give the verdict as **refutation-failed**, the grade as pass, and
the scope as stated under "Accepted judgment".

## Accepted judgment

This grade accepts that the five Lean target statements of `Challenge.lean`,
`Erdos1131.erdos_1131`, `Erdos1131.minI_upper_bound`,
`Erdos1131.minI_lower_bound`, `Erdos1131.not_tendsto_one` and
`Erdos1131.lagrangeIntegral_explicit_lower_bound`, say what the claim's Claim
paragraph says, row by row, and that the statements `Solution.lean` proves,
over the definitions of `Erdos1131/Statement.lean`, are those same
statements. It accepts that the two bound targets together state the limit
and the form $m_n=2-c^*/n+o(1/n)$, that each asserting sentence of the Covers
paragraph is true of the targets, and that the printed decimal is a correct
rendering of the constant. Under `docs/verification.md`, "Review and
acceptance", this is the graded fresh-context review that finds the targets
to be the result the partial claim states.

It does not cover the following. It says nothing about whether the proofs
are correct, what axioms they use, or whether the tree builds and replays;
that is the subject of a mechanical record this grade did not examine. It
takes as given that the files read are those of the external repository at
the named commit, and that the built `.olean` files come from those sources.
It says nothing about whether the result is new or whose it is, and it
accepts no written proof, including the paper proofs of the external
development. It does not accept the claim page's sentence on which nodes the
upper-bound proof uses, nor any page text outside the Claim and Covers
paragraphs, nor the claim page's front-matter values. It asserts no numerical
tier.
