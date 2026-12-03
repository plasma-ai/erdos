---
name: theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/grade
title: Grade of the whole-claim review of L293
desc: |
  PASS. The report meets the whole contract, its reviewer was independent,
  and the grader's own reading of the proof, the paper and the Lean and
  Mathlib sources finds that the proof establishes the statement exactly as
  stated, given the two Lean theorems at their library standing; the grade
  accepts the verdict refutation-failed and asks for no correction.
created: 2026-11-25T22:08:38Z
updated: 2026-11-25T22:08:38Z
---

# Grade of the whole-claim review of L293

***

## Subject and independence

**Grader.** The grader of this whole-claim review under `docs/verification.md`,
working in a fresh context started for this grade and given only its grading
task. The grader is distinct from the claim's author, from the preparer who
built the assignment, the extraction and the grading task, and from the
reviewer who wrote the report. It wrote none of the subject's corpus pages,
none of the assignment or extraction and none of the report, took no part in
the review, and took no part in the Lean development that the proof cites.
Model: Claude Opus 5.5 (`claude-opus-5-5`). The grader is not blind: it read
the full frozen pages, standing text included, as listed below.

**Date and times of the examination.** 2026-11-25, from 19:55 to 20:20 UTC.
External fetches: the arXiv pages at 19:58 UTC, the Lean and Mathlib files at
20:00 UTC, the two public verification records at 20:02 UTC and the two DOI
pages at 20:03 UTC.

**What was graded.** The report
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/review.md`
and its one support file
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/util/sampled_checks.py`,
together with the assignment they answer,
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/assets/whole_statement/assignment.md`,
and the frozen extraction the reviewer read,
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/assets/whole_statement/extraction/`
(`index.txt` and `01_card.txt` to `05_problem.txt`). These are the repository
paths at which the files are filed, as the filing notes give them.

**The reviewed subject.** The text of these repository-relative paths of the
corpus at its freeze, 2026-11-25T19:22:28Z (the committer time of the freeze
commit, read from its metadata), cut to a reviewer's subject under
`docs/verification.md` "Independence and the assignment", item 3:

- `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index.md`
  (the claim card)
- `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_proof.md`
  (the proof)
- `library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
- `wiki/problems/integer_sequences/E0770/_index.md` (the problem page)

The claim had no evidence folder at the freeze.

**External versions relied on.**

1. Y. Lamzouri, X. Li and K. Soundararajan, "Conditional bounds for the least
   quadratic non-residue and related problems", arXiv:1309.3595 version 1 (13
   September 2013) and version 3 (8 December 2016), read at
   <https://arxiv.org/abs/1309.3595v3>, <https://arxiv.org/html/1309.3595v3>
   and <https://arxiv.org/html/1309.3595v1>. The journal version, Math. Comp.
   84 (2015), no. 295, doi:10.1090/S0025-5718-2015-02925-1, and the corrigendum
   doi:10.1090/mcom/3261 were requested and refused (below); neither was read.
2. The Lean development <https://github.com/leanprover-community/riemann-hypothesis>
   at commit `40e56bab026552e089d7afcfeff08d2defb9c005` (Lean `v4.33.1`,
   Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`) and at commit
   `fcb6eac7534875d32d68030967e2deae6d686151` (Lean `v4.37.0-rc1`, Mathlib
   `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`): `src/Main.lean`,
   `src/Statements.lean`, `lean-toolchain` and `lake-manifest.json` at each
   commit; and Mathlib's `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`,
   `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean` and
   `Mathlib/NumberTheory/DirichletCharacter/Basic.lean` at each revision. No
   other file of either repository was read.
3. The two public verification records that the Lean source card names, read
   on 2026-11-25 only to check the sentences that characterize their rulings:
   the verification page <https://math.mit.edu/~drew/grh/> (it states "Page
   last updated 2026-11-24 05:25 UTC"), called "Sutherland's page" on the
   premise pages, and the joint statement of the Lean FRO and the Mathlib
   Initiative,
   <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
   (dated 2026-11-21).

**The grader's read set.**

- The grading task; the assignment, the six extraction files, the report and
  `review_support/sampled_checks.py`, each in full; the names and file times of
  the files in the review folder.
- At the freeze, read with `git show <the commit of 2026-11-25T19:22:28Z>:<path>`:
  `docs/verification.md` in full; `docs/anatomy.md`, sections "Claims",
  "Evidence", "Tiers", "Library cards", "Problems and claims", and in
  "Erdos-specific" the subsections "Library", "Project claims" and "Claim
  scrutiny"; the six subject pages in full, cut text included.
- Corpus pages beyond the reviewer's subject, at the freeze: the two premise
  source cards,
  `library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/_index.md`
  and
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`,
  in full; `library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2.md`,
  which the first premise page links, in full; from the Lean card's filed
  statement-fidelity record,
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/_index.md`
  in full, `grade.md` in that folder for its grade table and verdict lines and
  its section "The grader's own finding" (shared facts S1 to S9 and findings
  F1 to F5), and
  `evidence/assets/statement_fidelity/extraction/01_riemann_hypothesis.txt` and
  `04_l_function_eq_zero_re.txt`; the lines that mention L293 in
  `wiki/problems/integer_sequences/E0770/claims/2026_08_05_korsky.md` (lines
  96 to 106) and `wiki/problems/integer_sequences/E0770/claims/2026_11_23_gupta.md`
  (lines 90 to 102); line 142 of the generated `wiki/lemmas.md` and
  `wiki/standing.md`, and lines 63 to 66 of `wiki/theory/integer_sequences/_index.md`.
  The rest of the statement-fidelity record was copied to scratch with the
  pages above and not read.
- Listings at the freeze (`git ls-tree -r --name-only`) of the claim's
  folder, of `wiki/problems/integer_sequences/E0770/` and of the two premise
  source folders; and the search for L293 of check 9 below.
- The external sources of the list above.

Nothing about Problem 770 or the bound outside these was read: no note
collection, manuscript, forum post, proof claim or repository about the
problem, and no web search.

**Checks, each repeatable.**

1. *Extraction fidelity.* For each subject page, take its text at the freeze
   with `git show`; replace each line range that `index.txt` lists for that
   file by one line; compare the result line by line with the extraction file,
   allowing in `03_premises.txt` and `04_premise_standing.txt` only the
   `==== Premise page` header lines and one blank line between pages; check
   that each replacing line begins `[Extraction cut:` at the start of a line.
   Result: every kept line is the page's text at the freeze, all 39 markers sit
   where the ranges say (9, 2, 14, 8 and 6 in the five files), every range in
   `index.txt` is right, and each file ends with a newline.
