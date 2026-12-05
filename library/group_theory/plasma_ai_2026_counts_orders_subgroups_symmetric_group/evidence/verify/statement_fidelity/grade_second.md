---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade_second
title: "Grade: statement-fidelity review of the Problem 1162 targets (second grade)"
desc: |
  A second grade, kept beside the grade of record: pass for the
  statement-fidelity report on the seven Problem 1162 targets, with the
  verdict refutation-failed and the full scope accepted, and its own wording
  for two Covers sentences, which the claim page does not carry.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Grade: statement-fidelity review of the Problem 1162 targets (second grade)

***

## Subject and independence

**Grader.** I am a second grader of the report named below. Another grader,
the grader of record, grades the same report separately and at the same time.
I did not read that grade and did not look for it. This record is my own
judgment and is kept outside the corpus working tree.

I worked in a fresh context, given only the grading task and a short
commissioning note of machine facts. I did not write the report. I did not
write the problem page, the claim page, the source card or its result pages. I
did not write the Lean development. I did not prepare the subject the reviewer
read or the assignment. I used no network, contacted no one and started no
other agent.

**Model, and a disclosure.** I run on the model Claude Fable 5.2. The external
source's own metadata says that this model "contributed to documentation and
metadata" of the development under review. I am a fresh context with no access
to that work, its drafts or its authors' context. I weigh the disclosure under
"Independence and exposure ruling" below.

**Date.** I examined the material on 2026-12-05 UTC.

**What was graded.** Paths are relative to the corpus repository root. The
card folder is

```text
library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group
```

and under it:

- the report, `evidence/verify/statement_fidelity/review.md`;
- the assignment, `evidence/assets/statement_fidelity/assignment.md`;
- the reviewed subject, frozen at 2026-12-05T05:47:42Z:
  `evidence/assets/statement_fidelity/mathematical_subject.md` and
  `evidence/assets/statement_fidelity/Challenge.lean`.

The report names no support file and the reviewer wrote none.

**External source.** The public repository `plasma-ai/erdos-1162` at commit
`06da04c85f98077d6ae3e5393f5b7a9915169efa`, on Lean and Mathlib `v4.35.0`.

**What I read.** The grading task; the report; the assignment; the two subject
files; `docs/verification.md` in full, `docs/anatomy.md` sections "Tiers" and
"Problems and claims", and `docs/lean_authoring.md` sections "Statement
fidelity and data discipline" and "Statement fidelity and validation", all as
they stood at the freeze time. In the external tree: `Challenge.lean`,
`Solution.lean`, `Erdos1162/Statement.lean`, `Erdos1162/FinalAssembly.lean`,
`comparator.json` and `scripts/StatementCheck.lean`. In the pinned Mathlib and
Lean sources: the declarations listed under "The grader's own finding".

**Limits of my session.** The external tree I was given is extracted and not
built, and a lock on the machine forbids every Lean build, so I compiled
nothing. The pinned Mathlib source was supplied as a separate copy, outside
the tree's package folder. Every finding below rests on reading.

**My own exposures.** I record four, and I used none of them in my finding.

1. For the subject check I read the five pages the subject was cut from, in
   full, at the freeze time. That showed me their standing text: the problem
   page's front matter, Status, Formalization and Current assessment; the
   claim page's front matter (its status, claim value and scope fields), "Who
   proved what", "Argument and formalization", Standing and "Depends on"; and
   each result page's Proof pointer, Read status and "Bears on".
2. The repository's root instructions file for coding agents, and an
   organization-level file of working conventions, entered my context
   automatically when I opened a file in the working tree. Neither says
   anything about Problem 1162 or this development.
3. I printed the external tree's `lean-toolchain` file, one line giving the
   Lean version. It is not on the assignment's list of files. It says nothing
   beyond the version the assignment already states.
4. One sanity check of mine overlaps exposure 1 and I give it no weight; see
   "Own attacks" below.

## The assignment

**The seven items of "Independence and the assignment".**

1. Refutation charge: present, in section 1. It lists six concrete ways to
   break the correspondence and says that agreement is not the goal.
2. Claim statement, conventions and consumed ledger rows: present, in section
   2. The claim is defined as the Claim and Covers paragraphs of the subject,
   with a seven-row table tying each part to a target. It adds no convention.
   It lists no consumed row. I confirm that: the Claim and Covers paragraphs
   name no native corpus claim.
3. Exact subject: present, in section 3. It gives repository-relative paths
   and the freeze time, and it tells the reviewer to read the supplied
   extraction and not the pages. It names the corpus revision by its time
   only. The rules ask a private commission to name the pinned revision as
   well; a tracked file may not carry a commit id, so the id must have reached
   the reviewer in its operating instructions. I could not check that.
4. Complete checklist and report contract: present, in sections 4.1 to 4.6.
5. Durable home: present, in section 5.
6. Dependency standing: present, in section 6. Nothing is consumed.
7. Batch leg and second cycle: present, in section 7. Neither applies.

