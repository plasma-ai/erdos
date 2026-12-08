---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/grade
title: "Grade: second-cycle review of the Problem 1163 claim as a full answer"
desc: |
  Pass for the second-cycle report on the Problem 1163 claim taken as a full
  answer: the verdict refutation-failed and the finding that items 1 to 4
  answer the question as the Formulation reads it are upheld, one change to
  the Covers paragraph is ordered, and five defects of the assignment are
  resolved.
created: 2026-12-07T22:30:40Z
updated: 2026-12-07T22:30:40Z
---

# Grade: second-cycle review of the Problem 1163 claim as a full answer

***

## Subject and independence

**Grader.** An independent grader in a fresh context, given only the grading
task and the paths it names. The grader did not write the claim, the problem
page, the Lean development, the first-cycle review or the report graded here,
did not prepare the reviewed subject, and shares no context with any of them.
Model: Claude Sonnet 5.5. The grader read no corpus text beyond what the task
allows (see "Independence and exposure ruling"), compiled nothing, built
nothing, installed nothing and wrote nothing to the corpus except this grade
and one support file.

**Examination date.** 2026-12-07 (UTC).

**Graded.**

- The report:
  `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/review.md`
- Its support file:
  `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/model_check.py`
- The assignment it answers:
  `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/full_scope/assignment.md`

**Reviewed subject**, frozen 2026-12-07T21:57:32Z:

- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/full_scope/mathematical_subject.md`
- `library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/assets/full_scope/Challenge.lean`

**External source**, as section 3.2 of the assignment names it: the public
repository `plasma-ai/erdos-1163` at commit
`2ab8c143282e1bd8b0487968a7ecc90e951d66dd`, on Lean and Mathlib `v4.35.0`. The
grader read an extracted, unbuilt copy. In it the grader read `Challenge.lean`,
`Solution.lean`, `Erdos1163/Statement.lean` and
`Erdos1163/PalomarOrderModel.lean`, and in the supplied Mathlib source
(paths relative to its root)
`Mathlib/Probability/Distributions/Gaussian/Real.lean` (`gaussianReal`),
`Mathlib/Data/Nat/PrimeFin.lean` (`Nat.primeFactors`,
`Nat.mem_primeFactors`), `Mathlib/Data/Nat/Factorization/Defs.lean`
(`Nat.factorization`) and `Mathlib/Algebra/Group/Subgroup/Defs.lean`
(`Subgroup`).

**Support file written.**
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/grader_moment_check.py`
(described under "The grader's own finding").

**Rules graded by.** `docs/verification.md` in full, `docs/anatomy.md`
"Tiers" and "Problems and claims", and `docs/lean_authoring.md` "Statement
fidelity and data discipline" and "Statement fidelity and validation", as they
stood at the freeze.

## The assignment

**The seven items and the exclusions.** The assignment has all seven items of
"Independence and the assignment". (1) Section 1 is a refutation charge that
names five ways to refute and says agreement is not the goal. (2) Section 2
gives the claim, the table of Lean targets, no convention beyond the Lean
files, and "Consumed ledger rows: none". I checked the none against the frozen
bytes: the Claim and Covers paragraphs name no L-number. (3) Section 3 names the
two subject paths and the freeze time. The external version is named. The
relation of the files to the pages is explicit. (4) The contract and checklist
are in section 4. (5) Section 5 names the durable home and says to keep code
and reasoning. (6) Section 6 says no corpus claim is consumed, so no dependency
standing is checked. (7) Section 7 lists the first cycle's attacks and requires
different ones. The assignment gives no private plan, memory, motivating story,
argument for why the claim should be true, or sibling verdict.

**Sections 4.1 to 4.6 against the rule pages.** I compared them by program.
Sections 4.1, 4.2, 4.3 and 4.4 are byte-for-byte substrings of the rule text
they say they copy: the "Report contract" section, the "Audit checklist —
the canonical failure modes" section, and the Erdos-specific "Whole-claim
report" and "Audit checklist" subsections of `docs/verification.md`. Section
4.5 is the first paragraph of "Statement fidelity and validation" of
`docs/lean_authoring.md`, unchanged. Section 4.6 copies the rule paragraph that
begins "If only the proposed proof fails", the paragraph "Write
**refutation-failed** and **refuted-as-stated** in full", and the paragraph
"Use **refutation-failed** when a proof survives" without change. Its last
paragraph, "Here the words mean this", is the assignment's own gloss, which the
task for this grade asks me to apply. The gloss reads "in part" and "target is
not the property" as grounds for refuted-as-stated, because the frozen
statement is the claim's scope of "full". That is a sound reading of a
disproof of the claim as recorded, and it does not change a rule word.