2. *Rule copies.* Compare the blocks of the assignment's sections 4.1 to 4.4
   line for line with `docs/verification.md` at the freeze, lines 423 to 486,
   584 to 677, 875 to 902 and 906 to 937, and its section 4.5's three copied
   paragraphs with lines 555 to 559, 578 to 580 and 962 to 968. Result: all
   exact. The assignment's copy of the `statement:` field (its lines 68 to 74)
   equals the card's field (lines 14 to 20 of the card, indentation removed).
3. *The reviewer's code.* Run
   `python3 -I wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/util/sampled_checks.py 20000` (Python
   3.14.7). Then build two mutants of it: one whose `h_of` returns 2 (the
   pairwise reading) and one that expects $h(86)=7$, and run each with
   `N = 200`. Results in "Contract, part by part".
4. *The paper.* Convert the two HTML pages to text, keeping each formula as its
   LaTeX `alttext`; `diff` the two versions; read §1.1, §2 through Lemma 2.4
   and its proof, §3 (Lemma 3.1, §3.1 and §3.2) and the v3 acknowledgments; read
   the abstract page's comments field and submission history.
5. *The Lean and Mathlib sources.* Fetch the fourteen raw files of external
   source 2 at
   `https://raw.githubusercontent.com/<repository>/<commit>/<path>`, 4 seconds
   apart; read the declarations and definitions the subject and the report
   quote, and their line numbers; `diff` `RiemannZeta.lean` between the two
   revisions.
6. *Verification records.* Fetch the two records of external source 3 and
   compare them with the Standing sections of the second and third premise
   pages and with the Lean card's Standing section.
7. *Journal pages.* Request `https://doi.org/10.1090/S0025-5718-2015-02925-1`
   and `https://doi.org/10.1090/mcom/3261`. Both resolve to the American
   Mathematical Society's pages for Math. Comp. volume 84, issue 295 (2015),
   and volume 86, issue 307 (2017), and both refused the request (HTTP 403).
8. *The Lean pages against the fidelity record.* Compare the Statement sections
   of the two Lean premise pages at the freeze with the files `01_*` and `04_*`
   of the fidelity record's extraction. Result: identical.
9. *Tier text.* At the freeze, `git grep -n -w L293` and
   `git grep -l collective_gcd_threshold_polylog_bound`, then read each hit for
   a tier. Results in "Filing notes".

## The assignment

**Item 1, refutation charge.** Met. Section 1 charges the reviewer to refute,
lists each assertion of the statement, each consequence sentence on its own
(the $\epsilon$ consequence and the Problem 770 sentence against the
Formulation), each premise's interface and every other assertion of the kept
text, and says that agreement is not the goal.

**Item 2, statement, convention and consumed rows.** Met. The `statement:`
field is copied verbatim (check 2), the convention adds nothing to the page's
own, and the consumed-row list, none, is derived from the frozen bytes. The
grader read the full card and proof: `depends_on` is `[]`, the proof's only
native link is to L293 itself, and the cut text (Significance, outline, How to
verify, Current standing) names no other native claim. No consumed row is
missing.

**Item 3, exact subject.** Met. The assignment names the six paths and the
freeze time; the reviewer received the commit separately, which satisfies
"a private commission also names the pinned revision" while the filed text
names only the time. The extraction is exact (check 1). The cut keeps the
card's `statement:` field and Statement section, the whole proof, the premise
pages' statements with their Source paragraphs, proof pointers and dependency
sections, the premises' standing rows, and the problem page's Statement,
Statement (modified), Notes and Formulation. It removes the card's status,
tier, Significance, Proof outline, How to verify and Current standing, the
premise pages' Bears-on sections (the second page's gives L293's tier), and the
problem
page's Status, Source, Formalization and everything from Current assessment
on. The card's title and description, `id` and `depends_on`, and the proof
page's title and description, are kept: the title and description are claim
surfaces that the assignment asks the reviewer to check, `id` and `depends_on`
are identification and the dependency declaration item 2 needs, and none
carries standing. Within the cut.

One kept clause is standing text: the last sentence of the problem page's
Formulation ends "the first two questions are open under either reading, so
the standing does not depend on the choice" (problem page lines 98 to 99;
`05_problem.txt` lines 84 to 85). It sits inside the Formulation's reason for
rejecting the "for some $\epsilon$" reading, and a whole-line cut would have
removed formulation text with it. It concerns the problem's first two
questions, says nothing about L293, its proof, any review or the third
question under the adopted reading, and the report makes no use of it. Ruling:
a minor over-inclusion, immaterial, not a defect that affects the review.

**Item 4, checklist and contract.** Met. Sections 4.1 to 4.4 copy the shared
report contract, the shared audit checklist, the Erdos whole-claim report and
the Erdos audit checklist without change, and 4.5 copies the three
verdict-word paragraphs exactly (check 2). The lead-in's instruction that a
report missing the Checklist part or any of the 29 rows is void restates the
rule, adds no substitute, and is right.

