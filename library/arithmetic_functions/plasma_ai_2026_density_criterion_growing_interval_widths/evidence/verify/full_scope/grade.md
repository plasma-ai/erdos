---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/grade
title: "Grade: second-cycle review of the Problem 122 claim as a full answer"
desc: |
  Pass for the second-cycle report on the Problem 122 claim taken as a full
  answer: the finding that the targets answer the question in part is upheld,
  two changes to the Covers paragraph are given, and two minor defects of the
  assignment are resolved.
created: 2026-12-03T01:42:37Z
updated: 2026-12-03T01:42:37Z
---

# Grade: second-cycle review of the Problem 122 claim as a full answer

***

## Subject and independence

**Grader.** An independent grader in a fresh context, given only its grading
task. The grader took no part in writing the claim page, the problem page, the
Lean development, the first-cycle review, its grade or this report, and did not
prepare the subject the report read. It is distinct from the authors and from
the reviewer. It worked in isolation, contacted no one, used no network and
made no search on the subject. The model is Claude Opus 5.5, the model the
reviewer also discloses; the grader is a separate instance with no access to
the reviewer's context.

**Date of examination.** 2026-12-03 (UTC).

**What was graded.**

- The report:
  `library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/review.md`.
- The assignment it answers:
  `library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/assets/full_scope/assignment.md`.
- Support files: the report names none, and its folder held no `util/` folder
  before this grade.

**Reviewed subject.** Frozen 2026-12-03T00:18:22Z:

- `library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/assets/full_scope/mathematical_subject.md`;
- `library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/assets/full_scope/Challenge.lean`.

**External source.** The public repository `plasma-ai/erdos-122` at commit
`42262e6487c1194663435bba37e844311d397395`, on Lean and Mathlib
`v4.35.0-rc4`, read in an extracted, built copy.

**Rules graded by.** At the corpus state of 2026-12-03T00:18:22Z:
`docs/verification.md`, read in full; `docs/anatomy.md`, sections "Tiers" and
"Problems and claims"; `docs/lean_authoring.md`, sections "Statement fidelity
and data discipline" and "Statement fidelity and validation".

**Material read.** The grading task; the report; the assignment; the two
subject files; the three rule pages as above. For check 2 only, at the corpus
state of 2026-12-03T00:18:22Z, the two pages the subject's headings name, in
full: `wiki/problems/arithmetic_functions/E0122/_index.md` and
`wiki/problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai.md`.
For check 1 only, at the same state, the first-cycle report
`library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/review.md`:
its front matter, subject and independence part, restatement, findings on the
claim table and on the Covers paragraph, the first items of its checklist, its
weakest steps, strongest attack and premises; not its verdict part. In the
external tree: `Challenge.lean`, `Solution.lean` and
`Erdos122/Statement.lean`. No Mathlib or Lean core source was opened: the
grader's finding uses `Nat.ceil`, `Finset.Icc`, `Finset.range`,
`Finset.filter` and `Finset.card` at their standard meaning, and its Lean file
leaves their use to the kernel.

**Grader's computation.** One Lean file, kept beside the report:
`library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/util/grader_signed_witness.lean`.
It imports `Challenge` and proves, for the report's witness
$g(n)=-\lfloor n/2\rfloor$, that no width is admissible
(`not_admissible_g`), that `Clustering g` holds (`clustering_g`), that
`Criterion g` holds (`criterion_g`), and that $g$ falls outside the hypothesis
of `width_classification` (`g_outside_hypothesis`). It was compiled from that
path on the date of examination with

```
nice -n 19 lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/grader_signed_witness.lean
```

where `<tree>` is the built copy of the external source and `<util>` is the
report's `util/` folder. It exited 0 with no error or warning and printed:

