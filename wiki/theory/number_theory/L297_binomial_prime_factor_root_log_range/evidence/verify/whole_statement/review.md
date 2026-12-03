---
name: theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/review
title: "Whole-claim review of L297: a prime factor of binom(n, k) in [n - k + 1, n] when 1 + (22/25) sqrt(n) log n <= k <= n/2"
desc: |
  The reviewer's report of 2026-11-25 on L297's statement and proof as they
  stood at 2026-11-25T13:23:02Z: verdict refutation-failed, with two notes
  on source fidelity, two limits of the read set, two finite cross-checks
  kept under util/, and five limitations.
created: 2026-11-25T14:24:59Z
updated: 2026-11-26T21:44:44Z
---

# Whole-claim review of L297: a prime factor of binom(n, k) in [n - k + 1, n] when 1 + (22/25) sqrt(n) log n <= k <= n/2

***

## 1. Subject and independence

**Reviewer.** An independent whole-claim reviewer charged to refute the claim:
an instance of Claude Opus 5.5 (model id `claude-opus-5-5`), started in a fresh
context for this one review and given only its assignment. I took no part in
writing the claim, its proof, the premise pages or the problem page, and I have
not seen the context in which they were written. I have not seen any other
review or grade of this claim or of any sibling claim. A distinct grader grades
this report.

**Frozen subject.** The text of these corpus pages as they stood at the freeze,
2026-11-25T13:23:02Z (UTC committer time):

- `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_index.md`
  (the claim card)
- `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_proof.md`
  (the proof)
- `library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5.md`
  (premise page 1, the published theorem)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
  (premise page 2, the Lean theorem)
- `wiki/problems/factorials_binomials/E0683/_index.md` (the problem page)

The claim has no evidence folder at the freeze. I read the subject only through
the frozen extraction supplied in
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/assets/whole_statement/extraction/`
(files `index.txt`, `01_card.txt`, `02_proof.txt`, `03_premises.txt`,
`04_premise_standing.txt`, `05_problem.txt`). What I examined is that
extraction as supplied; the rules of my assignment did not let me compare it
with the repository, and I did not.

**Claim scope and convention.** The claim is the card's `statement:` field
together with the card's Statement section, which ends with the consequence
sentence on Problem 683. Logarithms are natural; $n,k$ are integers; $P(m)$ is
the largest prime factor of $m$. The proof page's conventions (its opening
paragraphs) and the problem page's Statement and Formulation paragraphs fix the
remaining notation. Section 2 restates the claim.

**External versions relied on.**

1. E. Carneiro, M. B. Milinovich and K. Soundararajan, "Fourier optimization
   and prime gaps", arXiv:1708.04122, version 2 (14 September 2018); journal
   reference Comment. Math. Helv. 94 (2019), no. 3, 533--568,
   doi:10.4171/CMH/467. Read at <https://arxiv.org/abs/1708.04122v2> and
   <https://arxiv.org/html/1708.04122v2>.
2. The Lean development <https://github.com/leanprover-community/riemann-hypothesis>:
   `src/Main.lean` and `lake-manifest.json` at the archive commit
   `40e56bab026552e089d7afcfeff08d2defb9c005` (20 November 2026; Lean `v4.33.1`,
   Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`) and at the
   cleanup commit `fcb6eac7534875d32d68030967e2deae6d686151` (25 November 2026;
   Lean `v4.37.0-rc1`, Mathlib revision
   `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`); and Mathlib's
   `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` at each of the two Mathlib
   revisions. All read at the `raw.githubusercontent.com` URLs of the
   assignment.

**Date of examination.** 2026-11-25 (UTC).

**Material allowed.** The assignment; the six extraction files; the two arXiv
pages above; the four Lean development files and two Mathlib files above; and
`docs/verification.md` in full and `docs/anatomy.md` sections "Tiers" and
"Claims", each printed by the one `git show` command of the assignment at the
freeze.

**Material actually read.** The assignment; the six extraction files in full;
`docs/verification.md` in full; the sections "Tiers" and "Claims" of
`docs/anatomy.md` (the command printed the whole page, and I read only those
two sections); the arXiv abstract page; of the arXiv HTML, §1, §5 and §6 in
full, the entries of the reference list that the proof and premise pages cite,
and of §2--§4 and §7 only the table of contents and opening lines; and the four
Lean development files and two Mathlib files in full. I read nothing else of
the corpus, of either repository, or of the web, and I ran no web search.

**Exposure.** None of excluded content. One fact for the record: a directory
listing of the review folder, made to find where to put my support file,
showed a file named `grading_task.md` beside the assignment. I saw only its
name and did not open it. My background knowledge predates the release of the
Lean development, so I had no prior knowledge of it; for its acceptance I rely
on the premise standing that the extraction gives (Section 6).

**Independent computation.** Two programs, kept beside this report in
`util/` (Python 3 standard library only; run here with Python
3.14.7):

