---
name: theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/grade
title: Grade of the whole-claim review of L297
desc: |
  PASS. The report meets the whole contract, its reviewer was independent,
  and the grader's own reading of the proof, the paper and the Lean and
  Mathlib sources finds that the proof establishes the statement exactly as
  stated; the grade accepts the verdict refutation-failed and asks for no
  correction.
created: 2026-11-25T14:24:59Z
updated: 2026-11-25T14:53:04Z
---

***

## Subject and independence

**Grader.** A grader distinct from the claim's author, from the preparer who
built the assignment and the extraction, and from the reviewer who wrote the
report. It worked in a fresh context, given only its grading task. It wrote
none of the corpus pages, none of the assignment or extraction and none of the
report. It took no part in the review, in the paper of the first premise or in
the Lean development of the second. Model: Claude Opus 5.5 (model id
`claude-opus-5-5`), disclosed. The reviewer is a separate fresh-context
instance of the same model. The rules require separate roles and contexts, not
separate models.

**Examination.** 2026-11-25, from about 14:00Z to 14:20Z (UTC). The reviewed
pages changed earlier that day, and the report was written that day, so times
are given.

**What was graded.** The report
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/review.md`,
with its two support programs
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_arithmetic.py`
and
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_range_check.py`.
The report answers the assignment
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/assets/whole_statement/assignment.md`,
whose subject is the frozen extraction in
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/assets/whole_statement/extraction/`
(the files `index.txt` and `01_card.txt` to `05_problem.txt`). These are the
repository paths at which the records are filed, as the filing notes at the
end ask.

**The reviewed subject.** The text of these five pages of the corpus as it
stood at 2026-11-25T13:23:02Z (UTC committer time), the freeze, cut to a
reviewer's subject:

- `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_index.md`
  (the claim card)
- `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_proof.md`
  (the proof)
- `library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5.md`
  (premise page 1, the published theorem)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
  (premise page 2, the Lean theorem)
- `wiki/problems/factorials_binomials/E0683/_index.md` (the problem page)

The claim had no evidence folder at the freeze. The claim is the card's
`statement:` field together with the card's Statement section, which ends with
the consequence sentence on Problem 683.

**External versions relied on.**

- E. Carneiro, M. B. Milinovich and K. Soundararajan, "Fourier optimization
  and prime gaps", arXiv:1708.04122, version 2 (14 September 2018), read at
  <https://arxiv.org/abs/1708.04122v2> and
  <https://arxiv.org/html/1708.04122v2>. The abstract page gives the journal
  reference Comment. Math. Helv. 94 (2019), no. 3, 533--568, and the related
  DOI 10.4171/CMH/467.
- <https://github.com/leanprover-community/riemann-hypothesis> at the archive
  commit `40e56bab026552e089d7afcfeff08d2defb9c005` and at the cleanup commit
  `fcb6eac7534875d32d68030967e2deae6d686151`.
- <https://github.com/leanprover-community/mathlib4> at revision
  `0df444a360eaa60ab8c11dca51a86af692955474` (the archive's pin) and at
  revision `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` (the cleanup's pin).
- The joint statement of the Lean FRO and the Mathlib Initiative, "Lean
  verification of the Riemann Hypothesis",
  <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
  (dated 2026-11-21 13:55 on the page), retrieved 2026-11-25T14:09:13Z. The
  page carries no version, so the retrieval time names the text read. It was
  read only to check a sentence of premise page 2 that characterizes its
  ruling.

**The grader's read set.**

- Task material: the grading task, the assignment, the six extraction files,
  the report and the two support programs, all in full.
- Rules, at the freeze: `docs/verification.md` in full; `docs/anatomy.md`,
  sections "Claims" and "Tiers", and in "Erdos-specific" the subsections
  "Project claims" and "Claim scrutiny". The command printed the whole of
  `docs/anatomy.md`; the grader also searched its headings and the word
  "Roadmap", to check the card's section layout.
- Corpus pages at the freeze: the five subject pages in full, including the
  text cut from the reviewer's subject; the source cards
  `library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/_index.md`
  and
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`;
  the five pages under `wiki/problems/factorials_binomials/E0683/claims/`
  (`_index.md` and the four claim pages); and, of the Lean source card's
  filed statement-fidelity record,
  `evidence/verify/statement_fidelity/_index.md` and
  `evidence/verify/statement_fidelity/grade.md`. The other files of that
  record were copied to scratch but not read. File listings at the freeze
  were made of the L297 card folder, the first premise's card folder, the
  Problem 683 claims folder and the Lean card's evidence folder.
- The paper (HTML of v2): §1.2 from the paragraph after Corollary 4 to the
  end of the introduction, including Theorem 5 and (1.15); in §5, Lemma 6,
  the opening of §5.1 and the displays (5.5) to (5.11); §6 in full (Lemma 7
  and its proof, (6.4) and
  (6.5), Lemma 9, §6.1 to §6.3); the reference entries [34] to [40]; and the
  abstract page.
- The Lean development, at both commits: `src/Main.lean`,
  `lake-manifest.json`, `src/Statements.lean` and `lakefile.toml`.
- Mathlib: `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` at both revisions,
  its module docstring and the declarations cited below read, and the two
  revisions diffed whole-file; `Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean`
  at both revisions,
  searched for its lemmas on the value at 1; `Mathlib.lean` at the archive's
  pin, searched for the import of `RiemannZeta`; and the import headers of
  `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean` and
  `Mathlib/NumberTheory/LSeries/ZMod.lean` at the cleanup's pin.

The files beyond the assignment's section 3.2 were read to check
characterizations in the subject and the report: premise page 2's sentences
that the theorem's type is Mathlib's `RiemannHypothesis` and that Mathlib gives
`riemannZeta` a finite value at 1, and the report's limit on name resolution
and its note on `riemannZeta 1`.

