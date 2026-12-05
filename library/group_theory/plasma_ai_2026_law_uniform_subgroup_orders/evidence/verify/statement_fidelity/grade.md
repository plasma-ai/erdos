---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 1163 targets"
desc: |
  Pass for the statement-fidelity report on the seven Problem 1163 targets,
  with the verdict refutation-failed accepted and the claim found partial; two
  sentences of the claim page's Covers paragraph are to be changed, and two
  defects of the assignment are resolved.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Grade: statement-fidelity review of the Problem 1163 targets

***

## Subject and independence

**The grader.** I am an independent grader in a fresh context, given only my
commission. I did not write the report, the claim page, the problem page, the
source card, the Lean development or the reviewed subject, and I did not
prepare the subject. I am distinct from the author and from the reviewer. I saw
no other grade of this report.

**Date of examination.** 2026-12-05 UTC, after the freeze time below.

**Graded.** The report
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/review.md`;
the assignment it answers,
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/statement_fidelity/assignment.md`;
and the frozen subject, with the freeze time 2026-12-05T05:47:42Z:
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/statement_fidelity/mathematical_subject.md`
and
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/statement_fidelity/Challenge.lean`.
The report names no support file, and its folder holds none.

**External source.** The public repository `plasma-ai/erdos-1163` at commit
`80c3d80830119affc30399d66dcc2e5b91eec7b9`, on Lean and Mathlib `v4.35.0`, as
section 3.2 of the assignment names it. I read, in the extracted copy,
`Challenge.lean`, `Solution.lean`, `Erdos1163/Statement.lean` and
`Erdos1163/PalomarOrderModel.lean` and no other module. I read Mathlib and Lean
core sources at `v4.35.0` for the definitions the targets reach.

**What I read and my exposures.**

- The rule pages `docs/verification.md` in full, `docs/anatomy.md` (whole
  page saved, sections "Tiers" and "Problems and claims" read) and
  `docs/lean_authoring.md` (the two named sections read), each at the commit of
  2026-12-05T05:47:42Z.
- For check 2 only, the pages the subject names, at that commit: the problem
  page in full, the claim page in full, the first 114 lines and the closing
  paragraph of the source card (plus a heading survey of the rest), and the two
  result pages in full. This exposed me to their standing text, among it the
  claim page's "Who proved what", "Argument and formalization", "Standing" and
  "Depends on" paragraphs, the problem page's status and "Current assessment"
  text, the card's credits, and the result pages' proof pointers and read
  status. I use none of it in any finding below.
- The corpus's standing agent-instruction file was delivered to me by the
  harness while I worked. It holds repository-wide working rules and nothing
  about the subject. I used none of it in any finding.
- I listed the report's own folder once, to see whether support files exist. I
  listed the top level of the Mathlib source folder and tested for a `.lake`
  folder in the extracted tree. I read no other corpus text and no other file of
  the external tree.
- I compiled nothing and ran no Lean command: the extracted tree is not built
  and Lean builds are barred on this machine. I wrote no Lean file, so there is
  no support file of mine. The Mathlib source I read is the pinned `v4.35.0`
  source supplied beside the extracted tree, since the tree has no package
  folder.

## The assignment

**The seven items.** The assignment holds all seven items of "Independence and
the assignment". (1) Section 1 is a refutation charge and says agreement is not
the goal. (2) Section 2 gives each claim statement as the Claim and Covers
paragraphs of the subject, a table that sends each of the seven rows to its Lean
target, the convention (none added), the explicit assumption, and the consumed
ledger rows: none. I checked that list against the frozen bytes. The Claim and
Covers name no native corpus claim, so none is consumed. (3) Section 3 names the
subject by repository-relative paths and the freeze time, and names the external
revision. (4) Section 4 copies the contract and checklists. (5) Section 5 names
the durable home, `evidence/verify/`, and where code and support files go. (6)
Section 6 says how dependency standing is checked and that none is consumed. (7)
Section 7 says that this is neither a batch nor a second cycle, which is true.