**Item 5, durable home.** Met. Section 5 names
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/`
with its subfolder `whole_statement/`, requires the reasoning, any code and
the external locators to be kept, and keeps temporary work in scratch.

**Item 6, dependency standing.** Met. No native claim is consumed, and section
6 says what the Premises part must record for the external premises.

**Item 7, reproduction leg and second cycle.** Met. One claim, a
noncomputational proof, a first cycle.

**Exclusions.** Met. The assignment carries no private plan, motivating
narrative, explanation of why the claim should be true, sibling verdict or
unrelated approach information, and no account of an earlier check: it does
not mention the Lean card's statement-fidelity review, the library's acceptance
of the Lean theorems, the outside claims on Problem 770 or any tier. Its
external-version list identifies sources and says nothing about their
standing.

**Preparation facts.**

1. *The preparer's reading.* Accepted. Reading the fidelity record's file paths
   and locator table to name versions put no verification content into the
   assignment, and the model record the preparer read is another claim's and
   left no trace in it.
2. *External sources added.* Accepted and right. The proof consumes the two
   Lean theorems and Mathlib's definitions, so the review needs those files.
   The commits, revisions, Lean versions and Mathlib paths match the Lean card
   and the fidelity record at the freeze, and the toolchain and manifest files
   confirm the pins (check 5). The arXiv dates and the absence of a journal
   reference match the abstract page (check 4), and the DOI resolves as stated
   (check 7).
3. *Read status of the Lean pages.* Within the cut. Under `docs/anatomy.md`
   "Library cards" and the Erdos "Library" subsection, a result page's read
   status is that result's recorded reading depth, a standing row of the
   premise; item 3 sends the premises' standing rows, and the first premise
   page's Read status is kept on the same footing.
4. *Working instructions.* Not excluded material. They are tool and shell rules
   with no mathematical content.
5. *Rule-page commands.* Right as given; at filing the checkout path becomes
   `.` and the placeholder stays.

**Assignment defects recorded by the report.** None recorded. The grader finds
none that affects the review; the Formulation clause above is an observation,
not a defect.

## Contract, part by part

**Subject and independence (report section 1).** Present and complete. It
gives the reviewer's role, independence facts and model; the six paths and the
freeze time, read through the named extraction; the claim scope and
convention; the external versions; the allowed and the actual reading, file by
file with line ranges; the code's location, what it checks, its rerun command,
its output and a failing input for each check; the exposures; the UTC date; and
assignment defects (none). It records that the reviewer could not compare the
extraction with the repository, which the grader did (check 1). It names no
corpus commit and no per-file hash.

**Restatement (section 2).** Present. It keeps every quantifier: the lower
bound for every $n\ge2$ with existence of $h(n)$; for every real $A>4$ an
$n_0(A)$ depending only on $A$; the consequence with $n_1(\epsilon)$; and the
Problem 770 sentence against the Formulation's third question, quoted.

**Checklist (section 3).** Present, 29 rows, each with an explicit verdict and
a reason (table below).

**Weakest steps (section 4).** Present: W1, the external input (4.1), with the
paper's §3.2 checked line by line; W2, the discharge of the paper's GRH and RH
by the Lean theorems, with Mathlib's objects identified with the classical
ones; W3, the count and where $A>4$ enters. Each is rederived and its
composition with the rest of the proof stated.

**Strongest attack (section 5).** Present. The attack is the exact calibration
of $A>4$ against the constant $1$ in $\ell\le(\log q)^2$, pressed at six
points: the constant and form of part (2), a hidden "$q$ large", a hidden input
or an unreached character, losses in the count, the consequences, and the
finite clause. Each failure is explained.

**Premises (section 6).** Present: no native claim consumed; for each external
premise the source and version, the statement and locator, the hypotheses and
their discharge, the specialization and range, and the reading depth (proof
partially verified for the paper's theorem, claims checked for the two Lean
theorems) with its scope; the premises' standing quoted from
`04_premise_standing.txt`; the explicit assumptions, each classical fact and
numerical constant listed.

**Verdict and limitations (section 7).** Present. Verdict
**refutation-failed**, written in full, four minor findings and five
limitations. The grading is left to the grader.

**The code.** `review_support/sampled_checks.py` computes $h(n)$ and $P(n)$
from their definitions in exact integer arithmetic. Rerun as the report says,
with $N=20000$: check 1 pass, check 2 pass, $h(n)=P(n)$ for 9784 of 19999
values, largest $h(n)/(\log n)^2$ over $n\ge3$ with $h(n)>P(n)$ equal to
$2.4856$ at $n=3$, no $n\le20000$ above $\max\{P(n),\lfloor(4+10^{-6})(\log
n)^2\rfloor\}$, exit 0, 16.6 seconds. Every line matches the report. Failing
inputs: the pairwise mutant exits 1 with check 1 failing at each of the 100
even $n\le200$ and check 2 failing; the mutant expecting $h(86)=7$ exits 1
with check 2 alone failing. So each exit-status check names an input on which
it fails, as the report says. The exceedance count is information only, as the
report says, and gates nothing; no verdict rides on it.

**The 29 checklist rows.**

| Row | Item | Report | Grader |
| --- | --- | --- | --- |
| E1 | Quantifiers and scope | Pass | Pass. Lower bound for every $n\ge2$, upper bound eventual in $n$ for each $A$, $n_0$ and $n_1$ depend only on $A$ and $\epsilon$. |
| E2 | Circularity | Pass | Pass. |
| E3 | Model and convention changes | Pass | Pass. $G=\mathbf F_q^\times$ for prime $q$; the Lean-to-$\xi$ transfer is proved. |
| E4 | Finite and statistical overreach | Pass | Pass. |
| E5 | Uniformity | Pass | Pass. Constant $1$ uniform in $q\ge3000$ and in $H$; §3.2 needs only $X\ge64$. |
| E6 | Extremal conclusions | Pass | Pass. $h(n)$ and $P(n)$ exist; no sharpness of $A>4$ is claimed. |
| E7 | Consequences and composition | Pass | Pass. |
| E8 | Computation | Not applicable to the subject | Not applicable to the subject; the reviewer's own code checked above. |
| E9 | Reproduction | Not applicable to the subject | Not applicable to the subject; the report's own rerun line reproduced. |
| E10 | Source and verdict fidelity | Pass, with nits | Pass, with nits; the "refereed" sentence checked true (own finding); the report's "identical" for §1.1, in other parts, is loose (disagreement 1). |
| F1 | "almost all" upgraded to "all" | Not applicable | Not applicable. |
| F2 | Induction presupposing termination | Not applicable | Not applicable. |
| F3 | Probabilistic or averaging heuristics | Pass | Pass. |
| F4 | Circular use of an equivalent statement | Pass | Pass. |
| F5 | Exceptional sets dropped | Not applicable | Not applicable. |
| F6 | Finite verification as more than base cases | Not applicable | Not applicable. |
| F7 | Relaxed system for actual objects | Pass | Pass. |
| N1 | Model-class transport | Not applicable | Not applicable. |
| N2 | Uniformity from finitely many instances | Pass | Pass. |
| N3 | Extremal claims in the claim's own units | Not applicable | Not applicable. |
| N4 | Consequence sentences are claim surfaces | Pass | Pass. Grader also checked the proof's own consequence sentences. |
| N5 | Carry hypotheses actually used | Pass | Pass. |
| N6 | A composition inherits its unproved premises | Pass, with stated boundary | Pass, with the same boundary: the Lean theorems at their library standing. |
| N7 | Reproducibility notes are claims | Pass | Pass. |
| N8 | Verifier quotations are claims | Not applicable to this reviewer | Grader's check: pass. Every characterization checked holds (own finding). |
| N9 | Verdict words spelled in full | Pass | Pass. |
| N10 | Certified-bracket functions fail loudly | Not applicable to the subject | Not applicable to the subject; the reviewer's floor routine raises when uncertified. |
| N11 | A harness leg with no failing input | Not applicable to the subject | Not applicable to the subject; the reviewer's legs fail on named inputs (mutants). |
| N12 | A gate that reads caches | Not applicable to the subject | Not applicable to the subject. |

Every part of the contract is present, and every row has a verdict with a
reason.

## Independence and exposure ruling

**The reviewer.** The report records a fresh context started for the review,
given only the assignment, with no part in the claim, its proof, the premise
pages or the problem page, and the model Claude Opus 5.5. Nothing in the
record contradicts this.

**File times** (modification times, UTC, 2026-11-25): extraction files
`01_card.txt` 19:32:58, `02_proof.txt` 19:33:02, `03_premises.txt` 19:33:23,
`04_premise_standing.txt` 19:33:33, `05_problem.txt` 19:33:39, `index.txt`
19:34:37; the grading task 19:39:07; `assignment.md` 19:39:20;
`review_support/sampled_checks.py` 19:48:58; `review.md` 19:54:56. All follow
the freeze at 19:22:28. No extraction file changed after the assignment was
written, so the extraction the grader checked is the one the reviewer read. The
review folder holds nothing else.

**Exposures disclosed.** (1) A listing of the review folder showed the name of
the grading task, which the reviewer did not open. (2) While locating the two
allowed sections of `docs/anatomy.md`, the reviewer saw that command's front
matter, opening paragraphs and headings, which are part of the allowed output.
The report also records that the reviewer's general working rules had no
content about the subject.

**Ruling.** By the content test, nothing in the report could only have come
from excluded material, and neither the direction of the attacks nor the
strength of the refutation charge followed any. The file name carries no
content; the grading task holds no mathematics and no verdict, and the report
uses none of its preparation facts. The strongest attack (calibration against
Bach's constants $2$ and $3$ from the paper's §1.1) is drawn from the allowed
arXiv text, not from the card's cut Significance, which makes a different
remark about Bach's asymptotic bound. Both exposures are immaterial and the
reviewer's independence is upheld.

**The grader's own exposure.** The grader read the full frozen subject pages,
including the card's Significance (its account of the outside claims and of
whom the argument is credited to), its Current standing (tier 0), the problem
page's Status and Current assessment, the premise pages' Bears-on sections,
the Lean card, part of its fidelity record, the lines of two claim pages that
mention L293, and the grading task's description of the preparation. None of
it enters the grader's finding below, which is derived from the proof, the
paper and the Lean and Mathlib sources. The grader read no note, manuscript,
forum post or repository about the problem or the bound.

## The grader's own finding

**Finding: the proof establishes the statement exactly as stated**, given the
two Lean theorems at the standing the library gives them.

**The elementary sections.** §1: for $2\le k\le M'<p=P(n)$, Fermat and
$p-1\mid n$ give $k^n\equiv1\pmod p$, so $D(M')\ge p$ and $h(n)\ge P(n)$, with
$P(n)=2$ trivial. §2: $q\le M'$ would put $q^n-1$ in the list, so $q\mid1$.
§3: $H=\ker(x\mapsto x^n)$ has order $\gcd(n,q-1)\le n$ and contains the
residues of $1,\ldots,M'$ and of their products; with $M'=n+1$ this gives
$D(n+1)=1$, so $h(n)$ exists and $h(n)\le n+1$. §6: with
$M^*=\max\{P(n),M\}$, a prime $q\mid D(M^*)$ divides $D(M)$ by (0.1), so
$q\le P(n)\le M^*$ by (5.3), against $q>M^*$. §7: with $A=5$ and
$n^\epsilon>5(\log n)^2$ eventually, $P(n)>n^\epsilon$ makes the maximum
$P(n)$, so $h(n)=P(n)$. Each step holds as written.

**Weakest step 1: the external input (4.1).** At v3 §1.1, Theorem 1.1 reads
"Assume GRH. Let $q\geq3000$ be an integer, and let $H$ be a proper subgroup of
$G=({\mathbb Z}/q{\mathbb Z})^{*}$", and part (2) reads "Suppose $q$ is not
divisible by any prime below $(\log q)^{2}$. Then there is a prime
$\ell\leq(\log q)^{2}$ with $\ell$ not lying in the subgroup $H$." The proof
quotes both exactly, and v1 has the same text. The logarithm is natural (the
paper's constants $\log2\pi$, $\psi_0(1)=-\gamma$). The hypotheses are
discharged for a prime $q\mid D(M')$ with $M'\ge3000$: $q>M'\ge3000$; $H$
proper by supposition; $q$'s only prime factor is $q>(\log q)^2$. The
conclusion $\ell>M'$ follows because primes $\le M'$ lie in $H$ and
$\ell<q$, and the range of use is $q>M\ge3000$, inside the theorem's. The
grader checked the proof of part (2) in §3.2 line by line given Lemmas 2.1 to
2.4, with $X=(\log q)^2\ge(\log3000)^2>64$:

- (3.4): $\chi(n)=1$ on every prime power $n\le X$ (primes $\le X$ lie in $H$
  and none divides $q$), so Lemma 2.1 gives
  $\operatorname{Re}S(X,\chi)\ge X-2|B|(\sqrt X+1)-\log(2\pi)\log X-1$, the
  series term being nonnegative, where $B=\frac12\log4\pi-1-\frac\gamma2
  =-0.02309\ldots$ (the paper's (2.2)).
- $S(X,\chi)=S(X,\tilde\chi)$ because $q$ has no prime factor below $X$; for
  prime $q$, $\tilde\chi=\chi$ has modulus $q\ge3$, as Lemmas 2.2 and 2.3
  require.
- Lemma 2.4 gives $\sum_{n\le X}\frac{\Lambda(n)}n(1-\frac nX)\ge\log X-\frac85$,
  since $1+\gamma+2|B|/8<1.584$. Lemma 2.3 then gives
  $|\operatorname{Re}B(\tilde\chi)|\le(1-X^{-1/2})^{-2}(\frac12\log\frac{\tilde
  q}\pi-\log X+\frac85+E_{\mathfrak a}(X))$, using
  $1+\frac{2\theta}{\sqrt X}+\frac1X\ge(1-X^{-1/2})^2$.
- $(1-u)^{-2}\le1+\frac52u$ for $0<u\le\frac18$, since
  $(1+\frac52u)(1-u)^2-1=u(\frac12-4u+\frac52u^2)>0$ there.
  $E_0(64)=-0.897$ and $E_1(64)=-0.273$, and both decrease in $X$, so both
  stay below the threshold $\frac76-\frac85+\frac12\log\pi=0.1390$ for
  $X\ge64$.
- The step to $\frac{\log q}2-\frac{\log X}2-\frac47$ uses
  $\frac{5\log q}{4\sqrt X}\le\frac54$; the remaining difference equals
  $-0.0265$ at $X=64$, and its derivative is $X^{-1}$ times
  $\frac{5\log X-15.83}{4\sqrt X}-\frac12$, which is negative because the
  first term is at most $0.19$.
- With Lemma 2.2 and $\tilde E_{\mathfrak a}(X)<0$, expanding and using
  $\log q\le\sqrt X$ gives (3.5),
  $\operatorname{Re}S(X,\chi)\le\sqrt X\log q-\frac{\sqrt X}7-2\log X-\frac87$.
  Since $\sqrt X\log q\le X$, (3.4) minus (3.5) is at least
  $\sqrt X(\frac17-2|B|)+(2-\log2\pi)\log X+\frac17-2|B|>0$, the
  contradiction.

The grader also rederived Lemmas 2.1 and 2.4 by residues: at $s=1$ the
residues $x$ and $\log x-1-\gamma$, at $s=0$ the terms in $\log2\pi$ and
$(\zeta'/\zeta)'(0)=1-\pi^2/24-\sum_\rho\rho^{-2}$, at the trivial zeros
$-x^{-2k}/(4k^2)$ and $-x^{-2k-1}/(2k(2k+1))$, and under RH
$\sum_\rho|\rho|^{-2}=2|B|$, since $|\rho-1|=|\rho|$ on the critical line.
Both statements are right. Lemmas 2.2 and 2.3 were read for structure: the
same contour shift over the zeros of $\xi(s,\chi)$, with GRH entering through
$\sum_{\rho_\chi}|\rho_\chi|^{-2}=2|\operatorname{Re}B(\chi)|$. Their
Gamma-factor terms $\tilde E_{\mathfrak a}$ and $E_{\mathfrak a}$ were taken as
stated, apart from the numerical bounds above. Lemma 3.1 is not used in §3.2.
The v3 acknowledgments place the corrected error in Lemma 6.1, which only §6
(Theorems 1.2 and 1.3) uses; in v1 and v3, Theorem 1.1, the statements of
Lemmas 2.1 to 2.4 and the argument of §3 agree in content.

**Weakest step 2: the discharge of GRH and RH.** The paper's GRH (v3 §2) is
that the zeros of $\xi(s,\chi)=(q/\pi)^{s/2}\Gamma(\frac{s+\mathfrak
a}2)L(s,\chi)$, $\chi$ primitive, "are precisely the non-trivial zeros of
$L(s,\chi)$" and have the form $\frac12+i\gamma_\chi$. `LFunction_eq_zero_re`
has type `DirichletLZerosOnLine` (`src/Statements.lean` lines 10 to 12 at the
archive commit, 14 to 16 at the cleanup commit, identical): for every
$N$ with `NeZero N`, every `χ : DirichletCharacter ℂ N` and every $s$ with
$0<\operatorname{Re}s<1$ and `DirichletCharacter.LFunction χ s = 0`,
$\operatorname{Re}s=1/2$. For $\chi$ primitive modulo prime $q$: Mathlib's
`LFunction χ` equals the series for $\operatorname{Re}s>1$
(`LFunction_eq_LSeries`) and is entire for $\chi\ne1$
(`differentiable_LFunction`), so it is the classical $L(s,\chi)$ on all of
$\mathbb C$; in $\operatorname{Re}s>0$ the factor
$(q/\pi)^{s/2}\Gamma(\frac{s+\mathfrak a}2)$ is finite and nonzero;
$L(s,\chi)\ne0$ for $\operatorname{Re}s\ge1$; the functional equation carries
this to $\operatorname{Re}s\le0$. So every zero of $\xi(s,\chi)$ lies in the
open strip and has real part $\frac12$. For RH, `riemannHypothesis` has
Mathlib's type `RiemannHypothesis` (`RiemannZeta.lean` lines 185 to 186 at both
revisions), and Mathlib's `riemannZeta` is the classical $\zeta$ on
$\mathbb C\setminus\{1\}$ (lines 121, 139 and 207), so every non-trivial zero
has real part $\frac12$. The paper uses no other $L$-function in §3.2. Both
Lean declarations stand in `src/Main.lean` as the premise pages quote them
(archive lines 4 and 10, cleanup lines 46 and 51), in files that open no
namespace. The transfer is right. What it rests on is the library's acceptance
of the two theorems, discussed under "Characterizations" below.

**Weakest step 3: the count.** With $M=\lfloor A(\log n)^2\rfloor$ and
$r=\lfloor\sqrt M/\log M\rfloor$: (C1) holds exactly for
$n\ge\exp\sqrt{3000/A}$; (C2) from the prime number theorem once
$M\ge X_0$; (C3) from $\sqrt t>\log t$, $\sqrt M\ge2$ and (C2). For (C4),
$r>\sqrt M/\log M-1$ and $\log(\sqrt M/2)>0$ give
$r\log\frac{\sqrt M}2>\frac{\sqrt M}2-\frac{(\log2)\sqrt M}{\log M}-\frac{\log
M}2+\log2>\frac{\sqrt M}2g(M)$, with $g(t)>1-0.175-0.15$ for $t\ge3000$ (the
hand bounds $e^8<2996.1$, $2^{10}<2.7^7$ and $e^4>54.5$ all hold). With
$\sqrt M>\log n\sqrt{A-(\log n)^{-2}}$ the left side exceeds $\Phi(n)\log n$,
$\Phi(n)\to\sqrt A/2>1$. Each condition holds from some point on, so
$n_0(A)$ exists and depends on $A$ alone. Under $H\ne\mathbf F_q^\times$,
(4.1) gives $q>e^{\sqrt M}\ge M^r$, so the $\binom{\pi(M)}r\ge(\sqrt M/2)^r>n$
products of $r$ distinct primes $\le M$ are distinct nonzero residues in $H$,
against $|H|\le n$. So $q-1\mid n$ and $q\le P(n)$. The constant $1$ of part
(2) is exactly what lets $r$ reach $\sqrt M/\log M$, and $A>4$ is exactly
$\sqrt A/2>1$.

**Consequence sentences.** The $\epsilon$ consequence follows from (6.1) with
$A=5$. The Problem 770 sentence is right: the Formulation's $h$ (least
$M\ge2$, collective gcd, $n\ge2$) and $P$ are the claim's, its third question
("For every fixed $\epsilon>0$, is it true for all sufficiently large $n$ that
$P(n)>n^\epsilon$ implies $h(n)=P(n)$?") is the consequence word for word in
its quantifiers, and the Statement (modified) agrees, since the greatest prime
$p$ with $p-1\mid n$ and $p>n^\epsilon$, when one exists, is $P(n)$. The proof's
own consequence sentences hold: $D(n+1)=1$ and $h(n)\le n+1$ (§3); "(4.1) holds
without hypothesis" (§4), given the library's acceptance; "It is not computed"
and "No computation is involved" (§§5, 7); and "'For all large $n$' enters
only in the four conditions of Section 5 ... and in the choice of
$N_\epsilon$" (§7), the prime number theorem's $X_0$ entering through (C2).
The description's closing clause reads with its opening "all large $n$"; the
title is a name, not a bound on $h(n)$ alone (rulings below).

**Each premise at its source.**

- *Theorem 1.1(2) of Lamzouri, Li and Soundararajan* (arXiv v1 and v3, §1.1;
  convention §2; proof §3.2). Statement and hypotheses as above; discharged
  for prime $q>M'\ge3000$ and $H=\ker(x\mapsto x^n)$; used only in (4.1) with
  $M'=M$. Grader's reading depth: **proof partially verified**. The statement
  and the §2 convention were read clause by clause at both versions. The
  deduction of part (2) in §3.2 from Lemmas 2.1 to 2.4 was checked line by
  line with every numerical constant. Lemmas 2.1 and 2.4 were rederived by
  residues. Lemmas 2.2 and 2.3 were read for structure, their stated constants
  taken as given. The journal version and the corrigendum were not read.
- *`LFunction_eq_zero_re`* (`src/Main.lean`, archive line 10, cleanup lines 51
  to 52; type `DirichletLZerosOnLine`). It discharges the paper's GRH for the
  one primitive character modulo $q$ that §3.2 uses, through the transfer
  above. Grader's reading depth: **claims checked**. The statement was read
  against `src/Statements.lean` and Mathlib's `DirichletCharacter`
  (`DirichletCharacter/Basic.lean` line 40 / 39) and `LFunction`
  (`DirichletContinuation.lean` line 61 / 60) at both commits and revisions.
  The proof was not read, and nothing was built.
- *`riemannHypothesis`* (`src/Main.lean`, archive line 4, cleanup lines 46 to
  47; type Mathlib's `RiemannHypothesis`). It discharges RH in Lemmas 2.1 and
  2.4. Grader's reading depth: **claims checked**, as for the previous
  premise.

**Characterizations of a verifier's ruling or a premise's standing.** Each was
checked against the record it cites.

- Proof §4, "The paper is a refereed journal article": true. The DOI resolves
  to Mathematics of Computation, volume 84, issue 295 (2015), a refereed
  journal of the American Mathematical Society, as the first premise page and
  its source card give it (check 7; the publisher's page itself refused).
- Proof §4, that the result page records the theorem as read clause by clause
  at arXiv v1 and v3, the proof of part (2) as read for which $L$-functions it
  uses and not line by line, the journal version not compared and the
  corrigendum not read: true of the first premise page's Read status and of
  the source card, which names the corrigendum (Math. Comp. 86 (2017),
  doi:10.1090/mcom/3261, resolving to volume 86, issue 307).
- Proof §4, "The acknowledgments of v3 say that an error in Lemma 6.1 of the
  earlier version affects Theorems 1.2 and 1.3, which v3 corrects, and v3
  states Theorem 1.1 as v1 does": true. The v3 acknowledgments (headed
  "Aknowledgements") read "an error in Lemma 6.1 of the previous version of
  the paper, which affects the asymptotic bounds in Theorems 1.2 and 1.3
  there. These results are corrected in this updated version." The abstract
  page's comments field says the same.
- Proof §4, "The library accepts these two theorems on the public verification
  records named on their source card, and no other declaration of that
  development is used": true. The Lean card's Standing section accepts exactly
  five theorems, these two among them, under the named exception of
  `docs/anatomy.md` "Tiers", which names this development, and the proof uses
  no other declaration.
- First premise page, "Both hypotheses are theorems ..., so the theorem holds
  unconditionally", and its Read status, "Nothing here is independently
  reviewed": true. The first rests on the library acceptance just described,
  and no review record exists for the paper's card.
- Second premise page, Standing: "For this theorem the record is the kernel
  checks, the axiom report and the independent rebuild on Sutherland's page;
  the joint certification of the Lean FRO and the Mathlib Initiative does not
  discuss it." True. The verification page reports, for all five theorems, the
  axiom audit (`propext`, `Classical.choice`, `Quot.sound` only), the kernel
  checks of the full export (Lean's default and paranoid kernels, nanoda,
  con-leche, con-ron, lean4lean) and a sandboxed rebuild whose export is byte
  for byte the published one; it also reports con-leche and con-ron `--compare`
  matching all five statements to the challenge. The joint statement
  certifies only "that both the statement and the proof of the Riemann
  Hypothesis are correct" and does not mention the Dirichlet theorems.
- Third premise page, Standing: "The joint statement of the Lean FRO and the
  Mathlib Initiative certifies this theorem's statement and proof." True, in
  the words just quoted.
- Second and third premise pages, Read status (claims checked; proof not read;
  nothing built): consistent with the Lean card's Read status.
- Lean card, Standing, on the verification page and the joint statement: true
  as checked above, including the Comparator run whose build step was a stub
  and the end-to-end `lake comparator` run whose default-kernel stage was
  still running. On the statement-fidelity review: "Its verdict is
  refutation-failed for each, and a distinct fresh-context grader passed it;
  reviewer and grader are each a fresh-context instance of Claude Opus 5.5",
  with two wording weaknesses needing no correction and one overstated Scope
  sentence. True of the filed grade and its index page. The fidelity grade
  found both readings that L293 consumes, F1 and F4, faithful at both commits,
  and the two pages' Statement sections at the freeze are those it reviewed
  (check 8).
- Card, Current standing (cut text): "Tier 0: the proof is author-recorded
  ..., without independent review or a Lean proof", the premise "recorded on
  its library page as claims checked", and the Lean theorems accepted "on
  public verification records under the named exception of `docs/anatomy.md`
  'Tiers'". True at the freeze. The tier sentence must be rewritten at filing.
- Card, Significance (cut text): "from refereed inputs". Accurate for Theorem
  1.1 of the paper, the one refereed input. The Lean theorems are not refereed;
  they are accepted on public verification records. The card's reconciled
  text must keep that distinction (Accepted judgment). Its account of the
  paper's §1.1 (Ankeny, Ann. of Math. 55 (1952); Bach, Math. Comp. 55 (1990),
  with $(1+o(1))(\log q)^2$ for primes not dividing $q$) matches §1.1 and
  references [1] and [2].
- Problem page (cut Status and Current assessment), Lean card and second
  premise page (Bears-on rows), and two claim pages: "L293, at tier 0". True
  at the freeze; to be reconciled (Filing notes).

The record behind `LFunction_eq_zero_re` is narrower than the one behind
`riemannHypothesis`: the verification page alone, without the joint
certification. That is what the named exception of
`docs/anatomy.md` "Tiers" admits, a published verification record stated on
the source card with what it covers. The card states it. It does not affect
this grade, which reads the premises at their library standing, and the
accepted judgment names it.

## Rulings on the report's findings and limits

- **Minor finding 1, the title.** Confirmed as a nit. Read as a bound on
  $h(n)$ alone the title is false ($h(p-1)=p$ for every prime $p$). It is a
  name, and the description and statement give the bound
  $\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ exactly. No correction.
- **Minor finding 2, the description.** Confirmed as a nit. Its last clause
  takes "all large $n$" from the sentence's opening, and it uses $h(n)$ for
  the least $M$ it has just described. No correction.
- **Minor finding 3, proof §5.** Confirmed. For $n=2$ and
  $4<A<2/(\log2)^2=4.16\ldots$, $M=1$, and $\log M$ and $r$ are undefined. The
  conventions define $r$ only for $M\ge2$, and such $n$ fail (C1), so the
  definition of $n_0(A)$ and the proof are unaffected. No correction.
- **Minor finding 4, proof §4 source remarks.** "Earlier version" fairly
  renders "previous version of the paper". The "refereed journal article"
  sentence, which the reviewer could not check, the grader checked and found
  true. The corrigendum remains unread by both. No correction.
- **Limitation 1, the Lean theorems not built or replayed.** Upheld. This is
  the boundary of the named exception, and the accepted judgment states it.
- **Limitation 2, Lemmas 2.1 to 2.4 taken as stated.** Narrowed. The grader
  rederived Lemmas 2.1 and 2.4 by residues under RH. Lemmas 2.2 and 2.3 remain
  taken as stated, with their structure read.
- **Limitation 3, the journal version and the corrigendum.** Upheld. The
  grader's requests were refused. The reviewer's risk assessment stands: the
  error the authors acknowledged is in Lemma 6.1, used only in §6, and
  Theorem 1.1, the statements of Lemmas 2.1 to 2.4 and §3 agree in content at
  v1 (2013) and v3 (2016).
- **Limitation 4, the extraction not compared with the repository.** Closed.
  The grader's check 1 found it exact.
- **Limitation 5, the sampled computation.** Upheld. It is information only
  and bears on nothing asymptotic.
- **The E10 nit, that "previous version" is v2.** Right by arXiv's numbering
  (v2, 28 September 2016) and immaterial.
- **The remark that the GRH theorem rests on a narrower record.** Ruled above.
  It does not affect the grade, and the accepted judgment names it.
- **Exposures (1) and (2).** Immaterial (independence ruling).
- **Assignment defects.** None recorded, and none found that affects the
  review.

## Disagreements with the report

1. Strongest attack, item 3, says "§§1.1, 2 and 3 are identical in v1 and v3",
   and Limitations say "Theorem 1.1, §2 and §3 are identical". They are not
   byte-identical. In §1.1, v1 recalls Bach's bounds as "at most
   $2(\log q)^2$" and "at most $3(\log q)^2$", where v3 has "less than". §§2
   and 3 differ in capitalization and in writing $\operatorname{Re}B(\chi)$ as
   $\operatorname{Re}(B(\chi))$. Theorem 1.1, the statements of Lemmas 2.1 to
   2.4 and the argument of §3 agree in content, as the report's E10 row says
   correctly. No effect on the verdict.
2. Premises, external premise 2, gives the cleanup-revision ranges of
   `LFunction_eq_LSeries` and `differentiable_LFunction` as lines 74 to 75 and
   97 to 98. These are the statements' lines; the declarations run 74 to 76
   and 97 to 99. Premise 3 says `RiemannZeta.lean` differs between the
   revisions "only in imports and proof-tactic names"; one proof,
   `riemannZeta_residue_one`, is also restyled from `by exact` to a term.
   Both are precision points with no effect.

There is no disagreement on the mathematics, the checklist verdicts, the
premises' interfaces or reading depths, or the verdict.

## Grade

**PASS** for the claim L293.

The report's verdict: **refutation-failed**.

## Accepted judgment

**What is accepted.** The statement of L293 is proved exactly as stated by its
proof page. This covers the card's `statement:` field and its Statement
section, including the consequence for every fixed $\epsilon>0$ and the closing
sentence on Problem 770, as they stood at the freeze, 2026-11-25T19:22:28Z. It
covers both bounds: $P(n)\le h(n)$ for every integer $n\ge2$, and for every
real $A>4$ an $n_0(A)$ with $h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$
for every $n\ge n_0(A)$, natural logarithms. It covers the consequence: for
every fixed $\epsilon>0$ an $n_1(\epsilon)$ such that $P(n)>n^\epsilon$ gives
$h(n)=P(n)$ for every $n\ge n_1(\epsilon)$. And it accepts that this answers
yes to the third question of Problem 770 as the problem page's Formulation
states it. The statement is unconditional. This PASS on a whole-claim review
under a refutation charge, with the verdict **refutation-failed**, is the
acceptance for tier 1.

**The premises, and the depth at which each is accepted.**

- Theorem 1.1, part (2), of Lamzouri, Li and Soundararajan (arXiv:1309.3595
  v1 and v3, §1.1; Math. Comp. 84 (2015)), at **proof partially verified**.
  The statement and the §2 convention were read clause by clause. The
  deduction of part (2) in §3.2 from Lemmas 2.1 to 2.4 was verified line by
  line by the reviewer and the grader. Lemmas 2.1 and 2.4 were rederived by
  the grader. Lemmas 2.2 and 2.3 are taken as stated. The journal version and
  the corrigendum were not read.
- `LFunction_eq_zero_re` and `riemannHypothesis`, at **claims checked**. Their
  statements were read against the Lean and Mathlib sources at both commits
  and revisions, by the reviewer and the grader. They are accepted as the
  library accepts them, under the named exception of `docs/anatomy.md`
  "Tiers": on the public verification records the Lean card names, with no
  rebuild or kernel replay in this repository, and with the statements graded
  faithful by the card's filed statement-fidelity record.
  `riemannHypothesis` rests on the joint statement of the Lean FRO and the
  Mathlib Initiative and on the verification page. `LFunction_eq_zero_re`
  rests on the verification page alone.

The acceptance is read at its filing. If the library later withdraws its
acceptance of either Lean theorem, or either is refuted, the card discloses the
premise's live standing and its verification is reassessed under
`docs/verification.md` "Grading and claim standing".

**What it does not cover.** It does not cover the proofs of the two Lean
theorems, of the Riemann hypothesis or of GRH. It does not cover the proofs of
Lemmas 2.2 and 2.3 beyond their structure, the journal version or the
corrigendum. It does not cover the card's Significance, Proof outline, How to
verify and Current standing, which were outside the reviewed subject. It
covers no value of $n_0(A)$ or $n_1(\epsilon)$, no sharpness of $A>4$, and
neither the first nor the second question of Problem 770; the problem stays
open. It is not a review of the note results/0770, of Korsky's manuscript or
proof-claim post, of Zeng's claim, or of any claim page, and it does not by
itself change any claim page's status or evidence.

**Corrections.** None. The grade specifies no change to any reviewed byte. The
`statement:` field is untouched, and the grade stays in force without
condition under `docs/verification.md` "Grading and claim standing". The
four minor findings need no correction. The title, description and proof keep
their reviewed text. A rewording of any of them would be a change to reviewed
text, which this grade does not cover, and a change to the `statement:` field
would make a new frozen subject.

**How the card records this grade.**

- Scope: the statement of L293 (its `statement:` field and Statement section)
  as frozen at 2026-11-25T19:22:28Z, with its proof page; tier 1, recorded on
  the card as this grade's acceptance, the card asserting no tier of its own;
  `status` stays `proved`.
- Verdict: **refutation-failed**, written in full.
- Reviewer: a fresh-context whole-claim reviewer charged to refute, given only
  its assignment (model: Claude Opus 5.5). Grader: a distinct fresh-context
  grader given only its grading task (model: Claude Opus 5.5). The grade cited
  by path.
- Findings: no defect in the statement or proof. Four minor findings needing
  no correction: the title read as a bound on $h(n)$ alone; the description's
  implicit "for large $n$" in its last clause; (C2) to (C4) undefined for
  $M\le1$, harmless; the source remarks of proof §4. The independence ruling:
  exposures immaterial.
- The premises' standing: Theorem 1.1(2) at proof partially verified; the two
  Lean theorems at claims checked, accepted under the named exception, the GRH
  theorem on the verification page alone.
- What the card must not strengthen. It must not say that the Lean proofs, RH
  or GRH were checked, rebuilt or reviewed here. It must not call the Lean
  theorems refereed: "from refereed inputs" applies to the paper's theorem
  only. It must not say that the review covered the note results/0770,
  Korsky's manuscript or any outside claim, or answered the first two
  questions of Problem 770. It must not state a value of $n_0(A)$ or a
  sharpness of $A>4$. It must not present the acceptance as independent of
  the library's acceptance of the Lean theorems.

## Filing notes

**Where each file is filed.** Under
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/`
(below, `evidence/`):