**Sections 4.1 to 4.6 against the rule pages.** I compared them line by line
with the rule pages at the freeze time. Section 4.1 is the whole body of
"Report contract — void if any part is missing". Section 4.2 is the whole body
of "Audit checklist — the canonical failure modes". Section 4.3 is the whole
body of "Whole-claim report". Section 4.4 is the whole body of the
Erdos-specific "Audit checklist". Each is identical to the rule text, with
nothing dropped. Section 4.5 is the first paragraph of "Statement fidelity and
validation", unchanged, and the assignment says that it is the first
paragraph. Section 4.6 copies three paragraphs unchanged: two from "Grading
and claim standing" and one from "Durable reports and current standing". The
first two are not adjacent on the rule page and the assignment joins them
without marking the gap. No rule text is altered. The closing paragraph of
4.6, which says what the three verdicts mean in this review, is the
assignment's own and is marked as such by its place after the copies.

**Exclusions.** The assignment supplies no private plan, no advocacy, no
sibling verdict and no account of why the claim should be true.

**Neutrality.** The six questions are put neutrally. Three descriptions state
unverified things as fact:

- "proves them in `Solution.lean`", in the opening section;
- "that the source proves outside the seven targets", in section 2;
- "the claim page credits the count to Amir Sarid", in section 2, which also
  reports a section of the claim page that the subject leaves out.

Each concerns proofs or credit, which the assignment places outside the
review. None bears on what a target states. I rule them lapses of wording that
are not material.

**Wrong statements of fact.** Three, all about the working conditions:

- section 3.2 calls the supplied copy of the tree "built";
- section 3.5 permits compiling "against the built tree";
- section 3.3, item 4, places the Mathlib source in the tree's package folder.

The opening section of the same assignment says "You cannot compile", so the
assignment also contradicts itself. I rule on these under "Assignment
defects". Everything the assignment states about the subject's mathematics is
correct. In particular the problem page does list the parts
`asymptotic_formula` and `order_statistics`, which I confirmed when I read the
page for the subject check.

## The subject

**`mathematical_subject.md` against its pages.** The file has five sections,
each headed by the path of its page. I compared each section with its page at
the freeze time. Each section is one contiguous block of its page, line for
line, with nothing changed, added or removed inside the block. The file adds
only its own title and a line giving the freeze time.

What was kept, and what was left out of each page:

- `wiki/problems/group_theory/E1162/_index.md`: kept, the Statement and
  Formulation paragraphs. Left out: the front matter (status, claim value,
  parts, tags), the navigation lines, Status, Source, References,
  Formalization, "Current assessment", "Scoped deduction" and the generated
  list of library links.
- `wiki/problems/group_theory/E1162/claims/2026_12_05_plasma_ai.md`: kept, the
  Claim and Covers paragraphs. Left out: the front matter (authors, status,
  claim value, scope, dates, links), "Who proved what", "Argument and
  formalization", Standing and "Depends on".
- `count_asymptotic.md`, `order_gaussian_law.md` and `order_concentration.md`
  in the card folder: kept, the Statement section and the Source paragraph.
  Left out of each: the front matter, the Proof pointer, the Read status and
  "Bears on".

This is the cut that "Independence and the assignment", item 3, prescribes.

**Did anything left out carry something the review needed?** Two things, and
neither leaves a target unjudged.

- The parts list is in the problem page's front matter. The assignment gives
  the two labels, so the reviewer had them.
- No statement of Sarid's claim is in the subject. The Claim paragraph says
  that $M_n$ "is the leading term $L_n$ of Sarid's claim", and the Covers
  paragraph says what the theorems do not state of his. The reviewer could
  check the second against the targets but could not check the first against
  Sarid. I rule on this under "Assignment defects".

The Formulation's "(below)" points at omitted text on a theorem of
Roney-Dougal and Tracey. The review did not need it. The "Depends on"
paragraph names only the three result pages, which agrees with the
assignment's "Consumed ledger rows: none". The "Bears on" lines repeat what
the Covers paragraph says.

**Was anything kept that a reviewer should not have had?** Nothing material.
Three kept clauses carry standing or the author's own checking:

- "with proofs that no check here has replayed", inside the Claim paragraph;
- "an unrefereed preprint result that would make the question claimed", inside
  the Formulation, about another author's result;
- "`Erdos1162/Statement.lean` (lines 26-53) repeats these definitions for
  `Solution.lean`, word for word", in each Source paragraph.

The first two could not be cut without changing a sentence of the claim or the
Formulation, and neither favours the claim. The third is an assertion the
reviewer was charged to test and did test. The module text of
`Challenge.lean` also asserts that $M_n$ is positive and that the saddle
equation has one solution. That text is part of the frozen statement file, and
the reviewer rederived both facts.

**`Challenge.lean`.** The subject's `Challenge.lean` is byte for byte the
`Challenge.lean` of the external tree I was given.

The comparisons of this section and the last were made mechanically, line by
line or byte by byte. The small scripts I used stay in my scratch directory
and are not part of this record; any line or byte comparison repeats them.

**What I did not check.** That the tree I was given is the external
repository's tree at the named commit. The assignment takes that as given and
a separate mechanical record compares it.

## Assignment defects

**Defect 1, disclosed by the report: the tree is not built.** Sections 3.2 and
3.5 describe a built tree and permit compiling against it. The reviewer's tree
was unbuilt and its toolchain unavailable, as the assignment's own opening
section says.

- Is it a defect? Yes. The assignment contradicts itself, and two of its
  statements of fact were false of the reviewer's session.
- Was the handling sound? Yes. The reviewer disclosed it in the subject block,
  compared source statements throughout, gave the examples of
  `scripts/StatementCheck.lean` no weight as run results, and named under its
  verdict the one thing a compile would settle and what each outcome would
  mean. The disclosure names sections 3.2 and 3.5 only; it does not say that
  the opening section contradicts them. That omission changes nothing.