**Exclusions.** The assignment supplies no private plan, memory, motivating
narrative, sibling verdict or explanation of why the claim should be true. Three
mild points. The question list points at features a reader would probe (the
"positive power of two" wording, the existential sequence, the installed
instance). These are questions in the direction of the refutation charge, not
advocacy. The sentences "a separate mechanical record covers the build and the
kernel" and "a separate mechanical record compares them" say that other records
exist and say nothing of their result. The report relies on neither, and says
that the proofs and the axiom list belong to the mechanical record. I find the
descriptions of the subject neutral.

**Sections 4.1 to 4.6.** I compared each with the rule text at the commit, line
by line. Section 4.1 equals the shared report contract. Section 4.2 equals the
shared audit checklist, from "Every failure mode here is demotion on sight"
through the closing paragraph. Section 4.3 equals the Erdos whole-claim report
and 4.4 the Erdos audit checklist. Section 4.5 equals the first paragraph of
"Statement fidelity and validation". Section 4.6 equals the verdict-word
paragraphs of "Grading and claim standing" and "Durable reports and current
standing". I found no change, omission or addition. The local gloss that closes
4.6 gives the three words their meaning for this review and is the assignment's
own text, correctly set apart.

**Facts stated about the subject.** Everything I could check is right: the
problem adopts no reading; the card lists three readings; the claim page states
seven theorems; the development is `Challenge.lean` (Mathlib alone) and
`Solution.lean`; the section 3.3 files exist. One statement is wrong: section
3.2 calls the extracted copy built, and section 3.5 offers compilation against
it. See defect D1. I could not check that "the corpus holds that tree as an
archive", which is outside my read set.

## The subject

`mathematical_subject.md` is the pages' text at the commit with nothing changed.
I diffed each section against its page at the commit and found no difference:

- Problem page `wiki/problems/group_theory/E1163/_index.md`: the Statement
  paragraph, identical. Left out: the front matter, the Status, Source,
  References and Formalization paragraphs, the whole "Current assessment"
  (question, claims, related results, search scope, remaining gaps), the scoped
  deduction and the generated link block.
- Source card `.../_index.md`: the "Readings of Problem 1163" paragraph,
  identical. Left out: the front matter, the introduction and held-tree notices,
  the credits ("Who proved what"), "Results and scope", "Method and formal
  evidence", and the other "Bears on" entries.
- Claim page `wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`:
  the Claim paragraph with its list of seven items and its closing sentences,
  and the Covers paragraph, both identical. Left out: the front matter (status,
  claim value, scope, links), "Who proved what", "Argument and formalization",
  "Standing" and "Depends on".
- `.../uniform_subgroup_order_laws.md`: the statement, finite law, scope and
  Lean paragraphs, identical. Left out: the front matter, the proof pointer, the
  read status and the "Bears on" list.
- `.../distinct_order_count.md`: the statement, scope and Lean paragraphs,
  identical. Left out: the same four kinds of text.

Nothing left out carries a statement about the subject that the review needed.
The omitted proof pointers and read-status paragraphs are the kind of text the
rules withhold (why the claim should hold, earlier reading). Nothing kept is
material a reviewer should not have had. The "Scope of the statements"
paragraphs are statement-level analysis of the pages themselves and are
mathematical context the review may use. `Challenge.lean` in the subject is byte
for byte the `Challenge.lean` of the external tree (`cmp` reports no
difference). My exposure to the omitted text is recorded above.

## Assignment defects

