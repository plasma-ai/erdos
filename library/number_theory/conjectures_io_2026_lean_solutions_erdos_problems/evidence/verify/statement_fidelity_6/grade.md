---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/grade
title: "Grade: second-cycle statement-fidelity review of Problem 354"
desc: |
  Pass for the second-cycle report on the Problem 354 target, with the verdict
  refutation-failed accepted and no correction to any page; six of its seven
  attacks are ruled structurally different from the first cycle's.
created: 2026-11-29T07:51:26Z
updated: 2026-11-29T07:51:26Z
---

# Grade: second-cycle statement-fidelity review of Problem 354

***

## Subject and independence

The grader is a fresh-context grader (model: Claude Opus 5.5), given only its
grading task. It did not write the report it grades, the claim page, the
problem page, the assignment or the extraction, and took no part in the earlier
review. It is distinct from the reviewer and from the pages' authors. It read
only the material its task allows, listed below with its exposures.

Date of examination: 2026-11-29 (UTC).

What was graded:

- the report,
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/review.md`;
- the assignment it answers,
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_6/assignment.md`;
- the frozen extraction it read, the three files `index.txt`,
  `01_e0354_claim.txt` and `02_e0354_problem.txt` of
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_6/extraction/`.

The reviewed subject is the text of two corpus pages as they stood at the
corpus commit of 2026-11-29T06:45:23Z:

- `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md` (the claim
  page);
- `wiki/problems/additive_bases/E0354/_index.md` (Problem 354).

The rule pages read, at that commit: `docs/verification.md` in full,
`docs/lean_authoring.md` section "Statement fidelity and validation", and
`docs/anatomy.md` section "Tiers".

External revisions, as the assignment names them:

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`, with toolchain
  `leanprover/lean4:v4.33.1`, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`
  and Batteries `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` (the unported pins);
- the audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at commit
  `7af5c26410631a213de97a3d327a5fac8ad9ca14`;
- the task folder `pool/tier-1/erdos-354-parts-i-formalized` of
  conjectures-tasks at commit `275ef4824c41d41f97ac4e9fff95ca471de9341d`;
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at commit
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`;
- the replay environment: `leanprover/lean4:v4.34.1`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, formal-conjectures
  `7d1a8c9912747679d0093f6d1216420c33ee5ffa` with the audit patch applied and
  then the corpus's port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`;
  Lean core at the tag `v4.34.1` of <https://github.com/leanprover/lean4>.

Material the grader read, beyond the task, the report, the assignment, the
extraction and the rule pages:

- the two full pages at the commit, for the extraction check only;
- the section "F3: Problem 354, first question" of the first cycle's report,
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/review.md`,
  for the check of the assignment's section 7 only (the grader saved that file
  to its scratch directory and read the file's heading list and that section,
  nothing else);
- the port diff, by its path;
- from formal-conjectures at the pinned commit: `354.lean`, `lakefile.toml`,
  `lake-manifest.json`, `lean-toolchain`, the two root files, and every module
  the two root files list (183 files), the last searched as text only;
- the audit patch, `Challenge.lean` and `manifest.json` of the task folder, and
  `lean/TaskSupport.lean`;
- Mathlib at `d13f23b…`: `Mathlib/NumberTheory/Real/Irrational.lean`,
  `Mathlib/Algebra/Order/Floor/Defs.lean`,
  `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`,
  `Mathlib/Order/Filter/AtTopBot/Defs.lean`; at `0df444a…` the first two;
- Batteries at `f2effa3…`: `Batteries/Util/ExtendedBinder.lean`;
- Lean core at `v4.34.1`: `src/Init/Core.lean`, `src/Init/Prelude.lean`,
  `src/Init/Meta/Defs.lean`, `src/Init/BinderPredicates.lean`,
  `src/Lean/Elab/Extra.lean`, `src/Lean/Elab/SyntheticMVars.lean`.

Nothing was built or elaborated, and no Lean was run. No web search was made.

## The assignment

**The seven items.** The assignment carries each item of "Independence and the
assignment". (1) Section 1 is a refutation charge that names the failure kinds
of a fidelity review and says agreement is not the goal. (2) Section 2 states
the claim F1, its reading and question by extraction file, the conventions,
two explicit assumptions and the consumed ledger rows (none), with the reason
derived from the frozen bytes. (3) Section 3 names the two pages by path, the
freeze time, the cut date, the extraction path and the pinned external
revisions. (4) Section 4 copies the contract and checklists. (5) Section 5
names the durable home and the `util/` folder. (6) Section 6 states that there
is no dependency standing to check, and why. (7) Section 7 states that no
reproduction leg is needed, because nothing is computed, and gives the first
cycle's attacks with the requirement of distinct ones.

**Exclusions.** The assignment supplies no plans, advocacy, motivating
narrative, sibling verdict or unrelated approach information. It says that the
corpus replayed the record and on what toolchain, which it needs in order to
define the environment; it does not say what the replay found about the
statement. The exclusion list in section 3.4 bars the pages themselves, the
earlier review, the record's Lean file, and all review and acceptance sources.

**Sections 4.1 to 4.5.** The grader compared them with the rule pages at the
commit by an exact text comparison. Sections 4.1 ("Report contract — void if
any part is missing"), 4.2 ("Audit checklist — the canonical failure modes"),
4.3 ("Whole-claim report") and 4.4 (the Erdos "Audit checklist") are
byte-identical to the rule text after their introductory lines. Section 4.5 is
byte-identical to the first paragraph of `docs/lean_authoring.md` "Statement
fidelity and validation". Section 4.6's two quoted passages appear in it
unchanged. Nothing is shortened or altered.

**Neutrality and facts.** The descriptions of the subject are neutral: they
pose the two questions of the review without suggesting an answer, and the
example consequence sentence in section 1 is offered as a target of attack.
Every fact the assignment states about the subject that the grader checked is
right: the task's `Challenge.lean` declares `Bounty.target` through
`fcTypeOfName%`; that elaborator is in `lean/TaskSupport.lean`; the unported
toolchain, Mathlib and Batteries pins are as stated; the port diff rewrites
`lake-manifest.json` and `lakefile.toml`. One wording is loose: section 3.2
places the answer marker in `FormalConjecturesUtil/Answer.lean`, while its
syntax is declared in `FormalConjecturesUtil/Answer/Syntax.lean`, which
`Answer.lean` imports. That changes nothing.

**Section 7.** Against the first cycle's section on this claim, the six listed
attacks are faithful: that section compared the reading's parts with the Lean
statement, checked the quotation by expanding the marker and binder notation,
built the index-set bijection, compared integers with natural numbers, checked
the Formulation's conventions, and took each Covers clause as a limit. The list
gives none of that section's findings or verdicts, and its wording leans
neither way. It omits two minor things the first cycle also recorded: a
one-line uniformity verdict (the threshold may depend on the pair on both
sides) and a remark that the declaration reads the same at two
formal-conjectures commits. The first is covered by item 1's words "hypotheses,
quantifiers and conclusions". The second concerns the declaration across
formal-conjectures revisions, not the dependency revisions that the report's
A4 compares. Neither omission misleads the reviewer about what was already
attacked. The grader rules section 7 faithful and neutral.

## The extraction

The grader compared each extraction file with its page at the commit. Each
kept span is an exact substring of the page, the spans occur in the page's
order, and the only added lines are the `[Extraction cut:` markers. Where a
cut begins inside a line (the two descriptions), the kept part is printed
unchanged and the marker stands on its own line, as `index.txt` says.

**What the cuts removed, claim page.** The front matter other than the title
and description (the page name, status, claim, scope, evidence, dates, authors
and links); the description's last sentence, on the bounty site's certification
and payment; the Claim section's account of the proof's structure and its links
to a result page and a source card; and every later paragraph: claimant and
posting, acceptance and its record of an earlier review and correction, the
bounty site's certification, notes on revisions, "Depends on" and the replay
record.

**What the cuts removed, problem page.** The front matter other than the title
and description (including a standing sentence in the description), the
navigation links, the Status, Source, References and Formalization paragraphs,
and every later section (Current assessment, which holds an Origin paragraph
quoting the original sources, standing of both questions, Progress and known
results, and linked library material).

**Cut text the review needed.** None. The cut text that makes claims about
the subject is of three kinds. First, acceptance sentences saying that the
target's type and reached definitions match the formal-conjectures statement:
the assignment requires the reviewer to establish that independently, and the
report did. Second, the Formalization paragraph's history of the
formal-conjectures file, which pins a later formal-conjectures revision than
section 3.2: the claim page's kept text names no revision, and the assignment
defines the replay tree directly, so the statement is judged there. Third, the
Origin paragraph's quotation of the original question, which bears on how
repeated values count: the problem page's kept Formulation already fixes that
reading, and the question is defined as the Statement read by its Formulation.
Under `docs/verification.md` item 3, Current assessment, status and standing do
not travel; the cut follows the rule.

**Kept text a reviewer should not have had.** None of consequence. The claim
page's title and description travel because the assignment defines them as part
of the reading; they carry the claimant's handle and the claim itself, not
standing or acceptance. The problem page's Formulation ends "the two readings
have different answers below", a forward pointer to cut standing text about the
second question. It says nothing about the first question and gives no answer,
so it is harmless to this review.

## Assignment defects

**Disclosed by the report.**

- *Read scope for ambient declarations.* The reviewer fetched all 170 modules
  of `FormalConjecturesForMathlib/` and searched them. `354.lean` imports
  `FormalConjecturesUtil`, which publicly imports all of them, so any global
  instance or notation in them takes part in elaborating the statement. Item 3
  of section 3.3 allows files "that the statement reaches or that defines
  notation it uses"; the reviewer's reading is the only one that lets that test
  be applied. The files are public Apache-licensed source with nothing about
  reviews or verdicts. Ruling: a gap in the assignment's wording, soundly
  handled; no verdict is left unsupported. The grader made the same reading for
  its own search.
- *Lean repository file listing.* Section 3.3 item 7 allows Lean source files
  but names a listing only for formal-conjectures and Mathlib. The reviewer
  fetched the Lean listing once to locate Lake files. It holds file names only,
  and nothing excluded. Ruling: a minor departure, immaterial.
- *Answer-marker location.* As stated under "The assignment": loose wording,
  no defect of substance; the reviewer read both files.
- *Consumed ledger rows.* The reviewer agrees that none are consumed. The
  grader agrees: the subject names no native claim, and "Hegyvári's conjecture"
  in the Covers paragraph is named as context that the target does not touch,
  not used as a premise.

**Not disclosed.** The grader found no other assignment defect. The section 7
omissions noted above are not defects that affect any verdict.

## Contract, part by part

**Subject block (report section 1).** Present. It identifies the reviewer by
role, isolation and model; names both pages by path and the freeze time; names
the extraction by path and states it was read in full; states the claim scope
and convention; lists the external revisions as the assignment gives them;
gives the date; and says no code was used. It does what the contract asks.

**Independence section (section 1).** Present. It records separation from
authorship, the material allowed, the material actually read (in detail, with
search depth), that the frozen text is what was read, and the one exposure.
It does what the contract asks.

**Restatement (section 3).** Present. It restates the Lean statement, the
reading and the question with every quantifier, the threshold's dependence,
the empty sum and the index convention. Its account of the reading is drawn
from the Claim section and Covers paragraph; the title and description are not
restated separately. The grader decides those sentences below.

**Checklist (section 5).** Present and complete. Each of the ten Erdos items
has a verdict, with a reason for each that does not apply. Each of the seven
shared canonical modes and each of the twelve named patterns has an explicit
verdict. The two neighbouring disciplines do not apply and are not mentioned,
which the contract permits.

**Weakest steps (section 6).** Present: three steps (binder types, answer
mode, order on ℤ), each rederived with how it composes with the rest.

**Strongest attack (section 7).** Present: A1, with the mechanism of its
failure traced to source lines.

**Premises (section 8).** Present: no corpus claim consumed; each external
interface with its reading depth; four explicit assumptions, the assignment's
two among them; no batch order.

**Verdict and limitations (section 9).** Present: **refutation-failed**,
written in full, with five limitations.

**Difference from the first cycle (section 10).** Present. Rulings by attack:

- A1 (binder types under numeral defaulting) is structurally different. The
  first cycle took the binder domain as fixed; A1 attacks the elaboration
  process with a counterfactual in which the statement would be vacuous.
- A2 (build configuration and answer mode) is different: it asks which mode
  the marker is expanded in and whether the task's elaborator substitutes,
  where the first cycle expanded the marker.
- A3 (ambient instances and notations) is a different surface.
- A4 (revision drift of the reached Mathlib, Batteries and core definitions) is
  a different surface.
- A5 (degenerate filter, satisfiable hypothesis, discriminating predicate) is a
  different refutation strategy: models on both sides, not clause comparison.
- A6 (quantifier order and the threshold) is not structurally different. The
  assignment's item 1 names quantifiers among what the first cycle compared,
  and the report's sentence "None of (1)-(6) concerns quantifier order" is
  wrong on that wording. A6's witness against a uniform threshold adds a model,
  but the surface is the same. It counts as a route tested twice.
- A7 (the Statement's union against its own "That is" clause) is different:
  it tests the question against itself, where item 5 tested the Formulation
  against the definitions.

Six of the seven attacks are structurally different, and together they cover
every part of F1 on a surface the first cycle did not use. The requirement of
"Independent routes and repeated review" is met.

## Independence and exposure ruling

The reviewer is independent: a fresh context given only the assignment, with
no part in the pages, the Lean, the formal-conjectures statement or the earlier
review.

**The reviewer's disclosed exposure.** At start the environment loaded the
corpus's root agent-instruction file and the organization-wide one. By the
content test: they state general rules on layout, gates, conventions and
publication, and nothing about Problem 354, the record, any review or any
verdict (the same two files reached the grader's context, so the grader can
confirm this). Nothing in the report could only have come from them; no
attack's direction or the strength of the charge follows them. Ruling:
immaterial.

**The procedural reads.** The full search of the formal-conjectures support
modules and the one Lean file listing are allowed or harmless (see "Assignment
defects"). Ruling: immaterial.

**Contamination by the earlier review.** The report shows no sign of the first
cycle's findings. Its attacks do not single out any sentence the first cycle
found wanting, and it states no expectation about the earlier outcome.

**The grader's own exposures.** The grader read the two full pages, including
their standing, acceptance and certification text, the claimant attribution
and the record of the earlier review's verdict and a correction made after it;
and the first cycle's section on this claim, including its verdict. The same
two instruction files loaded into the grader's context at start. The grader
used none of this in its own finding, which rests only on the Lean sources and
the extraction.

## The grader's own finding

### Shared facts

The grader established the target's type from the pinned sources.

The task's `Challenge.lean` (conjectures-tasks, held under reserved terms; one
line, line 6) states the target:

```lean
theorem target : fcTypeOfName% "Erdos354.erdos_354.parts.i" := by
```

In `lean/TaskSupport.lean` (lines 8-10 and 54-60), the elaborator looks up the
named constant and returns its stored type; it substitutes nothing. The
task's `manifest.json` has an empty answer policy and lists the source theorem
as a forbidden dependency. So the target's type is the type stored for
`Erdos354.erdos_354.parts.i` when the problem module is built.

The declaration (formal-conjectures `FormalConjectures/ErdosProblems/354.lean`,
lines 27, 30-34 and 39-42, Apache License 2.0):

```lean
noncomputable def FloorMultiples (a γ : ℝ) (n : ℕ) : ℤ := ⌊γ ^ n * a⌋
```

```lean
noncomputable def FloorMultiples.interleave (a b γ : ℝ) (n : ℕ) : ℤ :=
  if n % 2 = 0 then
    FloorMultiples a γ (n / 2)
  else
    FloorMultiples b γ (n / 2)
```

```lean
@[category research open, AMS 11]
theorem erdos_354.parts.i : answer(sorry) ↔ ∀ᵉ (α > 0) (β > 0), Irrational (α / β) →
    IsAddCompleteNatSeq' (FloorMultiples.interleave α β 2) := by
  sorry
```

The definitions it reaches
(`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean`, lines
38-39 and 96-97, Apache License 2.0):

```lean
def subseqSums' (A : ℕ → M) : Set M :=
  {n | ∃ B : Finset ℕ, n = ∑ i ∈ B, A i}
```

```lean
def IsAddCompleteNatSeq' (A : ℕ → M) : Prop :=
  ∀ᶠ k in Filter.atTop, k ∈ subseqSums' A
```

The audit patch changes seven other problem files and one subset file; it does
not touch `354.lean` or any support module. The port diff changes nine support
modules, the import linter, the manifest, the lakefile and the toolchain file;
the grader found no hunk that adds an instance or notation, or names
`Irrational`, `IsAddCompleteNatSeq'`, `FloorMultiples` or `Erdos354`. In
`lakefile.toml` the port removes the library `FormalConjecturesAnswerPostpone`,
the only place that set `weak.google.answer = "postpone"`; the remaining
problem library sets no answer option. `FormalConjecturesUtil/Answer.lean`
registers the option with default `alwaysTrue` (lines 66-69), and in that mode
(lines 138-139, Apache License 2.0):

```lean
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

`↔` is `infix:20 " ↔ " => Iff` (core `src/Init/Core.lean` line 197), so the
marker is elaborated against `Prop`, and syntax equality on `TSyntax` compares
the raw syntax by `structEq`, which ignores source information (core
`src/Init/Meta/Defs.lean` lines 519-528). The marker becomes the constant
`True`. `∀ᵉ (α > 0) (β > 0), b` expands to `∀ α > 0, ∀ β > 0, b` (Batteries
`Batteries/Util/ExtendedBinder.lean` lines 44-55), and `∀ x > y, p` to
`∀ x, x > y → p` (core `src/Init/BinderPredicates.lean` line 55).

The binder types are real. `α > 0` is elaborated by `elabBinRelCore` under
`withSynthesizeLight` (core `src/Lean/Elab/Extra.lean` lines 497-499; the
comment there describes this exact case, a numeral compared before the other
side's type is known), and `withSynthesizeLight` runs synthesis with
`postpone := .yes`, which never reaches `synthesizeUsingDefault` (core
`src/Lean/Elab/SyntheticMVars.lean`, the loop of lines 611-648 and
`withSynthesizeLightImp`). The later explicit arguments of `interleave`, whose
parameters are `ℝ`, then fix both types.

Mathlib's `Irrational x` is `x ∉ Set.range ((↑) : ℚ → ℝ)`
(`Mathlib/NumberTheory/Real/Irrational.lean` line 37 at both revisions);
`Int.floor` is the floor of a `FloorRing`, whose Galois connection pins it as
the greatest integer below (`Mathlib/Algebra/Order/Floor/Defs.lean` line 178
and 248, line 180 and 250 unported); `atTop` is `⨅ a, 𝓟 (Ici a)`. These read
the same at the replay and unported pins.

So in the replay environment the target's type is `True ↔ P`, where `P` says:
for every real `α > 0` and real `β > 0` with `α/β` not rational, there is an
integer `N` such that every integer `k ≥ N` is the sum of the terms of
`⌊α⌋, ⌊β⌋, ⌊2α⌋, ⌊2β⌋, ⌊4α⌋, …` over some finite set of positions, each
position used at most once. This is the report's account; the grader confirms
each of its parts.

### F1: Problem 354, first question

**The reading.** The Claim section states `P` in the pair-of-sets form; the
correspondence of positions `2s` and `2t+1` with pairs `(S,T)` makes the two
forms the same proposition. Its quotation of the Lean is the target's type.
Its accounts of `interleave`, `subseqSums'` and `IsAddCompleteNatSeq'` match
the definitions. The Covers paragraph's limits all hold: base `2`, the
irrational-ratio hypothesis, sums over positions, exponent `0` included; no
strong-completeness claim (the target uses `IsAddCompleteNatSeq'`, not
`IsAddStronglyCompleteNatSeq`, and asserts nothing after removing terms); no
set-union claim; nothing about a base `γ ∈ (1,2)`; nothing about pairs with a
rational ratio, which the hypothesis excludes.