- Does it leave the verdict unsupported? No. I could not compile either. I
  resolved the defect by reading: for every place where the meaning of a
  target depends on how Lean elaborates it, I read the rule in the Lean source
  and the usage in the Mathlib source. The places and my readings are under
  "The grader's own finding". I list there the two points that only a compile
  would settle. Neither is a point about what a target, once elaborated,
  states.

**Defect 2, not disclosed: where the Mathlib source is.** Section 3.3, item 4,
places it in the tree's package folder. It was supplied as a separate copy. It
is a defect of location only. The report cites Mathlib files by path from the
Mathlib source root and declarations by name, with line numbers for anonymous
instances. I checked a sample of those locators against the pinned source
(listed under "The grader's own finding") and every one is exact, including
the paths under `Mathlib/Basic/`, which is where this version of Mathlib holds
those files. The reviewer read the pinned source. The report should have said
where it found it. The verdict is not affected.

**Defect 3, not disclosed: where the report was written.** Section 5 tells the
reviewer to write the report at its corpus path. My commissioning note says
that the reviewer's session could not write in the corpus, that the report was
written in that session and that it was copied unchanged to the path. The
report does not say so. I cannot check the copy; I take it as stated. It does
not touch the mathematics. The filed record should state it.

**Defect 4, handled by the report as a limitation: Sarid's statement is not in
the read set.** The Claim paragraph identifies $M_n$ with "the leading term
$L_n$ of Sarid's claim". Section 2 puts Sarid's rate and approximations
outside the review but not this identification, and gives the reviewer nothing
to check it against.

- Is it a defect? Yes, a gap in the read set for one identifying clause.
- Was the handling sound? Yes. The report's Premises part says that the
  manuscript was outside the read set, that the finding is "correspondence to
  the supplied specification", and that no result of the paper is a premise.
  It did not call this an assignment defect. It should have.
- Does it leave the verdict unsupported? No, for everything about the targets.
  The clause itself is not covered by the review or by this grade.

**Defect 5, a consequence of defect 1.** Section 2 offers the examples of
`scripts/StatementCheck.lean` as "evidence" that a hypothesis can be
satisfied. In an unbuilt tree they are the authors' unverified text. The
reviewer treated them as that and derived each fact independently. Sound.

**Consumed rows.** None omitted. The frozen Claim and Covers paragraphs
consume no corpus claim.

No defect is left unresolved.

## Contract, part by part

**Subject block.** Present, and it opens the report. It gives the reviewer's
role and independence facts, the two frozen paths and the freeze time, the
claim scope (seven statements against the Claim, the result pages and the
Covers paragraph; both questions of the Statement), the convention (one count
per subgroup of permutations of labeled points) and the external source as
section 3.2 names it. It says that the reasoning is the reviewer's own and
needs no program. It does what the contract asks.

**Independence section.** Present, merged with the subject block as the Erdos
form allows. It records separation from authorship, the allowed and the actual
reading, that the frozen files stayed unchanged, and that no excluded
communication, search or subject material reached the reviewer. It gives the
examination date. It names no person, agent, session or tool, no corpus
commit and no hash. It does what the contract asks, apart from the two
undisclosed working facts under defects 2 and 3.

**Restatement.** Present. It unfolds `fraction`, `center`,
`subgroupCountBenchmark` and `SubgroupCountingAsymptotic` to imported names,
then each imported name to its mathematical meaning, with the totalised cases
(`Nat.card` of an infinite type, real division by zero, `ENNReal.toReal` at
infinite mass, the zero-variance branch of `gaussianReal`). It states the
seven targets in ordinary words with their quantifiers in order. I checked it
clause by clause against the sources and found no error.

**Checklist.** Present and complete. The ten Erdos items each have a verdict.
The seven shared canonical failure modes each have a verdict. The twelve named
patterns each have a verdict. Every "inapplicable" has a reason. I found no
wrong verdict.

**Weakest steps.** Present: three, each rederived. They are the meaning and
positivity of the coefficient, the existence and uniqueness of the saddle with
the conventions at $n=0,1$, and whether a law for the standardized logarithm
answers the question and implies the concentration. I reworked each; all three
are correct.

**Strongest attack.** Present. The reviewer tried to turn the two denominators
($M_n$ in the lower counts, $s_n$ in `fraction`) into a counterexample to the
Covers paragraph, with explicit witnesses, and tried to show that the
development changed the population between `Challenge.lean` and
`Solution.lean`. Both attacks are real and both are explained. The first one
succeeds against a reading that gives each theorem of a group the full law; I
rule on that under "Rulings".

**Premises.** Present. No corpus claim is consumed. The explicit assumption of
section 2 is recorded. The development interfaces and the library declarations
are listed by file and name with reading depth.

**Findings on the claim table and the Covers paragraph.** Present. There is a
finding on each of the seven rows and on each of the seven asserting sentences
of the Covers paragraph. The six questions of the assignment's opening section
are each answered. The sentences on what is not among the compared theorems
are each ruled on, in the Premises part.

**Verdict and limitations.** Present. One verdict, written in full, with the
point that only compiling would settle and the meaning of each outcome.

No part is missing and no part is silent where the contract asks for a
verdict.

## Independence and exposure ruling