**The grader's checks.** These were run in scratch storage and are not
retained. Each is described so that it can be repeated.

1. **Freeze time.** The committer time of the commit the grading task names
   is 2026-11-25T06:23:02-07:00, that is 2026-11-25T13:23:02Z.
2. **Extraction fidelity.** For each extraction file, the two header lines
   and the one separating blank line of the two-page files were set aside.
   A dynamic-programming alignment then decided whether the rest equals the
   page's text at the freeze with blocks of whole consecutive lines each
   replaced by exactly one marker line, every other line unchanged. All five
   files align. The page lines replaced by each marker were printed and
   compared with the marker's description. Where markers are separated only
   by blank lines, the split that puts each section and its inner blank lines
   under its own marker was confirmed by line number.
3. **Rule copies.** Sections 4.1 to 4.5 of the assignment were compared line
   by line with the corresponding lines of `docs/verification.md` at the
   freeze (report contract, audit checklist, Erdos whole-claim report, Erdos
   audit checklist, and the two verdict-word paragraphs). All are identical.
4. **The reviewer's programs.** Both were rerun with Python 3.14.7, as
   `python3 -I <path>`, with the path of section "What was graded". Their
   output matched the report (details under "Contract, part by part").
5. **External fetches.** Each external file was fetched at the URL of the
   assignment's section 3.2, the further Lean and Mathlib files at the same
   raw-file pattern, and the joint statement at its URL, at least 3.5
   seconds apart, with a generic User-Agent, each into its own new folder.
   The arXiv HTML was turned into text with each formula replaced by its
   LaTeX source. `RiemannZeta.lean` was diffed between the two revisions.
6. **File times.** The UTC birth and modification times of the files in the
   review folder were read with `stat`.
7. **Hand arithmetic.** Every inequality of the proof's Sections 2 to 6 was
   rechecked by hand, against the exact values that the reviewer's arithmetic
   program prints.

## The assignment

The assignment was checked against the seven items and the exclusions of
`docs/verification.md` "Independence and the assignment".

1. **Refutation charge.** Present (section 1). It names the main assertion,
   each consequence sentence separately, each external premise's interface
   (statement, variable, range, interval, logarithm, and the discharge of the
   hypothesis by the Lean statement), and every other assertion of the kept
   card text and proof page. It says plainly that agreement is not the goal.
2. **Claim, convention and consumed rows.** Present (section 2). The
   statement field is quoted exactly; the grader compared it with the card at
   the freeze. The conventions are stated without addition. The grader
   confirms from the frozen bytes that no native claim is consumed:
   `depends_on` is `[]`; the proof's only link to a native claim is to L297
   itself; the premise pages' kept text names none. The proof's Section 6
   mentions the "accepted claims" of Erdős (1955) and of Jutila, Ramachandra
   and Shorey. These are Problem 683 claim pages, not native ledger rows, and
   Section 6 is not used by the statement. So no consumed row is omitted.
3. **Exact subject.** Present (section 3.1): the repository paths, the freeze
   time and, as a private commission does, the pinned revision. A preparer
   distinct from the reviewer built the extraction. Check 2 shows it is
   faithful:
   - Every kept line is the page's text at the freeze, and every removal is
     of whole lines under one marker.
   - Every removal is what its marker says, with one immaterial omission. The
     first marker of each page in `04_premise_standing.txt` lists what it
     removed before the Read status paragraph, but not the page's `***`
     rule, which it also removes. The rule carries no text, and
     `03_premises.txt` keeps it.
   - The cut matches item 3. Kept: the card's title, description, `id`,
     `statement:` and `depends_on` fields and its Statement section (the card
     has no Conventions or Scope paragraph; the Statement section plays that
     part); the proof page whole; each premise page's statement, Source,
     Proof pointer and Dependencies text and its standing rows (Read status,
     and for the Lean page its Standing section); the problem page's
     Statement and Formulation. Cut: the card's status and tier fields,
     Significance, Proof outline, How to verify and Current standing; the
     problem page's front matter, Status, Source, References, Formalization
     and Current assessment; the premise pages' Bears-on sections. No kept
     text gives L297's tier or any review of it.
   - The proof page, which travels whole, carries two sentences about the
     standing of other things: that "the library accepts" the Lean theorem on
     public records, and Section 6's "accepted claims" on the problem page.
     The first restates premise standing that item 3 sends anyway. The
     second is proof text that the reviewer could not check; this grade
     checks it.
4. **Contract.** Sections 4.1 to 4.5 reproduce the rule text verbatim and
   completely (check 3). The surrounding lines are the assignment's own
   instructions on part names, the 29 checklist rows and the verdict words,
   and they agree with the rules.
5. **Durable home.** Named (section 5): the card's `evidence/verify/`, in its
   subfolder `whole_statement/`. The assignment asks for the reasoning, the
   external locators and any code to be kept with the report, and for
   temporary work to stay in scratch.
6. **Dependency standing.** Correctly says there is none to check (section 6),
   and lists what the Premises part must record.
7. **Batch leg and second cycle.** Correctly says no reproduction leg is
   needed: one claim, and the proof has hand arithmetic but no program. It is
   a first cycle (section 7).

**Exclusions.** The assignment carries no plans, advocacy, narrative or
sibling verdicts. It gives no tier or standing of L297. Its descriptions of the
sources are neutral and come from the source cards. The working-storage path
names the batch; that is a folder name, not a verdict or an argument.

**Preparation facts.** The added Lean and Mathlib files (preparation fact 1)
are the sources of the second premise's statement, which the proof cites, so
the reviewer needed them. Fact 2 is borne out: `04_premise_standing.txt` gives
both the Read status paragraph and the Standing section of premise page 2.

**The report's two "assignment defects".** Neither is a defect.

