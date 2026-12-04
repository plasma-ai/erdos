---
name: theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/grade
title: "Grade of the whole-claim review of L298: large prime factors in intervals of length k beyond x^(2/3)"
desc: |
  PASS. The report meets the whole contract, its reviewer was independent,
  and the grader's own reading finds that the proof establishes the
  statement; the grade accepts the verdict refutation-failed, rules on
  findings F1 to F5, and gives one optional correction to the proof's
  description.
created: 2026-11-25T14:24:59Z
updated: 2026-12-04T04:48:48Z
---

# Grade of the whole-claim review of L298: large prime factors in intervals of length k beyond x^(2/3)

***

Grade: **PASS**. The report's verdict: **refutation-failed**.

## 1. Subject and independence

**Grader.** A grader in a fresh context, given only its grading task, distinct
from the claim's author, from the preparer who built the assignment and the
extraction, and from the reviewer who wrote the report. The grader wrote none
of the claim's pages, none of the assignment or the extraction, and none of
the report, and took no part in the review. The grader is an instance of
Claude Opus 5.5 (model id `claude-opus-5-5`). The grader is not blind: it read
the full frozen pages, including the text the extraction removed (the card's
Significance, Proof outline, How to verify and Current standing, and the cut
paragraphs of the premise and problem pages).

**Reviewer graded.** A reviewer in a fresh context, given only its assignment,
charged to refute, who took no part in the claim, its proof, the premise pages
or the problem pages; an instance of Claude Opus 5.5 (model id
`claude-opus-5-5`), as the report discloses.

**Dates and times (UTC).** The subject was frozen at 2026-11-25T13:23:02Z. The
extraction files were written at 13:37:56Z and its index at 13:40:39Z, the
assignment at 13:44:35Z, the reviewer's script at 13:51:34Z and the report at
13:56:58Z (file modification times). This examination ran on 2026-11-25 from
13:57:18Z to 14:12Z.

**What was graded.**

- The report:
  `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/review.md`.
- The reviewer's kept code:
  `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/util/l298_sanity.py`.
- The assignment:
  `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/assignment.md`.
- The extraction:
  `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/`
  (`index.txt`, `01_card.txt` to `06_problem.txt`).

**Reviewed subject.** These six pages of the corpus repository as they stood
at 2026-11-25T13:23:02Z:

- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index.md` (claim card)
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_proof.md` (proof)
- `library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md` (premise page)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md` (premise page)
- `wiki/problems/primes/E1184/_index.md` (problem page)
- `wiki/problems/factorials_binomials/E0685/_index.md` (problem page)

**External versions relied on.**

- J. Büthe, *Estimating $\pi(x)$ and related functions under partial RH
  assumptions*, arXiv:1410.7015v4 (journal reference Math. Comp. 85 (2016),
  no. 301, 2483–2498): the abstract page <https://arxiv.org/abs/1410.7015v4>
  (title, journal reference, the `[v4]` line of 25 May 2022) and the HTML page
  <https://arxiv.org/html/1410.7015v4>, Sections 1, 2 and 7, fetched once each
  on 2026-11-25 at 14:00Z, more than 3 seconds apart, with a generic
  User-Agent.
- C. Axler, *New estimates for some functions defined over primes*, Integers
  18 (2018), Paper A52, in the corpus's held transcription and held PDF (the
  journal edition; printed page 8 carries display (3.4)).
- B. Chahal, E. Elma, N. Fellini, A. Vatwani and D. N. T. Vo, *On the second
  Hardy–Littlewood conjecture*, arXiv:2503.02766v1, at its §1, display (1.8),
  with the definition of $\operatorname{li}$ there.
- The publisher's page for Schoenfeld's paper,
  <https://www.ams.org/journals/mcom/1976-30-134/S0025-5718-1976-0457374-X/>,
  was fetched once at 14:04Z and returned only a connection-verification
  page. It was not retried, and nothing was read from it.

**Read set.** The grading task; the assignment, the seven extraction files,
the report and the reviewer's script, in full. From the corpus at the freeze,
each by `git show <the commit of 2026-11-25T13:23:02Z>:<path>`: the six
subject pages in full; the listing of the claim's folder (`_index.md` and
`_proof.md` only); the two problems' claim pages
`wiki/problems/primes/E1184/claims/2026_11_25_plasma_ai.md` and
`wiki/problems/factorials_binomials/E0685/claims/2026_11_25_plasma_ai.md`; the
source cards of Schoenfeld's paper and of the Lean development; the Lean
card's `evidence/_index.md`, `evidence/verify/statement_fidelity/_index.md`
and `evidence/verify/statement_fidelity/grade.md` (its section on the
definitions reached, item S4, and its finding F1 on `riemannHypothesis`), with
the folder listings of `evidence/`, `evidence/verify/` and `evidence/assets/`;
the Axler card, transcription and PDF; the Chahal et al. card;
`docs/verification.md` in full; and `docs/anatomy.md` (its first lines, its
headings, and its sections "Claims", "Evidence" and "Tiers"). Of Chahal et
al.'s preprint, arXiv:2503.02766v1, its PDF and a transcription of it, which
the library does not hold, at the passages that check 6 below names.
Nothing else of the corpus, its history or the working storage was read.

**Grader's disclosures.**

- One command on the corpus had no path: `git show -s --format='%H %cI'` on
  the freeze commit, which printed only the commit id and commit time that
  the grading task already gives. It printed no file.
- Axler's held PDF is a Git LFS pointer at the freeze. Its bytes were obtained
  by `git lfs smudge`, with the LFS URL set to a closed local port so that no
  download could occur. The bytes match the size and digest the pointer records.
  The preprint was read in the PDF of arXiv:2503.02766v1.

- Background knowledge, from general training before June 2026: the usual
  statement of Schoenfeld's Corollary 1 (under the Riemann hypothesis,
  $|\pi(x)-\operatorname{li}(x)|<\frac1{8\pi}\sqrt x\log x$ for $x\ge2657$),
  Mathlib's definition `RiemannHypothesis`, and the classical facts the proof
  names. This agrees with the sources read and is not knowledge of this
  claim. The grader's training predates the Lean development's release, so
  it knows that development only from the corpus pages.
- The grader's context also held general working instructions (coding style,
  communication guidance) and a launching message of practical points that
  states it adds nothing about the mathematics. Neither carries anything
  about the subject.

**Checks run.** Each can be repeated from the files named.

1. *Extraction against the frozen pages.* A script split each extraction file
   (each page of the two two-page files) into kept blocks and
   `[Extraction cut:` markers, trimmed blank lines at block ends, and required
   each kept block to occur verbatim as consecutive lines of the frozen page,
   in order; it printed, for each marker, the frozen lines between the
   neighbouring kept blocks. All blocks were found verbatim and in order:
   card 55 lines, proof 446 of 452 lines (only six metadata lines removed),
   Schoenfeld page 64, Lean page 32, the two standing parts 9 and 5, each
   problem page 12. Every removal is the text its marker names.
2. *Rule copies.* A script compared, line for line, assignment lines 283–346,
   353–446, 453–480, 487–518, 525–529, 531–533 and 538–544 with
   `docs/verification.md` lines 423–486, 584–677, 875–902, 906–937, 555–559,
   578–580 and 962–968: the whole bodies of "Report contract — void if any
   part is missing", "Audit checklist — the canonical failure modes", the
   Erdos "Whole-claim report" and "Audit checklist", and the verdict-word
   sentences of "Grading and claim standing" and "Durable reports and current
   standing". All seven ranges are identical, and each section body ends where
   the next heading begins.
3. *Consumed ledger rows.* A search of the six frozen pages for native claim
   ids found only L298 in the card and proof; L296 and L297 occur only in the
   Lean page's "Bears on" rows, which the proof does not use.
4. *Report hygiene.* A search of the report and script for commit, tree or
   blob ids, hashes, and names of sessions, agents or tool harnesses found
   none, and found no trace of the cut text (no Hildebrand, Younis, forum
   posts, tier or status text).
5. *Rerun of the reviewer's script*, verbatim:
   `python3 -I wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/util/l298_sanity.py`. Same
   output as the report states (all 23 Part 1 checks ok; Part 2 normalized
   errors 0.5716 to 0.7906; Part 3 counts equal at all three $(n,k)$; "all
   checks pass"), exit 0, about 4 seconds.
6. *Sources.* Axler's transcription at lines 1–80, 200–254, 683–688 and
   730–736, with its list of headings, and display (3.4) on the held PDF's
   printed page 8, rendered as an image. A transcription of Chahal et al.'s
   preprint, arXiv:2503.02766v1, which the library does not hold, at the
   heading of §1, the definition of $\operatorname{li}$ in §1, display (1.8)
   in §1, the heading of the references and entry [19], and the text of
   display (1.8), of the definition of $\operatorname{li}$ and of the arXiv
   stamp (v1, 4 March 2025) in the preprint's PDF. Büthe's Sections 1, 2 and
   7, printed from the HTML page with each formula's LaTeX source.

7. *Own numerical spot checks* (not part of the finding): condition (2.1) at
   $L=\log x_0(\delta)$ for eight values of $\delta$ from $10^{-4}$ to
   $1/6-10^{-9}$ (margin at least 17.6); $13\sqrt2/(24\pi)=0.24384<1/4$;
   $\frac{12}{11}\cdot\frac94+\frac6{11}=3$ in exact rationals; and the
   Section 6 offset $\theta=(S-\int_1^Ag)\log x$ at $(x,k)=(10^{12},10^9)$,
   $(10^{15},10^{11})$ and $(10^{18},10^{13})$, which is $0.575$ each time,
   inside $[0,1]$ and near Euler's constant.

## 2. The assignment

1. **Refutation charge: met.** Section 1 charges the reviewer to refute, and
   directs separate attacks on the display, on (a) and (b) with their
   sentences naming Problems 1184 and 685, on each premise interface, and on
   every other sentence, titles and descriptions included. It says agreement
   is not the goal.
2. **Statement, conventions and consumed rows: met.** Section 2 names both
   forms of the statement, the titles and descriptions, the statement's own
   conventions and the problem pages' notation, and derives "none" for the
   consumed rows from the frozen bytes. Check 3 confirms "none".
3. **Exact subject: met.** Section 3.1 names the six paths, the freeze time
   and the pinned revision, and the extraction by path. By check 1, each kept
   passage is the frozen text unchanged and each removal is what its marker
   says. The cut follows item 3: the statement (the `statement:` field and the
   body's Statement section; the card has no Conventions or Scope paragraph),
   the proof in full, no evidence (the claim's folder holds only the card and
   the proof), the premise pages' statements, and their standing rows (the
   Schoenfeld page's "Read status." and the Lean page's "Standing"). The
   card's status, tier, Significance, Proof outline, How to verify and Current
   standing are cut. The extraction also keeps the card's title, description,
   `id` and `depends_on`, and the premise pages' titles, descriptions,
   "Source." paragraphs and the Schoenfeld page's "Proof pointer" and
   "Dependencies". I rule these within the cut: the titles and descriptions
   are claim surfaces the checklist requires attacking, `id` and `depends_on`
   carry no standing, and the premise text kept is statement and locator text
   of result pages, which item 3's rule for source and result pages lets
   travel. The problem pages are cut to their headings and statements, which
   is narrower than item 3 allows. The Lean page's "Read status." paragraph
   was cut; it describes the library's reading depth, and the page's standing
   row, its "Standing" section, travelled. Nothing outside the cut reached the
   reviewer: no standing, status, tier, history, roadmap, acceptance or review
   text of the claim, and no problem status or assessment.
4. **Complete checklist and contract: met.** By check 2, sections 4.1 to 4.5
   reproduce the rule text verbatim and completely.
5. **Durable home and preservation: met.** Section 5 names
   `evidence/verify/` and asks for the reasoning, code and inputs to be kept
   with the report and temporary work to stay outside. The filing subfolder
   `whole_statement/` that the grading task names is a filing detail, not a
   defect.
6. **Dependency standing: met.** Section 6 says no native claim is consumed and
   lists what the Premises part records for each external premise.
7. **Reproduction leg and second cycle: met.** Section 7 explains that neither
   applies: one claim, no code in the subject, no earlier cycle.

**Exclusions: met.** The assignment carries no plans, advocacy, sibling
verdicts, account of an earlier check of the claim, or explanation of why the
claim should be true. Its source locators are neutral. The premise standing
rows it supplies, including the Lean page's sentence on the joint
certification, are required by item 3; they concern the premises, not the
claim.

## 3. Contract, part by part

**Shared contract (`docs/verification.md`, "Report contract").**

- Subject block: present (§1): role and independence facts, the six paths and
  the freeze time, the claim scope and conventions, the code location and its
  rerun commands.
- Independence section: present (§1): separation from authorship, allowed and
  actually read material, that what was read is the frozen text, and exposure
  (none, with the allowed sentence of `docs/anatomy.md` "Tiers" and the
  heading list and preview of that page disclosed).
- (a) Restatement: present (§2), with every quantifier, the closed ranges, the
  unconditional form, the sequential reading of (a) and the uniform reading of
  (b).
- (b) Checklist: present (§3), 29 rows, listed below.
- (c) Weakest steps: present (§4), three, each re-derived with its
  composition.
- (d) Strongest attack: present (§5), with five pressure points and seven
  further attacks.
- (e) Dependencies: present (§6): no native claim, each external interface,
  reading depth, standing and explicit assumptions.
- Retained computation: present, with location, purpose, failing inputs and
  rerun command; rerun by the grader (check 5).

**Erdos whole-claim report.** Subject and independence (§1), Restatement (§2),
Checklist (§3), Weakest steps (§4), Strongest attack (§5), Premises (§6), and
Verdict and grading (§7: verdict, findings F1 to F5 and limitations, "Grading
is the grader's"): all present.

**Checklist rows.** Each row has an explicit verdict (pass, not present, not
applicable, or complied, some with a stated qualification) and a reason.

| # | Item | Report's verdict | Present |
|---|------|------------------|---------|
| E1 | Quantifiers and scope | pass | yes |
| E2 | Circularity | pass | yes |
| E3 | Model and convention changes | pass | yes |
| E4 | Finite and statistical overreach | pass | yes |
| E5 | Uniformity | pass | yes |
| E6 | Extremal conclusions | not applicable | yes |
| E7 | Consequences and composition | pass, with nits | yes |
| E8 | Computation | not applicable to the subject | yes |
| E9 | Reproduction | not applicable to the subject | yes |
| E10 | Source and verdict fidelity | pass, one sentence unverifiable, two limits | yes |
| C1 | "Almost all" upgraded to "all" | not present | yes |
| C2 | Induction presupposing termination | not applicable | yes |
| C3 | Heuristics as proofs | not present | yes |
| C4 | Circular use | not present | yes |
| C5 | Exceptional sets dropped | not present | yes |
| C6 | Finite verification overreach | not present | yes |
| C7 | Relaxed system for actual objects | not present | yes |
| P1 | Model-class transport instead of entailment | pass | yes |
| P2 | Uniformity from finitely many instances | not present | yes |
| P3 | Extremal claims in own units | not applicable | yes |
| P4 | Consequence sentences are claim surfaces | pass, with nits | yes |
| P5 | Carry hypotheses used | pass | yes |
| P6 | Composition inherits unproved premises | pass at the interface, with a limitation | yes |
| P7 | Reproducibility notes are claims | not applicable to the subject | yes |
| P8 | Verifier quotations are claims | not applicable to the reviewer | yes |
| P9 | Verdict words spelled in full | complied | yes |
| P10 | Certified-bracket functions fail loudly | not applicable | yes |
| P11 | Harness leg with no failing input | not applicable to the subject | yes |
| P12 | Gate reading caches | not applicable to the subject | yes |

The verdict is **refutation-failed**, one of the words the rules allow,
written in full each of the three times it appears. The report names its
subject by path and freeze time and names no corpus commit, tree or blob id
and no per-file hash; its placeholders `<freeze commit>` and `<commit>` name
none. Row P8 is the grader's check, made in section 5 below.

## 4. Independence and exposure ruling

**Independence upheld.** The reviewer worked in a fresh context from the
assignment alone, took no part in the subject, and is distinct from the
preparer (the extraction was cut before the assignment was written, and the
reviewer received only the assignment) and from this grader. That the
reviewer and the grader are instances of the same model does not bear on
independence, which rests on fresh, isolated contexts.

**Exposures, ruled immaterial by the content test.**

- The sentence of `docs/anatomy.md` "Tiers" on the Lean proof of the Riemann
  hypothesis is allowed material and says no more than
  `04_premise_standing.txt`.
- The heading list and the first 2 KB of `docs/anatomy.md`: I read the same
  bytes. They hold the repository layout and no text about the subject.
- Saving the whole transcriptions to scratch while opening only the listed
  ranges is the reading method the line locators require. The ranges read
  (Axler 60–76 and 205–249; in the transcription of Chahal et al.'s preprint,
  which the library does not hold, the definition of $\operatorname{li}$ and
  display (1.8) in §1 of arXiv:2503.02766v1) are the
  listed lines with their surrounding paragraphs; the extra Axler text is the
  proof of his Theorem 2 and Lemma 2, which say nothing about the claim.

- Background knowledge of Schoenfeld's Corollary 1 and of Mathlib's
  definitions is general mathematical knowledge, disclosed.

Nothing in the report could only have come from excluded material (check 4),
and neither the direction of its attacks nor the strength of its charge
followed any. The Lean source card's cut authorship paragraph says the
development's author found the proof "working with Claude"; the reviewer did
not see it, and the Lean development is an external premise accepted on
public records, not part of what this review assessed, so it is immaterial
here.

## 5. The grader's own finding

**Finding: the proof establishes the statement exactly as frozen**, from its
two external premises at their recorded standing. I re-derived every section.
The three weakest steps:

**(i) The external interface.** The proof consumes, for every real
$t\ge2657$, $|\pi(t)-\operatorname{li}(t)|<\frac1{8\pi}\sqrt t\log t$ with
$\pi(t)$ the number of primes $\le t$, used only through differences
$\int_u^v dt/\log t$ with $u\ge k\ge e^8>2657$ (Section 5: $u=x/a\ge x/A\ge
k$). At its sources:

- Axler, display (3.4), confirmed on the held PDF (printed page 8): "Under the
  assumption that the Riemann hypothesis is true", $<$, "for every $x\ge
  2{,}657$", citing "[33, Corollary 1]", with [33] Schoenfeld's paper (Math.
  Comp. 30 (1976), no. 134, 337–360); $\pi(x)$ is "the number of primes not
  exceeding $x$" (line 62) and $\operatorname{li}$ the principal value from 0
  (lines 72–74). Display (3.4) lies in §3.1 (lines 207–333).
- Chahal et al., display (1.8): "if the Riemann Hypothesis holds", $<$, "for
  $x\geqslant2657$ as shown by Schoenfeld [19]", with
  $\operatorname{li}(x)=\int_2^x du/\log u$; [19] is the same paper.
- Büthe, §1 states the bound with $\le$ for $x>2657$, "implied by the Riemann
  hypothesis [Sch76]"; §7 defines $\pi(x)=\sum_p\chi^*_{[0,x]}(p)$, and §2
  defines $\chi^*_A$ as 1 on the interior of $A$, $\frac12$ on its boundary and
  0 outside, so a prime at $x$ has weight $\frac12$, as the proof says. His
  Theorem 2, (7.2), proves $|\pi(x)-\operatorname{li}(x)|\le\frac{\sqrt
  x}{8\pi}\log x$ for $x>2657$ whenever the Riemann hypothesis holds for
  $0<\Im\rho\le T$ with $T\ge4.92\sqrt{x/\log x}$; the full hypothesis gives it
  for every $x>2657$.

So the consumed clause is stated by two restatements that cite Schoenfeld and
is a theorem of Büthe's refereed paper in the weaker form the proof also
handles. Schoenfeld's paper itself stays unread. The half-weight reading
changes $|\pi(t)-\operatorname{li}(t)|$ by at most $\frac12$, each $|E_a|$ by
at most 1, and $\sum|E_a|$ by at most $A\le x^{1/3-\delta}<x^{1/3}<k/(4L)$, as
$x^{1/3}>x^\delta\ge18L^2\ge4L$; (7.2) then holds with $\frac94$, which the
statement allows, since it leaves $C(\delta)$ free.

The hypothesis is discharged by `riemannHypothesis`, whose type the premise
page quotes as Mathlib's `RiemannHypothesis`. A nontrivial zero lies in the
open critical strip, so it is neither a negative even integer nor 1, and the
quoted proposition gives it real part $\frac12$. That Mathlib's `riemannZeta`
is the classical $\zeta$ on $\mathbb C\setminus\{1\}$, which the report records
as an assumption, is established in the Lean card's filed statement-fidelity
grade (item S4 and finding F1: `riemannZeta` is differentiable off 1 and
equals the Dirichlet series for $\operatorname{Re}s>1$, so the identity theorem
applies; `riemannZeta 1 ≠ 0`). That record, a fresh-context review with a
distinct grade, PASS, is the statement review that `docs/anatomy.md` "Tiers"
requires for the named exception under which the library accepts the theorem
on public verification records.

**(ii) The error budget at $x^{2/3}$ (Sections 2 and 5 to 7).** With
$L=\log x\ge(8/\delta)\log(8/\delta)$, $\phi(u)=\delta u-2\log u-\log18$ is
nondecreasing from $2/\delta$ and positive at $(8/\delta)\log(8/\delta)$, so
$x^\delta\ge18L^2$ and $L\ge12$. The decisive bullet:
$\sum_{a\le A}|E_a|<\frac1{4\pi}\sqrt{2x}\cdot\frac{13}{12}L\cdot2\sqrt{x/k}
=\frac{13\sqrt2}{24\pi}\frac{xL}{\sqrt k}$, and $k^{3/2}\ge x^{1+\delta}$ gives
$x/\sqrt k\le kx^{-\delta}$, so the sum is below $\frac14kLx^{-\delta}\le
k/(72L)$. This is exactly where $k\ge x^{2/3+\delta}$ is needed. The other
three error terms are $O(kx^{-\delta}/L)$. The main term rests on
$t\mapsto1/(t\log(x/t))$ decreasing on $[1,A]$ (derivative of $t\log(x/t)$ is
$\log(x/t)-1\ge\log k-1>0$), which gives $kS=k\log\frac{\log x}{\log
k}-k\eta+k\theta/L$ with $\theta\in[0,1]$ and $0\le\eta<2k/(x\log k)$. The
boundary cofactor $a=A+1$ is the only one above $A$ and contributes fewer than
$k^2/x$ primes. Representation (3.1) is exact because $k^2\ge x+k$. Total:
$<\frac{2k}{L}$.

**(iii) The composition of (b) (Section 9).** With $\delta=\epsilon/2$,
$x=n-k$ and $n\ge N_0(\epsilon)$: $n^\epsilon\ge4$, so $k\le n/4$, $x\ge
x_0(\delta)$, $x^{2/3+\delta}\le k\le x^{1-\delta}$, and (7.2) applies. A prime
$p>k$ divides $\binom nk$ exactly when it divides one member of
$\{n-k+1,\dots,n\}$, and at most one; with $k^2\ge n$ each member counted by
$N(x,k)$ has exactly one prime factor above $k$, so those primes number
$N(x,k)$. The shift $\log x\to\log n$ costs $\frac6{11}k/\Lambda$, the primes up
to $k$ at most $\frac32c_{\mathrm{Ch}}k/\Lambda$, Mertens at $n-1$ and $k$ at
most $(1+3c_M)/\Lambda$, and $\sum_{k<p<n}1/p\ge\epsilon/2$ turns the absolute
error into the relative error $\frac{2(C_1+C_2)}{\epsilon\log n}$, uniformly in
$k$. Under Büthe's reading (9.2) becomes $\frac{27}{11}+\frac6{11}=3$ with the
inequality strict, since (7.2) is strict.

**Part (a) and the consequence sentences.** $\delta=\frac12\min(\frac1\alpha-
\frac23,1-\frac1\alpha)\in(0,\frac1{12}]$ puts $k$ in
$[n^{2/3+\delta},n^{1-\delta}]$ eventually, $f(n,k)=N(n,k)$ exactly, and
$\log(\log n/\log k)\to\log\alpha=1-\rho(\alpha)$ on $(1,\frac32)$. (a)
answers Problem 1184's question affirmatively for exactly these $\alpha$; (b)
gives Problem 685's asymptotic, with relative error $O_\epsilon(1/\log n)$, on
the subrange $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$ of its range
$n^\epsilon<k\le n^{1-\epsilon}$. Neither sentence claims more. The card's and
the proof's titles hold; the proof's title is accurate even read literally,
since each counted $m$ has exactly one prime factor above $k$ and no such
prime divides two members.

**The classical inputs** (Euclid's lemma, Mertens' theorem with
$|r(t)|\le c_M/\log t$ for $t\ge2$, Chebyshev's bound for $t\ge2$, and
Dickman's $\rho=1-\log u$ on $[1,2]$) are standard and used only in their
stated forms.

**Row P8, verifier quotations.** At the freeze no sentence of the card, the
proof or the premise pages characterizes a verifier's ruling on L298; the
card's standing says "without independent review", which was true. The
proof's sentence that "the library accepts this theorem on the public
verification records named on its source card" matches the Lean card's
"Standing" section.

## 6. Rulings on the report's findings and limits

- **F1 (proof description): confirmed, a wording nit.** The description says
  the errors sum to $o(k/\log x)$, which is true of the prime-count errors, and
  that "the sum over the cofactors gives k log(log x / log k)". The main-term
  sum differs from that by $-k\eta+k\theta/\log x$, and $\theta$ does not tend
  to 0 (about 0.575 in check 7, near Euler's constant). Read as naming the main
  term, the sentence is loose, not false; the card's description and
  statement state the $O(k/\log x)$ error. No correction is required; an
  optional one is given in section 9.
- **F2 (constant in the proof's first sentence): confirmed, no effect.**
  $C(\delta)=2$ holds under the restatements' reading, which matches the
  corollary as Axler and Chahal et al. print it; under Büthe's reading the proof
  shows $\frac94$. The statement leaves $C(\delta)$ free.
- **F3 (Section 9 under Büthe's reading): confirmed.** The margin is exactly 3
  and the inequality stays strict. The proof's claim in Section 1 that "the
  conclusion survives this reading" holds for (b) too, though Section 9 does
  not say so.
- **F4 (range of $\epsilon$ in (b)): confirmed.** For $\epsilon>\frac16$ the
  range of $k$ is empty, and at $\epsilon=\frac16$ it holds at most one $k$.
  That part is vacuous, not false. Narrowing it would change the `statement:`
  field and make a new frozen subject, so no change is asked for.
- **F5 (Büthe's half weight): resolved; the proof's sentence is true.** The
  reviewer's read set held only Büthe's §1 and §7, so it could not see the
  definition of $\chi^*$. Büthe's §2 defines $\chi^*_A$ with value $\frac12$
  on the boundary of $A$, so $\pi(x)=\sum_p\chi^*_{[0,x]}(p)$ gives a prime at
  $x$ the weight $\frac12$.
- **"Assignment defects: none material", with the $\chi^*$ read limit:
  upheld.** The limit is a deliberate read-set boundary, now closed by F5.
- **Limit: unconditional only through `riemannHypothesis`: upheld.** The
  statement interface is now closed by the Lean card's filed record (section
  5); the proof of the Lean theorem is accepted only on the public
  verification records under the named exception, and neither this review nor
  this grade checks it.
- **Limit: Schoenfeld's paper unread: upheld.** The consumed clause is checked
  at two restatements, Axler's confirmed against the held PDF, and is a
  theorem of Büthe's refereed paper in the form the proof also handles.
- **Limit: numerical checks far below $x_0(\delta)$: upheld.** They are sanity
  checks; I reran them with the same output, and the finding does not rest on
  them.
- **Explicit assumption that `riemannZeta` is the classical $\zeta$ off 1:
  closed** by the Lean card's filed record.

## 7. Disagreements with the report

There is no disagreement on the verdict, the restatement, any checklist row,
any weakest step or attack, or any finding. Two points differ only in what
could be closed, and neither touches the verdict:

1. F5 is not an open limit: the sentence is true (section 6).
2. The assumption that Mathlib's `riemannZeta` agrees with the classical
   $\zeta$ on $\mathbb C\setminus\{1\}$ is established in the Lean card's filed
   statement-fidelity record, not only consistent with background knowledge.

## 8. Grade

**PASS.** The report's verdict: **refutation-failed**. The assignment meets
all seven items and the exclusions, the report meets the whole contract with
all 29 checklist rows, the reviewer was independent with no material
exposure, and the grader's own reading finds that the proof establishes the
statement.

## 9. Accepted judgment

**What the grade accepts.** Under `docs/verification.md`, this PASS on a
whole-claim review under a refutation charge, with the verdict
refutation-failed, is the tier-1 acceptance of L298. It accepts that the proof
in
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_proof.md`,
as it stood at 2026-11-25T13:23:02Z, establishes the statement of the card's
`statement:` field and Statement section at that time, exactly as stated:

- the displayed estimate, for every $\delta\in(0,\frac16)$, every real
  $x\ge x_0(\delta)$ and every integer $k$ with $x^{2/3+\delta}\le k\le
  x^{1-\delta}$, with $x_0(\delta)=(8/\delta)^{8/\delta}$ and $C(\delta)=2$
  (or $\frac94$ if Schoenfeld's bound is read in Büthe's form);
- part (a), for every fixed $\alpha\in(1,\frac32)$, and that it is the
  assertion of Problem 1184 for these $\alpha$;
- part (b), for every fixed $\epsilon\in(0,\frac13)$, uniformly in $k$, and
  that it is the asymptotic of Problem 685 for
  $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$;

together with the card's and the proof's titles and descriptions, subject to
F1. The acceptance rests on two external premises at their recorded standing:
Schoenfeld's Corollary 1 (Math. Comp. 30 (1976), 337–360), unread at the
source and checked at Axler's display (3.4), Chahal et al.'s display (1.8)
and Büthe's Theorem 2; and the Lean theorem `riemannHypothesis`, accepted by
the library under the named exception of `docs/anatomy.md` "Tiers", whose
statement has a graded fidelity review. If the library withdrew its acceptance
of `riemannHypothesis`, this record would no longer warrant the unconditional
statement; the reviewed argument would then show it only under the Riemann
hypothesis, which is a different statement.

**What it does not cover.** The proofs of either premise; the card's
Significance, Proof outline, How to verify and Current standing text (among
them the ranges attributed to Hildebrand and Younis and the forum posts); the
premise pages' "Bears on" rows; the problem pages' status and assessment text
and the two claim pages; Problem 1184 for $\alpha\ge\frac32$, and Problem 685
for $n^\epsilon<k<n^{2/3+\epsilon}$ or its second question. The numerical runs
are not part of the warrant.

**Corrections.** None is required. One optional correction, outside the
`statement:` field: in the proof's `desc`, replace

```
  cofactors gives k log(log x / log k).
```

with

```
  cofactors gives k log(log x / log k) + O(k / log x).
```

Made exactly so, and disclosed on the card as the place where the current
text differs from the reviewed text, it leaves this grade and the acceptance in
force. Any change to the `statement:` field, including the narrowing of F4,
makes a new frozen subject for which this record warrants no tier.

**How the card records this grade.** The card's Current standing should say,
without strengthening any part:

> Tier 1. A whole-claim review of 2026-11-25, by a reviewer in a fresh context
> charged to refute it (model: Claude Opus 5.5), examined the card's statement
> and the proof as they stood at 2026-11-25T13:23:02Z, with the two premise
> pages and the statements of Problems 1184 and 685, and returned the verdict
> refutation-failed. A distinct grader in a fresh context (model: Claude Opus
> 5.5) graded the report PASS
> ([evidence/verify/whole_statement/](evidence/verify/whole_statement/)). The
> review found no error in the statement or the proof. Its findings, none of
> which changes the verdict: the proof's description names the main term
> loosely, since the sum over the cofactors gives $k\log(\log x/\log k)$ only
> up to $O(k/\log x)$; the constant $C(\delta)=2$ holds in the restatements'
> reading of Schoenfeld's bound, and $\frac94$ in Büthe's reading, which the
> proof also covers, part (b) included; and in (b) the range of $\epsilon$
> above $\frac16$ is vacuous. The acceptance rests on two external premises at
> their recorded standing: Schoenfeld's Corollary 1, unread at the source and
> checked in Axler's and Chahal et al.'s restatements and against Büthe's
> Theorem 2; and the Lean theorem `riemannHypothesis`, which the library
> accepts on public verification records under the named exception of
> `docs/anatomy.md` "Tiers". Neither premise's proof was checked.

If the optional correction is made, the paragraph adds that the proof's
description differs from the reviewed text by that correction.

## 10. Filing notes

- File the report as
  `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/review.md`
  and this grade as `grade.md` beside it; the script as
  `evidence/verify/whole_statement/util/l298_sanity.py`, byte for byte; the
  assignment and the extraction (index and six files) under
  `evidence/assets/whole_statement/`.
- In the report, replace the working-storage paths: the extraction folder's
  path in §1, and the script's path and both rerun commands in §1 (the
  relative one becomes `python3 -I util/l298_sanity.py`, run from the
  record's folder). These paths also carry a local user directory name, which
  the replacement removes.
- In the assignment, replace the corpus commit in §3.1 and in the commands of
  §3.3 by "the commit of 2026-11-25T13:23:02Z", the working-storage paths in
  §§3.1, 3.4 and 5, and the corpus checkout path. In `extraction/index.txt`,
  replace the six absolute file paths. In this grade, replace the report,
  script, assignment and extraction paths of section 1 and the rerun command
  of check 5 by their filed paths. The scratch scripts of checks 1, 2, 6 and 7
  are not filed; the grade describes them.
- List every filing edit on the record's index page.
- Reconcile in the same change: the card's `tier` (0 to 1) and Current
  standing (section 9); the problem pages' "Status." paragraphs and Current
  assessment sentences, the two claim pages' descriptions, Standing and
  "Depends on" lines, and the Lean card's and the Lean result page's "Bears
  on" rows, each of which names L298 "at tier 0" or says it is without
  independent review.
- Flagged, outside this grade: the card has no `## Roadmap` section, which
  `docs/anatomy.md` "Claims" requires (one line suffices for a closed claim);
  and the Axler source card's consumed-statement list and read status do not
  record display (3.4) on printed page 8, on which the Schoenfeld result page
  now relies.