**Neutrality of the description of the subject.** The description matches the
frozen bytes. The claim page does state seven numbered results, the Lean file
imports only Mathlib, and the Covers paragraph does say that items 1 to 4 give
the limit laws as read and that items 5 to 7 lie outside the question as read.
Nothing the assignment states as fact about the subject is wrong. Two features
lean slightly. Section 2 lists, as things Finding B must test, "some prime, some
exponent, one parity of n or some part of such a law"; this points at likely
weak spots but gives no answer, and it serves the charge to refute. Sections
"The question" and 7 say that the claim was once recorded as partial and has
since been recorded as full. That is a standing fact, not a finding of the
first cycle. I rule neither a breach of the exclusions (see the exposure
ruling).

**Section 7 against the first cycle's report.** I read the first cycle's report
for this check only. The eleven listed attacks are faithful: each matches a
part of that report (the unfolding and clause comparison; the convention checks
at n = 0 and 1, division by zero, closed lower tail, filters; the existential
r_n; the hand evaluation of the finite law at n = 3 and 4; the total-variation
quantifier; the comparison of `Solution.lean` with `Challenge.lean` and the
list of compile-only points; the vacuity and hidden-assumption tests; the
"positive power of two" comparison; the Erdős–Turán comparison; the sentence by
sentence attack on the earlier Covers paragraph; the reading-by-reading
coverage). The descriptions are neutral in wording and give no finding and no
verdict of the first cycle. One point of that report is missing from the list:
in its target-by-target comparison it showed, with an order-18 subgroup in an
odd degree, that the event of item 2 does not fix the order to be 3 times a
power of 2. It is a one-line example inside the correspondence finding and the
assignment's attack 1 fairly covers it, but it is the same fact on which the
second report's strongest attack turns. I rule on the effect under
"Assignment defects".

## The subject

**Method.** I read the two pages at the freeze with `git show` (the problem
page `wiki/problems/group_theory/E1163/_index.md` and the claim page
`wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`). I checked by
program that every block of `mathematical_subject.md` between blank lines is a
verbatim substring of its page, in order and with the page's line breaks. Every
block is. Each section is headed by the path of the page it was cut from, and
both paths exist. The text is the pages' text unchanged.

**Left out of the problem page.** The front matter (status, claim, tags,
dates), the navigation lines, the Status paragraph, the Source and References
entries, the Formalization paragraph, the whole of Current assessment (the
assessment, the earlier results, the other readings, the search scope), the
section "Scoped deduction", and the generated library links. Kept: the
Statement and the Formulation.

**Left out of the claim page.** The front matter (status, claim value, scope,
evidence, dates, links), the paragraphs "Who proved what", "Argument and
formalization", "Acceptance" and "Depends on". Kept: Claim, Submission note,
Covers.

**Did the cut leave out anything the review needed?** No. The cut follows item
3 of "Independence and the assignment": standing, status, acceptance and
review-report sentences stay out, and the statement and formulation stay in.
The Formulation repeats the two other readings that the review needed, so
leaving out "The other readings" costs nothing. The two clauses of Covers that
quote the external repository's `formalization.yaml` and README could be
checked only against files the assignment bars; the left-out paragraphs do not
help with that. "Scoped deduction" is a research-note summary about odd primes
and p-groups; it bears on no question the review asked and its exclusion is
harmless. "Depends on" lists result pages of a library card, not ledger claims,
so the "none" of the consumed rows is unaffected.

**Did anything kept belong outside the cut?** Three items, none material.
(1) The last clause of Covers sentence 9, "this page records the claim as full,
so the problem's standing is solved in this reading and in no other", is a
standing sentence. It is part of the claim's own Covers text, which is the text
under review, and the assignment states the same decision in its own words, so
the reviewer learned nothing from it. (2) The Formulation's "The standing
concerns this reading" is a plain scope statement. (3) The Submission note
quotes the registrant's description of the result ("complete asymptotic order
law"); the assignment calls it the registrant's and not under review, and the
report did not rely on it. A cleaner cut would have dropped the Covers clause
in (1); that does not change my verdict.

**`Challenge.lean`.** The subject's copy and the external tree's copy are
byte-for-byte identical (`cmp` reports no difference).

## Assignment defects

Defects the report disclosed:

1. **Two Covers clauses cite files the assignment bars.** Covers sentence 13
   says what the repository's `formalization.yaml` says of item 5, and the end
   of sentence 14 says what its README answers from Dixon's theorem. The
   assignment lists the Erdős–Turán theorem and Dixon's theorem as not the claim
   but does not list these two attributions, and it forbids both files while
   asking for a finding on every asserting sentence. The report is right that
   this is a defect. Its handling was sound: it checked what the read set let
   it check (sentence 12 against the module documentation of `Challenge.lean`,
   and the "no item bears on" and "none of the seven Lean targets states it"
   parts of sentence 14), marked the rest "not checked", and did not guess.
   Resolution: I cannot read the two files either, so the defect cannot be
   cured here. It leaves the verdict supported on Finding A, Finding B and
   every sentence checked, and it leaves these two attributions outside what
   this record covers. They are of the same kind as the attributions that
   "What is not the claim" already sets aside. See the accepted judgment.