**The reviewer.** The report states a fresh context, no part in writing the
pages or the Lean development, and no access to the authors' context. Nothing
in the report contradicts that. It does not disclose its model, which the
rules allow.

**Exposures the report discloses.** One: name searches in the pinned libraries
showed neighbouring signatures, and the reviewer stopped at them. Those are
lines of allowed material, not excluded text. Not an exposure in the rules'
sense.

**Content test.** I looked for anything in the report that could only have
come from excluded material. I found nothing. Every fact it uses about the
development is in the six listed files. Its words for the excluded matters
("mechanical receipt", "replay history", "public acceptance") are the rule
pages' and the assignment's own. It does not use the proof pointers, the
credit paragraphs or the standing text that I saw on the full pages. The
direction of its attacks follows the assignment's charge and its own
unfolding, and the strength of its charge was not softened: it tested the
substitution order, the dummy values, vacuity of the hypotheses and a change
of population.

I rule the reviewer independent, and the review uncontaminated.

**This grader.** By the rules' test I qualify: a fresh context, isolated,
distinct from author and reviewer. The disclosure above is that my model is
the one the source's metadata credits with documentation and metadata of the
development. That is not shared context, and I saw none of that work. It is a
possible shared habit of reading: the module text of `Challenge.lean` may be
partly that model's writing, and a grader on the same model may find it more
natural than another reader would. Two things bound the risk. My findings on
the targets rest on the Lean and Mathlib sources, cited by file and
declaration, and can be checked by anyone. And this is a second grade; it does
not replace the grade of record. Whoever relies on it should weigh the
disclosure, and may reasonably prefer a grader on another model for the
record. I do not know the reviewer's model, so I cannot say whether reviewer
and this grader share one.

## The grader's own finding

### Definitions, as I read them

Paths are relative to the Mathlib source root (`Mathlib/...`) or the Lean
source root (`Init/...`, `Lean/...`).

- **The count $s_n$.** `Nat.card (Subgroup (Equiv.Perm (Fin n)))`.
  `Nat.card` (`Mathlib/SetTheory/Cardinal/Finite.lean`) is the cardinality as
  a natural number, and $0$ for an infinite type. The type is finite, so it is
  the true count. A subgroup is determined by its carrier
  (`Mathlib/Algebra/Group/Subgroup/Defs.lean`, the `SetLike` instance), so
  each subgroup of the permutations of $\{0,\dots,n-1\}$ counts once and
  conjugates count separately.
- **`fraction n P`.** The real quotient of `Nat.card {H // P H}` by $s_n$. The
  numerator carries a type ascription to `ℝ`, so the division is real. It
  gives every subgroup the weight $1/s_n$.
- **$G_R$.** `Nat.card (Submodule (ZMod 2) (Fin R → ZMod 2))` with `R = n / 2`
  in the natural numbers, so $R=\lfloor n/2\rfloor$. It is the number of
  subspaces of $\mathbb F_2^R$, of every dimension.
- **The coefficient.** `PowerSeries` is an abbreviation of
  `MvPowerSeries Unit` (`Mathlib/RingTheory/PowerSeries/Basic.lean`), and
  `coeff (n : ℕ)`, `C` and `X` there take the ring implicitly, so `coeff R`
  reads the coefficient of degree $R$. `PowerSeries.exp ℝ` has coefficient
  $1/k!$ in degree $k$ (`Mathlib/RingTheory/PowerSeries/Exp.lean`, `exp`,
  `coeff_exp`). In `Mathlib/RingTheory/PowerSeries/Substitution.lean`, `subst`
  has the signature `subst (a : MvPowerSeries τ S) (f : PowerSeries R)`, and
  `coeff_subst'` states, for `f.subst b` with `HasSubst b`, that its
  coefficient of degree $e$ is the finite sum over $d$ of the coefficient of
  $f$ in degree $d$ times the coefficient of $b^d$ in degree $e$. So in
  `f.subst b` the series `f` is the outer one. `HasSubst b` asks that the
  constant coefficient of $b$ be nilpotent, and
  `HasSubst.of_constantCoeff_zero'` gives it when that coefficient is zero.
  Here $b=y/2+y^2/6+y^4/384$ has zero constant coefficient. Therefore
  `(exp ℝ).subst (...)` is $\exp(y/2+y^2/6+y^4/384)$, and
  `subgroupCountBenchmark n` is the claim's $M_n$, with $\varepsilon=n\bmod
  2=n-2R$.
- **$\log_2|H|$.** `Real.logb 2 (Nat.card H)`, and `logb b x` is
  `log x / log b` (`Mathlib/Analysis/SpecialFunctions/Log/Base.lean`). The
  order is at least $1$, so no dummy value enters.
- **$\Phi(t)$.** `((gaussianReal 0 1) (Set.Iic t)).toReal`. In
  `Mathlib/Probability/Distributions/Gaussian/Real.lean`, `gaussianReal μ v`
  is the Dirac mass when $v=0$ and otherwise Lebesgue measure with density
  `gaussianPDF μ v`, and `gaussianPDFReal μ v x` is
  $(2\pi v)^{-1/2}\exp(-(x-\mu)^2/(2v))$. The second argument is the variance.
  At $\mu=0$, $v=1$ this is the standard normal law, so the value is $\Phi(t)$.