- Defect 1 (the "accepted claims" sentence of Section 6, and the card and
  claim-page sentences that Section 6 says it supports, cannot be checked).
  Item 3 requires that the problem page's Status and Current assessment and
  the card's Significance be cut, so the read set could not include the
  material. It is a limit of a blind read set by design. The grader, who is
  not blind, checks the sentences below.
- Defect 2 (`src/Statements.lean` and `lean-toolchain` are outside the read
  set). The commission named its sources, and the preparer added only the
  files that state and pin the theorem. Name resolution is a design limit,
  not a missing input. The grader narrows it below.

## Contract, part by part

The report meets every part of the contract, in identifiable sections under
the headings the assignment requires, in order.

- **Subject block** (section 1). It gives the reviewer's role, fresh context,
  isolation and disclosed model; the five paths and the freeze time; the claim
  scope and convention; the external versions; the examination date; and the
  code locations with exact rerun commands. It names no corpus commit, tree or
  blob id and no per-file hash; the only commit ids are the four external
  versions, which the external-version case allows.
- **Independence** (section 1). It lists the material allowed and the
  material actually read, states that it read the subject only through the
  extraction and could not compare it with the repository, and records its
  one exposure fact (a folder listing that showed the name of the grading
  task). Check 2 supplies what the reviewer could not: the extraction is the
  frozen text of those paths.
- **Code** (section 1). Two programs, each with its path, what it does, its
  exact rerun command and the observed result, and named failing inputs.
  Check 4 reproduced every stated result:
  - `l297_arithmetic.py` prints `PASS` and exits 0, with the exact values the
    report quotes (for example 0.88 · 7.21 · 3.95 = 25.06196, the threshold
    26.0737 at n = 52, 26.4357 at 53, 26.7954 at 54, 27.1529 at 55, and the
    first k ≥ 9 with 8(log k)² ≤ k equal to 241).
  - `l297_range_check.py` prints `PASS` and exits 0 in about 5 seconds: first
    pair (54, 27), 9,999,946 values of n ≤ 10⁷ with a solution, the one later
    gap n = 55, no window without a prime, and no failure of the Section 6
    legs for 9 ≤ k ≤ 20000.
  - With `--n-max 1000000 --k-max 2000 --constant 0.05` it reports 227
    windows without a prime, first pair (4, 2) and 1992 Section 6 failures,
    and exits 1. With `--constant 2.0` and the same bounds it reports first
    pair (688, 344) and range failures from k = 241, and exits 1.

  The report says plainly that the programs are cross-checks and not
  coverage, which matches their actual coverage.

- **Restatement** (section 2). It keeps every quantifier and the range,
  the natural logarithm, the reading for n ≥ 1, the consequence for every
  real c > 0, and the Problem 683 sentence in the page's non-strict reading
  for 1 ≤ k ≤ n − 1. It says what the claim does not assert, and checks the
  card's title and description and the proof page's title and description
  against the statement.
- **Checklist** (section 3). All 29 rows are present, each with an explicit
  verdict and a reason; none is silent. The grader agrees with every row:

  | Row | Item | Report's verdict | Grader |
  | --- | ---- | ---------------- | ------ |
  | E1 | Quantifiers and scope | Pass | agrees |
  | E2 | Circularity | Pass | agrees |
  | E3 | Model and convention changes | Pass | agrees |
  | E4 | Finite and statistical overreach | Pass | agrees |
  | E5 | Uniformity | Pass | agrees |
  | E6 | Extremal conclusions | Pass | agrees |
  | E7 | Consequences and composition | Pass | agrees |
  | E8 | Computation | Pass | agrees |
  | E9 | Reproduction | Not applicable to the subject | agrees |
  | E10 | Source and verdict fidelity | Pass, with two notes | agrees; both notes resolved below |
  | F1 | "Almost all" upgraded to "all" | Pass | agrees |
  | F2 | Induction presupposing termination | Not applicable | agrees |
  | F3 | Heuristics presented as proofs | Pass | agrees |
  | F4 | Circular use of an equivalent statement | Pass | agrees |
  | F5 | Exceptional sets dropped | Not applicable | agrees |
  | F6 | Finite verification beyond base cases | Pass | agrees |
  | F7 | Relaxed or averaged system | Not applicable | agrees |
  | P1 | Model-class transport instead of entailment | Pass | agrees |
  | P2 | Uniformity from finitely many instances | Pass | agrees |
  | P3 | Extremal claims in the claim's own units | Pass | agrees |
  | P4 | Consequence sentences are claim surfaces | Pass | agrees |
  | P5 | Carry hypotheses actually used | Pass | agrees |
  | P6 | A composition inherits its unproved premises | Pass | agrees |
  | P7 | Reproducibility notes are claims | Not applicable | agrees |
  | P8 | Verifier quotations are claims | Not applicable to this reviewer | agrees; the grader's check is below |
  | P9 | Verdict words spelled in full | Pass | agrees |
  | P10 | Certified-bracket functions fail loudly | Not applicable to the subject | agrees |
  | P11 | A harness leg with no failing input | Not applicable to the subject | agrees |
  | P12 | A gate that reads caches | Not applicable | agrees |

- **Weakest steps** (section 4). Three steps, each re-derived in the
  reviewer's own words, with how it composes with the surrounding argument:
  the discharge of Theorem 5's hypothesis by the Lean theorem, the
  specialization at x = n − k + 1 (with the source's reduction from (1.15)
  re-derived), and the arithmetic that forces n ≥ 53.
- **Strongest attack** (section 5). The Riemann-hypothesis interface, broken
  five ways (the value at s = 1, the identity of the function, the
  trivial-zero set, the division `1 / 2`, a changed statement between
  commits), with why each failed. Further attacks: a counterexample search,
  the boundary of the range, the Problem 683 sentence under Erdős's strict
  form, the "for every c" quantifier, and every sentence of the proof's
  Section 6 on its own. These are serious attacks.