- `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_arithmetic.py`
  prints the exact rational values of the products and squares in the proof's
  Sections 2 and 6, and 50-digit values of $\ln10$, $\ln2$, $e$, $e^2$ and of
  the threshold $1+\frac{22}{25}\sqrt n\ln n$ at $n=52,\ldots,56$. It also
  prints the values I use in Section 4 and Section 5. It asserts each
  inequality the review relies on and exits 1 if any is false; for example, a
  bound $\sqrt{52}>7.22$ in place of $7.21$ would fail, since
  $7.22^2=52.1284$. Rerun:
  `python3 -I wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_arithmetic.py`,
  which prints `PASS` and exits 0 (under a second).

- `wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_range_check.py`:
  for every integer $n\le10^7$ it finds the
  least $k$ allowed by the condition (R) of the statement and checks that
  $[n-k+1,n]$ holds a prime. It also checks that the first pair is $(54,27)$
  and, for $9\le k\le20000$, the range and reach sentences of the proof's
  Section 6. Comparisons with an integer are done in floating point and redone
  in 60-digit decimal arithmetic when the two lie within $10^{-6}$; the program
  raises if it still cannot separate them. Exit status 0 means every leg
  passed, 1 that a leg failed.
- Rerun commands (about 5 seconds each, from any directory):
  - `python3 -I wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_range_check.py`
    prints `PASS` and exits 0.
  - Failing inputs, which show that each leg can fail:
    `... l297_range_check.py --n-max 1000000 --k-max 2000 --constant 0.05`
    reports 227 windows without a prime, a first pair $(4,2)$ and 1992 failures
    of the reach sentence; `... --constant 2.0` with the same bounds reports a
    first pair $(688,344)$ and failures of the range sentence from $k=241$.
    Both exit 1.

These computations are cross-checks. They are not part of the proof, and I do
not count the range check as coverage of the statement beyond $n\le10^7$.

**Assignment defects and limits of the read set.**

1. The proof's Section 6, paragraph "Beyond the accepted partial claims",
   characterizes "the accepted claims of Erdős (1955) and of Jutila,
   Ramachandra and Shorey on the Problem 683 page". The extraction cuts that
   part of the problem page, so I cannot check this characterization, although
   section 1 of the assignment asks me to treat every assertion of the proof
   page. Those claims are not consumed: the proof says its Section 6 is not
   used by the statement, and I confirm that nothing in Sections 1--5 uses it.
   So no dependency row is missing for the statement. If those claims are
   native ledger rows, they are mentioned only for comparison. The same
   section's opening sentence refers to "sentences on the card and on the claim
   page", whose text the extraction also cuts.
2. The read set does not include the Lean development's module `Statements`,
   which `src/Main.lean` imports at both commits, nor its `lean-toolchain`.
   So I cannot confirm by reading that the identifier `RiemannHypothesis` in
   `src/Main.lean` resolves to Mathlib's definition, nor the toolchain versions
   that the assignment names. Section 4, step 1, gives the argument that
   narrows the first point to one fact outside the read set. Neither point
   blocks the review.

## 2. Restatement

Let $n$ and $k$ be integers such that
$1+\frac{22}{25}\sqrt n\,\ln n\le k\le n/2$. The left side is defined only for
$n\ge1$, so the condition can hold only there; in fact it first holds at
$(n,k)=(54,27)$. For every such pair:

1. some prime $p$ with $n-k+1\le p\le n$ divides $\binom nk$;
2. hence the largest prime factor satisfies $P(\binom nk)\ge n-k+1$, and, since
   $\min(n-k+1,k^{1+c})\le n-k+1$, also
   $P(\binom nk)\ge\min(n-k+1,k^{1+c})$ for every real $c>0$;
3. hence the pair satisfies the inequality of Problem 683,
   $P(\binom nk)\ge\min(n-k+1,k^{1+c})$, in the non-strict form and for the
   range $1\le k\le n-1$ in which the problem page reads the question, for
   every constant $c>0$, the same pair working for all $c$ at once.

The claim is unconditional. It rests on Theorem 5 of Carneiro, Milinovich and
Soundararajan, which assumes the Riemann hypothesis, and on the Lean theorem
`riemannHypothesis`, which the corpus accepts as a proof of it. It does not
claim to resolve Problem 683, says nothing about pairs outside the range, and
does not assert the strict inequality.

The card's title says the same as item 1. Its description says the same and
names the source theorem and the Riemann hypothesis as a theorem. The proof
page's title and description match the proof given.

## 3. Checklist

### 3.1 Erdos audit checklist

- **E1. Quantifiers and scope. Pass.** The statement is "for all integers
  $n,k$ satisfying (R)". There is no almost-all, no eventual form and no
  exceptional set. Theorem 5 holds for every real $x\ge4$; the paper covers
  $4\le x\le4\cdot10^{18}$ by the computation (1.15) and larger $x$ by its §6.
  I checked these boundary cases: $n\le0$ (the condition is undefined, so no
  pair); $1\le n\le52$ (Section 2: empty); $n=53$ (empty, since $k\ge27>26.5$);
  $n=55$ (also empty, as my computation found: $27.15>27$; the claim never
  says otherwise); $k=n/2$ exactly (then $p\ge n/2+1>k$ still holds); and the
  least $k$ for a given $n$ (then the window $[n-k+1,n]$ is shortest, and the
  bound $\frac{22}{25}\varphi(x)\le k-1$ still holds). "For every $c>0$" is
  checked per pair, and the inequality holds for every real $c$.