- **Limits.** `Filter.Tendsto` (`Mathlib/Order/Filter/Defs.lean`) along
  `atTop`, the infimum of the principal filters of the upper sets
  (`Mathlib/Order/Filter/AtTopBot/Defs.lean`), to `nhds` of a real number: the
  ordinary limit of a real sequence. `∀ᶠ n in atTop` is "for all large $n$".

### The seven rows

1. `subgroup_count_asymptotic` is `SubgroupCountingAsymptotic`: the real
   sequence $s_n/M_n$ tends to $1$. It has no hypothesis. **Faithful** to "the
   count: $s_n/M_n\to1$" and to item 1 of the count page.
2. `subgroup_count_benchmark_lower`: for every real $\delta>0$, for all large
   $n$, $(1-\delta)M_n\le s_n$. **Faithful** to the Claim's second count
   sentence and to item 2 of the count page.
3. `subgroup_order_gaussian`: for every sequence $r$ with $r_n>0$ and
   $\lfloor n/2\rfloor=r_n/2+r_n^2/3+r_n^4/96$ for every $n\ge2$, and every
   real $t$, the fraction of subgroups with
   $(\log_2|H|-\mu_n)/\sigma_n\le t$ tends to $\Phi(t)$, where
   $\mu_n=3\lfloor n/2\rfloor/4+r_n^2/24-r_n/8$ and
   $\sigma_n=r_n/\sqrt{24}$. The inequality is weak. There is no count
   hypothesis. **Faithful** to the Claim's first order-law sentence and to
   item 1 of the Gaussian page.
4. `subgroup_order_count_lower`: for the same $r$, every real $t$ and every
   $\delta>0$, for all large $n$ the number of subgroups in the same event is
   at least $(\Phi(t)-\delta)M_n$. **Faithful** to the Claim's second
   order-law sentence and to item 2.
5. `subgroup_order_gaussian_of_counting_asymptotic`: the conclusion of row 3
   under the added hypothesis `SubgroupCountingAsymptotic`, which is exactly
   the statement of row 1. **Faithful** to "the same limit as in the first,
   given $s_n/M_n\to1$ as a hypothesis" and to item 3.
6. `subgroup_order_concentration_count_lower`: for every $\varepsilon>0$ and
   $\delta>0$, for all large $n$ at least $(1-\delta)M_n$ subgroups satisfy
   $|\log_2|H|/n-3/8|<\varepsilon$, strictly. **Faithful** to the Claim's first
   concentration sentence (which writes $\eta$ for $\varepsilon$) and to item
   1 of the concentration page.
7. `subgroup_order_concentration_of_counting_asymptotic`: under the statement
   of row 1, for every $\varepsilon>0$ the fraction of subgroups in that event
   tends to $1$. **Faithful** to the Claim's second concentration sentence and
   to item 2.

### Hypotheses, free choices and exceptional cases

- **The saddle sequence.** Put $F(r)=r/2+r^2/3+r^4/96$. $F$ is continuous and
  strictly increasing on $r\ge0$ with $F(0)=0$ and $F(r)\to\infty$. For
  $n\ge2$ we have $\lfloor n/2\rfloor\ge1$, so there is exactly one $r_n>0$.
  The hypotheses can be met, so rows 3, 4 and 5 are not vacuous, and they fix
  $r_n$ for $n\ge2$, as the Claim says. The quartic has a negative root too,
  so `hpos` is needed, and it makes $\sigma_n>0$, which fixes the direction of
  the event.
- **$n=0$ and $n=1$.** $r_0$ and $r_1$ are free, and a zero or negative value
  makes Lean's quotient a dummy or reversed one. Only two terms of each
  sequence are touched, so no limit and no "for all large $n$" changes.
- **Positivity of $M_n$.** The coefficient is a sum of non-negative terms
  $1/(2^a6^{b+j}384^c\,a!\,b!\,c!)$ over $j+a+2b+4c=R$ with $j\le\varepsilon$,
  and the term $a=R$ is positive; $n!\ge1$ and $G_R\ge1$. So $M_n>0$ for every
  $n$ and the quotient in row 1 never divides by zero. No target states this,
  and none needs it as a hypothesis.
- **Conditional forms.** Rows 5 and 7 carry row 1 as an explicit hypothesis.
  The Claim says so in each case.

### The Covers paragraph, sentence by sentence

1. "The problem's first question asks for an asymptotic formula …" True of the
   Statement.
2. "The two count theorems bear on it: they state $s_n\sim M_n$ …" True of the
   pair, and of row 1 alone. Row 2 alone states the lower half only.
   **Imprecise in attribution, not false.** The Claim paragraph, two sentences
   above, says exactly what each theorem states.
3. "They do not state Sarid's relative error …" True of the targets: none
   gives a rate or an approximation of $M_n$. What Sarid's claim contains I
   could not check.
4. "The second question asks … which the page's Formulation reads …" True of
   the Statement and the Formulation.
5. "Under that reading the three order-law theorems bear on it: they state
   that the standardized $\log_2|H|$ converges in distribution …" True of row
   3. Row 5 states it under a hypothesis and row 4 states a one-sided count.
   Pointwise convergence of the distribution function to the continuous
   $\Phi$ is convergence in distribution, so the description of the law is
   right. **Imprecise in attribution, not false**, for the same reason as
   sentence 2.
6. "The two concentration theorems state the weaker law … in the conditional
   and lower-count forms above." **Accurate as it stands**: its own words send
   the reader to the two forms. "Weaker" is right, since $\mu_n/n\to3/8$ and
   $\sigma_n/n\to0$.