- `evidence/assets/whole_statement/assignment.md`: the assignment.
- `evidence/assets/whole_statement/extraction/`: `index.txt` and
  `01_card.txt` to `05_problem.txt`; the five page files byte for byte.
- `evidence/verify/whole_statement/review.md`: the report.
- `evidence/verify/whole_statement/grade.md`: this grade.
- `evidence/verify/whole_statement/util/sampled_checks.py`: the reviewer's
  `review_support/sampled_checks.py`, byte for byte.
- The index pages `evidence/_index.md`, `evidence/verify/_index.md` and
  `evidence/verify/whole_statement/_index.md`. The last states the subject
  paths and freeze time, the verdict refutation-failed in full, the grade
  PASS, the roles and models, the exposures and the ruling that they are
  immaterial, the rerun command, and each filing edit. It also says that the
  grading task, which the report mentions by file name, is working storage and
  is not filed.

**Working-storage paths to replace,** each by the filed repository-relative
path of the file or folder it names:

- `assignment.md` line 127: the extraction folder, which becomes
  `evidence/assets/whole_statement/extraction/` (full path from the
  repository root).
- `assignment.md` lines 220 and 222: the corpus checkout in the two rule-page
  commands becomes `.`. The placeholder `<the commit of 2026-11-25T19:22:28Z>`
  stays.