**D1. Built versus unbuilt tree (disclosed by the reviewer).** Section 3.2 calls
the extracted copy built and section 3.5 offers compilation against it. The
assignment's own question section says the toolchain is unavailable and the copy
unbuilt. The assignment contradicts itself, and the tree was in fact unbuilt.
It is a defect. The reviewer disclosed it in the Subject and independence part,
worked by source reading, did not pretend to have compiled, and listed in
"What compilation alone would check" what a build would settle. The handling is
sound. The defect leaves the verdict supported, because every point a compile
would settle either has a reading-only resolution that I checked (see "The
grader's own finding") or does not bear on what the targets state. My own
commission repeats the defect, and I treated it the same way.

**D2. Where the library source lives (not disclosed).** Section 3.3 item 4 puts
the Mathlib and core sources in the tree's package folder, which an unbuilt tree
does not have. The report does not say where its Mathlib and core reading came
from. This should have been disclosed. It has no effect on the verdict: I read
the pinned `v4.35.0` sources and the files and declarations in the report's
register resolve there. I spot-checked twenty of its Mathlib paths and the
statements it relies on (`Gaussian/Real.lean`, `PrimeFin.lean`,
`Factorization/Defs.lean`, `Subgroup/Finite.lean`, `Finrank.lean`,
`Ring/Defs.lean`), and all agree with its account.

**D3. Section 3.3 item 5 says the unread sections of the rule pages hold "no
text about this subject".** True of the subject. The "A separate Lean
formalization" subsection of `docs/verification.md` is rule text about this kind
of review and is read in full. No defect.

I find no omitted consumed row and no other defect.

## Contract, part by part

All parts are present, under headings the contract allows as equivalent.

- **Subject block.** Present, under "Subject and independence". It gives the
  reviewer's role and independence facts (fresh context, no part in writing the
  claim, the problem page or the development), the frozen subject by
  repository-relative paths and the freeze time, the external revision, and the
  convention (actual subgroups, uniform counting measure, each integer counted
  once). It records that no code was run. It does not name a model, which the
  rules make optional. Adequate.
- **Independence section.** Present in the same part. It records what was
  allowed and read, that the frozen text stayed unchanged, that no excluded
  communication or search occurred, and the assignment defect. Missing: where
  the library source was read (D2). The omission is immaterial.
- **(a) Restatement.** Present and thorough. It unfolds every reached definition
  to imported names: `Nat.card`, `Subgroup`, `Equiv.Perm`, `Set.ncard`,
  `Set.range`, `Nat.primeFactors`, `Nat.factorization`, `Module.finrank`,
  `Submodule`, `ZMod 2`, `gaussianReal`, `Set.Iic`, `Real.log`, `Real.sqrt`,
  `Filter.Tendsto`, `atTop`, the projections of the nested profile tuple and
  `Bool.toNat`. It states each target in mathematical words before comparing
  with the claim. I checked the projection reading, the profile equation and the
  weights against the Lean text and they are right.
- **(b) Checklist.** Present. All ten Erdos items, all seven canonical modes and
  all twelve named patterns carry an explicit verdict, and the inapplicable ones
  carry a reason. I accept each verdict. The "Computation" item is marked
  inapplicable as an evidence leg, though the report does hand computation; I
  checked those hand computations (below).
- **(c) Weakest steps.** Present, three, each rederived: the saddle root is
  forced for `n >= 2` and the scale and centre have the stated growth; the model
  counts the right objects (the `n = 3` and `n = 4` values); the single
  threshold over all events is the total-variation distance. I rederived all
  three and they hold.
- **(d) Strongest attack.** Present: it tries to show that only item 2 excludes
  the orders 1 and 3, using item 4 with `A = {1, 3}` and item 3 with the ratio
  of centre to scale. It succeeds against an implication reading and fails
  against the event reading, and it states exactly which. Real and well chosen.
  I verified both deductions.
- **(e) Premises.** Present under "Premises": no corpus claim is consumed; the
  Erdős-Turán and Dixon statements are used at the statement level only; the
  explicit assumption of section 2 is recorded; each Lean and Mathlib file and
  declaration is listed with its reading depth.