7. "The theorems give no rate …, no local limit theorem …, and no count of
   subgroups up to conjugacy or isomorphism." True.

The Claim's sentence on what is not among the compared theorems is also true:
the existence of a saddle sequence, the unconditional concentration and the
local limit theorems are not among the seven names in `comparator.json`.

### Scope against the Statement

**Full.**

- `asymptotic_formula` is settled by `subgroup_count_asymptotic` alone. It
  states $s_n\sim M_n$, and $M_n$ is an explicit function of $n$ that does not
  refer to the subgroups of $S_n$: a factorial, the number of subspaces of
  $\mathbb F_2^R$ (the classical finite sum of Gaussian binomial
  coefficients), and a finite sum of explicit rationals. A relative limit
  against such a term is an asymptotic formula. The rule on parts counts "an
  asymptotic formula" as a definite answer and asks for nothing more. The
  formula is not in elementary closed form and has no error term; the Covers
  paragraph says both, and neither is asked for by the Statement.
- `order_statistics` is settled by `subgroup_order_gaussian` alone. It is a
  limit law for the order of a uniformly random subgroup, of the same kind as
  the law the Formulation names. It needs no count hypothesis. It also answers
  the bare wording of the second question.
- `subgroup_count_benchmark_lower`, `subgroup_order_count_lower` and
  `subgroup_order_concentration_count_lower` settle no part: each is one-sided
  and measured against $M_n$.
- `subgroup_order_gaussian_of_counting_asymptotic` and
  `subgroup_order_concentration_of_counting_asymptotic` settle no part alone:
  each is conditional. With row 1 the first gives row 3 again. I do not need
  to decide, and do not decide, whether the concentration alone would count as
  a limit law under the Formulation.

This is a judgment on one point that an owner may weigh differently: whether
"an asymptotic formula" demands an elementary leading term. If it did, the
first part would be unsettled and the claim partial, settling
`order_statistics`. I do not read the Statement that way.

### The report's attacks, checked

- Substitution order and dummy value (weakest step 1): I read `subst` and
  `coeff_subst'` myself. The attack fails as the report says.
- $M_3=8$ against the six subgroups of $S_3$: I recomputed. Also $M_0=M_1=1$,
  $M_2=2$ and $M_4=24\cdot5\cdot7/24=35$.
- The saddle and the initial indices (weakest step 2): reworked; correct.
- Concentration from the Gaussian law (weakest step 3): reworked; correct,
  including $r_n^4\le96R$.
- The two-denominator witnesses (strongest attack): both are valid. A
  population of $2m$ with $m$ in the event meets every lower count against a
  benchmark $m$ at fraction $1/2$, and $\Phi(t+1)\ge\Phi(t)$ meets the Gaussian
  lower count.
- Population change: `canonical_subgroup_order_gaussian` in
  `Erdos1162/FinalAssembly.lean` does range over the image of an embedding, is
  a different declaration, and is not in `comparator.json`. The four
  definitions of `Erdos1162/Statement.lean` (lines 26 to 51) are, line for
  line, lines 73 to 98 of `Challenge.lean`, and the two files have the same
  imports. The seven statements of `Solution.lean` equal those of
  `Challenge.lean` as text, up to line breaks. The line numbers the report
  gives for all of these are exact.
- Locators: I checked the report's line numbers for the `SetLike` instance of
  `Subgroup`, the `CoeSort` instance of `SetLike`, the two instances of
  `Mathlib/Data/SetLike/Fintype.lean`, the `Field (ZMod p)` instance and the
  two binder lines of `Init/BinderPredicates.lean`, and the existence of its
  cited declarations in the Gaussian, CDF and substitution files. All exact.

### Own attacks, which the report did not make

1. **Natural-number arithmetic in the concentration event.** If `3 / 8` were
   read in the natural numbers it would be $0$, and rows 6 and 7 would state
   concentration at $0$. If `/ n` were not a real division the event would be
   another one. I read the rule: `/` and `-` expand to `binop%`
   (`Init/Notation.lean`), and the `binop%` elaborator
   (`Lean/Elab/Extra.lean`, module text) collects the leaves of the whole
   arithmetic tree, through parentheses, finds the largest type among them and
   inserts coercions at the leaves. The absolute-value bars are a macro for
   `abs` of that tree (`Mathlib/Algebra/Order/Group/Unbundled/Abs.lean`). One
   leaf, `Real.logb 2 _`, is real. So `n` is cast to `ℝ` and `3 / 8` is the
   real number $3/8$. The same rule makes `n.factorial` a real factor in
   $M_n$, and `(n / 2 : ℕ)` stays a floor division because it carries its own
   type ascription. The attack fails. The report states these readings and
   does not show this check for rows 6 and 7.
2. **Is the saddle of the order law the saddle of $M_n$?** If the equation in
   `hsaddle` were a mistyped or unrelated normalisation, the order law would
   be about some other scale. With $Q(y)=y/2+y^2/6+y^4/384$ we get
   $yQ'(y)=y/2+y^2/3+y^4/96$, which is the right side of `hsaddle` exactly. So
   $r_n$ is the saddle point of the coefficient extraction in $M_n$, and the
   constants $2$, $3$, $96$ agree with $2$, $6$, $384$. The attack fails.
