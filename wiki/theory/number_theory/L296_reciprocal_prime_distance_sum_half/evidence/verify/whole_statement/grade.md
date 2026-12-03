---
name: theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/grade
title: Grade of the whole-claim review of L296
desc: |
  PASS. The report meets the whole contract, its reviewer was independent,
  and the grader's own reading of the proof and of both premises at their
  sources finds that the proof establishes the statement exactly as stated;
  the grade accepts the verdict refutation-failed and asks for no correction.
created: 2026-11-25T14:24:59Z
updated: 2026-11-26T01:08:13Z
---

***

## Subject and independence

**Grader.** A grader distinct from the claim's author, from the preparer who
built the assignment and the extraction, and from the reviewer. It worked in a
fresh context given only its grading task. It wrote none of the five pages,
none of the extraction, none of the assignment and none of the report, and it
took no part in the review. Model: Claude Opus 5.5 (model id
`claude-opus-5-5`), disclosed. The reviewer and the preparer are separate
fresh-context instances of the same model. The card records the proof's author
as Plasma AI. The rules require separate roles and separate contexts, not
separate models.

**Examination.** 2026-11-25, from 13:58Z to 14:15Z (UTC). The reviewed
pages, the assignment and the report carry the same date, so times are given.
The freeze is 2026-11-25T13:23:02Z. In working storage, the extraction files
were written at 13:39:06Z and their index at 13:41:45Z; the assignment was
created at 13:43:51Z and last changed at 13:47:32Z; the report was written at
13:58:21Z.