- **Premises** (section 6). It records that no native claim is consumed; for
  each external premise, the source and version, the exact statement and
  locator, the hypothesis and its discharge, the specialization and range,
  and the reading depth with its scope; the premise standing quoted
  verbatim from `04_premise_standing.txt` (the grader compared it); every
  explicit assumption, classical fact and numerical constant; and that there
  is no batch order. This is contract part (e): no native claim is consumed,
  so there is no ledger standing to check.
- **Verdict and limitations** (section 7). The verdict is written in full,
  **refutation-failed**, with five limitations. The report leaves the grading
  to the grader.
- **Verdict words.** refutation-failed is written in full everywhere; no
  abbreviation appears.

The report has small inaccuracies, listed under "Disagreements with the
report". None removes a contract part or touches the verdict.

## Independence and exposure ruling

**Reviewer.** The report records a fresh context given only the assignment,
no part in the subject, no contact with anyone, and no web search. The file
times agree:

| Event | UTC |
| ----- | --- |
| extraction files 01 to 05 written | 13:39:07Z |
| extraction `index.txt` written | 13:43:15Z |
| grading task written | 13:44:19Z |
| assignment written | 13:44:28Z |
| support folder created | 13:52:21Z |
| `l297_range_check.py` written | 13:52:57Z |
| `l297_arithmetic.py` written | 13:59:28Z |
| report written | 14:00:18Z |

The assignment was not changed after it was written, so the reviewer worked
from its final text.

**The folder listing.** The report says one listing of the review folder,
made to find where to put its support files, showed a file named
`grading_task.md`, which it did not open. The grading task existed from
13:44:19Z, before the support folder, so the listing would have shown it. A
file name carries no mathematical content. The grading task itself holds
grading instructions and preparation facts and no view on the claim.

**General working instructions.** Preparation fact 3 says the reviewer
received general working instructions, such as tool and shell rules, apart
from the assignment. The report does not mention them. They are not excluded
material, and nothing in the report reflects any content beyond the
assignment and the allowed sources. The grader did not see their text.

**Content test.** Nothing in the report could only have come from excluded
material. It names none of the facts that the cut text holds: no tier of
L297, no claim page, no named verification record other than the joint
statement that the premise standing names, no Problem 961, no sibling claim.
Its knowledge of the Lean theorem's acceptance is the premise standing that
the extraction supplies. The direction and strength of its attacks follow
from the assignment's charge and the sources.

**Shared model family.** The reviewer and this grader are separate
fresh-context instances of a Claude model. The Lean source card's cut
Authorship paragraph quotes the development's author as having found the
proof "working with Claude", and the card names the claim's author as an AI
system. Neither the reviewer nor the grader helped build the development, the
paper, the pages, the assignment or the extraction. Independence is by role
and context. This fact is disclosed here and ruled immaterial, as the Lean
card's filed grade ruled the same fact.

**Ruling.** No excluded material reached the reviewer. The folder-listing fact
and the general instructions are immaterial. Independence holds.

**Grader's own exposure.** The grader read the full frozen pages, including
their standing text, the Problem 683 claim pages, the Lean card's filed
statement-fidelity grade and the joint statement. A grader is not blind, and
the report is its required evidence. The finding below was formed from the
proof, the paper, and the Lean and Mathlib sources. The standing text is used
only for the check of sentences that characterize a verifier's ruling.

## The grader's own finding

**The proof establishes the statement exactly as stated.** The grader read
every step of the proof's Sections 0 to 6 and rechecked each inequality. The
three weakest steps follow, then the consequence sentences, then each premise
at its source.

### Weakest step 1: the discharge of Theorem 5's hypothesis

*What the source consumes.* Theorem 5 is stated under "Assume the Riemann
hypothesis" (arXiv v2, §1.2). For x ≤ 4·10¹⁸ the paper rests on the
computation (1.15), which uses no hypothesis. For larger x, §6 uses the
hypothesis in two places:

- In passing from (6.1) to (6.4), the paper takes absolute values and drops
  the factor a^{iγ} from the sum over zeros. That needs |a^{iγ}| = 1, that is
  γ real for every zero ½ + iγ.
- In §6.1, "assuming the Riemann hypothesis and using summation by parts and
  Lemma 9", the sum Σ|f(γ)| over real ordinates is bounded through the
  zero-counting function, giving (6.9).

Both uses need only the classical statement: every zero of ζ in the critical
strip has real part ½. (The proof page and premise page 1 name only the §6.1
use. Their sentences are true; the use at (6.4) is a further site of the same
hypothesis, so the discharge below covers it. No correction is needed.)