2. **The Formulation leans on the page of Problem 1162 for "statistical
   theorem".** The page is outside the read set. The report judged against the
   Formulation's own words and said so. It is a defect only of the kind "the
   reading is not independently motivated", which the assignment excludes
   ("whether the Formulation is the right reading is not under review"). The
   handling was sound and the verdict does not depend on it.
3. **The root agent-instruction file reached the reviewer.** This is an
   exposure, not an assignment defect, and is ruled below.

Defects the report did not disclose:

4. **Section 7 omits one first-cycle observation** (the order-18 example above).
   The reviewer could not know it, so the report could not disclose the overlap
   of its strongest attack with it. Effect: the second report's strongest
   attack (does anything fix the exponent of 3, given that item 2's event does
   not?) rests on the same one-line fact. The surface differs, though. The first
   cycle used the example to show that items 1 and 2 are distinct statements.
   The second report asks whether the Formulation's "exponent of each" has an
   answer at every prime, which only the Formulation makes a question. I rule
   the strongest attack structurally different on that surface; the omission
   does not leave the verdict unsupported.
5. **The cut carried one standing clause** (Covers sentence 9, last clause). It
   is the claim under review, the reviewer treated the decision to record the
   claim as full as the corpus's and not as reviewed, and nothing in the report
   follows it. Not material.
6. **The frozen `Challenge.lean` documentation names the Problem 1162
   formalization and Sarid's count as what the proofs use.** The report says "no
   corpus claim consumed" and does not record this sentence under Premises. The
   Lean statements reach Mathlib alone, the proofs are not under review, and
   the sentence names no ledger claim. Not a consumed row; the report should
   have recorded the sentence and ruled it out in one line. Not material.

No omitted consumed ledger row exists.

## Contract, part by part

Each part is present and does what the contract asks, with the remarks stated.

- **Subject block.** Present, under "Subject and independence". It has the
  reviewer's role and independence facts, the frozen paths and the freeze time,
  the examination date, the external source as section 3.2 names it, the scope
  and convention, and the code location. It names no corpus commit, tree or
  blob id and no machine path.
- **Independence section.** Present in the same part: material allowed and
  actually read, the byte comparison of `Challenge.lean` (I reproduce it), no
  git command beyond three `git show` commands, no network, and one exposure
  disclosed.
- **Restatement.** Present. It sets the Statement's property beside the Lean's
  in ordinary words, with every quantifier, and adds a clause-by-clause table.
  I checked each Lean item against it and found no error. In particular its
  account of `orderModelProbability` (profile coordinates, weights, the exponent
  `dim u + b + e`, the marker `s`, the equation `a + 2(b+v) + s + 4e = R`)
  matches the Lean.
- **Checklist.** Present and explicit. Every one of the ten Erdos-specific
  items has a verdict with a reason (the inapplicable ones, extremal
  conclusions and computation as a basis of the claim, say why). All seven
  shared canonical failure modes and all twelve named patterns have a verdict;
  the inapplicable ones say why. I found no silent item.
- **Weakest steps.** Present: three, each re-derived. Step 1 (from item 1 to
  the exponent of every odd prime), step 2 (the saddle root is forced, and
  sigma_n tends to infinity), step 3 (items 3 and 4 describe one law; labelled a
  heuristic). I re-derived 1 and 2 myself (below). Step 3 is a heuristic and is
  labelled so; its numerical consequences I reproduce by a different route.
- **Strongest attack.** Present, with three attempts and the reason each
  failed. The first, on the exponent of 3, is the right one.
- **Premises.** Present. It records no consumed corpus claim, the two explicit
  assumptions, the Lean and Mathlib declarations with reading depth, the four
  compile-only points, and "no batch order". It misses the one sentence of
  `Challenge.lean` named in defect 6 and does not cite a Mathlib instance for
  the finiteness of the subgroup type; both are minor, and finiteness is a
  fact of mathematics, not of the instance.
- **Finding A.** Present, with the two groups of choices.
- **Finding B.** Present as "Yes", with a coverage table and the joint-law
  argument.
- **Finding on each asserting sentence of Covers.** Present for all fifteen
  sentences, with exact replacements for two. Thirteen are decided; two clauses
  are marked "not checked" for the reason in defect 1.
- **Verdict with limitations.** Present, in full words, with seven limitations.
  The sentence "The Covers paragraph survived the attacks: no sentence was
  found false of the targets" must be read with the two unchecked clauses
  (see Disagreements).
- **Difference from the first cycle.** Present: nine attacks, each with the
  reason it is not one of the eleven. It discloses two overlaps and says that no
  different attack exists for the comparison of `Solution.lean` with
  `Challenge.lean`.