```
'clustering_g' depends on axioms: [propext, Classical.choice, Quot.sound]
'criterion_g' depends on axioms: [propext, Classical.choice, Quot.sound]
'g_outside_hypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The textual comparisons of checks 1 and 2 were made line for line by short
scripts in the grader's scratch space; they are mechanical and anyone can
repeat them from the paths above.

**Exposures of the grader.** (1) Check 2 exposed the grader to the full pages:
their front matter, the problem page's Status and Current assessment, and the
claim page's Who proved what, Acceptance and Depends on paragraphs, including
the claim's recorded standing and the first cycle's verdict and grade as the
claim page reports them. (2) Check 1 exposed the grader to the first cycle's
findings, and its front matter states its verdict. (3) The working environment
placed two general agent-instruction files in the grader's context unasked: the
organization's and the corpus repository's. The second is corpus text outside
the read list; neither says anything about Problem 122, the claim or the Lean
development. (4) The grader ran one `git show` of the subject file's own path
at the frozen corpus state, outside the reads the task lists; it returned that
the path does not exist there, and no content was read. The grader's finding
below uses none of this material: it rests on `Challenge.lean`, the subject,
the grader's own derivations and the Lean file above.

## The assignment

**The seven items.** (1) The refutation charge is section 1: it asks for a
real error and names the outcomes sought, "no" and "in part" among them, and
says agreement is not the goal. (2) Section 2 gives the claim as the Claim and
Covers paragraphs, a table that pairs each part with its Lean target, the
conventions as the Lean files fix them, and the consumed ledger rows as none.
That list is right: the Claim and Covers paragraphs name no corpus claim, and
the subject consumes none. (3) Section 3 gives the subject by
repository-relative paths and the freeze time, names the external source by
repository and commit, and states the cut. (4) Sections 4.1 to 4.4 give the
report contract and the two checklists in full. (5) Section 5 gives the
durable home and asks for the reasoning and any code to be kept with the
report. (6) Section 6 records that no dependency standing applies. (7) Section
7 states that this is no batch and gives the second-cycle requirement with the
first cycle's attacks. The exclusions hold: the assignment carries no private
plan, motivation, advocacy or sibling verdict. It carries two pieces of
standing history, which "Assignment defects" below resolves.

**The copied rule text.** Each of sections 4.1 to 4.6 was compared line for
line with its source at the frozen corpus state. Section 4.1 copies the body of
"Report contract — void if any part is missing", 4.2 that of "Audit
checklist — the canonical failure modes", 4.3 and 4.4 those of the
Erdos-specific "Whole-claim report" and "Audit checklist", 4.5 the first
paragraph of
`docs/lean_authoring.md` "Statement fidelity and validation", and 4.6 the two
verdict paragraphs of "Grading and claim standing" and the verdict paragraph of
"Durable reports and current standing". All seven blocks are
identical to the rule text, complete and unchanged. Section 4.6 then adds a
paragraph that begins "Here the words mean this" and maps the verdict words to
Findings A and B. That paragraph is the assignment's own, and it says so. It
stays within the rules: the frozen statement here includes the Covers sentence
that the criterion is the answer, so showing that the targets answer the
question only in part disproves a sentence of the frozen statement. It does
mean that **refuted-as-stated** here never says that a Lean theorem is false.

**Neutrality and facts.** The opening section describes the problem, the claim
and the Lean development without advocacy; section 2's guidance for Finding A
names the domain and values of $f$ among the points to compare, and its
guidance for Finding B poses the question without leaning either way. The
assignment's statements of fact about the subject are right where they can be
checked: `Challenge.lean` imports only Mathlib; the tree's `Challenge.lean` is
the subject's file byte for byte; the subject is its pages' text unchanged
(check 2); and the three rule pages hold no text about this problem (a search
of each for the problem's number finds none). That the development proves its
eight theorems is the mechanical record's subject, and the assignment treats it
so.

**Section 7.** Against the first-cycle report, attacks 1 to 8 are identified
faithfully: the unfolding compared with the Claim paragraph's definitions; the
truncated count of `hits` and the $f$ it is exact for; the value at $0$,
natural bounds, the case $m=0$, positivity of the width and divergence through
the reals; the textual and fully elaborated comparison of `Solution.lean` with
`Challenge.lean`, with the name-capture check; vacuity of each target; the
unfolding of failing to cluster; the growth sentence as a consequence
sentence; and the vacuity and non-address sentences. The first cycle's checks
of coercions, of the density convention and of widths that are huge off the
integers fall within attacks 1, 3 and 5. One attack is missing: the first cycle
also checked the Covers sentence that states the reading against the Lean,
including the fact that "unbounded on every tail" is the same as a sequence of
starts along which the ratio tends to infinity, the Notes' reading. The
descriptions are neutral and state no finding or verdict, apart from the
history resolved below.

## The subject

**The corpus pages.** `mathematical_subject.md` has a title, the line "Frozen
2026-12-03T00:18:22Z." and two sections, each headed by a page path. The first
section is a contiguous, unchanged run of
`wiki/problems/arithmetic_functions/E0122/_index.md` at the frozen state: the
Statement, the modified Statement and the Notes. The second is a contiguous,
unchanged run of
`wiki/problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai.md`: the
Claim paragraph with its numbered list and closing paragraph, and the Covers
paragraph. Nothing in either section differs from its page.

**What was left out.** Of the problem page: its front matter (description,
tags, status and claim values), the link to its claims folder, the Status
paragraph, Source, References, the Formalization paragraph, the Current
assessment and the generated list of linked library material. Of the claim
page: its front matter (status, claim, scope, evidence, dates and links), and
the paragraphs Who proved what, Argument and formalization, Acceptance and
Depends on. Under item 3 of "Independence and the assignment", status fields,
the Current assessment, standing, acceptance and review-report sentences do not
travel, and attribution and novelty are not under review. Three left-out parts
state facts about the subject. The References identify the works the Notes
cite; the review had no use for them, since Erdős's text was outside every read
set, and the report says so. The Argument and formalization paragraph names the
eight declarations, which the assignment's table gives. The Depends on
paragraph says the claim rests on the Lean proof terms and on no wiki page,
which the assignment's "consumed ledger rows: none" conveys correctly. Nothing
left out carries a statement the review needed and did not have.

**What was kept.** The Covers paragraph's scope sentence carries a standing
statement ("this page records the claim as full, so the problem's standing is
solved in this reading and no other"). It is the claim surface that the
assignment's second question tests, so it must travel; the report treated the
recording decision as outside its review. The Notes' account of the catalog's
wording is part of the problem's formulation. The module documentation of
`Challenge.lean` carries a novelty sentence, an account of Erdős's reports and
the assertion that integer starts and widths give the same property; it is the
target file, which travels byte for byte. The report proves the integer-start
equivalence itself (its D1), so it does not rest on the author's assertion.
Nothing kept is material a reviewer should not have had.

**The Lean file.** The subject's `Challenge.lean` is byte for byte the
`Challenge.lean` of the external tree (compared with `cmp`).

## Assignment defects

The report discloses no assignment defect. Its "Frozen subject" paragraph
records that it could not compare the subject files with the freeze-time bytes,
which the assignment's read set rules out by design; check 2 above closes that
point. Two defects should have been disclosed.

1. **An omitted first-cycle attack.** Section 7 does not list the first cycle's
   check of the Covers reading sentence against the Lean, which included the
   equivalence of "unbounded on every tail" with a sequence of starts along
   which the ratio tends to infinity. It is a defect, a minor one. Its effect:
   the first half of the report's choice 9, the same equivalence, repeats that
   check unknowingly. The second half of choice 9 (D4, that a bounded set of
   starts adds nothing) and the rest of the report's reading-sensitivity attack
   (D1, D2, choice 7) are new. No contested finding rests on the repeated half,
   and the disjointness requirement is met without it. The verdict stays
   supported.
2. **Standing history in the assignment.** The opening section says that the
   earlier review was made "when the claim was recorded as a partial one", and
   section 7 says that the first cycle's sentence on growth "has since been
   reworded". The first is the claim's earlier standing, which item 3 of
   "Independence and the assignment" keeps out of a reviewer's subject. The
   second hints at a first-cycle outcome on that sentence, though section 7
   promises none of its findings. It is a defect, a minor one. By the content
   test it is immaterial. The report's answer "in part" rests on D6 and on the
   signed witness, its own derivations, which could not come from the bare fact
   of an earlier partial recording, and the charge names "in part" as a
   welcome outcome in any case. The report's attack on the growth sentence
   tests a measure of its own and finds the sentence true. The verdict stays
   supported.

The mapping of verdict words in section 4.6 is not a defect (see "The
assignment").

## Contract, part by part

- **Subject block.** Present and complete: role and independence facts, model,
  the frozen subject by path and freeze time, the claim scope and convention,
  the external source, the UTC date, and a statement that no code was used.
- **Independence section.** Present and complete: separation from authorship,
  allowed and actually read material (the Mathlib files are listed under
  Premises), the state of the frozen subject, and two exposures.
- **Restatement.** Present. It sets the Statement's property, with the Notes,
  beside the unfolded Lean property, keeps every quantifier and the exceptional
  set, and restates the eight targets.
- **Checklist.** Present and complete. Each of the ten Erdos items has an
  explicit verdict, with a reason for each that does not apply; each of the
  seven shared failure modes and each of the twelve named patterns is marked;
  the two neighboring disciplines are addressed.
- **Weakest steps.** Present: three, each rederived in the reviewer's words,
  with how it composes into Findings A and B.
- **Strongest attack.** Present: the restatement attack on item 1, with what it
  broke and what it did not, and the signed witness.
- **Premises.** Present: no consumed corpus claim, the Lean and Mathlib
  interfaces with reading depth, and the assignment's two explicit assumptions.
- **Finding A.** Present, with nine reading choices and a ruling on each.
- **Finding B.** Present: "in part", with what is and is not answered.
- **Covers sentences.** Present: a finding on each of the five asserting
  sentences, and exact replacements for two.
- **Verdict and limitations.** Present: **refuted-as-stated**, written in
  full, with what fails, what is not refuted, and five limitations.
- **Disjointness.** Present: five named attacks, each with why it is not a
  first-cycle attack.

**Structural difference from the first cycle.** The attacks are structurally
different, as "Independent routes and repeated review" requires. The first
cycle compared the Lean with the Claim paragraph's own definitions. This report
compares the Lean and the claim's reading with the Statement and Notes and with
alternative readings, and proves invariance or exhibits a change (D1, D2, D4,
choices 2 and 7); it re-derives item 1 from the definitions to measure what it
adds (D6), a refutation strategy the first cycle did not use; it attacks the
scope of "number theoretic function" through the admissibility encoding, where
the first cycle's signed example concerned only the truncated count; and it
asks what each item decides about the question, which the first cycle was told
not to ask. The overlaps are choice 5, which the report says it lists for
completeness, and the first half of choice 9 (defect 1). Neither carries a
finding that differs from the first cycle's.

## Independence and exposure ruling

The reviewer qualifies as independent: a fresh context, isolation, no part in
the claim, the pages, the Lean or the first cycle, and its model disclosed.

- **General instruction files.** The reviewer discloses two agent-instruction
  files placed in its context, the second being corpus text outside its read
  set. Nothing in the report could only have come from them, and no attack
  follows their direction: they hold no text about Problem 122. Immaterial.
- **Its own folder.** The reviewer tested whether its report folder existed
  before writing. No content was read. Immaterial.
- **Standing history in the assignment.** Not disclosed as an exposure, since
  it came in the assignment. Immaterial by the content test (defect 2).

## The grader's own finding

**The Statement's property.** For a number theoretic $f$, every $F$ with
$F(n)\to\infty$ and $F(n)/f(n)\to0$ for almost all $n$ has a sequence of $x$
along which $\#\{n:n+f(n)\in(x,x+F(x))\}/F(x)\to\infty$. **The Lean's
property** (`Challenge.lean`, `Clustering` through `Admissible`, `hits` and
`DensityZero`): for every $F:\mathbb R\to\mathbb R$ positive on $(0,\infty)$,
at least $L$ on some tail of the reals for every $L$, and with one set $S$ of
natural density zero such that for every $m$, $mF(u)\le f(u)$ at all large
integers $u\notin S$, and for all natural $C,N$, some real $x\ge N$ has more
than $C\,F(x)$ indices $n$ with $1\le n\le\lceil x+F(x)\rceil_+$ and
$x<n+f(n)<x+F(x)$.

**Finding A.** The reading's choices, numbered here independently of the
report's list, each checked by hand unless noted:

1. *$f$ real-valued on the positive integers, $f(0)$ ignored, indices from 1.*
   No change: every integer-valued $f$ is included, and one index changes a
   count by at most one while $F\to\infty$.
2. *$f\ge0$.* This narrows the Statement, which asks about number theoretic
   functions without a sign, and it changes the class. For signed $f$ the Lean
   writes $F/f\to0$ as $mF\le f$, which no positive width meets where $f<0$.
   Witness $g(n)=-\lfloor n/2\rfloor$: $n+g(n)=\lceil n/2\rceil$ takes each
   positive integer twice, so the true count in $(x,x+h)$ is at most $2h+2$;
   the width $\sqrt{|x|}+1$ tends to infinity with $F(n)/g(n)\to0$ and keeps
   the ratio at most $4$, so the Statement's property fails. In Lean no width
   is admissible and `Clustering g` and `Criterion g` both hold, and $g$
   falls outside the hypothesis of `width_classification` (compiled, grader's
   Lean file). The Claim paragraph states $f\ge0$ and the Covers' second
   sentence says "the nonnegative $f$", but the Covers sentence that lists the
   reading omits it, and so does the scope sentence.
3. *Real locations.* No change for $f\ge0$ (the report's D1): restricting a
   real width to the integers keeps bounded ratios, and an integer width
   extended by $|x|+2$ off the integers is admissible with ratios at most
   $\max(C,2)$, since $f\ge0$ gives at most $2x+2$ hits in $(x,2x+2)$.
4. *Widths on the reals, positive on $(0,\infty)$, diverging through the
   reals.* No change for $f\ge0$, by the same reset to $|x|+2$.
5. *$F/f\to0$ asked at integers as $mF(u)\le f(u)$ for every $m$.* No change:
   for $f\ge0$ and $F>0$ this is $F/f\le1/m$ off $S$, and zeros of $f$ fall
   into $S$, where $F/f$ is undefined.
6. *"Almost all" as natural density.* This is the standard meaning, and the
   Covers states it, but the choice changes the class against both other
   common readings. Against "all but finitely many", the report's point holds:
   $\omega$, $\Omega$ and $\tau$ would have no admissible width and so have
   the property, reversing item 2. Against logarithmic density, an attack the
   report did not make: let $T=\bigcup_{k\ge1}[2^{k^2},2^{k^2+1})$ and
   $h(n)=1$ on $T$, $h(n)=n$ off $T$. $T$ has upper natural density at least
   $1/2$ (at $n=2^{k^2+1}$ it holds $n/2$ of $[0,n)$), but logarithmic density
   $0$ (each block adds less than $1$ to $\sum1/n$, and at most
   $\sqrt{\log_2x}+1$ blocks lie below $x$). With natural density, any
   admissible width exceeds $1=h$ on $T$ from some point, so its set $S$ would
   contain a tail of $T$, which has positive upper density; so no width is
   admissible, and $h$ has the property vacuously. With
   logarithmic density, $T$ may be the exceptional set, $F(x)=\sqrt{|x|}+1$
   is admissible, and the count in $(x,x+F)$ is at most $(F/2+1)+(F+1)$,
   so the ratio stays at most $3.5$ and $h$ lacks the property.
7. *One exceptional set for every accuracy.* No change (D2): the sets
   $\{u:mF(u)>f(u)\}$ increase with $m$, and the diagonal union over blocks
   $[M_m,M_{m+1})$ has density zero and serves every $m$.
8. *"Infinitely many $x$ such that the ratio tends to infinity" as unbounded
   on every tail.* No change for $f\ge0$: it is the Notes' sequence reading,
   and a bounded set of $x$ cannot carry ratios tending to infinity once the
   width is raised to at least $1$ below the tail (D4).
9. *The truncated count and natural $C,N$.* No change for $f\ge0$: a hit $n$
   has $n\le n+f(n)<x+h$, and $C,N$ round up because $F>0$.

**Accepted Finding A.** In the reading the claim fixes, and for real-valued $f$
with $f(n)\ge0$ at every positive $n$, `Admissible` and `Clustering` state the
property of the modified Statement as the problem page gives it with its
Notes. Real locations, real widths, the integer form $mF\le f$, one
exceptional set for every accuracy, the unbounded-on-every-tail reading, the
indices and the truncated count change nothing for such $f$. Natural density
as the meaning of "almost all" is the standard meaning and is stated, but it
does change the class against the cofinite and the logarithmic-density
readings. The restriction to nonnegative $f$ narrows the Statement: for signed
$f$ the Lean definitions are not the Statement's property, and the Covers'
description of its reading leaves that restriction out, although the Claim
paragraph and the Covers' second sentence state it.

**Finding B: in part.** The reasons:

1. *Item 1 is the property with the width chosen start by start.* The report's
   D6 was checked by hand, step by step. If `Criterion f` holds, then given an
   admissible $F$ with set $S$ and natural $C_0,N_0$, take $C=2C_0+2$ and its
   $L,m$; the obstruction set minus $S$ is not of density zero, so it has $u$
   past $N_0$ with $F(u)\ge L+2$ and $mF(u)\le f(u)$; with
   $w=\lfloor F(u)\rfloor$, `hits` is monotone in the width, so
   `hits f u (F u)` $>Cw\ge(2C_0+2)(F(u)-1)\ge C_0F(u)$. If `Criterion f`
   fails at some $C\ge2$, the sets `obstructions f C k k` increase with $k$
   and have density zero; the diagonal set $S$ of D2 has density zero; at
   each integer $u$ of block $k$ outside $S$ some integer $w(u)\ge k$ has
   $kw(u)\le f(u)$ and at most $Cw(u)$ hits, and putting $F(u)=w(u)$ there and
   $F(x)=|x|+2$ elsewhere gives an admissible width whose ratio is at most $C$
   at every $x\ge0$, since `hits` is at most $\lceil 2x+2\rceil_+<2x+4$. Neither
   direction uses $f\ge0$ or any arithmetic of $f$: in Lean,
   `width_classification` holds for every real $f$ without its hypothesis,
   which matters only for `hits` to be the true count. The criterion removes
   the quantifier over all widths, a real simplification of the definition's
   form, but it decides no function by itself: to decide a given $f$ by it one
   needs the counts $Q_f(u,w)$ at almost all $u$ and every $w$ in a range,
   which is the information the definition asks for.
2. *Items 2 to 4 decide what they name.* The five functions lack the
   property; every nondecreasing positive integer-valued $f\to\infty$ lacks it
   (also elementary: $n+f(n)$ is then a strictly increasing integer sequence,
   so a window of width $h$ holds at most $h+1$ hits, and the width
   $1+\sqrt{f(\lfloor x\rfloor_+)}$ is admissible with ratio at most $2$); and
   below every nondecreasing bound tending to infinity some positive
   integer-valued $f\to\infty$ has it. With these, every $f$ with no admissible
   width has the property vacuously, and these are exactly the $f$ that do not
   tend to infinity outside some set of density zero.
3. *Signed $f$ are not treated* (choice 2).

The grader also attacked the answer "in part" from the other side, an attack
the report did not make: it tried to read "for which $f$" as asking only for a
condition simpler in form than the definition, under which item 1 would be a
full answer. The attack fails. The criterion still speaks only of the counts
of $n+f(n)$ in windows, the very quantity the property is about; the Notes
read the property as some short intervals receiving many more values of
$n+f(n)$ than their length, and the criterion restates that at integer starts
and integer widths without describing which $f$ do so.

So the targets answer, for nonnegative real $f$: an exact reduction of the
property to the density criterion on counts at integer starts and widths; the
failure of the property for $\omega$, $\Omega$, $\phi$, $\sigma$, $\tau$ and for
every nondecreasing positive integer-valued $f\to\infty$; the existence of
functions with the property below every growth bound, so that growth alone
does not decide it; and the vacuous membership of every $f$ with no admissible
width. They do not answer: which other nonnegative $f$ have the property,
since they give no description of the class beyond the counts the definition
already asks about; and $f$ that take negative values.

## Rulings on the report's findings and limits

- **Finding A: upheld, corrected.** Two corrections: natural density changes
  the class against the logarithmic-density reading as well as the cofinite
  one (choice 6 above); and the nonnegativity restriction is stated in the
  Claim paragraph and in the Covers' second sentence, the omission being in
  the reading sentence and the scope sentence. The wording accepted is
  "Accepted Finding A" above.
- **Choices 1 to 9 of the report.** Upheld. Choice 2's witness is upheld: its
  Lean side by the grader's compiled file, its Statement side by hand. Choices
  4, 5, 8 and 9 (D1, the reset of choice 5, D2 and D4) were checked by hand and
  are correct. Choice 7 is corrected as above (the grader's choice 6); its
  phrase "the Statement's only notion of size" has no support in the
  Statement, and nothing rests on it.
- **Finding B: upheld, "in part".** D6, the short proof of item 4 and the
  description of the functions with no admissible width were checked by hand
  and are correct. The lists of what is and is not answered are upheld; the
  largest prime factor stands only as an example the targets do not decide.
- **Covers sentence 1 (the reading).** Upheld: true of the targets, but it
  omits the restriction to nonnegative $f$. The report's replacement is
  accepted word for word.
- **Covers sentence 2 (characterization and growth).** Upheld: true.
- **Covers sentence 3 (the scope sentence).** Upheld that "the criterion of
  item 1 is the answer in this reading" claims more than the targets give.
  "This page records the claim as full" is the corpus's decision, outside this
  grade. The report's finding that the consequence "so ... solved" falls with
  the clause is corrected: standing derives from the recorded scope, so the
  consequence follows from the decision, not from the clause, and stands as the
  decision's consequence. "And no other" is narrower than the mathematics
  requires, as the report says (D1, D2 and D4 are correct), but it states the
  scope of the corpus's recording, is not false, and needs no change.
- **Covers sentence 4 (what is not addressed).** Upheld: true.
- **Covers sentence 5 (vacuity).** Upheld: true, of the targets and of the
  Statement in every reading considered.
- **The report's replacement for the scope sentence.** Rejected in its form.
  It deletes the corpus's recording decision, which the assignment says is not
  the reviewer's to make or unmake, and replaces it with "the claim therefore
  answers the question in this reading in part", which contradicts the recorded
  scope instead of reporting the finding beside it. The grader's replacement is
  under "Grade".
- **Checklist verdicts, weakest steps, strongest attack and premises.**
  Upheld.
- **Verdict.** Upheld: **refuted-as-stated**, in the meaning of section 4.6.
  The report's list of what is not refuted is upheld: no Lean target is shown
  false, item 1 is a correct equivalence, items 2 to 4 stand as stated.
- **Limitation 1 (Finding B rests partly on a judgment).** Upheld; the grader
  makes the same judgment on its own reasons.
- **Limitation 2 (D6 and the witness are on paper).** Resolved: D6, D1, D2
  and D4 were checked by hand, and the witness's Lean side by a compiled file.
- **Limitation 3 (no proof was read).** Upheld; proofs are the mechanical
  record's subject.
- **Limitation 4 (logarithmic density undetermined).** Resolved: it changes
  the class (choice 6 above).
- **Limitation 5 (no comparison with the freeze-time bytes).** Resolved by
  check 2: the subject's sections are the pages' text at the frozen state.

## Disagreements with the report

1. The report leaves open whether logarithmic density changes the class. It
   does.
2. The report says the Covers' answer clause "drops" item 1's nonnegativity.
   The Covers' second sentence states it; the reading sentence and the scope
   sentence leave it out.
3. The report says the consequence "so the problem's standing is solved" falls
   with the clause before it. It follows from the corpus's recording decision,
   not from that clause.
4. The report's replacement for the scope sentence deletes the corpus's
   recording decision. The grader's replacement keeps it and states the
   targets' content accurately.
5. The report discloses no assignment defect. Two minor ones exist, both
   immaterial.
6. The report calls natural density "the Statement's only notion of size". The
   Statement has no notion of size; nothing rests on the phrase.

## Grade

**Pass.** The report meets every part of the contract, its independence holds,
each exposure is immaterial, the two assignment defects are resolved as
immaterial, and its attacks are structurally different from the first
cycle's.

**Verdict accepted: refuted-as-stated**, in the meaning section 4.6 of the
assignment gives it: the targets answer the Statement's question only in part,
and the clause "the criterion of item 1 is the answer in this reading" is not
true of them as an answer to the question which functions have the property.
No Lean target is shown false, and items 1 to 4 stand as stated. **Finding B:
in part.**

**Changes to the claim page**,
`wiki/problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai.md`,
Covers paragraph. Line breaks follow the page; only the words matter.

Change 1. Replace

```text
The modified Statement of
[[problems/arithmetic_functions/E0122/_index|Problem 122]], which adds
$F(n)\to\infty$, in this reading: the locations $x$ are real, "almost all"
means outside one set of natural density zero that serves every accuracy, and
"the ratio tends to infinity for infinitely many $x$" means that it is
unbounded on every tail.
```

with

```text
The modified Statement of
[[problems/arithmetic_functions/E0122/_index|Problem 122]], which adds
$F(n)\to\infty$, in this reading: $f$ is real-valued and nonnegative, the
locations $x$ are real, "almost all" means outside one set of natural density
zero that serves every accuracy, and "the ratio tends to infinity for
infinitely many $x$" means that it is unbounded on every tail.
```

Change 2. Replace

```text
The question asks which functions have the property; the criterion of item 1
is the answer in this reading, and this page records the claim as full, so
the problem's standing is solved in this reading and no other.
```

with

```text
The question asks which functions have the property. In this reading item 1
gives, for nonnegative $f$, a condition equivalent to the property, stated
through the counts $Q_f(u,w)$ at integer starts $u$ and integer widths $w$,
and items 2 and 4 decide the functions they name. This page records the claim
as full, taking the criterion of item 1 as the answer in this reading, so the
problem's standing is solved in this reading and no other.
```

**The finding the page reports beside its decision.** The targets answer the
question as the modified Statement poses it in part. For nonnegative real $f$
they reduce the property to the criterion of item 1, which follows from the
definitions without any property of $f$, and they decide the functions items 2
and 4 name and give functions with the property below every growth bound
(item 3). They give no other description of the functions with the property,
and they do not treat $f$ that take negative values. Recording the claim as
full is the corpus's decision, which this grade neither confirms nor reverses.

**Does the verdict hold for the page once the changes are made?** Yes. With
both changes, each sentence of the Claim and Covers paragraphs is true of the
targets, and the recording decision is stated as a decision. Finding B is
unchanged, since it concerns the targets and not the wording, so the verdict
**refuted-as-stated**, in the sense of section 4.6 (the targets answer the
question only in part), holds for the corrected page as it holds for the
reviewed one, and the corrected wording needs no further review.

## Accepted judgment

This grade accepts the report as a valid second-cycle review. It accepts that,
for nonnegative real-valued $f$ and in the reading the claim states, the Lean
definitions say what the modified Statement says, with the reading's choice of
natural density stated and material, and with signed $f$ outside both the
reading and the targets. It accepts that the eight targets answer the question
in part: they turn the property into an equivalent condition on counts, which
follows from the definitions alone, decide the five named functions and every
nondecreasing positive integer-valued function tending to infinity, and show
that growth alone does not decide the property, but they give no other
description of which functions have it. It accepts the verdict
**refuted-as-stated** in the assignment's sense, which says that the claim,
recorded as a full answer, says more than its targets give, not that any target
is false.

It does not cover: whether the proofs are correct, which is a mechanical
record's subject; whether the result is new, or whose it is; any written proof;
whether the modified Statement is a better statement of the problem than the
catalog's wording; readings of the Statement other than those named above; or
the corpus's decision to record the claim as full. It asserts no numerical
tier.