3. **Does a second module structure change $G_R$?** If Lean chose another
   `Module (ZMod 2)` instance on `Fin R → ZMod 2`, would the subspaces differ?
   No. A submodule over $\mathbb Z/2$ is exactly an additive subgroup, whatever
   the instance, so $G_R$ is the number of subgroups of $(\mathbb Z/2)^R$. The
   attack fails.
4. **A name clash from `open ProbabilityTheory`.** `Challenge.lean` opens that
   namespace before its definitions and `Erdos1162/Statement.lean` does not. A
   declaration `ProbabilityTheory.exp`, `.X`, `.C`, `.coeff` or `.subst` could
   make a short name in `subgroupCountBenchmark` resolve differently in the
   two files. I searched the declaration lines of `Mathlib/Probability` for
   those names and found none. The search does not cover declarations made in
   that namespace from other folders, so this attack fails only as far as the
   search goes; Comparator's comparison of the two definitions closes the
   rest.
5. **Growth.** The module text of `Challenge.lean` quotes
   $\log_2 s_n=(1/16+o(1))n^2$. From the definition,
   $\log_2 G_R=R^2/4+O(1)$ and the other factors add $O(n\log n)$, so
   $\log_2 M_n=n^2/16+O(n\log n)$, in agreement. A benchmark built on
   $\mathbb F_2^n$ in place of $\mathbb F_2^R$ would have failed this.

A sixth check carries no weight. From the generating function I estimated the
mean and variance of $\log_2|H|$ heuristically and recovered the target's
$\mu_n$ and $\sigma_n$. The estimate needed a guess at the structure behind
the three terms of $Q$, and the Proof pointer I had read for the subject check
describes that structure. I cannot call the guess my own, so I set the check
aside.

### Points that only compiling would settle

1. **That `Challenge.lean` elaborates under the pin, and elaborates as read.**
   One would compile a file that imports `Challenge` and prints the four
   definitions and the seven types with coercions and numeral types shown. If
   the output shows `subst` applied with the polynomial as substituent and
   `exp ℝ` as the outer series, `↑n`, and real `3` and `8`, my readings are
   confirmed and the rulings stand. If it shows anything else for a target,
   that target does not state its row and the verdict for that row would be
   refuted-as-stated. If the file does not compile there is no statement, and
   the verdict would be proof defective; statement unresolved. I judge the
   readings settled by the sources; the compile would confirm them.
2. **That `Solution.lean` proves the statements `Challenge.lean` writes.** The
   texts agree. But the files I may read do not show which module gives
   `Solution.lean` the names `fraction`, `center`, `subgroupCountBenchmark` and
   `SubgroupCountingAsymptotic`: `Erdos1162/FinalAssembly.lean` imports six
   development modules and not `Erdos1162.Statement` directly. Comparator
   settles this, and it belongs to the mechanical record. Equal types and
   definitions would confirm the texts. A difference would not change what
   `Challenge.lean` states; it would mean the supplied proofs prove something
   else.

## Rulings on the report's findings and limits

**Findings.**

1. Rows 1 to 7 are each faithful. **Upheld**, each on my own reading.
2. Scope is full; row 1 settles `asymptotic_formula` and row 3 settles
   `order_statistics`, under the Formulation and under the bare wording.
   **Upheld**, with the one judgment stated above.
3. Rows 2, 4 and 6 settle no part alone; rows 5 and 7 are conditional.
   **Upheld.**
4. Row 7 with the count is "a weaker, constant limit law for
   `order_statistics`". **Not adopted and not needed.** I leave open whether
   concentration alone is a limit law in the Formulation's sense.
5. "The lower-count results about orders also give statistics under the broad
   literal wording." **Not adopted and not needed.**
6. Covers sentences 1, 3, 4 and 7 are accurate. **Upheld**; sentence 3 only as
   to what the targets do not state.
7. Covers sentences 2, 5 and 6 are correct collectively and would be wrong if
   each theorem of a group were given the group's full conclusion. **Upheld
   for 2 and 5**: imprecise in attribution, not false. **Sentence 6 is
   accurate as written** and needs no change.
8. The three proposed replacements. The count replacement is right in
   substance. **The Gaussian replacement is not adopted as worded**: "by
   showing" asserts a proof, which the review did not examine, and it drops
   "Under that reading". The concentration replacement is unnecessary. My own
   corrections are under "Grade".
9. `hpos` and `hsaddle` fix $r_n$ for $n\ge2$, an admissible sequence exists,
   and the free values at $n=0,1$ lose nothing. **Upheld.**
10. $M_n>0$ for every $n$; $M_0=M_1=1$; $M_3=8$. **Upheld**, recomputed.
11. The sentences on what is not among the compared theorems are accurate.
    **Upheld.**
12. The four definitions agree between `Challenge.lean` and
    `Erdos1162/Statement.lean`, the seven statements agree between
    `Challenge.lean` and `Solution.lean`, and the canonical-family theorem is
    another declaration. **Upheld as a comparison of text**, with the limit
    stated in point 2 above.
13. The unconditional concentration follows from the Gaussian law and also by
    composition. **Upheld.**
14. Every checklist verdict. **Upheld.**

**Limitations.**

1. The tree was unbuilt and nothing was compiled. **Sound**, and true of this
   grade as well.
2. No question about the meaning of a challenge statement needs a Lean term
   evaluated; equality of the elaborated `Solution` and `Challenge` interfaces
   is separate. **Upheld**, with point 1 above added as what a compile would
   confirm.