**Are the report's attacks structurally different from the first cycle's?**
Yes. The first cycle's surface was correspondence: Lean against the Claim items
and result pages, Lean conventions, hand evaluation in small degrees. The
second report's surfaces are new. It compares the Lean with the Formulation's
clauses, tests the answer for coverage of every prime and both parities, derives
the joint law, tests whether a parity-free limit exists, tests whether item 4
only renames the question (the model is defined without subgroups and is
evaluated at degree 40001), runs negative controls on the constants of item 3 at
large degree, and attacks the rewritten Covers paragraph. The large-degree
evaluation uses a primitive the first cycle did not use. Two overlaps are
disclosed honestly; I add the third of defect 4, which the report could not
know. The ruling for "Independent routes and repeated review" is that the two
cycles have distinct coverage.

**The support file.** `util/model_check.py` has a stated purpose, a rerun line
and an exit status. I ran it as written (`python3 -I` from the repository root,
about 20 seconds). It exited 0 and printed every row the report prints, with
the same numbers to the printed digits. It has legs that can fail: leg 1 fails
if the hand values at n = 2 and 3 differ (I re-derived both by hand, and they
agree with the actual subgroups of S_2 and with the model at n = 3), leg 2
fails if the two arithmetic routes differ, and leg 3 fails if a constant of mu_n
or sigma_n is altered. It raises on a failed root search or on lost mass. The
report is honest that at small n the altered scale does better than the true
one and that the leg tests the controls at the largest degree only.

## Independence and exposure ruling

**The reviewer.** The reviewer worked in a fresh context from the assignment
and from operating instructions that say where files are. It took no part in
the claim, the page, the Lean development or the first cycle. It is distinct
from the grader and does not grade. I rule it independent.

**Exposure the report discloses.** The tooling delivered the repository's root
agent-instruction file to the reviewer unasked. By the content test: that file
holds general repository rules, none about Problem 1163, this claim, its
source, the Lean development or the earlier review. Nothing in the report could
only have come from it, and the direction of its attacks and the strength of its
charge follow the assignment's two questions and the Formulation, not that
file. The same file was delivered to me. I rule the exposure immaterial.

**Assignment-borne information.** The assignment tells the reviewer that the
claim was once recorded as partial and that an earlier review exists whose
attacks are listed. Both are required or allowed by "Independent routes and
repeated review". Content test: the report's strongest attack aimed at "in
part", which the charge itself invites, and the reviewer reached "yes" against
that lean, not along it. Immaterial.

**The reviewer's model.** The report discloses its model. The claim page's
standing text, which I read for check 2 only, names the same model among the
tools of the external source's contributors. Fresh context and isolation, not
the model name, are what the rule asks for, and no item of the report depends
on a contributor's work. I rule that model identity is a fact to record and not
a bar. The integrator, who is not blind, should say so on the card as it did
for the first cycle.

**Frozen subject unchanged.** The report read the frozen text; the byte
comparison of `Challenge.lean` agrees with mine.

**Operating instructions.** The reviewer says it had operating instructions
that say where files are. I treat these as the same kind of pointer I was
given, and neutral.

**The grader's own exposures.** (1) For check 1 I read the first cycle's
report, so I know its findings and its verdict; I used none of them in my own
finding. (2) For check 2 I read the full problem page and claim page, so I know
their standing, status and acceptance text; I used none of it in Finding A,
Finding B or my attacks. The one place that text touched this grade is the
ruling on the reviewer's model above, which concerns independence and not the
finding. (3) Two general agent-instruction files, an organization-wide one and
the repository's root one, were delivered into my context without my asking;
they hold general rules and nothing on this problem. (4) I listed the top level
of the extracted external tree once, which showed the names of files I may not
read (the README, `formalization.yaml`, `blueprint/`, `scripts/`, `vendor/`); I
opened none of them. (5) Contrary to the shell rules I used `cd` inside three
compound commands and made one empty scratch file with a here-document; neither
touched any excluded text. No other excluded material reached me.

## The grader's own finding

### What I read and did

I read the assignment, the report, the subject, `Challenge.lean`, the four
allowed external files, the Mathlib sources listed above, and the rule pages.
`Challenge.lean` and `Solution.lean` agree as text on all seven theorem
statements and on every definition; `Statement.lean` and
`PalomarOrderModel.lean` repeat the definitions (five and one) as text. That
elaborated types agree, including the local `AddCommGroup (ZMod 2)` instance in
`orderModelProbability`, only compiling settles. That is also the one thing
the first cycle left to compilation, and I leave it to the mechanical record.

### Restatement in my words

Statement as the Formulation reads it: let H be uniform on all subgroups of
S_n, each subgroup once and conjugates separately. Give limit laws as n tends to
infinity for the set of primes dividing |H| and for the exponent of each prime.

Lean: the sample space is the type of all subgroups of the permutations of an
n-element set; the probability of an event is the count of subgroups with the
property over the count of all subgroups; the order is `Nat.card H`.

### Finding A

**Accepted: the Lean definitions state the Statement's property in the reading
the claim fixes.** The sample space, the weights, the statistic and the sense of
limit are those of the Formulation. Items 1 and 2 are the limit laws of the
shape of the odd part and of the prime set. Item 3 is the limit law of the
exponent of 2. Item 4 is a total-variation approximation of the whole law by an
explicit finite law. No choice of the reading changes which objects have the
property. The choices, each with its effect:

1. All subgroups, each once, conjugates separate, uniform weights, factorization
   as the statistic, limits as n tends to infinity. These are the Formulation's
   own four choices and the Lean makes the same four. They select one question
   among those of the bare Statement and decide nothing the Statement decides
   otherwise. Whether the selection is right is not under review.
2. The point set is `Fin n`. The law of |H| is the same for any n-element set.
   No effect.
3. A subgroup is a term of `Subgroup (Equiv.Perm (Fin n))`, which is determined
   by its carrier. So a count of terms is a count of subgroups, once each. The
   type is finite (it injects into the finite set of subsets of S_n) and
   nonempty, so `Nat.card` is the true count and the ratio is the uniform
   probability. No effect.
4. The prime set is `Nat.primeFactors (Nat.card H)`, with `p` in it exactly when
   `p` is prime, divides and the number is nonzero (`Nat.mem_primeFactors`). An
   order is never 0. Item 2 asserts equality with Q_n, which is stronger than
   inclusion. No effect.
5. The exponent is stated directly only for p = 2 (`Nat.factorization`, read
   at 2). The exponent of 3 and of each prime from 5 on is carried by item 1
   through the shape c_n 2^k with c_n in {1, 3}. This is a choice of how to
   state the laws and loses nothing, because the shape fixes every other
   exponent on an event of probability tending to 1.
6. The limits of items 1 and 2 run along all n with a parity-dependent target.
   This is two limits, one along even n and one along odd n. No single
   parity-free limit exists for the prime set: the probability that 3 divides
   |H| tends to 0 along even n and to 1 along odd n, by items 1 and 2. The
   Formulation does not forbid this and a law may depend on n.
7. "Limit law" has three senses. Items 1 and 2: an event of probability tending
   to 1 (a point-mass limit along each parity). Item 3: convergence at every
   real t of a distribution function to a continuous one, which is convergence
   in distribution (the closed tail `≤ t` makes no difference since the limit
   is continuous). Item 4: closeness in total variation to a law that moves
   with n; it is not a limit object. Item 4 is a stronger description, not a
   limit law, and the answer to the question does not need it.
8. Item 3 normalises through r_n, defined by the saddle equation, and through
   R = floor(n/2), so n = 2R and n = 2R+1 share the centering and scaling. For
   n of at least 2 the equation has a unique positive root (the function
   r/2 + r^2/3 + r^4/96 is continuous, strictly increasing, zero at 0 and
   unbounded, and R is at least 1), so the existential is forced. For n of at
   most 1 the values are free and do not touch a limit. I rederived this. Since
   r_n^4/96 is at most R and equals R minus order sqrt(R), r_n is about
   (48 n)^(1/4), sigma_n^2 = r_n^2/24 is about sqrt(n/12), so the Gaussian is
   not degenerate. The odd-degree shift of the centering is bounded (see my
   second attack), so a shared normalization is legitimate.
9. Item 4 quantifies over all sets of naturals after n is fixed, so the sets may
   depend on n. At fixed n both laws have finite support, so this is the maximum
   over events, that is, total variation. No effect.
10. The finite law is written without reference to subgroups. Its profile
    coordinates `(b, v, a, e, s)` carry the weights 1/8, 1/24, 1/2, 1/384 and
    1/6 and the constraint `a + 2(b+v) + s + 4e = R`, with `s = 0` for even n
    and the order `2^(dim u + b + e) * 3^s`. This is the formula of the Claim
    paragraph. The ranges `{0, ..., R}` are forced by the constraint. No
    effect.
11. Items 5 to 7 are about the set of distinct orders, each integer once, and
    are outside the Formulation's question.

### Finding B

**Accepted: yes.** Items 1 to 4 answer the question as the Formulation poses it.
For the factorization of |H| the table is:

| Part | Even n | Odd n | From |
| --- | --- | --- | --- |
| set of primes | {2} with prob. to 1 | {2,3} with prob. to 1 | item 2 |
| exponent of 2 | Gaussian after mu_n, sigma_n | the same | item 3 |
| exponent of 3 | 0 with prob. to 1 | 1 with prob. to 1 | item 1 |
| exponent of p, 5 or more | 0 with prob. to 1 | 0 with prob. to 1 | item 1 |

The joint law of all coordinates follows, because all coordinates except the
exponent of 2 are asymptotically constant: for the event E_n of items 1 and 2
together (probability tends to 1 by the union bound) and any t,
`|Pr(E_n, T_n <= t) - Pr(T_n <= t)| <= 1 - Pr(E_n)`.

Is something left without a statement? No prime, no exponent, neither parity
and no part of the law. Four points could suggest otherwise and do not.