- **E2. Circularity. Pass.** The proof uses only Theorem 5, the Lean theorem
  and elementary facts. Neither input depends on L297 or on any statement
  about binomial coefficients. There is no induction.
- **E3. Model and convention changes. Pass.** Two transfers occur. (a)
  Mathlib's `RiemannHypothesis` is a statement about Mathlib's `riemannZeta`,
  which takes a finite value at $s=1$, and the paper uses the classical
  hypothesis. I checked that the first entails the second (Section 4, step 1).
  (b) Theorem 5 is stated for real $x$ and used at the integer $x=n-k+1$;
  restriction is harmless. The logarithm is natural in both the claim and the
  paper (Section 4, step 2).
- **E4. Finite and statistical overreach. Pass.** The only finite range in
  the proof, $1\le n\le52$, is handled exactly by concavity, not by sampling.
  Inside the source, the computation (1.15) is used exactly for its own range
  $4\le x\le4\cdot10^{18}$ as base coverage, and §6 covers the rest. No
  statistics are used. My own computation is labeled as a finite cross-check
  only.
- **E5. Uniformity. Pass.** The constant $\frac{22}{25}$ is the same for every
  $x\ge4$ in Theorem 5. The proof uses no constant that depends on $n$, $k$ or
  $c$.
- **E6. Extremal conclusions. Pass.** The statement has no extremal or
  sharpness sentence. The proof page's "first instance" sentence (no pair with
  $n\le53$; $(54,27)$ is one) is extremal in kind. I checked it in the claim's
  own coordinates with exact rational bounds: $7.28^2=52.9984$,
  $0.88\cdot7.28\cdot3.95=25.30528$, $7.35^2=54.0225$,
  $0.88\cdot7.35\cdot4=25.872$, $2.718^2=7.387524$, $7.387^2=54.567769$. I
  also confirmed it by computation in 60-digit arithmetic, where the threshold
  is $26.4357$ at $n=53$ and $26.7954$ at $n=54$.
- **E7. Consequences and composition. Pass.** Each consequence was attacked on
  its own (Section 5). The composition takes Theorem 5's one hypothesis and
  discharges it at full strength by the Lean theorem (Section 4, step 1). It
  takes Theorem 5's conclusion on its stated range, at $x\ge28$ (Section 4,
  step 2).
- **E8. Computation. Pass.** The subject contains no program. Its hand
  arithmetic (Section 2 and Section 6 of the proof) I rechecked exactly with
  rational arithmetic and 50-digit values: $\ln10=2.302585\ldots>2.302$,
  $\ln2=0.693147\ldots<0.6932$, $e=2.718281\ldots>2.718$,
  $e^2=7.389056\ldots<7.39$, $2(2.302)-0.6932+0.0392=3.95$,
  $0.04-0.04^2/2=0.0392$, $7.21^2=51.9841$, $0.88\cdot7.21\cdot3.95=25.06196$.
  All of these are exact. My range-check program fails loudly on an
  undecidable comparison, and it has failing inputs (Section 1).
- **E9. Reproduction. Not applicable to the subject.** The subject states no
  rerun command or coverage claim. The rerun commands of my two programs are in
  Section 1; both recompute everything from scratch on each run.
- **E10. Source and verdict fidelity. Pass, with two notes.** The quotations
  of Theorem 5, of the paragraph before it, and of the phrases "Assume the
  Riemann hypothesis", "assuming the Riemann hypothesis" (§6.1) and "plainly
  implies" (after (1.15)) match arXiv v2 word for word. The cited references
  match the paper's list: [34] Montgomery--Vaughan, Mathematika 20 (1973);
  [37] Oliveira e Silva--Herzog--Pardi, Math. Comp. 83 (2014) 2033--2060;
  [40] Trudgian, J. Number Theory 134 (2014) 280--292. The Lean declaration and
  the Mathlib definition quoted on premise page 2 match the files at both
  commits and both revisions. Note 1: premise page 2's one-line Statement and
  description drop the Lean hypothesis $s\ne1$. For the classical $\zeta$, which
  has a pole at $1$, the paraphrase is exactly the Riemann hypothesis. As a
  paraphrase of the Lean type, it is exact only if Mathlib's
  `riemannZeta 1` $\ne0$, which the read set does not show (the Mathlib file
  says only that "some values" are assigned there). The proof page states the
  Lean type with $s\ne1$ correctly, and nothing in the proof depends on this.
  Note 2: the characterization of the accepted partial claims in the proof's
  Section 6 cannot be checked inside the read set (Section 1, defect 1). The
  description of the Lean theorem's acceptance is standing text, which this
  review does not grade.

### 3.2 Canonical failure modes

- **F1. "Almost all" quietly upgraded to "all". Pass.** No almost-all
  statement appears in the claim, the proof or Theorem 5 as used.
- **F2. Induction that presupposes termination. Not applicable.** The proof
  uses no induction.
- **F3. Probabilistic or averaging heuristics presented as proofs. Pass.** None
  are used. The source's proof is an explicit-formula argument with explicit
  error terms, not a heuristic.