The title says the first question is answered yes; the description says that
"the doubling floors of two positive reals with irrational ratio form a
complete sequence, answering the first question". Both match `P`: the
description carries both hypotheses (positivity and an irrational ratio), the
base (doubling), every exponent from `0`, and completeness in the problem's
sense. The handle and the words "bounty-site Lean proof" are provenance, not
statement content, and are outside a statement review.

**The question.** The problem page's Statement, read by its Formulation's
"That is" clause, asks for each pair `α, β > 0` with irrational ratio whether
every sufficiently large natural number is such a sum, equal values at
different indices counting separately. The answer yes is `P`, with the
threshold depending on the pair. Integers beyond a non-negative threshold are
natural numbers, so the integer form agrees. `True ↔ P` is equivalent to `P`
without classical reasoning, so a proof of the target answers that question
yes. It contains no free base, and its base `2` lies outside `(1,2)`, so it
decides nothing about the second question under either reading.

**The grader's own attacks.** Two attacks that neither the report nor the
first cycle made:

- *G1. Name shadowing.* Could `Irrational`, `IsAddCompleteNatSeq'` or
  `FloorMultiples.interleave`, written unqualified inside `namespace Erdos354`,
  resolve to a declaration other than the one read? Lean would prefer an
  `Erdos354.`-prefixed declaration over a root one. The grader fetched all 183
  modules the two root files list and searched them for `Erdos354`,
  `Irrational`, `IsAddCompleteNatSeq`, `subseqSums` and `FloorMultiples`. The
  only hits are the two definitions in `AdditivelyComplete.lean`; no support
  module opens the namespace `Erdos354` or defines a rival name, and `354.lean`
  has no `open`. A root-level duplicate would fail to build. The attack fails.