- The exponent of 3 has no Lean term of its own. Item 2 alone does not fix it
  (an order of the form 9 times a power of 2 has prime set {2,3}; in S_7 the
  group generated by (123), (456) and (14)(25)(36) has order 18, prime set
  {2,3} and is not of the form 3 times a power of 2). Item 1 fixes it: if
  |H| = c 2^k, then v_3 is 1 when c = 3 and 0 when c = 1, and no prime from 5
  on divides |H|.
- The odd-degree limit of the prime set is approached slowly in the model,
  at about 6/(r_n + 6), which is of order n^(-1/4). The Formulation asks for
  limit laws and states none for rates.
- No single limit across both parities exists (point 6 above). The claim states
  two limits, which is the whole answer.
- The question does not contain "which divisors of n! are orders". Items 5 to 7
  bound the size of that set and say nothing on which integers are orders.

The answer is not a restatement of the property. The model law is defined from
tuples of integers and subspaces of F_2^R with no mention of subgroups of S_n,
and it can be evaluated (at n = 40001 in under a second by my route). Items 1,
2 and 3 are statements about the actual subgroups. Items 5 to 7 neither add to
nor take from the answer: by items 1 and 3, for any omega_n tending to
infinity, at most 2 omega_n sigma_n + 1 orders carry probability tending to 1,
which is of order omega_n n^(1/4), while item 5 gives `|D_n|` at least
`exp(0.12 sqrt(n/log n))`; the law does not see most of `D_n`.

### My own attacks

The report's attacks and mine differ as follows. Each is one the report did not
make or did not make in this form.

1. **Parity-sharing attack on item 3.** The target shares mu_n and sigma_n
   between n = 2R and n = 2R+1. If the odd-degree law had a different centering
   by order sigma_n, item 3 would fail in odd degree. I derived the odd-degree
   shift: the 3-point orbit (marker s = 1, probability about r/(r+6)) uses one
   unit of R, so the mean of `b + e` drops by d(b+e)/dR = (r/4 + r^3/96) /
   (1/2 + 2r/3 + r^3/24), which tends to 1/4. The mean offset therefore tends to
   about -0.25 Pr(s = 1) in odd degree and to 0 in even degree, bounded, and
   small against sigma_n, which grows like n^(1/4). The computation gives
   -0.2150 at n = 40001 against the prediction -0.216, and +0.0013 at n =
   40000. The report printed these offsets but did not attack the shared
   centering as such.
2. **Different-primitive reproduction of the model quantities.** The report
   enumerates profiles and sums subspace counts. I did not enumerate profiles. I
   used the coefficients c_j of exp(x/2 + x^2/6 + x^4/384) (recurrence
   `j c_j = c_{j-1}/2 + c_{j-2}/3 + c_{j-4}/96`) and the factorial-moment
   identities that turn a moment of a profile coordinate into a shifted
   coefficient (for example E[b] = g(2)/(8 g(0)) with g(m) the sum over the
   allowed markers s of (1/6)^s c_{R-s-m}). The probability of the item-1 event
   in odd degree is (c_{R-1}/6)/(c_R + c_{R-1}/6), with c_{R-1}/c_R tending to
   the saddle root r, so it is r/(r+6) in the limit; in even degree the event is
   certain in the model. Mean and variance of `dim u + b + e` come from these
   moments and the Gaussian-binomial law of `dim u`. The route does not compute
   the whole law or a Kolmogorov distance. It tests the constants of item 3 by
   their first two moments.
3. **Entailment audit between the targets.** Item 4 together with the explicit
   facts on the model above gives items 1 and 2 (the sets A_n may depend on n).
   Items 1 and 2 are nevertheless stated, and proved, for the actual subgroups
   with no model. Item 2 does not give item 1 (the order-18 example) and item 1
   does not give item 2 (its event holds for the orders 1 and 3). So each Covers
   sentence that credits an item credits a different statement, and the
   credits are correct. The report's overlap of item 2 with items 1 and 3 is the
   same direction as this one.
4. **A coverage test of the answer against every named object.** I took each
   coordinate of the factorization (the prime set, the exponent at 2, at 3, at
   each prime from 5 on, in each parity) and asked which Lean term fixes its
   limit law. The table in Finding B is the result; no coordinate is left
   without a term, and the only indirect one (the exponent of 3) is covered by
   item 1.

**Support file and result.** The file is
`library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/grader_moment_check.py`.
It uses the standard library only and says nothing about the actual subgroups.
It computes the coefficients c_j in exact rationals (n of 21, 101, 400, 401) and
in decimal arithmetic with a wide exponent range (nine degrees up to 40001) and
prints for each n: the saddle root r_n, the probability of the item-1 event,
the mean of the exponent of 2 minus mu_n, and the variance over sigma_n^2. Leg 1
fails if the two routes disagree. Leg 2 fails if, along either parity, the
variance ratio does not fall toward 1, if the mean offset reaches 0.3, or if the
odd-degree event differs from r/(r+6) by more than 0.1 percent at the largest
degree; the ratio is taken against the sigma^2 of item 3, so an altered
sigma^2 moves it away from 1 and fails leg 2. Command, from the repository
root:

```sh
python3 -I library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/util/grader_moment_check.py
```

It printed, with exit status 0 and "RESULT: PASS":

| n | event of item 1 | mean offset | variance / sigma^2 |
| --- | --- | --- | --- |
| 21 | 0.403828 | -0.1087 | 2.2421 |
| 101 | 0.548990 | -0.1359 | 1.4075 |
| 400 | 1.000000 | +0.0100 | 1.1915 |
| 401 | 0.648038 | -0.1602 | 1.1926 |
| 2001 | 0.740502 | -0.1842 | 1.0933 |
| 10000 | 1.000000 | +0.0026 | 1.0494 |
| 10001 | 0.812523 | -0.2028 | 1.0497 |
| 40000 | 1.000000 | +0.0013 | 1.0303 |
| 40001 | 0.860471 | -0.2150 | 1.0304 |

The exact and decimal routes agree where both ran (legs 1 and 2 print "pass").
These agree with the report's rows to the printed digits, by a route that does
not enumerate profiles. I also reran the report's `model_check.py` as it states
and it printed `RESULT: PASS` with the same figures. Neither computation is
evidence for any of the seven theorems: both test whether the constants of item
3 and the events of items 1 and 2 describe the law that item 4 names.

**What compiling would settle and I cannot.** That `{2}` and `{2, 3}` elaborate
as finite sets of naturals; which instances the local `AddCommGroup (ZMod 2)`
selects for the module structure and for `Module.finrank`; that the repeated
definitions are equal after elaboration and not only as text; and that
`Solution.lean` proves exactly the statements of `Challenge.lean` with the
permitted axioms. All four belong to the mechanical record.

## Rulings on the report's findings and limits

**Finding A (report): "The Lean definitions state the Statement's property in
the reading the claim fixes. No choice found changes which objects have the
property."** Upheld. I accept this wording, with one addition to its choice 7:
item 4 is a total-variation approximation to a moving law and not a limit law;
the limit laws of the factorization are items 1 to 3.

**Finding B (report): "Yes".** Upheld, in the report's wording: "the targets
answer the question as the Statement poses it in the Formulation's reading.
Every part of the factorization has its limit law, in both parities." I accept
it in the form of my own table above.

**Sentence-by-sentence findings.**

- Sentences 1 to 4, 6, 7, 8, 10, 11 and 15: upheld as true. For sentence 7 I add
  that "the whole law approaches the finite law" is exactly item 4 and nothing
  more is claimed.
- **Sentence 5** ("so that for odd n the exponent of 3 is 1"): the report finds
  it true on the natural reading, inside "with probability tending to 1", and
  not true read outside it. I agree, and I rule it imprecise: a reader who
  takes the consequence outside the probability gets a false statement (the
  trivial subgroup), and a consequence sentence is a claim surface in its own
  right. I also rule that it is incomplete against the Formulation's "the
  exponent of each", since the sentence names the exponent of 3 only in odd
  degree. The page should take the report's replacement. See "Grade".
- **Sentence 9**: the report finds "items 1 to 4 give them" true and offers an
  optional replacement that credits items 1 to 3 with the limit laws and item 4
  with the whole law up to total variation. I rule that the sentence is true:
  items 1 to 4 together answer the question, and the sentence does not say that
  each is a limit law. No change is required. The replacement is correct and
  may be taken.
- **Sentence 12** (Erdős–Turán): the report's "supported in substance within the
  read set" is right. The module documentation of `Challenge.lean` says that
  the Erdős–Turán count of distinct element orders implies a stronger lower
  bound for `D_n`, for the reason the sentence gives. The year and the formula
  are the page's attribution and are not covered by this record.
- **Sentence 14**, apart from its README clause: upheld. "No item bears on" the
  third reading and "none of the seven Lean targets states it" are true, since
  every target concerns uniform subgroups or the set of distinct orders.
- **Sentence 13** and the README clause of **sentence 14**: marked "not checked"
  by the report. I rule the handling sound and the record silent on them: I
  could not check them either.
- "No new bound" in sentence 13 follows from sentence 12's reading if the
  Erdős–Turán theorem is as the page states it; the `Challenge.lean`
  documentation says only that the stronger bound follows. The sentence's other
  content is the attribution to `formalization.yaml`, which this record does not
  cover.

**Limitations the report states.** Nothing was compiled: accepted, and the four
points are the right four. The verdict is relative to the Formulation and says
nothing on the other readings: accepted, and it is the assignment's rule. Two
clauses not checked: accepted as a limit. The two replacements are improvements
in precision: I rule one (sentence 5) required and one (sentence 9) optional.
The answer carries no rates: accepted, and the n^(-1/4) rate statement is a fact
about the model only, as the report says. The computation is not evidence for
the theorems: accepted.