- `assignment.md` line 583: the report, which becomes
  `evidence/verify/whole_statement/review.md`.
- `assignment.md` line 590: the support folder `review_support/`, which
  becomes `evidence/verify/whole_statement/util/`.
- `extraction/index.txt` lines 26, 40, 50, 70 and 85: the five extraction
  files, which become `evidence/assets/whole_statement/extraction/01_card.txt`
  to `05_problem.txt`.
- `review.md` line 34: the extraction folder, as for the assignment.
- `review.md` line 96: the script, which becomes
  `evidence/verify/whole_statement/util/sampled_checks.py`; line 97's "in the
  record's folder: `review_support/sampled_checks.py`" becomes
  `util/sampled_checks.py`.
- `review.md` line 105: the rerun command becomes
  `python3 -I util/sampled_checks.py 20000`, run from
  `evidence/verify/whole_statement/`.
- `grade.md` (this file), section "Subject and independence", under "What was
  graded", lines 21, 23, 25 and 27: the report, the script, the assignment and
  the extraction folder, each by its filed path, with the sentence after them
  (lines 28 to 29) stating that these are the filed paths. In check 3 of the
  same section (line 132), `<review folder>/review_support/` names the
  working-storage folder and becomes `util/`, run from
  `evidence/verify/whole_statement/`; the grader's two mutants were scratch
  files and are not filed.