- *G2. Instance choices inside the definition bodies.* `interleave` branches on
  `if n % 2 = 0`, which needs a `Decidable` instance, and `FloorMultiples`
  computes `γ ^ n`, which needs a power instance. A different instance could in
  principle change the sequence. It cannot here. `Decidable p` has at most one
  value, and `ite` takes its first branch exactly when `p` holds, whatever
  instance decides it. `n : ℕ` is declared, so `γ ^ n` is the monoid power, and
  even a real power would agree with it for natural exponents and base `2`.
  The search of G1 found no `open Classical` that would apply in `354.lean`.
  The attack fails.

The grader also checked the report's failed attacks. A1's source chain is as
the report gives it. A2's lakefile reading and default mode are confirmed. A3's
two alias instances (`FormalConjecturesForMathlib/Data/Int/Order/Basic.lean`
lines 20-21) are both `inferInstance` over Mathlib's order on `ℤ`; the file is
a `module` with no `public section`, so on the module system's rule they are
private, and either way the filter is the usual one. A4's comparisons hold
(Irrational at line 37 and the floor definitions at the shifted lines at both
pins). A5's three probes are correct, including the witnesses `α = √2, β = 1`
and the pairs `α = β = 2` and `α = β = 1`. A6's witness `β = N+2,
α = (N+2)√2` is correct. A7's computation that positive values on one side are
distinct, and that `α = 1, β = √2` gives a coincidence across the sides, is
correct.

**Finding.** The Lean statement says what the claim page's reading says, and
it is the first question of Problem 354, as the problem page states it, with
the answer yes, and no other question. The grader found no difference.

## Rulings on the report's findings and limits

**Findings.**

- *Verdict refutation-failed on F1.* Upheld.
- *O1, "the theorem proved is the formal-conjectures statement … with its
  answer instantiated to true".* The declaration proved is `Bounty.target`,
  but its type is the stored type of the named statement, in which the default
  answer mode has already put `True`. The sentence identifies the proposition
  correctly. Ruling: no defect; no correction needed.
- *O2, the Statement's union sign.* The Statement is erdosproblems.com's
  wording, and the Formulation fixes its reading by the "That is" clause, with
  "(the multiset)" meaning repeated values count separately. Ruling: a wording
  remark about the source's notation, not a defect of the reading or the
  question; no correction needed.
- *O3, the Hegyvári clause.* The report checked it "only as far as the target
  goes". The clause says only that the target leaves rational-ratio cases
  untouched; a statement whose hypothesis requires an irrational ratio asserts
  nothing about any pair with a rational ratio, whatever the conjecture says
  about such pairs. Ruling: the clause is decided, and true.

**Limitations.**

- *No elaboration.* Accepted. The grader confirmed the cited source chain; the
  residual risk is that the elaborator behaves otherwise than its source reads,
  and the record's replay (an explicit assumption) bears on it.
- *Unported answer mode not established.* Accepted and immaterial: the
  assignment defines the replay environment as the one judged.
- *Export of the alias instances not settled.* Accepted and immaterial, as
  ruled above.
- *Problem page's fidelity to erdosproblems.com, and Hegyvári's conjecture,
  outside the material.* Accepted: the claim is defined against the problem
  page. The Hegyvári part does not limit the verdict (O3).
- *Text search of the support modules.* Accepted. The grader's G1 search is
  also textual; together the two searches cover instances, notations and
  rival names.

**Sentences of the reading outside a verdict.** The report gives no explicit
treatment to the title, the description, or the Covers paragraph's
"no strong-completeness claim". Each is part of the reading the claim covers.
The grader decided each above: all hold. Nothing follows for the claim or the
page beyond the report's own verdict.

## Disagreements with the report

1. The report says A6 is disjoint from the first cycle's attacks because none
   of them "concerns quantifier order". The assignment's item 1 says the first
   cycle compared quantifiers. A6 is not structurally different; the other six
   attacks still meet the second-cycle requirement.
2. The report's restatement and attacks leave the title, the description and
   the strong-completeness clause of Covers without explicit treatment, while
   its verdict says `P` is "exactly the claim page's reading". The grader
   checked those sentences itself; they hold, so the disagreement is about
   coverage, not about the verdict.
3. O3 need not be a limitation: the clause is decided from the target alone.
4. W3 calls the alias instances "probably private"; the grader reads them as
   private under the module rule. Either way the order is standard.

## Grade

**F1: pass.** The report meets the whole contract and the independence record
for F1. The verdict accepted is **refutation-failed**. The pass depends on no
correction to any page.

## Accepted judgment

For F1, this grade accepts that the Lean statement of the Conjectures.io task
target for Problem 354, the type of `Bounty.target`, which is the stored type
of `Erdos354.erdos_354.parts.i` in the replay environment, says what the claim
page's title, description, Claim section and Covers paragraph say, and that it
is the first question of Problem 354, as the problem page's Statement and
Formulation state it, answered yes, and no other question.

It concerns statements only. It does not say that any theorem is proved. It
assesses no build, kernel check or axiom report, and it relies on the two
explicit assumptions of the assignment: that the record's file proves the
target with that type in the replay environment, and that the task's own tree
is the public formal-conjectures commit with the audit patch. It says nothing
about the problem page's fidelity to erdosproblems.com, about the second
question, or about the subject's text after 2026-11-29T06:45:23Z.