- **Finding on each row of the table and each sentence of Covers.** Present. The
  seven rows are covered under "Findings on the numbered questions" and the
  seven asserting sentences of Covers under question 7, with two exact
  replacement sentences. The row findings are brief ("agrees with Claim n and
  its result page"), and the clause-level comparison sits in the Restatement.
  Adequate.
- **Answers to the seven questions.** All seven are answered.
- **Verdict with limitations.** Present, in the words the rules allow, spelled
  in full. The limitations (no build, no kernel, no proof audit, no tier, the
  literature attributions kept as attributions, the compile-only checks) are
  spread over the verdict paragraph and "What compilation alone would check".
  Adequate.

## Independence and exposure ruling

The reviewer reports a fresh context, no authorship, and no exposure to excluded
material, and I find no sign of any. By the content test, I looked for anything
in the report that could only have come from excluded text. Everything it cites
beyond the subject and the four allowed Lean files is Mathlib or Lean source or
a rule page. It names the Dixon theorem, the Erdős-Turán asymptotic, the
order-decomposition hypothesis, the comparator selection and the axiom list, and
all of these appear in the frozen subject. It names the lemma
`orderModelProbability_eq_configuration`, which is in an allowed file. It makes
no reference to the README, blueprint, credits or any other module. The
direction and strength of its attacks follow from the Lean text and the subject
(the "positive power of two" and the existential sequence are in the subject's
own scope paragraphs). I rule the reviewer independent. The only undisclosed
fact, the source of the library files (D2), is not an exposure to excluded
material.

My own exposures (the full claim, problem, card and result pages, and the
standing file) are recorded above. The content test applies to me as well: no
finding below depends on any sentence of omitted text. The scope finding and the
reading of each target rest on the Statement, the readings paragraph, the Claim
and Covers paragraphs, `Challenge.lean`, the three Lean files and the pinned
sources.

## The grader's own finding

**What I read.** `Challenge.lean`, in full. `Solution.lean`, `Statement.lean`
and `PalomarOrderModel.lean`, in full. I diffed the definitions and the seven
types: the five definitions of `Challenge.lean` equal `Statement.lean`'s text,
the definition of `orderModelProbability` equals `PalomarOrderModel.lean`'s
text, and the seven types in `Solution.lean` equal those of `Challenge.lean`.
Only the proof bodies differ. Equality of text is not equality of elaborated
terms across modules; that is Comparator's check, and fidelity concerns the
`Challenge.lean` statement, so it does not bear on my finding.

**The definitions, from the sources.**

- `fraction n P` is `Nat.card {H // P H}` over `Nat.card (Subgroup (Perm (Fin
  n)))` with both casts at the leaves (the arithmetic elaborator inserts
  coercions at the leaves; `Lean/Elab/Extra.lean`, "The coercions are inserted
  in the leaves"). So it is a real quotient, not a rounded one. The type of
  subgroups is finite (injection into the subsets of a finite group), so
  `Nat.card` is the count, and the empty group `S_0` and `S_1` give one
  subgroup. Mathlib has no instance `Finite (Subgroup G)`, which is irrelevant:
  `Nat.card` is the true count of a finite type whether or not Lean finds the
  instance.
- `goodOrder n m` is `exists k, m = c * 2^k` with `c = 1` or `3` by parity and
  `k` natural, so `k = 0` is allowed, as Claim item 1 says.
- `exponentCenter n r` is `3 * (n/2) / 4 + r^2/24 - r/8` with natural division
  inside the cast, which is `3R/4 + r^2/24 - r/8`.
- `attainableOrders` is the range of `Nat.card` on all subgroups; its `ncard` is
  the number of distinct orders since the range is finite; `logCount` is
  `Real.log` of it.
- `Nat.factorization m 2` is the multiplicity of 2
  (`Data/Nat/Factorization/Defs.lean`, from `primeFactorsList`);
  `Nat.primeFactors` is the finite set of prime divisors
  (`Data/Nat/PrimeFin.lean`).
- `gaussianReal 0 1` has density `(sqrt(2 pi v))^-1 exp(-(x-mu)^2/(2v))` at
  `v = 1`, mean 0 (`Probability/Distributions/Gaussian/Real.lean`), so it is the
  standard normal; `Set.Iic t` is the closed lower tail.
- `orderModelProbability` takes profiles `((((b,v),a),e),s)` in a box of
`range (R+1)` with the filter `s = true -> n odd` and `a + 2(b+v) + s + 4e = R`;
the weights are `w 8 b * w 24 v * w 2 a * w 384 e * (1/6)^s` with `w d k =
(1/d)^k / k!`; the average is over all subspaces `u` of `Fin R -> ZMod 2` of the
indicator that `2^(finrank u + b + e) * 3^s` is in `orders`. I matched each
projection by hand (`p.1.1.1.1 = b`, `p.1.1.1.2 = v`, `p.1.1.2 = a`, `p.1.2 =
e`, `p.2 = s`) and every coordinate is where Claim item 4 puts it. The box bound
is implied by the equation. The denominator is positive, since the profile `a =
R` is admissible.
- The local instance `Ring.toAddCommGroup` is the group structure of the ring
  `ZMod 2` itself (`Algebra/Ring/Defs.lean`: `Ring` extends `AddCommGroup`).
`Submodule (ZMod 2) (Fin R -> ZMod 2)` needs the `Module` instance to agree with
the scalar action over that same addition, so any file in which this term
elaborates uses the ring's own addition; a different addition would not unify
with `Semiring.toModule`. The subspaces and their dimensions are those of
`F_2^R`. Since `Challenge.lean` states its theorems by this definition, the
statements are about the intended object.

**Each target against its row.**

1. `uniform_subgroup_order`: the limit of `fraction` of `goodOrder` is 1. Row 1
   says this exactly, including `k >= 0`. Faithful.
2. `uniform_subgroup_prime_factors`: the prime factor set equals `{2}` or
   `{2,3}` by parity. Row 2, exact. Faithful.
3. `uniform_subgroup_exponent_gaussian`: one sequence `r`, positive and obeying
   the saddle equation for every `n >= 2`, and for every real `t` the normalized
   exponent of 2 has limit `Phi(t)`. Row 3, exact. The sequence is forced for
   `n >= 2`: `F(x) = x/2 + x^2/3 + x^4/96` is continuous and strictly increasing
   on `[0, infinity)` from 0 to infinity, and `R >= 1`. Only `r 0` and `r 1`
are free, and a finite prefix does not affect a limit at `atTop`. The
existential does not weaken the target. Faithful.
4. `uniform_subgroup_order_total_variation_model`: for every positive `epsilon`,
   eventually in `n`, for all sets of naturals, the absolute difference is below
   `epsilon`. Row 4, exact. The order of quantifiers (threshold before the set)
   is the total-variation form, which I checked: the maximum over events of the
   difference equals half the sum of absolute mass differences. Faithful.
5. `distinct_order_count_lower`: there is `N` with the lower bound for all
   `n >= N`. Row 5 exact; the constant is `(log 2)^2/4`. Faithful.
6. `distinct_order_count_upper`: `exists C > 0, exists N`, the bound for all
   `n >= N`. Row 6 exact. Faithful.
7. `distinct_order_count_upper_explicit`: the same with 125. Row 7 exact.
   Faithful.

**Hidden assumptions.** None found. The junk-value conventions are the
ones the report lists: a zero denominator or a zero logarithm would only arise
at `n <= 1`, and the limits and the eventual bounds ignore a finite prefix. The
`Nat.card` of the subgroup type, of the type of subspaces, and of the subtype of
subspaces with order in `orders` are all finite and positive in the first two
cases. `Set.ncard` of a finite set is its size.

**Hand computations I checked.** `M_3`: `R = 1`, profiles `a = 1, s = 0` of
weight 1/2 and `a = 0, s = 1` of weight 1/6, so mass 3/8 each on 1 and 2 and 1/8
each on 3 and 6. `M_4({1}) = (1/24 + 1/8)/(5 * 7/24) = 4/35`. `n = 0` and
`n = 1`: the sole subgroup has order 1; item 1 has probability 1 and 0, item 2
has 0 and 0, and `logCount` is 0. The saddle identity
`mu/sigma = sqrt 24 (1/4 + 7r/24 + r^3/128)` holds. The order-18 subgroup of
`S_9` generated by two disjoint 3-cycles and a disjoint transposition satisfies
item 2's predicate and fails item 1's. All agree with the report.

**Attacks of my own.**

- *Coercion placement in `fraction`, `w` and the model quotient.* If a cast sat
  outside a natural division, `fraction` would be a floor, and item 1's limit
  would be 0, not 1. The arithmetic elaborator coerces at the leaves, so the
  quotients are real. Reading settles this.
- *Is item 3 trivially satisfiable?* The positive root is unique for each
`n >= 2`, so no fitting is possible, and `mu_n = r^4/128 + 7r^2/24 + r/4` after
substitution, with `sigma_n^2 = r^2/24`.
- *Are items 5 to 7 trivial or junk-valued?* `logCount` is the logarithm of a
  positive count, and `sqrt(n/log n)` is positive for `n >= 2`. The upper bound
  is far below the trivial `log(n!)`, so it has content. The constants are
  consistent: the cyclic-subgroup count (log about `2.565 sqrt(n/log n)`) lies
  between them.
- *Is `fraction` of an event with respect to subgroups or to conjugacy classes?*
  Subgroups. `S_3` has six subgroups, three of order 2, and the model
  mass at order 2 is 3/8 against 1/2 actual at `n = 3`; the two differ at small
  `n`, which is allowed, since the theorem is a limit.
- *The assumption `n >= N` against `n >= 2`.* The eventual quantifiers absorb
  it.
- *Is "only item 2 excludes them" false?* Under the implication reading yes:
  items 3 and 4 each imply that the probability of the orders 1 and 3 tends to
  zero. I confirmed both deductions. Under the event reading, which the page's
  words ("its event ... excludes") support, it is true. The sentence is
  imprecise, as the report says (see the rulings).

**What only compiling would settle.**

1. Whether the elaborated types of the seven targets in `Challenge.lean` and in
   the development are the same terms. One would compile
   `import Challenge` and `import Solution` files that `#print` each type under
   `set_option pp.all true`, or state each as an `example` against the other by
`rfl`. If they match, the proved statement is the statement I read. If they do
not, a definition has elaborated differently across modules, and only Comparator
(the mechanical record) decides. This bears on whether the proofs prove the
targets, not on what the targets state, so my verdict about the statements does
not depend on it.
2. Whether `Challenge.lean` elaborates as read: the leaf coercions, the
projection chain, and the local instance. One would compile it and `#print` the
definitions with `pp.all`, and check that the two coercions in `fraction` are
`Nat.cast`, and that the instance is the ring's. If any differs, the reading
above must be redone for the changed term. I have argued each point from the
Lean and Mathlib sources, and none is in doubt.

I wrote no Lean file and compiled nothing.

**The reading each target answers.** The problem page lists three readings.
Reading 1 (order of a uniform random subgroup): items 1 to 3 answer parts of it
exactly, as limit laws for the order's form, its prime set and the exponent of 2
(and so its size and number of prime factors). Item 4 answers it by
approximation: the law of the order is within a vanishing total-variation
distance of an explicit finite law, which has no closed form and no limit.
Reading 2 (the set of orders as a subset of the divisors of `n!`): items 5 to 7
only bound it, through the size of the set, and say nothing about which divisors
are orders; items 1 to 4 do not address it. Reading 3 (order of the subgroup
generated by a few random permutations): no target answers or bounds it.

**Scope against the Statement.** Partial. The Statement asks for a description
of the arithmetic structure of the orders and the page adopts no reading. The
targets give limit laws under one sampling rule (uniform over subgroups),
without rates, bound the size of the set of orders without describing it, and
say nothing on a third reading. The Covers paragraph says exactly this.

**Covers, sentence by sentence.** (1) the Statement and the three readings:
true. (2) items 1 to 4 bear on the first reading: true; "the parity class" is
loose (it means the form fixed by the parity of `n`) and I note it without
requiring a change. (3) the zeroth power sentence: true on the event reading,
imprecise on parity and open to an implication reading; the report's edit is
warranted. (4) items 5 to 7 only through size: true. (5) the Erdős-Turán
comparison: the cyclic-subgroup inclusion and the comparison of constants hold
as the page states the theorem; the theorem itself is outside my read set. (6)
the third reading: true of the seven targets; "no Lean file of the repository
states it" reaches beyond the targets and beyond my read set, and is unverified;
the report's edit is warranted. (7) partial: true.

## Rulings on the report's findings and limits

- **Q1 and Q2, the seven correspondences.** Accepted. Each target states its
  row. The reading-by-reading classification is accepted, with the wording in
  the disagreements below.
- **Q3, "positive power of two".** Accepted. The module summary says
  `k >= 1` on the usual reading and `goodOrder` says `k >= 0`; the summary
  follows from items 1 and 2 together (the intersection has probability tending
  to one, and the set of prime factors forces `k >= 1`). No theorem changes.
- **Q4, Erdős-Turán.** Accepted. Distinct element orders are among distinct
subgroup orders (cyclic subgroups) and `(log 2)^2/4` is below `2 pi/sqrt 6`, so
item 5 follows from the stated theorem and adds nothing numerically. The upper
bounds are not implied by it.
- **Q5, free choices.** Accepted. `r` is forced for `n >= 2`; `r 0` and `r 1`
  are free and irrelevant; the local instance adds no choice; no target is
  conditional.
- **Q6, hidden assumptions.** Accepted: none.
- **Q7, partial.** Accepted. Against the Statement the claim is partial.
- **The Covers sentence 3 finding.** Accepted as an imprecision, not a false
statement. The sentence compares events, so it is true as written, but it names
both orders against item 1 without saying that the order 1 belongs to even
degree and the order 3 to odd degree, and a reader may take "only item 2
excludes them" to mean that no other item implies they are improbable, which is
false. A change is warranted.
- **The Covers sentence 6 finding.** Accepted. "No Lean file of the repository
states it" is a statement about the whole repository and cannot be supported by
the seven targets or by the files the review may read. A change is warranted.
- **Limit: compile-only checks not run.** Accepted, with my own resolution
  above. The report's `rfl` diagnostic is untested text and is not evidence.
- **Limit: literature attributions.** Accepted. The Erdős-Turán, Dixon and
  README attributions are kept as the page's attributions, unread by the
  reviewer and by me.
- **Limit: no proof audit and no tier.** Accepted.

## Disagreements with the report

I find no disagreement of substance. Small points:

1. The verdict paragraph says Covers is right "when its comparison of events is
   read as written". I would say plainly that sentences 3 and 6 need the two
   changes below, and that the verdict holds once they are made.
2. The report calls item 4 an answer "by approximation to a moving model". I
   would say that item 4 answers reading 1 only by approximation to an explicit
   finite law with no closed form. The report's own text agrees.
3. The report treats the contradiction as lying in sections 3.2 and 3.5 only.
   The assignment's question section says the opposite of both, so the
   assignment contradicts itself.
4. The report does not say where it read the library sources (D2).
5. The report does not flag "the parity class" in Covers sentence 2 as loose. I
   do not require a change.
6. The final verdict paragraph holds fewer limitations than the report as a
   whole. They are all present in the report.

## Grade

**Pass.** The report meets the whole contract, its independence record
qualifies, its one assignment defect is disclosed and soundly handled, and its
verdict is supported by my own reading.

**Verdict accepted: refutation-failed.** In the assignment's section 4.6 sense,
every target states its part of the claim faithfully, and the Covers paragraph
survives the attacks except for two wording points that this grade corrects. It
is not refuted-as-stated: no sentence is false of the targets, and no target
differs from its row. The claim is partial against the Statement.

**Changes to the page.** Two sentences of the Covers paragraph of the claim page
`wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`.

First change. Replace

> Item 1 allows the zeroth power of $2$, so its event includes the orders $1$
> and $3$; only item 2 excludes them.

with

> Item 1 allows the zeroth power of $2$, so its event includes the order $1$ in
> even degree and the order $3$ in odd degree; the event of item 2 excludes
> both.

Second change. Replace the clause

> the repository's README answers it from Dixon's theorem of 1969, and no Lean
> file of the repository states it.

with

> the repository's README answers it from Dixon's theorem of 1969, and none of
> the seven Lean targets states it.

The report's own replacement sentences make the same two changes in substance;
either wording may be used, and these are the grade's. Both changes are to the
wording of the Covers paragraph. They do not touch the seven Lean targets, the
Claim list or any definition. The verdict holds for the page once they are made
word for word and disclosed on the page as the place where the current text
differs from the reviewed text.

## Accepted judgment

This grade accepts that the seven statements in `Challenge.lean`, with the
definitions they reach in `Challenge.lean`, Mathlib and Lean core, say what the
Claim paragraph and the two result pages say: the same objects (all subgroups of
the symmetric group on labelled points, each counted once, and the set of
distinct orders), the same quantifiers, constants, exceptional cases and
conclusions. It accepts that against the problem's Statement the claim is
partial: it answers the first reading's order laws in the stated limit sense, it
only bounds the size of the set of orders for the second reading, and it says
nothing on the third.

It does not say that the proofs are correct, which is the mechanical record's
subject. It does not say that the Lean files of the corpus subject are those of
the external repository at the named commit: that is the assignment's explicit
assumption, and a separate mechanical record compares them. It does not say that
the elaborated types agree across modules (the compile-only point above). It
does not check the Erdős-Turán, Dixon or README attributions. It does not say
that the result is new or whose it is. It accepts no written proof and asserts
no numerical tier.