- **F4. Circular use of a statement equivalent to the claim. Pass.** See E2.
- **F5. Exceptional sets dropped from density arguments. Not applicable.**
  There is no density argument, and Theorem 5 has no exceptional set.
- **F6. Finite verification cited as more than base-case coverage. Pass.**
  The source's computation (1.15) is cited only for $4\le x\le4\cdot10^{18}$,
  its own range; §6 proves the rest. Section 2 of the proof is a proof, not a
  check.
- **F7. Convergence of a relaxed or averaged system standing in for the actual
  objects. Not applicable.** No relaxed or averaged system appears. The proof
  works with the actual primes and the actual binomial coefficient.

### 3.3 Named patterns

- **P1. Model-class transport instead of entailment. Pass.** The one place
  where two formalisms meet is the Lean `RiemannHypothesis` against the
  classical hypothesis. I checked entailment directly rather than relying on
  similar wording (Section 4, step 1).
- **P2. Uniformity over an infinite family asserted from finitely many
  instances. Pass.** No bound is verified on finitely many cases and then
  extended. The constant $\frac{22}{25}$ is proved uniform in $x$ by the
  source.
- **P3. Extremal claims audited in the claim's own units. Pass.** The only
  extremal sentence (the first instance) was checked in $(n,k)$ with exact
  rational bounds (E6).
- **P4. Consequence sentences are claim surfaces. Pass.** I attacked
  separately the sentence $P(\binom nk)\ge n-k+1$, the sentence
  $n-k+1\ge\min(n-k+1,k^{1+c})$ for every $c>0$, the Problem 683 sentence
  under the page's reading and under the stricter original reading, and each
  sentence of the proof's Section 6 (Section 5). All survive. The statement
  uses budget-style phrasing ("has a prime factor $p$ with ..."); it smuggles
  in no quantifier.
- **P5. Carry hypotheses actually used by a quantified argument. Pass.** The
  argument uses: $n,k$ integers; (R); $x\ge4$ for Theorem 5, which holds since
  $x\ge28$; and the Riemann hypothesis, which is discharged. No inventory or
  boundedness hypothesis is used. Every hypothesis the proof uses is stated or
  discharged.
- **P6. A composition inherits its unproved premises. Pass.** The composition
  consumes exactly Theorem 5 (a refereed published theorem, used as an
  external premise at reading depth "claims checked, proof partially
  verified") and the Lean theorem (accepted by the corpus on published
  verification records, statement checked here). No clause is left owed. The
  unconditional form of the claim inherits the acceptance of the Lean theorem
  (Section 7).
- **P7. Reproducibility notes are claims. Not applicable.** The subject holds
  no rerun instruction, pass-count line or harness-coverage statement. The
  premise pages' Read status paragraphs describe reading depth, not reruns.
- **P8. Verifier quotations are claims. Not applicable to this reviewer.** The
  card's standing text is outside my subject. The proof page's sentence that
  "the library accepts this theorem on the public verification records named
  on its source card" refers to records that I may not read. Under the rule,
  the grader or integrator checks such sentences.
- **P9. Verdict words spelled in full. Pass.** This report writes its verdict
  as refutation-failed, in full, everywhere it appears.
- **P10. Certified-bracket functions fail loudly. Not applicable to the
  subject.** The subject has no numeric routine. My range-check program raises
  when it cannot separate a threshold from an integer, and returns no capped
  value.
- **P11. A harness leg with no failing input is decoration. Not applicable to
  the subject.** The subject has no harness. Each leg of my range-check
  program was shown to fail on a named input (constants 0.05 and 2.0; Section
  1), and each assertion of my arithmetic program fails if its inequality is
  false.
- **P12. A gate that reads caches instead of re-running is defective. Not
  applicable.** The subject has no gate. My programs recompute their sieve and
  every comparison on each run and read no stored output.

## 4. Weakest steps

**Step 1. Discharging Theorem 5's hypothesis by `riemannHypothesis`.**

What the source needs: Theorem 5 assumes the Riemann hypothesis. Its §6
starts from Lemma 7, an unconditional explicit formula over the nontrivial
zeros $\rho=\frac12+i\gamma$ with $\gamma$ complex. It then uses the hypothesis,
"assuming the Riemann hypothesis" in §6.1, to take every $\gamma$ real. That is
what makes the summation by parts against the zero-counting function $N(x)$,
and the bound through $|f(\gamma)|$ in (6.5) and (6.9), valid. So the clause
consumed is that every zero of the classical $\zeta$ other than the trivial
zeros $-2,-4,\ldots$ has real part $\frac12$. (A side remark on the source:
Lemma 7 writes the strip condition as $|\mathrm{Re}(\gamma)|<1/2$ where
$|\mathrm{Im}(\gamma)|<1/2$ is meant. This does not touch the interface,
since under the hypothesis $\gamma$ is real.)