3. The supplied Lean files are assumed to be the external repository's at the
   named commit. **Sound**; it is the assignment's stated assumption.
4. Sarid's manuscript was outside the read set, and the finding is
   correspondence to the supplied specification. **Sound.** It follows that
   neither the review nor this grade covers the clause "this is the leading
   term $L_n$ of Sarid's claim".
5. The examples of `scripts/StatementCheck.lean` are source text and no run
   result. **Sound.**
6. Remarks on how proofs proceed and on replay history are outside the
   review. **Sound.** It follows that the result pages' sentences "its proof
   uses no upper bound on $s_n$" and "the development proves it in the course
   of its proofs" are covered only as to the hypotheses the statements carry.
7. Library proofs were not audited; reliance is at the level of definitions
   and lemma statements. **Sound.**
8. Proof validity, priority, numerical tiers and public acceptance are
   outside the verdict. **Sound.**

## Disagreements with the report

1. The Gaussian replacement sentence. I do not accept "by showing", and the
   qualifier "Under that reading" should stay.
2. Covers sentence 6. The report offers a replacement; I find the sentence
   accurate as written.
3. The report treats the concentration with the count as a limit law bearing
   on `order_statistics`, and the lower counts as statistics under the bare
   wording. I adopt neither; the scope finding does not need them.
4. The defect disclosure is incomplete: it omits the location of the Mathlib
   source, the assignment's contradiction of itself, the fact that the report
   could not be written at its path, and it treats the missing Sarid statement
   as a limitation without calling it a defect. None is material.
5. The report says that the solution "imports `Erdos1162.FinalAssembly` and
   exports the theorems" and compares `Erdos1162/Statement.lean`, but does not
   say that the listed files do not show `Erdos1162.Statement` in the import
   chain. The gap belongs to the mechanical record.
6. The report does not show the check that the arithmetic of the concentration
   event is real. Its reading is right.

I disagree with no finding on a target and with no checklist verdict.

## Grade

**Pass.** The report meets every part of the contract, its independence
record is sound, and every assignment defect is resolved above.

**Verdict accepted: refutation-failed.** In the meaning of the assignment's
section 4.6: every target states its part of the claim faithfully, and the
Covers paragraph survives the attacks, the reviewer's and mine.

**Scope accepted: full.** `Erdos1162.subgroup_count_asymptotic` settles
`asymptotic_formula`. `Erdos1162.subgroup_order_gaussian` settles
`order_statistics`. The other five targets settle no part on their own.

**Changes to the claim page.** The verdict holds for the frozen text as it
stands. The grade calls for two corrections of attribution in the Covers
paragraph, which also make it say what is settled.

First, replace

> The two count theorems bear on it: they state $s_n\sim M_n$, a relative
> limit against a leading term defined by a coefficient extraction, with no
> rate of convergence.

with

> `Erdos1162.subgroup_count_asymptotic` states an asymptotic formula of the
> kind it asks for: $s_n\sim M_n$, a relative limit against a leading term
> defined by a coefficient extraction, with no rate of convergence.
> `Erdos1162.subgroup_count_benchmark_lower` states the lower half of that
> limit.

The sentence that follows it, "They do not state Sarid's relative error …",
stays as it is; "They" then refers to the two theorems just named.

Second, replace

> Under that reading the three order-law theorems bear on it: they state that
> the standardized $\log_2|H|$ converges in distribution to the standard
> normal law, as convergence of the distribution function at every real
> threshold, with an explicit centering and scale.

with

> Under that reading `Erdos1162.subgroup_order_gaussian` states a limit law of
> the kind it asks for: the standardized $\log_2|H|$ converges in distribution
> to the standard normal law, as convergence of the distribution function at
> every real threshold, with an explicit centering and scale. The other two
> order-law theorems state the lower-count form and the same limit given
> $s_n/M_n\to1$.

The sentence on the two concentration theorems, which follows it, stays as it
is.

**The verdict holds for the page once these two changes are made.** They
assert only what the rulings above establish, and they say what the theorems
state, not that they are proved.

The page's front matter and its Standing paragraph are outside the frozen
subject. Bringing them into line with the scope finding is the integrator's
work, and this grade supplies no text for it.

This is a second grade. Where it differs from the grade of record on a
correction, the two judgments are to be kept side by side and the record is to
say which one authorized the standing.

## Accepted judgment

This grade accepts one thing: that the seven Lean target statements of
`Challenge.lean`, in the external source named above, say what the claim
page's Claim paragraph and the three result pages say they state; that the
Covers paragraph is true of them; and that together they answer both questions
of the problem's Statement as the problem page formulates it.

It does not cover the following.

- **Proofs.** It does not say that the proofs in `Solution.lean` are correct,
  that they prove these statements, or that the tree builds. That is the
  subject of a mechanical record: the rebuild, Comparator and the kernel
  replay. Until that record exists the claim is not accepted on this grade.
- **The tree's identity.** It does not say that the files read are the
  external repository's files at the named commit.
- **Credit and novelty.** It does not say that any result is new, or whose it
  is. It does not confirm that $M_n$ is Sarid's $L_n$.
- **Written proofs.** It accepts no paper proof, note or blueprint.
- **A tier.** It asserts no numerical tier. The development lies outside the
  corpus's own Lean closure.
- **The grade of record.** It is a second opinion, written by a grader whose
  model the source credits with documentation of the development, as
  disclosed above.