*What the Lean theorem gives.* `theorem riemannHypothesis : RiemannHypothesis`
is line 4 of `src/Main.lean` at the archive commit and lines 46 to 47 at the
cleanup commit. Neither file opens a namespace. Mathlib's definition, at lines
185 to 186 of `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (docstring and
attribute at 182 to 184), is the same at both revisions:
for every complex s with `riemannZeta s = 0`, s not of the form −2(n + 1) with
n a natural number, and s ≠ 1, `s.re = 1 / 2`. The two revisions of that file
differ only in import lines and in the proof scripts of four lemmas. Both
`lake-manifest.json` files pin these revisions (`rev` and `inputRev` equal).

*The entailment.* `riemannZeta := hurwitzZetaEven 0` (line 121) is
differentiable at every s ≠ 1 (line 139) and equals Σ 1/n^s for Re s > 1
(line 207). The classical ζ is holomorphic on the connected open set
ℂ \ {1} with the same series there, so the identity theorem makes them equal
on ℂ \ {1}. A nontrivial classical zero ρ is not 1 (a pole) and not −2(m + 1),
so the Lean statement gives Re ρ = ½. The value at 1 is also harmless as a
paraphrase: Mathlib proves `riemannZeta_one : riemannZeta 1 = (γ − log (4π)) / 2`
and `riemannZeta_one_ne_zero` (`Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean`
lines 418 and 441 at the archive's pin, 420 and 443 at the cleanup's pin). So
the hypothesis s ≠ 1 removes no zero, and premise page 2's one-line statement,
which omits it, is exact.

*Name resolution.* `src/Statements.lean` declares four other propositions and
no `RiemannHypothesis` at either commit. Mathlib's defining module is in the
import closure of `src/Main.lean` at both commits: at the archive,
`Statements` imports `Mathlib`, whose root file imports
`Mathlib.NumberTheory.LSeries.RiemannZeta` (line 5812 at the archive's pin);
at the cleanup, `Main` publicly imports `Statements`, which publicly imports
`Mathlib.NumberTheory.LSeries.DirichletContinuation`, which publicly imports
`Mathlib.NumberTheory.LSeries.ZMod` (line 9), which publicly imports
`Mathlib.NumberTheory.LSeries.RiemannZeta` (line 10). Lean admits one
constant per name in an environment. So if the file compiles, the type is
Mathlib's definition, unless an unread module exports an alias. The Lean
card's filed statement-fidelity grade searched every `.lean` file under `src`
at both commits and found no alias or syntax naming this identifier, and the
joint statement reports two tools confirming that the proved theorem is
exactly Mathlib's statement. The residue is that a text search is not an
elaboration. It is small, and compilation itself is part of the premise's
accepted standing, not of this review.

### Weakest step 2: Theorem 5 at x = n − k + 1

The source statement, quoted exactly by the proof and premise page 1, has a
real variable x ≥ 4 and a closed interval. The logarithm is natural. The
paper writes one symbol, log, throughout; its Lemma 9 is the Riemann–von
Mangoldt formula with log(x/2πe), and (5.6)–(5.7) write the window as
[a e^{−2πΔ}, a e^{2πΔ}] with 4πΔ = log(1 + c log x/√x). Both hold only for
the natural logarithm.

In the proof, (R) and k ≤ n/2 give, by Section 2, n ≥ 53 and so the integer
x = n − k + 1 ≥ n/2 + 1 ≥ 27.5, hence x ≥ 28. Also k ≥ 1, so x ≤ n. Since
φ(t) = √t log t increases on [1, ∞) (φ′ = (log t + 2)/(2√t)), the window's
length is (22/25)φ(x) ≤ (22/25)φ(n) ≤ k − 1. So the prime p lies in
[n − k + 1, n]. Then p ≥ n/2 + 1 > k, so p divides none of 1, …, k, and by
Euclid's lemma p divides k!·C(n, k) = n(n − 1)⋯(n − k + 1) but not k!, so
p | C(n, k). Every link is exact. The +1 in (R) is exactly what makes
x + (k − 1) = n.

### Weakest step 3: Section 2, a nonempty range needs n ≥ 53

ψ(t) = 1 + (22/25)φ(t) − t/2 is concave on [1, ∞), since
φ″(t) = −log t/(4t^{3/2}) ≤ 0, so on [1, 52] it is at least
min(ψ(1), ψ(52)). ψ(1) = ½. For ψ(52): 7.21² = 51.9841 < 52;
log 52 = 2 log 10 − log 2 + log 1.04 > 2(2.302) − 0.6932 + 0.0392 = 3.95,
using log 10 = 2.30258… > 2.302, log 2 = 0.693147… < 0.6932, and
log(1 + t) ≥ t − t²/2; and 0.88 · 7.21 · 3.95 = 25.06196 > 25. So
ψ(52) > 0, and no integer 1 ≤ n ≤ 52 admits a k. All values are exact.

### The consequence sentences

- P(C(n, k)) ≥ n − k + 1: C(n, k) ≥ p ≥ 2, so P is defined and at least p.
- n − k + 1 ≥ min(n − k + 1, k^{1+c}) for every c > 0: true for every real
  c, trivially.
- "Every such pair satisfies the inequality of Problem 683 for every constant
  c > 0": the problem page reads the question with the non-strict inequality
  for 1 ≤ k ≤ n − 1, and 1 ≤ k ≤ n/2 ≤ n − 1. The sentence is per pair and
  claims no resolution of the problem. The grader also confirms the report's
  side result that the strict form holds: if q = n − k + 1 is prime, Theorem
  5 at x slightly above q puts the next prime in (q, q + (22/25)φ(q)] ⊆
  (q, n], and that prime divides C(n, k).
- The card's title and description say what the statement says. The
  description's "the Riemann hypothesis, which is a theorem" is the premise
  the proof discharges.

### The proof's Section 6

Each sentence was checked and is correct:

- No pair has n ≤ 53, and (54, 27) is one: √53 > 7.28 (7.28² = 52.9984),
  1 + 0.88 · 7.28 · 3.95 = 26.30528 > 26; √54 < 7.35 (54.0225), and
  log 54 < 4 because e > 2.718 gives e⁴ > 7.387² = 54.567769;
  1 + 0.88 · 7.35 · 4 = 26.872 < 27.
- For k ≥ 9, every n with 2k ≤ n ≤ k²/(4 log² k) satisfies (R): √n log n < k,
  and 1 + 0.88k ≤ k needs 0.12k ≥ 1, true for k ≥ 9. The range is nonempty
  exactly when 8 log² k ≤ k (from k = 241 on).
- The reach n < (625/484) k²/log² k and the two-sided bound on N_k follow as
  written.
- "Beyond the accepted partial claims": the arithmetic holds, and the
  characterization of the two claims matches their claim pages (see the last
  subsection).

None of Section 6 is used by the statement.

### Premise 1 at its source

- **Source and version.** arXiv:1708.04122v2, §1.2, Theorem 5; journal
  reference Comment. Math. Helv. 94 (2019), no. 3, 533--568 (from the
  abstract page).
- **Statement.** "Assume the Riemann hypothesis. Then, for x ≥ 4, there is
  always a prime number in the interval [x, x + (22/25)√x log x]." The proof
  and premise page 1 quote it exactly. The display before it,
  p_{n+1} − p_n ≤ (22/25)√p_n log p_n "for all primes p_n > 3", is restated
  faithfully on premise page 1. The sentence after (1.15) reads "Estimate
  (1.15) plainly implies the conclusion of Theorem 5 for all
  4 ≤ x ≤ 4·10¹⁸"; premise page 1 quotes its phrase "plainly implies"
  exactly. The cited references are [34] Montgomery and Vaughan, Mathematika
  20 (1973), 119–134; [37] Oliveira e Silva, Herzog and Pardi, Math. Comp. 83
  (2014), 2033–2060; [40] Trudgian, J. Number Theory 134 (2014), 280–292, as
  the pages say. Premise page 1's Proof pointer describes §6 correctly:
  (5.6)–(5.8), Lemma 7 with H(x/0.9), Lemma 9, (6.10), and the failure at
  c = 1/J(F) with J(F) = 1.1405… > 25/22.
- **Reading depth: claims checked; proof partially verified.** The theorem
  and the paragraphs before and after it were read clause by clause. §6 was
  read in full; the two uses of the hypothesis were located; the reduction
  from (1.15) was re-derived (for 11 ≤ x ≤ 4·10¹⁸, take the largest prime
  q ≤ x; the next prime is below q + log² q ≤ x + log² x ≤ x + 0.88√x log x,
  since log x/√x ≤ 2/e < 0.88; for 4 ≤ x < 11 the primes 5, 7 and 11 lie in
  the windows); and the closing step of §6.3 was checked given (6.16)
  (log((log 2/4) log(4·10¹⁸)) = 2.0045 ≥ 2 and 1/1.1405 = 0.8768 < 0.88).
  Not verified: the estimates (6.9) and (6.12)–(6.15), the values of J(F)
  and ‖F‖₁, the contour shift of Lemma 7, and the computation behind (1.15).
  The journal version was not compared.
- **A typo in the source.** Lemma 7 writes the condition on the zeros as
  |Re(γ)| < ½; with ρ = ½ + iγ in the strip it should be |Im(γ)| < ½, as the
  report says. Under the hypothesis γ is real, so nothing depends on it.
- **Basis for reliance.** A refereed published theorem, used as an exact
  external premise under `docs/verification.md` "Premises and source
  boundaries", at the specialization x = n − k + 1 ≥ 28.

### Premise 2 at its source

- **Source and version.** `src/Main.lean` of the development, at the two
  commits above; Mathlib's `RiemannHypothesis` at the two pinned revisions.
- **Statement.** As quoted under weakest step 1. Premise page 2's quotation
  of the declaration (without its proof) and of Mathlib's definition (without
  its docstring and attribute) is exact at both commits and revisions.
- **Reading depth: claims checked** (statement only), with the name
  resolution narrowed as above. No proof was read, nothing was built, and no
  Lean was run.
- **Standing.** Accepted in the library under the named exception of
  `docs/anatomy.md` "Tiers", on the public verification records the source
  card names, with the graded statement-fidelity review that the exception
  requires (the Lean card's `evidence/verify/statement_fidelity/`, PASS for
  this theorem). It is a library result, not a native claim, so no tier
  applies to it.

### Sentences that characterize a verifier's ruling

The grader checked every such sentence of the five frozen pages, including
their cut text, and of the two source cards insofar as they bear on the
premises' standing.

1. Premise page 2, Standing: "Accepted on the public verification records
   named on the source card, without a rebuild or kernel replay here. The
   joint statement of the Lean FRO and the Mathlib Initiative certifies this
   theorem's statement and proof." **Accurate.** The source card names two
   records and says no rebuild or replay was made. The joint statement says:
   "We hereby certify that both the statement and the proof of the Riemann
   Hypothesis are correct", and that two tools confirm "the theorem proved in
   Alpöge's library is exactly Mathlib's statement of the Riemann
   Hypothesis".
2. The proof page, Section 1: "The library accepts this theorem on the
   public verification records named on its source card". **Accurate**, as
   in item 1.
3. The proof page, Section 1: "The result page records the statement as read
   clause by clause at arXiv v2; the proof and the computation were not
   checked here, and the journal version was not compared." **Accurate**
   against premise page 1's Read status (the proof was read for where it
   uses the hypothesis, not checked line by line).
4. Premise page 1, Read status: "Nothing here is independently reviewed."
   **Accurate** at the freeze: the first premise's card folder holds only the
   card and the result page.
5. The proof page, Section 6, and the card's Significance: the "accepted"
   claims of Erdős (1955) and of Jutila, Ramachandra and Shorey "settle the
   instances with k ≤ n/2 and n − k at most a constant multiple of k log k,
   and of k log k log log k/log log log k, respectively". **Accurate.** Both
   claim pages have `status: accepted` with `refereed` evidence, and their
   Covers paragraphs state exactly these ranges.
6. The card's Current standing: tier 0, author-recorded, without independent
   review or a Lean proof; premise 1 "recorded on its library page as claims
   checked" with the stated scope; the Lean theorem "which the library
   accepts on public verification records". **Accurate at the freeze.** The
   tier sentence is superseded by this grade on filing (see "Accepted
   judgment").
7. The problem page, Status and Current assessment: the 1934, 1955 and
   Jutila–Ramachandra–Shorey claims are "accepted partial" claims "with
   refereed evidence", and the 2026 claim page is "pending" through L297 "at
   tier 0". **Accurate at the freeze** against the four claim pages. The
   Current assessment's statement that the bound of Jutila, Ramachandra and
   Shorey is "accepted on Problem 961's claim page" agrees with the Problem
   683 claim page's "Depends on" line; the Problem 961 page itself is outside
   the grader's read set.
8. The Lean source card, Standing (bears on premise 2): the statement-fidelity
   review's verdict is refutation-failed for each theorem, and a distinct
   fresh-context grader passed it, with two wording weaknesses needing no
   correction and one overstated Scope sentence. **Accurate** against the
   filed grade.

No absent or reversed ruling was found.

## Rulings on the report's findings and limits

- **E10 note 1 (premise page 2 drops s ≠ 1): resolved; no correction.** The
  report rightly left it open inside its read set. Mathlib proves
  `riemannZeta 1 ≠ 0`, so the one-line statement and description are exact,
  as the Lean card's filed fidelity grade also found.
- **E10 note 2 and defect 1 (Section 6's characterization of other claims):
  resolved.** Accurate against the claim pages (item 5 above). The card and
  claim-page sentences that Section 6 says it supports were also read: the
  card's Significance and the claim page's Covers paragraph state the range
  for k ≥ 9, its reach of order k²/log² k and the comparison with the two
  claims, and Section 6 proves each.
- **Side remark (Lemma 7's |Re(γ)| < ½): confirmed.** A typo in the source;
  it does not touch the interface.
- **The strict-form attack: confirmed.** The argument is correct. The claim
  does not assert the strict form, and the report proposes no change.
- **The gap at n = 55: confirmed** (threshold 27.1529 > 27). The claim never
  says every n ≥ 54 admits a k.
- **Defect 2 and limitation 2 (name resolution): narrowed.** Closed as far as
  reading can close it (weakest step 1). The toolchain pins, which the report
  could not read, are recorded in the Lean card's filed grade as
  `leanprover/lean4:v4.33.1` and `leanprover/lean4:v4.37.0-rc1`; this grader
  did not read the `lean-toolchain` files.
- **Limitation 1 (the unconditional form rests on the library's acceptance
  of the Lean theorem): upheld as stated.** This is the claim's actual
  dependence, and the card's description and standing show it. If that
  acceptance were withdrawn, L297 would be proved only under the Riemann
  hypothesis, and `docs/verification.md` "Grading and claim standing" would
  govern the consumer.
- **Limitation 3 (Theorem 5's proof only partly verified): upheld.** Reliance
  on a refereed external theorem with stated reading depth is what
  "Premises and source boundaries" allows.
- **Limitation 4: narrowed by the grader**, as ruled under note 2.
- **Limitation 5 (finite computation is a cross-check): upheld.**

## Disagreements with the report

None on the verdict, on any finding or on any limit. The grader differs from
the report on these details. None touches the verdict.

1. **The range-check description.** Section 1 of the report says that
   comparisons with an integer are made in floating point and redone in
   60-digit arithmetic when close, and that the program raises when it
   cannot separate them. That holds for the threshold comparisons. The
   Section 6 leg's other comparisons (the floor of k²/(4 log² k), the lower
   bound for N_k and the reach bound) are made in plain floating point with
   no fallback. The leg is a cross-check, so this changes nothing.
2. **"Quotations ... of the paragraph before it."** Item E10 says premise
   page 1's quotation of the paragraph before Theorem 5 matches word for
   word. The page restates that paragraph's display without quotation marks
   ("for every prime" for the paper's "for all primes"). The restatement is
   faithful.
3. **A locator.** Mathlib's definition is at lines 185 to 186; lines 182 to
   184, which the report's range includes, are its docstring and attribute.
4. **The two "assignment defects".** The report records them as defects; the
   grader rules them design limits of a blind read set and closes or narrows
   both. The report correctly says neither blocks the review.

## Grade

**PASS** for the claim L297.

The report's verdict, in full: **refutation-failed**. The report meets the
whole contract, with explicit verdicts on all 29 checklist rows; its attacks
are serious and correctly resolved; the reviewer was independent; and the
grader's own reading finds that the proof establishes the frozen statement
exactly as stated, with both premises supplied at the strength the proof
consumes. This grade accepts the verdict refutation-failed.

## Accepted judgment

**What is accepted.** As the pages stood at 2026-11-25T13:23:02Z, the proof
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_proof.md`
establishes the statement of
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_index.md`
exactly as stated:

- for all integers n and k with 1 + (22/25)√n log n ≤ k ≤ n/2, with the
  natural logarithm, C(n, k) has a prime factor p with n − k + 1 ≤ p ≤ n;
- consequently P(C(n, k)) ≥ n − k + 1 ≥ min(n − k + 1, k^{1+c}) for every
  c > 0;
- and every such pair satisfies the inequality of Problem 683, as its page
  reads it (non-strict, for 1 ≤ k ≤ n − 1), for every constant c > 0.

The verdict is **refutation-failed**. Under `docs/verification.md`
"Independence and the assignment", this PASS grade on a whole-claim review
under a refutation charge, with that verdict, is itself the acceptance for
tier 1.

The proof rests on two external premises, both supplied at the strength it
consumes: Theorem 5 of Carneiro, Milinovich and Soundararajan
(arXiv:1708.04122v2, §1.2), a refereed theorem read at claims checked and
proof partially verified; and the Lean theorem `riemannHypothesis`, accepted
in the library under the named exception of `docs/anatomy.md` "Tiers", whose
statement was read here against Mathlib's definition and found to give the
classical Riemann hypothesis.

**What it does not cover.**

- The proof of the Lean theorem, its build, its kernel checks, and the public
  verification records it is accepted on. The claim is unconditional exactly
  as far as the library's acceptance of that theorem.
- The parts of Theorem 5's proof listed as not verified, the computation
  behind (1.15), and the journal version.
- Problem 683 itself, which stays open; the instances with
  k < 1 + (22/25)√n log n; and any bound of the form k^{1+c}.
- The proof's Section 6 as a separate result. Its sentences were attacked and
  survive, and the grader checked each, but the tier covers the statement.
- The card's cut sections (Significance, Proof outline, How to verify) and
  the Bears-on rows, beyond the sentences checked under "Sentences that
  characterize a verifier's ruling".
- Any Lean proof of L297. The claim has none.

**Corrections.** None. No byte of the reviewed subject needs to change for
this grade, and the grade carries no condition, so nothing under "Grading and
claim standing" bears on whether it stays in force. The observation that the
source also uses its hypothesis at (6.4), which the subject's locators do not
name, needs no correction, because the discharge covers the whole hypothesis.

**How the card records this grade.** The card records tier 1, cites this
grade, and asserts no tier of its own. Its standing should give:

- the scope: a whole-claim review charged to refute, of the `statement:`
  field and the Statement section as they stood at 2026-11-25T13:23:02Z, with
  the two external premises at the reading depths above;
- the verdict, refutation-failed, written in full;
- the reviewer, an independent whole-claim reviewer in a fresh context
  charged to refute, and the grader, a distinct grader in a fresh context,
  each an instance of Claude Opus 5.5;
- the findings: no defect in the statement or the proof; premise page 2's
  one-line statement is exact because Mathlib proves `riemannZeta 1 ≠ 0`;
  the source's Lemma 7 has a harmless typo (|Re(γ)| for |Im(γ)|); the
  finite computations (n ≤ 10⁷ and 9 ≤ k ≤ 20000) are cross-checks, not
  coverage; and the claim is unconditional exactly as far as the library
  accepts the Lean theorem, whose proof this review did not read.

It should not strengthen any of these. In particular it should not say that
the Lean proof or Theorem 5's proof was verified here, or that the review
covered Problem 683 beyond the stated range.

## Filing notes

- **Where the record goes.** Under
  `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/`:
  - `verify/whole_statement/review.md` (the report) and
    `verify/whole_statement/grade.md` (this grade);
  - `verify/whole_statement/util/l297_arithmetic.py` and
    `verify/whole_statement/util/l297_range_check.py`, byte for byte (the
    reviewer's `review_support/` folder, filed as `util/` as in the Lean
    card's record);
  - `assets/whole_statement/assignment.md` and
    `assets/whole_statement/extraction/` (`index.txt` and the five files
    `01_card.txt` to `05_problem.txt`, the five byte for byte);
  - index pages for `evidence/`, `evidence/verify/` and
    `evidence/verify/whole_statement/`, which list each filing edit and state
    the roles, the exposure facts (the folder listing and the shared model
    family) and the ruling.

  The grading task is not named for filing.

- **Working-storage paths to replace** by the filed repository-relative path
  (line numbers as in working storage). Replacing them also removes a
  machine-local user name.
  - `review.md`: line 28 (the extraction folder); lines 87 and 95
    (`l297_arithmetic.py`, in the list and in its rerun command); lines 98
    and 108 (`l297_range_check.py`, in the list and in its rerun command).
    The shortened command at lines 111 to 114 may stay as written.
  - `assignment.md`: line 121 (the extraction folder); lines 195 and 197
    (the corpus checkout in the two `git show` commands, which becomes `.`,
    the repository root); line 556 (the report); line 563 (the support
    folder, filed as `util/`).
  - `extraction/index.txt`: lines 24, 36, 45, 60 and 71 (the five
    extraction files).
  - `grade.md`: the five paths under "What was graded", and the sentence
    after them, which then states that they are the filed paths.
- **The corpus commit.** `assignment.md` names the commit of this repository
  at lines 101, 195 and 197. Replace it by its UTC time, 2026-11-25T13:23:02Z,
  in the sentence of line 101, and by `<the commit of 2026-11-25T13:23:02Z>`
  in the two commands. The extraction files and the report name no corpus
  commit. The external commits and revisions in the assignment, the report
  and this grade stay; they are the external versions relied on.
- **Rerun commands after filing.** From the repository root:
  `python3 -I wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_arithmetic.py`
  (prints `PASS`, exits 0) and
  `python3 -I wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_range_check.py`
  (prints `PASS`, exits 0, about 5 seconds), with the failing inputs of the
  report's section 1. Neither program reads a file, so they run from any
  directory.
- **Standing to reconcile in the same change.** At the freeze these pages
  give L297 as tier 0 or as without independent review, and need updating
  when the tier is recorded:
  - the card: the front-matter `tier: 0`, and the Current standing paragraph
    ("Tier 0: the proof is author-recorded ..., without independent review
    or a Lean proof");
  - `wiki/problems/factorials_binomials/E0683/claims/2026_11_25_plasma_ai.md`:
    its description ("tier 0, author-recorded ... without independent
    review"), its Standing paragraph and its "Depends on" line ("(tier 0)");
    the generated line in `claims/_index.md` that repeats its description;
  - `wiki/problems/factorials_binomials/E0683/_index.md`: the Status
    paragraph ("through its native claim L297 at tier 0") and the Current
    assessment ("L297, at tier 0");
  - `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`,
    Bears on ("native claim L297, at tier 0");
  - `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`,
    Bears on ("its native claim L297 at tier 0").

  The generated ledger views follow from the card's front matter. The claim
  page's and the problem page's status fields follow their own rules, which
  this grade does not apply. Other pages not read here may also mention L297.

- **An observation outside the reviewed subject.** The card's cut "How to
  verify" section says that Section 6 proves consequences "that this card and
  the claim page state", including "the first instance". Neither the card nor
  the claim page states the first instance (54, 27); the card's Proof outline
  states only that the range is empty unless n ≥ 53. This is outside the
  reviewed text and the grade, and is flagged only.