What the Lean theorem gives: `theorem riemannHypothesis : RiemannHypothesis`
is line 4 of `src/Main.lean` at the archive commit and line 46 at the cleanup
commit, the same name and the same written type at both. Mathlib's definition
is at lines 182--186 of `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, and is
identical at both Mathlib revisions (the two files differ only in their imports
and in the proofs of four lemmas):

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

The entailment, re-derived. In the same file, `riemannZeta` is
`hurwitzZetaEven 0` (line 121). It is differentiable at every $s\ne1$
(`differentiableAt_riemannZeta`, line 139), and it equals
$\sum_{n}1/n^{s}$ for $\mathrm{Re}\,s>1$ (`zeta_eq_tsum_one_div_nat_cpow`,
line 207). The classical $\zeta$ is analytic on $\mathbb C\setminus\{1\}$ and
equals the same series for $\mathrm{Re}\,s>1$. $\mathbb C\setminus\{1\}$ is open and connected,
so by the identity theorem the two functions agree on all of it. Now let
$\rho$ be a zero of the classical $\zeta$ that is not trivial. Then
$\rho\ne1$, because $1$ is a pole. So `riemannZeta` $\rho=0$; $\rho$ is not of
the form $-2(m+1)$ with $m\in\mathbb N$, which is exactly the set of trivial
zeros; and $\rho\ne1$. The Lean statement gives $\mathrm{Re}\,\rho=\frac12$.
Here `1 / 2` is real division, since `s.re` is real, so it means $0.5$ and not
natural-number division. The value Mathlib assigns at $s=1$ plays no part,
because the classical zeros never include $1$. So the Lean statement gives the
hypothesis in exactly the form the source uses, and (1.1) of the proof holds
for every real $x\ge4$ without hypothesis, given the acceptance of the Lean
theorem.

Residual limit. `src/Main.lean` has no `namespace` or `open` at either commit,
so its identifier `RiemannHypothesis` names a root-level constant, or an alias
that an imported module exports. Mathlib declares `RiemannHypothesis` at the
root, in the same module as `riemannZeta`. Lean forbids two constants with one
name, and it rejects an identifier that is ambiguous in a type. So if that
Mathlib module is in the import closure of `src/Main.lean` and the file
compiles, the type is Mathlib's definition. Whether the module is in that
closure (through `Statements`) is outside my read set. The premise standing
records that the Lean FRO and Mathlib Initiative joint statement certifies the
theorem's statement. I record this as a limit of reading depth, not as a gap
in the proof.

**Step 2. Specializing Theorem 5 at $x=n-k+1$.**

The source statement (§1.2 of arXiv v2) is: "Assume the Riemann hypothesis.
Then, for $x\geq 4$, there is always a prime number in the interval
$[x,\,x+\frac{22}{25}\sqrt{x}\log x]$." The interval is closed. Nothing
restricts $x$ to integers, and the proof treats $x$ as real.

The logarithm is natural. The paper does not say so in words, but its proof
forces it. In (5.6)--(5.7) the window $[x,x+c\sqrt x\log x]$ is written as
$[ae^{-2\pi\Delta},ae^{2\pi\Delta}]$ with
$4\pi\Delta=\log(1+c\log x/\sqrt x)$. The closing contradiction of §6.3 then
compares $\frac c2\log x$, from the window, with $\log(1/2\pi\Delta)$, from the
Riemann--von Mangoldt main term of Lemma 9, and that comparison only balances
with natural logarithms. The explicit formula (Lemma 6) also uses
$\Lambda(n)=\log p$ inside $\widehat h(\log n/2\pi)$. Had the base been $2$,
the theorem would give a longer window and the proof of L297 would not go
through. It is natural, as the claim assumes.

My re-derivation of the specialization. Let (R) hold. By step 3, $n\ge53$.
Since $k\le n/2$, $x=n-k+1\ge n/2+1\ge27.5$, so the integer $x$ is at least
$28\ge4$. Since $\varphi(t)=\sqrt t\ln t\ge0$ for $t\ge1$, (R) gives $k\ge1$,
so $x\le n$. Since $\varphi'(t)=(\ln t+2)/(2\sqrt t)>0$ on $[1,\infty)$, we get
$\frac{22}{25}\varphi(x)\le\frac{22}{25}\varphi(n)\le k-1$. So Theorem 5's
window $[x,x+\frac{22}{25}\varphi(x)]$ lies inside $[n-k+1,n]$, and it holds a
prime $p$. Then $p\ge n/2+1>k$, so $p$ divides none of $1,\ldots,k$ and so not
$k!$. But $p$ is one of the factors of $n(n-1)\cdots(n-k+1)=k!\binom nk$. By
Euclid's lemma, $p\mid\binom nk$. Each link is exact; the $+1$ in (R) is
exactly what absorbs the window's left end, since
$x+(k-1)=n$.

Composition with the source's proof. For $x\le4\cdot10^{18}$ the source rests
on (1.15) and states that this "plainly implies" the theorem. I re-derived
that step. For $11\le x\le4\cdot10^{18}$, let $q$ be the largest prime $\le x$.
The next prime is below $q+\ln^2q\le x+\ln^2x$, and $\ln^2x\le0.88\sqrt x\ln x$
because $\ln x/\sqrt x\le2/e<0.88$. For $4\le x<11$, the primes $5,7,11$ lie in
the windows, since $x+0.88\sqrt x\ln x$ is increasing and equals $6.44$, $8.17$
and $11.53$ at $x=4,5,7$. Only $x\ge28$ is used by L297.

**Step 3. Section 2: (R) forces $n\ge53$.**

This is the proof's only numerical arithmetic, and step 2 needs it for
$x\ge4$. (Strictly, step 2 needs only $n\ge6$, so the margin is wide.) Put
$\psi(t)=1+\frac{22}{25}\varphi(t)-t/2$. Since
$\varphi''(t)=-\ln t/(4t^{3/2})\le0$ on $[1,\infty)$, $\psi$ is concave there,
and on $[1,52]$ it is at least $\min(\psi(1),\psi(52))$. I checked the
derivatives by hand: $\varphi'=\frac{\ln t}{2\sqrt t}+\frac1{\sqrt t}$, and
the quotient rule gives $\varphi''$. Then $\psi(1)=\frac12$. For $\psi(52)$:
$7.21^2=51.9841<52$; $\ln52=2\ln10-\ln2+\ln1.04>4.604-0.6932+0.0392=3.95$,
using $\ln(1+t)\ge t-t^2/2$, which holds since both sides vanish at $0$ and
$\frac1{1+t}\ge1-t$; and $0.88\cdot7.21\cdot3.95=25.06196>25$. So
$\psi(52)>0.06>0$. The 60-digit value of the threshold at $n=52$ is
$26.0737>26$. So no integer $n$ in $[1,52]$ admits $k$, and since the
condition needs $n\ge1$, (R) forces $n\ge53$. The proof's Section 6 sharpens
this to $n\ge54$, which I checked under E6.

## 5. Strongest attack

**The strongest attack: break the Riemann-hypothesis interface.** Everything
in L297 except one link is elementary. The one link that could fail without a
visible arithmetic error is the claim that the Lean theorem supplies the
hypothesis that Theorem 5's proof consumes. I tried five ways to break it.

1. *The $s\ne1$ escape.* Mathlib gives `riemannZeta` a finite junk value at
   $s=1$, and the Lean statement excludes $s=1$. If the source needed a
   statement at $s=1$, the discharge would fail. It does not: the source's
   zeros are zeros of the classical $\zeta$, which has a pole at $1$.
2. *The wrong function.* If Mathlib's `riemannZeta` differed from the
   classical $\zeta$ off $s=1$, the Lean theorem would be about another
   function. It does not differ: they agree by the identity theorem, using the
   two Mathlib lemmas cited in Section 4, step 1.
3. *The wrong trivial-zero set.* If the excluded set were larger than
   $\{-2,-4,\ldots\}$, some nontrivial zero might be exempted. The set is
   exactly $\{-2(m+1):m\in\mathbb N\}$.
4. *Natural-number division in `1 / 2`.* That would make the Lean statement
   say $\mathrm{Re}\,s=0$. It is real division, since `s.re : ℝ`.
5. *A different theorem behind the same name, or a changed statement between
   the commits.* The written declaration is identical at both commits, and the
   Mathlib definition is identical at both pinned revisions, which the two
   `lake-manifest.json` files pin as stated (`rev` and `inputRev` equal to the
   assignment's revisions). The remaining question, whether the name resolves
   to Mathlib's definition, depends on one fact outside the read set (Section
   4, step 1). That fact is covered by the premise's standing, not by my
   reading.

The attack failed. The interface holds, with the residual limit stated.

**Other attacks attempted.**

- *Counterexample search.* The main assertion is equivalent to "for every
  pair in range, $[n-k+1,n]$ holds a prime", since any prime there exceeds
  $n/2\ge k$ and so divides $\binom nk$. The hardest $k$ for a given $n$ is
  the least one. For all $n\le10^7$ (9,999,946 values of $n$ admit some $k$)
  every such window holds a prime. This is evidence only; the proof covers all
  $n$.
- *Boundary of the range.* I attacked $n\le0$, $n\le53$, the isolated empty
  case $n=55$, $k=n/2$ with $n$ even, and the least $k$ (E1). None breaks the
  proof. The $+1$ in (R) is exactly what makes the window fit, as Section 4,
  step 2, shows.
- *The Problem 683 sentence under a stricter reading.* The problem page reads
  the question with a non-strict inequality, for $1\le k\le n-1$, and the card
  uses that reading. The pair satisfies it: $k\le n/2\le n-1$ for $n\ge2$, and
  $P\ge n-k+1\ge\min(n-k+1,k^{1+c})$. I tried Erdős's strict form
  $P>\min(n-k+1,k^{1+c})$, which would fail only if $P(\binom nk)=n-k+1$, and
  so only if $n-k+1$ is prime. The strict form also holds. Let $q=n-k+1$ and
  suppose $q$ is prime. Theorem 5 at $x=q+\varepsilon$,
  with $\varepsilon\to0^+$, puts the next prime $q'$ at most
  $q+\frac{22}{25}\varphi(q)\le q+\frac{22}{25}\varphi(n)\le q+k-1=n$. So $q'$
  lies in $(q,n]$, exceeds $k$, and divides $\binom nk$, giving $P>q$. So the
  sentence survives either reading. I note this only to record the attack.
  The claim does not assert the strict form, and I propose no change to it.
  I also checked the page's reasons for its reading. At $n=2^t$, $k=n-1$ the
  coefficient is $2^t$, so for $t\ge2$ we get $P=2=\min(2,k^{1+c})$ and the
  strict form fails. (At $t=1$ it holds, since then $k^{1+c}=1$; the page
  leaves $t\ge2$ implicit, which affects nothing here.) At
  $k=n$ the coefficient is $1$. For $n/2\le k\le n-1$, the Sylvester--Schur
  theorem applied to $\binom n{n-k}$ gives a prime factor above $n-k$, so the
  inequality holds. The page's citations of Erdős's paper and of
  erdosproblems.com are outside the read set.
- *The "for every $c>0$" quantifier.* Problem 683 asks for one constant $c$
  that works for all pairs. The claim says each pair satisfies the inequality
  for every $c>0$. That is true, and stronger per pair. It implies that for
  any fixed $c$ all pairs in range satisfy the inequality. It does not claim,
  and the card does not suggest, that Problem 683 is resolved.
- *The proof's Section 6 sentences, attacked on their own.*
  - First instance: verified (E6).
  - "For every $k\ge9$, every $n$ with $2k\le n\le k^2/(4(\log k)^2)$
    satisfies (R)": re-derived. We have $\sqrt n\le k/(2\ln k)$ and
    $\ln n\le2\ln k-2\ln(2\ln k)<2\ln k$, so $\sqrt n\ln n<k$. Then
    $1+0.88\sqrt n\ln n<1+0.88k\le k$, which needs $0.12k\ge1$, true for
    $k\ge9$. The range is nonempty exactly when $8(\ln k)^2\le k$. This first
    happens at $k=241$ ($8(\ln240)^2=240.3$, $8(\ln241)^2=240.7$), and
    $f(k)=k-8(\ln k)^2$ stays positive after that, since
    $f'(k)=1-16\ln k/k>0$ for $k\ge241$.
  - "Every pair satisfying (R) has $n<\frac{625}{484}k^2/(\log k)^2$":
    re-derived from $\frac{22}{25}\sqrt n\ln k<\frac{22}{25}\sqrt n\ln n\le k-1$.
  - "For each $k$ the admissible $n$ are consecutive from $2k$": true, because
    the threshold increases in $n$.
  - The two-sided bound on $N_k$: holds.
  - "Beyond the accepted partial claims": the arithmetic is correct. From
    $\ln\ln\ln k\ge1$ and $k\ge4(C+2)(\ln k)^4$ one gets
    $k^2/(4\ln^2k)\ge(C+2)k\ln^2k\ge Ck\ln^2k+k+1$, so
    $n=\lfloor k^2/(4\ln^2k)\rfloor\ge2k$ and $n-k>Ck\ln^2k$. The
    characterization of the other claims is unverifiable here (Section 1,
    defect 1).

  My program confirms the range, reach and $N_k$ sentences for
  $9\le k\le20000$. None of these sentences is used by the statement.

No attack produced a counterexample, a false step or an unproved
load-bearing step.

## 6. Premises

**Native corpus claims consumed: none.** The card's `depends_on` is `[]`.
Neither the card text nor the proof uses any native claim. The proof's
Section 6 mentions accepted partial claims on the Problem 683 page without L
numbers. I cannot tell whether they are native ledger rows, and in any case
they are mentioned for comparison only (Section 1, defect 1). There is no
batch acceptance order.

**External premise 1: Theorem 5 of Carneiro, Milinovich and Soundararajan.**

- Source and version: arXiv:1708.04122v2 (14 September 2018), whose abstract
  page gives the journal reference Comment. Math. Helv. 94 (2019), no. 3,
  533--568, and doi:10.4171/CMH/467.
- Statement and locator: §1.2, Theorem 5, quoted in Section 4, step 2.
- Hypothesis: the Riemann hypothesis. It is discharged by external premise 2
  (Section 4, step 1).
- Specialization and range used: integer $x=n-k+1$ with $28\le x\le n$, and
  only the conclusion $x\le p\le x+\frac{22}{25}\sqrt x\ln x$.
- Reading depth: **claims checked; proof partially verified.**
  - Claims checked: the theorem and the paragraphs before and after it,
    clause by clause, in the v2 HTML.
  - Proof partially verified: I read §6 in full and §5.1 for the set-up. I
    re-derived the reduction from (1.15) for $4\le x\le4\cdot10^{18}$,
    including $4\le x<11$. I located where the Riemann hypothesis is used. I
    checked the closing contradiction of §6.3 given (6.16), including
    $\log\bigl(\frac{\log2}4\log(4\cdot10^{18})\bigr)=2.0045\ge2$ and
    $1/J(F)=1/1.1405=0.8768<\frac{22}{25}$.
  - Not verified: the explicit estimates (6.9), (6.12)--(6.15); the numerical
    values $J(F)=1.1405\ldots$ and $\|F\|_1=0.83337\ldots$; Lemma 7's contour
    shift; and the computation behind (1.15). The journal version and v1 were
    not compared.
- Basis for reliance: a refereed published theorem, used as an exact external
  premise under `docs/verification.md`, "Premises and source boundaries".

**External premise 2: the Lean theorem `riemannHypothesis`.**

- Source and version: `src/Main.lean` of
  <https://github.com/leanprover-community/riemann-hypothesis>, at line 4 of
  commit `40e56bab026552e089d7afcfeff08d2defb9c005` and line 46 of commit
  `fcb6eac7534875d32d68030967e2deae6d686151`. Its type is the identifier
  `RiemannHypothesis`. Mathlib's definition is at lines 182--186 of
  `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` at revisions
  `0df444a360eaa60ab8c11dca51a86af692955474` and
  `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`; the two `lake-manifest.json`
  files pin exactly these revisions.
- Statement: quoted in Section 4, step 1.
- Hypotheses: none. It is a closed theorem.
- How it is used: to discharge premise 1's hypothesis, via the entailment of
  Section 4, step 1.
- Reading depth: **claims checked** (statement only).
  - I compared the declaration at both commits with Mathlib's definition at
    both revisions.
  - I did not read the proof. It is one term at each commit, to be read in
    full at the source, and its terms come from modules outside the read
    set.
  - I built nothing and replayed nothing.
  - Name resolution is limited as stated in Section 4, step 1.

**Premise standing, as `04_premise_standing.txt` gives it.**

- Premise page 1, Read status: "Claims checked: the theorem and the paragraph
  after it were read clause by clause at the HTML of arXiv v2; the proof in §6
  was read for where it uses the Riemann hypothesis and its other inputs, not
  checked line by line. The computation behind (1.15) was not checked, and
  neither v1 nor the journal version was compared. Nothing here is
  independently reviewed."
- Premise page 2, Read status: "Claims checked: the statement was read against
  Mathlib's definition of `RiemannHypothesis`; the proof was not read, and
  nothing was built here."
- Premise page 2, Standing: "Accepted on the public verification records named
  on the source card, without a rebuild or kernel replay here. The joint
  statement of the Lean FRO and the Mathlib Initiative certifies this
  theorem's statement and proof."

**Explicit assumptions used without proof in the subject.**

- Classical facts:
  - Euclid's lemma.
  - $n!/(n-k)!=k!\binom nk$.
  - A concave function on an interval is at least the smaller of its two
    endpoint values.
  - $\ln(1+t)\ge t-t^2/2$ for $t\ge0$ (proved in the text).
  - The derivatives of $\varphi$ (computed in the text).
  - $(\ln k)^2/k\to0$ and $(\ln k)^4/k\to0$, used in Section 6 only.
- Numerical constants: $\ln10>2.302$, $\ln2<0.6932$, $e>2.718$, and
  $e^2<7.39$ (Section 6 only). I confirmed all of them to 50 digits.
- Further facts that my interface argument uses: the classical $\zeta$ is
  analytic on $\mathbb C\setminus\{1\}$ with a pole at $1$; the identity
  theorem; and the Mathlib theorems `differentiableAt_riemannZeta` and
  `zeta_eq_tsum_one_div_nat_cpow`, taken at their stated types.
- Inside premise 1, by the source's own citation: the computation (1.15); the
  Montgomery--Vaughan inequality (6.10); and Trudgian's bound for $N(T)$ in
  Lemma 9.

**Conditional or unconditional.** The statement does not mention the Riemann
hypothesis. The card's description and the proof both say that the claim
rests on Theorem 5 under the Riemann hypothesis, taken as a theorem through
the Lean proof. So the dependence is visible on the card. The claim is
unconditional exactly as far as the corpus accepts that Lean proof, which the
corpus law ("Tiers") does by a named exception. If that acceptance were
withdrawn, L297 would become a statement conditional on the Riemann
hypothesis, with the same proof.

## 7. Verdict and limitations

**Verdict: refutation-failed.** The proof establishes the frozen statement
exactly as stated:

- every quantifier and the range (R), including its empty initial segment and
  its boundary cases;
- the prime factor in $[n-k+1,n]$;
- the inequality $P(\binom nk)\ge n-k+1\ge\min(n-k+1,k^{1+c})$ for every
  $c>0$;
- the closing sentence that every such pair satisfies the inequality of
  Problem 683, as the problem page reads it, for every constant $c>0$.

The premise interface holds: Theorem 5's statement, real variable, closed
interval, natural logarithm and range $x\ge4$ cover the use at $x\ge28$, and
the Lean statement entails the hypothesis in the form the source's proof
consumes. Every other assertion of the kept card text and of the proof page
that I could check inside the read set is correct.

Limitations:

1. The claim's unconditional form rests on the corpus's acceptance of the
   Lean theorem `riemannHypothesis` on published verification records. I did
   not read its proof, build it, or read those records, and my background
   knowledge does not cover that development.
2. I could not confirm by reading that `RiemannHypothesis` in `src/Main.lean`
   resolves to Mathlib's definition. That depends on the import closure
   through the unread module `Statements` (Section 4, step 1). The premise's
   standing covers it.
3. Theorem 5's proof was verified only in part (Section 6), and the
   computation behind (1.15) not at all. I rely on it as a refereed published
   theorem.
4. The characterization of other accepted claims in the proof's Section 6,
   and the card and claim-page sentences that Section 6 says it supports, are
   outside the read set and unverified. None of them is used by the
   statement.
5. My computation covers $n\le10^7$ and $9\le k\le20000$ only, and is a
   cross-check, not coverage.