The phrases "the working storage that holds this assignment" (assignment lines
237 to 238 and 594) are words, not paths, and stay. No filed file names a
corpus commit, tree or blob id: the extraction index and the assignment name
the freeze by its UTC time, so no commit is replaced. The external commits and
Mathlib revisions stay as external versions.

**Rerun after filing.** From the repository root:
`python3 -I wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/util/sampled_checks.py 20000`.
It runs in about 17 seconds and exits 0, printing check 1 pass, check 2 pass,
9784 of 19999, $2.4856$ at $n=3$, and 0 values above the bound.

**Pages whose text gives L293's tier, to be reconciled in the same change.**
Each is listed with its lines at the freeze.

- The card,
  `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index.md`:
  the front-matter `tier: 0` (line 22) becomes `tier: 1`. The Current standing
  paragraph (lines 167 to 179) is rewritten to state tier 1 on this grade, as
  "How the card records this grade" says. The Significance's "from refereed
  inputs" is kept to the paper's theorem.
- `wiki/problems/integer_sequences/E0770/_index.md`: lines 122 ("L293, at
  tier 0") and 249 to 250 ("at tier 0").
- `wiki/problems/integer_sequences/E0770/claims/2026_08_05_korsky.md`: lines
  101 to 102.
- `wiki/problems/integer_sequences/E0770/claims/2026_11_23_gupta.md`: lines 95
  to 96. Whether its "until this project's reviewer signs off" or either
  claim page's status or evidence changes is decided under `docs/anatomy.md`
  "Problems and claims"; this grade reviews L293, not the note.
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`:
  line 269, in its Bears-on row for Problem 770.
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`:
  line 87, in its Bears-on row for Problem 770. That section was cut from the
  review, so editing it leaves the reviewed premise text unchanged.
- The generated `wiki/lemmas.md` and `wiki/standing.md` (line 142 of each),
  regenerated from the card with `erdos ledger`, not edited by hand.

The edits on the problem page and the premise page fall in sections cut from
the reviewer's subject, so they touch no reviewed byte.