**What follows for the claim and the page.** No sentence is false of the
targets. One sentence (5) is imprecise and should be replaced. The claim as
recorded stands: Finding A and Finding B hold against the Statement as the
Formulation reads it. The change to sentence 5 does not touch a result item,
the Claim paragraph or any statement of the Lean file.

## Disagreements with the report

1. **"The Covers paragraph survived the attacks."** I accept this only for the
   paragraph other than two attributions (the `formalization.yaml` clause of
   sentence 13 and the README clause of sentence 14) that nobody in this record
   read. The report discloses them, so this is a point of wording and scope, not
   an error of fact.
2. **Sentence 5 replacement.** The report calls both replacements not needed. I
   call the one for sentence 5 required, for the reasons given above.
3. **The report's list of assignment defects** is incomplete in the three ways
   of defects 4, 5 and 6 above. Defect 4 was unknowable to the reviewer.
4. **Premises.** The report does not record `Challenge.lean`'s statement of what
   the proofs use, and does not cite how the finiteness of the subgroup type is
   known. Neither changes a finding.
5. **Strongest attack versus the first cycle.** I rule the second report's
   strongest attack structurally different on the surface (coverage against the
   Formulation), while noting a shared one-line fact (defect 4). The report
   said it found no overlap there; the reviewer could not have known.

I find no mathematical error in the report: its derivations of the forced root,
the non-degeneracy, the odd-degree rate, the control constants (0.241 and
0.083), the hand values at n = 2 and n = 3, the joint-law bound and the support
count all check.

## Grade

**Pass.** Every part of the contract is present and does what it is asked. The
independence record is complete and the one exposure is immaterial. The
assignment defects are resolved: the two that the report disclosed are handled
soundly; the three it did not disclose leave the verdict supported. The attacks
are structurally different from the first cycle's. I rerun the support file and
reproduce the report's numbers by a different route.

**Verdict accepted: refutation-failed.** In the assignment's words, this holds
because Finding A is that the target is the Statement's property in the
reading, Finding B is "yes", and the Covers paragraph survives the attacks,
apart from the two attributions of defect 1, which this record does not cover.

**Finding A, accepted.** The Lean definitions state, for a subgroup drawn
uniformly from all the subgroups of S_n (each once, conjugates separate), the
limit laws as n tends to infinity of the set of primes dividing the order (item
2), of the shape of the odd part and so of the exponent of every odd prime
(item 1), and of the exponent of 2 (item 3), together with a total-variation
approximation of the whole law by an explicit finite law (item 4). None of the
reading's choices changes which objects have the property.

**Finding B, accepted: yes.** Items 1 to 4 give limit laws for the set of
primes dividing the order and for the exponent of each prime, in both parities.
Nothing of the question as read is left without a statement. Items 5 to 7 add
nothing to that answer and take nothing from it. What the targets do not give,
and the question as read does not ask: rates, a closed-form description of the
finite law, the other two readings.

**Change to a page.** One change, to the Covers paragraph of the claim page
(`wiki/problems/group_theory/E1163/claims/2026_12_05_plasma_ai.md`).

Exact sentence to change:

> By item 1 the order is, with probability tending to $1$, a power of $2$ for
> even $n$ and $3$ times a power of $2$ for odd $n$, so that for odd $n$ the
> exponent of $3$ is $1$.

Exact replacement:

> By item 1 the order is, with probability tending to $1$, a power of $2$ for
> even $n$ and $3$ times a power of $2$ for odd $n$, so that, with probability
> tending to $1$, the exponent of $3$ is $0$ for even $n$ and $1$ for odd $n$,
> and no prime $p\ge5$ divides the order.

Both the sentence and its replacement are about what item 1 gives and are true
of the targets. **My verdict holds for the page once this change is made.** The
change sits outside any result item and outside the Lean file; it is made word
for word and disclosed on the page as the place where the current text differs
from the reviewed text, as "Grading and claim standing" provides. The optional
replacement of sentence 9 is not required and, if taken, is also covered by the
verdict.

## Accepted judgment

This grade accepts that the second-cycle report was run under the whole report
contract with its independence record in order, and that its verdict
**refutation-failed** is right on the two questions it was asked. In plain
words: the seven Lean statements of the external formalization, read from
Mathlib alone, say what the Statement says under the Formulation's reading (all
subgroups of S_n, each once, drawn uniformly; limit laws for the set of primes
dividing the order and for the exponent of each), and items 1 to 4 answer that
question. The verdict covers the Covers paragraph apart from the two clauses
that quote the external repository's `formalization.yaml` and README, and it
holds for the page when the sentence 5 correction is made.

It does not cover: that the proofs are correct (a mechanical record's subject);
that the result is new or whose it is; any written proof (it accepts none); the
credits and the theorems of Erdős and
Turán and of Dixon, and the attributions of the two unchecked clauses; whether
the Formulation is the right statement of the problem, or the other two
readings; the standing recorded on the problem page or the claim page and the
decision to record the claim as full, which are the corpus's; or any numerical
tier. This review seeks no tier and asserts none, and this grade asserts none.