**What was graded.** The report
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/review.md`.
It has no support files: the folder `review_support/` beside the report in
working storage does not exist, and the report says it kept none. The report
answers the assignment
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/assets/whole_statement/assignment.md`,
whose subject is the frozen extraction in
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/assets/whole_statement/extraction/`
(the files `index.txt` and `01_card.txt` to `05_problem.txt`). These are the
repository paths at which the records are filed, as the filing notes at the
end ask.

**The reviewed subject.** The text of these five pages as it stood at
2026-11-25T13:23:02Z (the freeze), cut to a reviewer's subject:

- `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index.md`
  (the claim card)
- `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_proof.md`
  (the proof)
- `library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md`
  (a premise page)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
  (a premise page)
- `wiki/problems/primes/E0950/_index.md` (the problem page)

The claim is the card's `statement:` field together with the card's Statement
section, which adds a sentence on Problem 950's questions.

**External versions relied on.**

- Axler, *New estimates for some functions defined over primes*, Integers 18
  (2018), Paper A52: the journal's copy,
  <https://math.colgate.edu/~integers/s52/s52.pdf> (page 8, read as a
  rendered image, and reference [33]), and the corpus's held transcription
  at the freeze.
- Chahal, Elma, Fellini, Vatwani and Vo, *On the Second Hardy–Littlewood
  Conjecture*, arXiv:2503.02766v1 (4 March 2025), read in a transcription of
  that version, with the version date from an arXiv record of it.
- Büthe, *Estimating π(x) and related functions under partial RH
  assumptions*, arXiv:1410.7015v4 (25 May 2022), published in Math. Comp. 85
  (2016), no. 301, 2483–2498: the abstract page
  <https://arxiv.org/abs/1410.7015v4> and the HTML rendering
  <https://arxiv.org/html/1410.7015v4>.
- The Lean development <https://github.com/leanprover-community/riemann-hypothesis>
  at the archive commit `40e56bab026552e089d7afcfeff08d2defb9c005`
  (`src/Main.lean`) and at the cleanup commit
  `fcb6eac7534875d32d68030967e2deae6d686151` (`src/Main.lean`,
  `lake-manifest.json`), the two commits the Lean source card names.
- Mathlib at revision `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` (tag
  `v4.37.0-rc1`, the cleanup's pin): `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`.
  For the archive's pin (tag `v4.33.1`) this grade relies on the Lean card's
  filed statement-fidelity grade, which found the definition the same at both
  revisions.
- Schoenfeld's paper was not reached. The journal's page for the paper and
  its PDF link both answered with a connection-verification page (HTTP 403).
  No browser or login was allowed, so the paper and its corrigendum stay
  unread.

**The grader's read set.**

- This grading task; the assignment, the six extraction files and the report,
  in full.
- The five frozen pages in full, including all the text the extraction cut:
  the card's frontmatter, Significance, Proof outline, How to verify and
  Current standing; each premise page's frontmatter, Read status, Standing and
  Bears-on text; and the problem page's frontmatter, Status, Source,
  Formalization, Current assessment and linked library list. The grader is not
  blind.
- At the freeze: the source cards of both premises; the Lean card's filed
  records `evidence/_index.md`, `evidence/verify/_index.md`,
  `evidence/verify/statement_fidelity/_index.md` and
  `evidence/verify/statement_fidelity/grade.md`, in full; the opening of the
  Axler source card; Axler's held transcription at the assignment's lines and
  their neighbourhood (lines 1–80, 225–254, 683–691 and 726–737, and its
  heading lines); and the file listings of the four library folders and of
  the card's and the problem's folders.
- Of Chahal et al.'s preprint, arXiv:2503.02766v1: an arXiv record of that
  version, and a transcription of it at the assignment's lines and their
  neighbourhood (lines 1–6, at the title and authors; 58–137, at the
  definition of li and display (1.8) in §1; and 512–519, at reference [19]).
- Rules at the freeze: `docs/verification.md` in full; `docs/anatomy.md`,
  sections "Claims", "Tiers" and "Problems and claims", and its Erdos-specific
  subsections from "Library" to "Claim scrutiny".
- The row of L296 in `wiki/lemmas.md` and in `wiki/standing.md`, and no other
  row.
- Git metadata only: the committer time of the freeze commit, and the fact
  that the checkout's HEAD was that commit, with a clean working tree,
  throughout this examination.
- External: Büthe's abstract page; his HTML rendering, converted to text,
  searched in full for the symbol χ* and read at Section 1, the opening of
  Section 2 (to the definition of χ*), Section 7 and the reference entry
  [Sch76]; Axler's journal PDF at page 8 and reference [33]; and the Lean and
  Mathlib files listed above.

**The grader's checks.** The finding rests on reading. These checks ran in
scratch storage and are not retained; each is described so that it can be
repeated.

1. **Extraction fidelity.** Each extraction file was compared with
   `git show <the freeze commit>:<path>` of its page by a line diff, and
   `03_premises.txt` and `04_premise_standing.txt` with their two pages
   concatenated in the proof's order. A second pass split each file at its
   `[Extraction cut:` lines, found each run of kept lines whole and in order
   in the frozen page, and printed each removed run beside its marker. Every
   kept line is unchanged. Every removal is of whole lines and is what its
   marker says. The only added lines are the markers, the two page headings
   and the one blank separator in each of the two premise files. In two places
   a blank line between two adjacent markers fits either side
   (`05_problem.txt`, between the Status-Source-Formalization marker and the
   Current-assessment marker; `03_premises.txt`, between the Lean page's
   Standing and Bears-on markers). In each, one placement matches both marker
   descriptions exactly, and the kept text is the same either way.
2. **Rule text.** Assignment lines 289–352, 359–452, 459–486, 493–524,
   531–535, 537–539 and 544–550 were compared line for line with
   `docs/verification.md` at the freeze, lines 423–486, 584–677, 875–902,
   906–937, 555–559, 578–580 and 962–968. All seven pairs are identical. The
   first four ranges are each the whole body of its section, between that
   section's heading and the next heading.
3. **Consumed rows.** A search of the extraction and of the five full frozen
   pages for native claim numbers (`L` followed by digits) and for links into
   `wiki/theory/`. The extraction names only L296. The full pages add L297 and
   L298, only in the cut Bears-on rows of the Lean premise page, as consumers
   of the Lean theorem.
4. **Source locators.** Every locator that the proof, the first premise page
   and the report cite was opened at its source: Axler's transcription lines
   9, 62, 72–74, 242–246, 691 and 733, and his journal PDF at page 8; the
   section heading that places display (3.4) in §3.1 (transcription line 207,
   before §3.2 at line 334); Chahal et al.'s transcription lines 1–3 (the
   title and authors), 65–67 (the definition of li in §1), 127–133 (display
   (1.8) in §1) and 516 (reference [19]); Büthe's Section 1 display, Section
   2's definition of χ*, Section 7's Theorem 2 and the entry [Sch76]; and
   Büthe's version and publication data on the abstract page.
5. **The proof.** Read line by line and every inequality re-derived by hand.
   A high-precision evaluation of the numerical constants (with mpmath, in
   scratch, not retained) agreed with the hand values: e³ = 20.0855,
   e^0.7 = 2.01375, e² = 7.38906, g(20) = 0.31966, B = 1.77558 at L = 20,
   20/(20 − 2 log 2) = 1.07448, 1/(40π) = 0.0079577, and the root of
   L = 8 log L near 26 is 26.0935 (e^26.0935 ≈ 2.149·10¹¹).
6. **The Lean premise at its source.** `src/Main.lean` at both commits and
   the cleanup's `lake-manifest.json` were fetched, and Mathlib's
   `RiemannZeta.lean` at the cleanup's pin; the lines cited under "The
   grader's own finding" were read.
7. **File times.** The birth and modification times of the working files,
   given above under "Examination".

## The assignment

The assignment was checked against the seven items and the exclusions of
`docs/verification.md` "Independence and the assignment".

1. **Refutation charge.** Present. It tells the reviewer to attack each
   consequence sentence separately, including the sentence on the problem's
   questions against `05_problem.txt`; each external premise's interface, its
   hypothesis and its range; and every other kept sentence, titles and
   descriptions included. It says that agreement is not the goal.
2. **Claim statement, conventions and consumed rows.** Present. The quoted
   `statement:` field is identical to the card's. The conventions are those
   of the statement and the problem page, and the assignment adds none.
   "Consumed ledger rows: none" is correct: check 3 confirms it from the full
   frozen bytes. The card's cut Significance links a research page for a
   summation-by-parts identity, but the proof proves its own identity (3.1)
   and does not use that page, and it is not a native claim.
3. **Exact subject.** Present: the five repository paths, the freeze time,
   and the extraction's path. A preparer distinct from the reviewer built the
   extraction, and check 1 shows it is faithful. The kept text is what item 3
   prescribes: the card's statement fields, title, description and Statement
   section; the proof; each premise page's statement text; the premises'
   standing; and the problem page's Statement paragraph, which the claim's
   statement refers to. The cuts are page metadata, the card's status and
   tier, generated navigation, the card's Significance, Proof outline, How to
   verify and Current standing, the premise pages' Bears-on rows, and the
   problem page's Status, Source, Formalization and Current assessment. Item 3
   says that a private commission also names the pinned revision. The
   assignment names it by its committer time to the second, which identifies
   it. The rulings below cover the practical gap this left.
4. **Contract.** Sections 4.1 to 4.5 reproduce the rule text verbatim and
   completely (check 2). Section 4.5 copies the three verdict phrases from the
   passages of "Grading and claim standing" and "Durable reports and current
   standing" that state them.
5. **Durable home.** Named: the card's
   `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/`,
   with instructions to keep the reasoning, any code and the required inputs
   with the report.
6. **Dependency standing.** Correct: no native claim is consumed, so there is
   no ledger standing to check, and section 6 asks for each external premise's
   interface, reading depth and standing.
7. **Batch leg and second cycle.** Correct: one claim, no computation, so no
   reproduction leg; a first cycle.

**Exclusions.** The assignment carries no plans, advocacy, sibling verdicts or
motivating narrative. Its description of the subject is neutral. Its pointer
to the paragraph of `docs/anatomy.md` "Tiers" on external Lean proofs concerns
the second premise's standing, which is part of the subject.

**Rulings on the facts of the assignment's construction.**

- **The cut.** One minor defect; the rest of the cut has none. The Lean
  premise page's Read status paragraph ("Claims checked: the statement was read
  against Mathlib's definition of `RiemannHypothesis`; the proof was not
  read, and nothing was built here") appears in neither premise file, while
  the Schoenfeld page's Read status was given as its standing. Item 3 asks
  for the premises' standing, and a library page's read status records its
  reading depth, so this is a minor defect. It is immaterial. The kept
  Statement section quotes the declaration and Mathlib's definition, the kept
  Standing section says that nothing was rebuilt or replayed, the reviewer had
  to establish its own reading depth in any case, and nothing in the omitted
  paragraph bears on any attack.
- **The external sources.** No defect in the fixed read set or in the
  preparer's additions, which are the sources the proof and the first premise
  page cite for the statement and its conventions. One minor defect: Büthe's
  Section 7 was added "for the counting convention of π(x)", but Section 7
  writes π(x) with the symbol χ*, which Section 2 defines. The reviewer
  therefore could not confirm the proof's remark on that convention. It is
  immaterial: the proof applies the bound only at half-integers, where every
  counting convention agrees, and the grader confirms the remark (see
  "Rulings"). Leaving out Schoenfeld's paper followed the rule fixed for the
  read set, because the premise page records it as unread.
- **What the assignment leaves out.** Leaving out the tool instructions is no
  defect: they carry nothing about the subject, and the report states that
  the assignment was its only instruction about the subject. Naming the corpus
  commit only by its committer time is what a filed record must do. It left
  the assignment's read commands with a placeholder that the reviewer could
  fill only from commit metadata, which the assignment's ban on reading the
  log arguably covers. This is a minor defect and immaterial. The reviewer
  disclosed the one metadata read, it carries no mathematical content, and
  the checkout's HEAD was the freeze commit, so what the reviewer read was
  the frozen text.
- **The copied rule text.** No defect (check 2).
- **The preparer.** No defect. A fresh-context instance distinct from the
  author and the reviewer, who wrote none of the pages.

## Contract, part by part

The report meets every part of the contract. Its seven parts use the headings
the assignment names, in order.

- **Subject and independence** (section 1). It gives the reviewer's role,
  fresh context, isolation and model. It names the five paths and the freeze
  time, says the subject was read through the extraction, names it by path,
  and says what was read is the extraction's text of those paths at the
  freeze. It gives the claim scope and conventions, the external versions as
  the assignment names them, the UTC date, the material allowed and the
  material actually read (with line ranges), its exclusions and exposures, the
  absence of kept code, and three assignment defects. It names no corpus
  commit, tree or blob id and no per-file hash.
- **Restatement** (section 2). The bound (A), with both constants absolute and
  no exceptional set; the consequence (B); and the problem sentence (C), each
  with its quantifiers. It notes that the statement carries no hypothesis and
  that the proof uses the Riemann hypothesis through the second premise.
- **Checklist** (section 3). Twenty-nine rows: the ten Erdos items (rows 1–10),
  the seven canonical failure modes (rows 11–17) and the twelve named patterns
  (rows 18–29), each named as the rules name it, each with an explicit verdict
  (Pass, Not present, or Inapplicable) and a reason. No item is silent.
- **Weakest steps** (section 4). Three, each re-derived in the reviewer's own
  words with how it composes with the rest: the premise interface and the
  hypothesis transfer; the interval counts (2.1) and their range; the partial
  summation, the direction of each bound, and the constant.
- **Strongest attack** (section 5). Four attacks, the strongest first, each
  with why it failed, and a sentence-by-sentence check of the kept card and
  proof text.
- **Premises** (section 6). No consumed native claim and no batch order; for
  each external premise its source, the statement used, its hypothesis and
  discharge, its range, its reading depth with scope, and its standing quoted
  from `04_premise_standing.txt`; and a list of explicit assumptions and
  classical facts.
- **Verdict and limitations** (section 7). The verdict, refutation-failed,
  written in full, and six limitations. The report leaves the grading to the
  grader.

The report writes no verdict word in abbreviated form.

## Independence and exposure ruling

**Reviewer.** The report records a fresh context, isolation, no contact with
anyone, and no part in the claim, its proof, the premise pages or the problem
page. The file times fit: the report was written after the assignment's last
change, and its read set matches the final assignment's locators.

**Disclosed exposures.** The report discloses four things: one read of the
checkout's commit time, to fill the assignment's commands; the heading lines
of `docs/anatomy.md`, to find the two permitted sections; the titles of
Büthe's Sections 2 to 6, seen in the table of contents; and one listing of the
review folder, which showed the name `grading_task.md`, a file it did not
open. None of these carries content about the claim, its proof or its review.
The grading task, had it been opened, describes only how the assignment was
built and says nothing about the proof or a verdict.

**Content test.** Nothing in the report could only have come from excluded
material. Its account of the premise's acceptance comes from
`04_premise_standing.txt` and from the permitted "Tiers" section. Its remark
that unconditional results give the prime number theorem only in intervals of
length about n^{7/12} is general knowledge, which the card's cut Significance
does not contain. Its attacks follow from the statement, the proof and the
sources; none follows the cut Significance's remarks on the route's limit.
The strength of the charge followed the assignment.

**Ruling.** No excluded content reached the reviewer. The disclosed items are
immaterial. Independence holds.

**Grader's own exposure.** The grader read the full frozen pages, including
the card's standing text ("Tier 0 ... without independent review"), its
Significance, the problem page's Current assessment, the premise pages'
Bears-on rows, which mention two other native claims (L297 and L298) by number
and result only, and the Lean card's standing and filed statement-fidelity
grade. It read no other claim's card, proof, review or grade, and no other
folder under the batch's review folder. It read the grading task, which
describes the assignment's construction and says nothing about the proof or
the report's verdict. A grader is not blind, and the report is its required
evidence. The finding below was formed from the proof and the sources; the
standing text is used only for the disclosure check of the report's
limitation 2 and the verifier-quotation check.

## The grader's own finding

### The proof's weakest steps

Notation as in the proof: n is an integer, L = log n, N(h) is the number of
primes p with n − h ≤ p ≤ n − 1, H₀ = √n L³ and E_n = √n L/(4π).

**W1. The input and its interface.** Section 2 of the proof uses (1.1) at the
two points x₁ = n − m − ½ and x₂ = n − ½, where m = ⌊h⌋ with 1 ≤ m ≤ n/2 and
n ≥ 5315. Since m is an integer at most ⌊n/2⌋, x₁ ≥ ⌈n/2⌉ − ½ ≥ 2657.5, so
both points lie in the range of every restated form (x ≥ 2657 or x > 2657).
No prime sits at a half-integer, so any counting convention for π gives
N(h) = π(x₂) − π(x₁): the primes in (x₁, x₂] are exactly those in
[n − m, n − 1]. Both points exceed 1, so li(x₂) − li(x₁) = ∫ dt/log t over
[x₁, x₂] under either definition of li. The two instances give
|N(h) − ∫| < (√x₁ log x₁ + √x₂ log x₂)/(8π) < 2√n L/(8π) = E_n, the last
step strict because √t log t is increasing and x₂ < n. If only the
non-strict form held, the middle term would be ≤, and the last step would
still be strict, so (2.1) is unchanged.

**W2. The counts (2.1) and their range.** The interval [x₁, x₂] has length m
and lies in [(n−1)/2, n) ⊂ [n/4, n), so L − 2 log 2 ≤ log t < L on it, and
m/L ≤ ∫ ≤ m/(L − 2 log 2). With h − 1 < m ≤ h this gives
(h − 1)/L − E_n < N(h) < h/(L − 2 log 2) + E_n for every real h in [1, n/2].
Section 4 uses it on [H₀, n/2]. That needs H₀ < n/2, that is
g(L) = L/2 − 3 log L − log 2 > 0. Here g′(L) = ½ − 3/L > 0 for L > 6, and
g(20) = 10 − 3 log 20 − log 2 ≈ 0.320 > 0. So the range holds for every
n ≥ e²⁰.

**W3. Partial summation, the direction of each bound, and the constant.**
For 0 < a < b and d in (a, b], 1/d = 1/b + ∫ₐᵇ 1[d ≤ h] h⁻² dh. The primes
with a < n − p ≤ b have n − p ≥ 1, so they number N(b) − N(a), and for h in
[a, b] those with n − p ≤ h number N(h) − N(a). Summing over these finitely
many primes gives (3.1) exactly. With a = H₀ and b = n/2: the first term
N(n/2)/(n/2) ≥ 0 is dropped; the subtracted term needs an upper bound for
N(H₀) and takes the upper side of (2.1); the integral needs a lower bound for
N(h) and takes the lower side. With J = 1/H₀ − 2/n in (0, 1/H₀], the integral
is at least (1/L)(log(n/(2H₀)) − J) − E_n J, which is at least
(1/L)(log(n/(2H₀)) − 1/H₀) − E_n/H₀. Then log(n/(2H₀)) = L/2 − 3 log L − log 2,
2E_n/H₀ = 1/(2πL²) and 1/(LH₀) = 1/(√n L⁴), which is (4.1):
f(n) > ½ − (3 log L + B)/L with
B = log 2 + L/(L − 2 log 2) + 1/(2πL) + 1/(√n L³). Each term of B decreases
in L (or in n), so B ≤ 1.7756 for n ≥ e²⁰, below the proof's 1.8, and
log L ≥ log 20 > 2 > B. Hence f(n) > ½ − 4 log log n/log n for every integer
n ≥ e²⁰, which is the statement with C = 4 and n₀ = ⌈e²⁰⌉, and with a strict
inequality.

**The consequence sentences.** Since log log n/log n → 0, the bound gives
liminf f(n) ≥ ½. The problem page asks whether liminf f(n) = 1 and
limsup f(n) = ∞, and whether f(n) = o(log log n). liminf f(n) is the quantity
the first question asks to equal 1. A lower bound of ½ is consistent with
liminf f(n) = 1 and with liminf f(n) < 1, says nothing about the limit
superior, and is consistent with f(n) = o(log log n) and with its failure. So
the card's sentence that the claim decides none of these is true. The card
counts three questions where the problem page writes two sentences, the
first a conjunction; the problem page itself speaks of "the three
questions", and no truth value changes.

**The other kept sentences.** The titles and descriptions of the card and the
proof page state (A) and (B) in asymptotic or explicit form and are true. The
card's description says the bound comes "from the prime number theorem in
intervals of length sqrt(n) (log n)^3"; (2.1) at h ≥ H₀ gives the count h/L
with relative error O(1/L), so that is a fair account. The proof's section 1
reports its sources correctly (see the premises below), including the remark
on Büthe's convention. Its closing list of the three uses of n ≥ e²⁰ is
complete.

### Premise 1: Schoenfeld's Corollary 1

- **Statement used.** Under the Riemann hypothesis,
  |π(x) − li(x)| < √x log x/(8π) for every real x ≥ 2657, used only at
  half-integers at least 2657.5 and only through differences.
- **At its restatements.** Axler's journal copy, page 8, display (3.4), reads
  exactly so, with "<" and "x ≥ 2,657", "Under the assumption that the
  Riemann hypothesis is true", citing "[33, Corollary 1]", and [33] is
  Schoenfeld's paper. The transcription agrees with the PDF at these lines.
  Axler defines π(x) as the number of primes not exceeding x and li as the
  principal value from 0. Chahal et al.'s display (1.8) gives the same bound
  for x ≥ 2657, "if the Riemann Hypothesis holds", citing [19], Schoenfeld's
  paper, with li(x) = ∫₂ˣ du/log u.
- **At Büthe, read at the source.** Section 1 states the bound with ≤ for
  x > 2657 and says the Riemann hypothesis implies it, citing [Sch76], which
  is Schoenfeld's paper. Section 7, Theorem 2, display (7.2), states as
  Büthe's own result that |π(x) − li(x)| ≤ √x log x/(8π) for x > 2657
  whenever the Riemann hypothesis holds for 0 < Im ρ ≤ T and
  4.92√(x/log x) ≤ T. Under the full hypothesis this holds for every
  x > 2657. Section 2 defines χ*_A as 1 on the interior of A, ½ on its
  boundary and 0 outside its closure, so Section 7's π(x) gives a prime at x
  the weight ½, as the proof says. Axler's Lemma 2 cites the unconditional
  range that Section 7 draws from this theorem as "Büthe [5, p. 2495]", where
  [5] is the journal version (transcription line 691), so the published
  paper carries the theorem.
- **Reading depth.** Schoenfeld's paper: unread at the source, for the
  author, the reviewer and this grader alike. The inequality the proof
  consumes: claims checked, in Büthe's Theorem 2, a refereed published
  theorem whose statement was read at its source, and in Axler's display at
  the journal's copy. No proof was read. By W1 the non-strict, x > 2657 form
  of Büthe's theorem is enough for the proof as written.
- **Robustness.** With C and n₀ unspecified, as the statement has them, any
  bound |π(x) − li(x)| ≤ K√x log x for x ≥ x₀ gives the claim, as the
  report's attack 1 shows; only the explicit C = 4 and n₀ = ⌈e²⁰⌉ use
  Schoenfeld's constants.

### Premise 2: the Lean theorem `riemannHypothesis`

- **At its source.** `src/Main.lean` declares
  `theorem riemannHypothesis : RiemannHypothesis` at line 4 of the archive
  commit and at line 46 of the cleanup commit, as the premise page says.
  The cleanup pins Mathlib at `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. At
  that revision `RiemannZeta.lean` lines 185–186 define `RiemannHypothesis`
  exactly as the premise page quotes it.
- **Transfer to the classical hypothesis.** At the same revision
  `riemannZeta := hurwitzZetaEven 0` (line 121), it is differentiable at every
  s ≠ 1 (line 139), and it equals Σ 1/n^s for Re s > 1 (line 207; the n = 0
  term is 0). The classical ζ is holomorphic on the connected open set
  ℂ \ {1} and equals the same series there, so by the identity theorem the two
  agree on ℂ \ {1}. A classical non-trivial zero ρ has ρ ≠ 1 and
  `riemannZeta ρ = 0`, so Mathlib's statement gives Re ρ = ½. So the Lean
  theorem implies the hypothesis the restatements assume. Mathlib's value at
  s = 1 plays no part in this direction. The filed statement-fidelity grade on
  the Lean card reached the same reading at both commits.
- **Reading depth.** Claims checked: the statement only. The proof was not
  read and nothing was built. The theorem's acceptance rests on the public
  verification records its source card names, which are outside this grade's
  read set and were not checked here.

### Dependency reading at verdict filing

No native claim is consumed: `depends_on` is `[]`, and check 3 finds no other
native claim in the proof or in any kept premise text. Rule (e) of the report
contract is therefore met with nothing to check. The external premises stand
as follows at the freeze, which was also the checkout's state throughout this
examination:

- Schoenfeld's Corollary 1: a library result page whose Read status is
  "Unread at the source", with its statement taken from the restatements, and
  "nothing here is independently reviewed".
- `riemannHypothesis`: Read status "Claims checked"; Standing "Accepted on the
  public verification records named on the source card, without a rebuild or
  kernel replay here". The source card accepts it as the named exception of
  `docs/anatomy.md` "Tiers", which names this development, and the card's
  filed statement-fidelity grade passed the theorem's reading.

### Own finding

The proof establishes the statement exactly as stated, with every quantifier,
range and consequence, given the two external premises at the standing just
recorded. The grader found no error, no unproved load-bearing step and no
failure of any checklist item.

## Rulings on the report's findings and limits

- **Assignment defect 1 (the commit named only by time): confirmed, minor,
  immaterial.** See the rulings under "The assignment".
- **Assignment defect 2 (χ* undefined in the permitted parts): confirmed,
  minor, immaterial.** χ* is defined in Büthe's Section 2, outside the
  reviewer's read set. The grader read the definition there, and the proof's
  remark is true.
- **Assignment defect 3 (no omitted consumed claim): confirmed** (check 3).
- **Attack 1 (the premise interface): confirmed.** The bound is used only at
  half-integers above 2657 and through differences, so the restatements'
  differences in strictness, range, counting convention and base point of li
  cannot matter. Büthe's Theorem 2 states the consumed inequality as his own
  theorem, and the claim with unspecified constants needs only a bound of von
  Koch's form.
- **Attack 2 (the reliance on the Riemann hypothesis): confirmed as a
  limitation, not a defect.** The hypothesis is load-bearing, and the claim's
  unconditional form rests on the accepted Lean theorem, as the corpus's rules
  allow.
- **Attack 3 (a numerical counterexample): confirmed.** The explicit bound
  has a non-positive right side for 20 ≤ L ≤ 26.09, and a statement with
  unspecified constants cannot be refuted by finitely many values. The
  crossing point is corrected under "Disagreements".
- **Attack 4 and the wording nit: confirmed.** (B) and (C) are true. The card
  counts three questions where the problem page writes two sentences; the
  problem page itself speaks of three questions, and no truth value changes.
  No correction is needed.
- **The sentence-by-sentence checks: confirmed.**
- **The twenty-nine checklist verdicts: confirmed.** Row 25 assigns the
  verifier-quotation check to the grader. At the freeze the card quotes no
  verifier ruling on L296; its standing says the proof is "without
  independent review", which was true. The second premise's Standing
  characterizes the joint statement of the Lean FRO and the Mathlib
  Initiative. The Lean source card gives the same account, and the statement
  itself lies outside this grade's read set.
- **Limitation 1 (external premises not verified): confirmed and narrowed.**
  Schoenfeld's paper stays unread, but the consumed inequality is checked at
  statement level in Büthe's Theorem 2 and in Axler's journal copy. The Lean
  theorem's statement is checked at its source; its proof and the
  verification records stay unchecked here.
- **Limitation 2 (where the reliance on the Riemann hypothesis is visible):
  closed.** The card's standing text discloses it ("its hypothesis, the
  Riemann hypothesis, is discharged by the Lean theorem linked above, which
  the library accepts on public verification records"), as do its
  Significance and Proof outline. The kept `statement:` field, Statement
  section and description do not mention it, and they need not: the
  statement carries no hypothesis, because the corpus accepts the Riemann
  hypothesis as a theorem.
- **Limitation 3 (the Mathlib identification): closed** by the reading of
  Mathlib's source given under "Premise 2".
- **Limitation 4 (Büthe's counting convention): closed.** The remark is true
  by Section 2's definition of χ*, and it is not load-bearing.
- **Limitation 5 (wording nit): confirmed.** No correction is needed.
- **Limitation 6 (out of scope): confirmed.** The grader checked the card's
  status (`proved`), tier (0) and standing text at the freeze. They agree with
  the record: no review existed, and the reliance on both premises is
  disclosed.

## Disagreements with the report

None on the verdict, on any finding or on any limit. The grader differs on
these details, and none touches the verdict.

1. **Attack 3's crossing point.** The report puts the end of the range where
   the explicit bound's right side is non-positive at "about 26.08". The root
   of L = 8 log L there is 26.0935, so the range ends at n ≈ 2.15·10¹¹. The
   report's "n ≲ 2·10¹¹" is right in order of magnitude.
2. **Limitations 2 to 4 and assignment defect 2.** They are narrower than the
   report could show inside its read set, as ruled above. This is extra
   evidence, not a correction.

## Grade

**PASS.**

The report's verdict is **refutation-failed**: the proof establishes the
statement exactly as stated. The report meets the whole contract, its
twenty-nine checklist rows are complete, its attacks are serious and
correctly resolved, and its reviewer was independent. The grader's own
reading of the proof and of both premises at their sources agrees. This grade
accepts the verdict refutation-failed.

## Accepted judgment

**What is accepted.** For an integer n ≥ 2 let f(n) be the sum of 1/(n − p)
over the primes p < n, with natural logarithms. Every integer n ≥ e²⁰ has
f(n) > ½ − 4 log log n/log n, so the statement of
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index.md`
holds with C = 4 and n₀ = ⌈e²⁰⌉, and liminf f(n) ≥ ½. The card's sentence that
the claim decides neither the question whether liminf f(n) = 1, nor the
question on limsup f(n), nor whether f(n) = o(log log n) is true. This is the
statement and the Statement section of the card, with the proof
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_proof.md`,
as they stood at 2026-11-25T13:23:02Z.

It rests on two external premises at their recorded standing:

- Schoenfeld's Corollary 1, under the Riemann hypothesis
  |π(x) − li(x)| < √x log x/(8π) for x ≥ 2657, as Axler and Chahal et al.
  restate it. Schoenfeld's paper is unread at the source, and the inequality
  the proof uses is also stated, with ≤ for x > 2657, as Büthe's Theorem 2
  (7.2), read at the statement.
- The Lean theorem `riemannHypothesis`, accepted under the named exception of
  `docs/anatomy.md` "Tiers", whose statement implies the classical Riemann
  hypothesis.

Under `docs/verification.md` "Independence and the assignment", this PASS
grade on a whole-claim review under a refutation charge, with the verdict
refutation-failed, is the acceptance for tier 1. The card records tier 1 and
cites this grade, and asserts no tier of its own.

**What it does not cover.**

- The proofs of the external premises: Schoenfeld's paper and corrigendum,
  Büthe's proof of Theorem 2, and the Lean development's proof, build, kernel
  checks and axioms, and the public verification records on which the library
  accepts it.
- Any answer to Problem 950's questions. The claim decides none of them.
- The card's Significance, Proof outline, How to verify and Current standing
  text, the premise pages' Bears-on rows and the problem page's Current
  assessment, apart from the disclosure check of limitation 2.

**Corrections.** None, so no condition attaches to this grade and it stands
in force as written. The wording nit needs no change. Any later change to the
reviewed bytes must be disclosed on the card as a place where the current text
differs from the reviewed text, and this grade would not cover it. Any change
to the `statement:` field makes a new subject.

**How the card records this grade.** The card's standing should give:

- the scope: a whole-claim review under a refutation charge of the card's
  statement and Statement section and its proof, as they stood at
  2026-11-25T13:23:02Z, read through a frozen extraction;
- the verdict, refutation-failed, written in full, and this grade, PASS;
- the reviewer and the grader by role, each a fresh-context instance of
  Claude Opus 5.5, with the preparer of the assignment a third, distinct
  fresh-context instance;
- the findings: no error in the proof; the explicit form C = 4 and
  n₀ = ⌈e²⁰⌉; one wording nit on the count of the problem's questions, which
  needs no correction; and the limits on the premises: Schoenfeld's paper
  unread at the source, with the consumed inequality checked at statement
  level in Büthe's Theorem 2 and in Axler's journal copy, and the Lean theorem
  accepted under the named exception, its statement checked and its proof not;
- that the reviewer's disclosed sightings were ruled immaterial and its
  independence upheld.

It should not strengthen any of these. In particular it should not say that
either premise was verified, that Schoenfeld's paper was read, or that the
claim bears on any of Problem 950's questions beyond the bound it states.

## Filing notes

- **Where the records go.** File the assignment as
  `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/assets/whole_statement/assignment.md`
  and the six extraction files as
  `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/assets/whole_statement/extraction/`
  (`index.txt` and `01_card.txt` to `05_problem.txt`, byte for byte apart from
  the path edits below). File the report as
  `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/review.md`
  and this grade as
  `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/grade.md`.
  There are no support files and no grade code to file. The grading task stays
  in working storage.
- **Path edits.** Replace each working-storage path with the filed
  repository-relative path, and list each edit on the record's index page.
  This also removes a machine-local user name from the filed text.
  - `review.md`, section 1, "Frozen subject": the extraction folder.
  - `assignment.md`, section 3.1: the six extraction file paths; section 5:
    the report's path, and the support folder `review_support/`, which was
    never created and has no filed counterpart, so it is replaced by words.
  - `extraction/index.txt`: the five extraction file paths.
  - `grade.md`, "What was graded": the paths of the report, the support
    folder (replaced by words), the assignment and the extraction folder, and
    the sentence after them, which should then say that they are the filed
    paths. These filing notes may stay as written, describing the records
    before filing.
  - The assignment's read commands name the corpus commit only as
    `<the commit of 2026-11-25T13:23:02Z>`; keep that form. No record names a
    commit id or hash of this repository.
- **Index pages.** Add `evidence/_index.md`, `evidence/verify/_index.md` and
  `evidence/verify/whole_statement/_index.md` under the card, after the
  Lean card's evidence pages as a model. The record's index page names the
  subject paths and the freeze time, the roles and models, the verdict
  refutation-failed in full and this grade's PASS, the findings and limits as
  listed under "How the card records this grade", the reviewer's disclosed
  sightings with the ruling that they are immaterial, and each filing edit.
- **The card.** Set `tier: 1`. Rewrite the Current standing paragraph in
  place to state tier 1 on this record, as "How the card records this grade"
  says, keeping its account of the premises. If the reviewed parts of the
  card or the proof page have changed since the freeze, the standing must say
  where the current text differs from the reviewed text.
- **Reconcile other standing prose in the same change.** These sentences say
  that L296 is at tier 0: the problem page's Current assessment
  (`wiki/problems/primes/E0950/_index.md`), the Problem 950 row of "Bears on"
  on the Lean source card
  (`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`),
  and the same row on the premise page `riemann_hypothesis.md`. Search the
  corpus for any other mention of L296's tier. Then regenerate the ledger
  views `wiki/lemmas.md` and `wiki/standing.md` with `erdos ledger` and run
  the wiki update and lint legs.
- **Check at filing.** The dependency reading above is that of the freeze.
  Before filing, confirm that the card's `depends_on` is still `[]`, that the
  Schoenfeld page's Read status and the Lean page's Standing are unchanged,
  and that the Lean card still accepts `riemannHypothesis` under the named
  exception. If any has changed, record the reading used and hold the filing
  for a grader's ruling where the change bears on the premises.
