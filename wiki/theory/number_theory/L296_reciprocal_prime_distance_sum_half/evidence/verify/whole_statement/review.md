---
name: theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/review
title: "Whole-claim review of L296: the sum of 1/(n - p) over primes p < n is at least 1/2 - o(1)"
desc: |
  The reviewer's report of 2026-11-25 on L296's statement and proof as they
  stood at 2026-11-25T13:23:02Z: verdict refutation-failed, with the explicit
  form C = 4 and n_0 = ceil(e^20), one wording nit on the count of Problem
  950's questions, and six limitations, chiefly on the two external premises.
created: 2026-11-25T14:24:59Z
updated: 2026-11-26T01:08:13Z
---

# Whole-claim review of L296: the sum of 1/(n - p) over primes p < n is at least 1/2 - o(1)

***

## 1. Subject and independence

**Reviewer.** An independent reviewer started in a fresh context for this one
review, an instance of Claude Opus 5.5 (model id `claude-opus-5-5`). I took no
part in writing the claim, its proof, the premise pages or the problem page, and
I have not seen the context in which they were written. The assignment was my
only instruction about the subject. I worked in isolation and contacted no one.
A grader distinct from me, from the claim's author and from the preparer of the
assignment grades this report; I do not grade it.

**Frozen subject.** The text of these five pages of the corpus repository as
they stood at its commit of 2026-11-25T13:23:02Z (the freeze):

- `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index.md`
  (the claim card)
- `wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_proof.md`
  (the proof)
- `library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md`
  (premise page)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
  (premise page)
- `wiki/problems/primes/E0950/_index.md` (the problem page)

I read this subject only through the supplied frozen extraction,
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/assets/whole_statement/extraction/`
(its `index.txt` and the files `01_card.txt` to `05_problem.txt`). What I read
is the extraction's text of those paths at the freeze; I made no comparison with
the pages themselves, which the assignment does not allow, and I took the
index's account of the cut as given. The card has no evidence folder and no
code.

**Claim scope and convention.** The claim is the card's `statement:` field
together with the card's Statement section. Logarithms are natural, $p$ runs
over primes, and $f(n)=\sum_{p<n}1/(n-p)$ for integers $n\ge2$, in the notation
of the problem page. No native corpus claim is consumed.

**External versions read.**

- Axler (2018), *New estimates for some functions defined over primes*,
  Integers 18 (2018), Paper A52, published 5 June 2018, in the corpus's held
  transcription
  `library/primes/axler_2018_new_estimates_some_functions_defined_over_primes/axler_2018_new_estimates_some_functions_defined_over_primes.md`
  at the freeze.
- Chahal, Elma, Fellini, Vatwani and Vo, *On the Second Hardy–Littlewood
  Conjecture*, arXiv:2503.02766v1 (4 March 2025), in a transcription of that
  version.
- Büthe, *Estimating $\pi(x)$ and related functions under partial RH
  assumptions*, arXiv:1410.7015v4 (25 May 2022), published in Math. Comp. 85
  (2016), no. 301, 2483–2498: the abstract page
  <https://arxiv.org/abs/1410.7015v4> and arXiv's HTML rendering of v4,
  <https://arxiv.org/html/1410.7015v4>.

**Date of examination.** 2026-11-25 (UTC).

**Material allowed.** As the assignment's section 3.3 lists it: the assignment;
the extraction index and its five files in full; the two transcriptions at the
listed lines and their immediate neighbourhood; Büthe's abstract page and,
in the HTML rendering, Section 1, Section 7 and the reference list;
`docs/verification.md` at the freeze in full; and `docs/anatomy.md` at the
freeze, sections "Tiers" and "Claims" only.

**Material actually read.**

1. The assignment, in full.
2. The extraction index and the five extraction files, in full.
3. `docs/verification.md` at the freeze, in full.
4. `docs/anatomy.md` at the freeze: the sections "Claims" and "Tiers". To find
   them I listed the page's heading lines; I read no other body text of it.
5. The Axler transcription at lines 1–12, 58–77, 238–249 and 730–735.
6. The Chahal et al. transcription at lines 1–5 (the title and authors),
   60–69 (the definition of $\operatorname{li}$ in §1), 123–136 (display (1.8)
   in §1) and 513–518 (reference [19]).
7. Büthe's abstract page: title, authors, abstract, comments, journal
   reference, DOI, subject classes and submission history.
8. Büthe's HTML rendering: the list of section headings (only to locate the
   permitted sections), Section 1, Section 7 and the reference list.

The assignment's commands name the freeze commit only by its time. To use them I
read one piece of metadata: the commit time of the checkout's current commit,
which is 2026-11-25T13:23:02Z. I read no log, blame, branch or commit message,
and made no search of the corpus.

**Exclusions and exposure.** I read no other corpus text: no claim page, no
library card, no review record, no working tree and no history. I did not read
Schoenfeld's paper or its corrigendum, the Lean development or Mathlib. I made
no web search and read nothing else about Problem 950, this claim, its proof or
the Lean development. Text seen beyond the listed parts, all of it only to
locate permitted parts: the heading lines of `docs/anatomy.md`, and the titles
of Sections 2 to 6 of Büthe's paper. A directory listing of the review folder,
made to confirm that the report path was free, showed the name of one other
file there, `grading_task.md`; I did not open it. None of this carries content
about the claim, its proof or its review. No excluded communication reached me.

**Code.** None kept. This is a mathematical review and its reasoning is in this
report. To print the permitted parts of the two arXiv pages I used a small
text-extraction aid, which performs no mathematical check and is not retained.
No file is kept under `review_support/`.

**Assignment defects.**

1. The assignment's read commands need the freeze commit, which it names only
   by its time, while it forbids reading the log. I resolved this by the single
   metadata read described above. No mathematical content was involved.
2. The assignment permits Büthe's Section 7 "for the counting convention of
   $\pi(x)$ used there". Section 7 writes
   $\pi(x)=\sum_p\chi^*_{[0,x]}(p)$ but does not define $\chi^*$; the
   definition lies outside the permitted parts. So the proof's remark that this
   count gives a prime at $x$ the weight $1/2$ cannot be confirmed within the
   read set. The remark is not load-bearing (section 6).
3. No omitted consumed native claim: I found none (section 6).

## 2. Restatement

For an integer $n\ge2$, let $f(n)$ be the sum of $1/(n-p)$ over all primes $p$
with $p<n$. A prime equal to $n$ is excluded, and $f(2)=0$. Logarithms are
natural. The claim asserts three things.

- **(A) Uniform lower bound.** There exist two numbers $C$ and $n_0$, depending
  on nothing, such that every integer $n\ge n_0$ satisfies
  $f(n)\ge\frac12-C\,\frac{\log\log n}{\log n}$. The bound is asserted for every
  such $n$, with no exceptional set.
- **(B) Consequence.** The limit inferior of $f(n)$ as $n\to\infty$ through the
  integers is at least $1/2$.
- **(C) Bearing on the problem (card's Statement section).** This limit
  inferior is the quantity that the first question of Problem 950 asks to equal
  $1$. The claim does not decide that question, nor the question about
  $\limsup f(n)$, nor whether $f(n)=o(\log\log n)$.

The statement carries no hypothesis. Its proof uses the Riemann hypothesis
through the second premise, which the corpus treats as a proved theorem. The
proof establishes (A) in an explicit form: every integer $n\ge e^{20}$ has
$f(n)>\frac12-\frac{4\log\log n}{\log n}$, so $C=4$ and
$n_0=\lceil e^{20}\rceil$ serve.

Problem 950, as `05_problem.txt` gives it, asks: is it true that
$\liminf f(n)=1$ and $\limsup f(n)=\infty$? Is it true that
$f(n)=o(\log\log n)$ for all $n$?

## 3. Checklist

Each row gives one verdict. **Pass** means the item was inspected against the
claim and proof and no failure was found. **Not present** means the failure
mode was looked for and does not occur. **Inapplicable** gives the reason the
item does not apply. Rows 1–10 are the Erdos audit checklist, rows 11–17 the
canonical failure modes, and rows 18–29 the named patterns.

### Erdos audit checklist

1. **Quantifiers and scope — Pass.** The claim asserts the bound for every
   integer $n\ge n_0$, and the proof proves it for every integer $n\ge e^{20}$,
   which is exactly every integer $n\ge\lceil e^{20}\rceil$. Lemma (2.1) is
   proved for every real $h\in[1,n/2]$ and every integer $n\ge5315$, with no
   exceptional $h$ or $n$; it is then used for all $h\in[H_0,n/2]$. The
   consequence is about the limit inferior, not the limit superior, and the
   card says so. The boundary case $n=5315$, $h=n/2$ gives $m=2657$ and
   $x_1=2657.5$, inside the premise's range.
2. **Circularity — Pass.** The proof assumes no bound on $f$ or on any
   reciprocal prime sum. Its inputs are an explicit prime-counting bound and the
   Riemann hypothesis, neither of which is equivalent to the claim. There is no
   induction.
3. **Model and convention changes — Pass.** The proof works with the actual
   counts $N(h)$ and an exact partial-summation identity, not an averaged model.
   The three convention gaps between the premise's restatements are closed by
   the proof's own choices: the premise is applied only at half-integers, where
   every convention for $\pi$ gives the same value; only differences of
   $\operatorname{li}$ enter, so its base point cancels; and the strict
   inequality is not needed (section 4, step 1). The change from Mathlib's
   formulation of the Riemann hypothesis to the classical one is made by
   entailment, not by similarity of wording (section 4, step 1).
4. **Finite and statistical overreach — Not present.** No finite case and no
   heuristic or average is used as proof; the argument is deductive for every
   $n\ge e^{20}$.
5. **Uniformity — Pass.** $C=4$ and $n_0=\lceil e^{20}\rceil$ are absolute.
   Schoenfeld's constant $1/(8\pi)$ and threshold $2657$ are absolute. Each
   numerical bound in the constant $B$ holds for every $L\ge20$, either because
   the term is monotone in $L$ or because the bound uses only $L\ge20$. The only
   exchange of sum and integral is over finitely many primes.
6. **Extremal conclusions — Pass.** The only extremal sentence is (B). In the
   claim's own units, (A) gives $f(n)\ge\frac12-4\frac{\log\log n}{\log n}$ for
   all $n\ge n_0$, and the right side tends to $1/2$, so
   $\liminf f(n)\ge1/2$. The claim asserts no attainment and no sharpness.
7. **Consequences and composition — Pass.** (B) follows from (A) on its own
   (row 6). (C) was checked against the exact questions of `05_problem.txt`
   (section 5, attack 4); it is accurate, with one wording nit. The composition
   consumes exactly two external clauses: the bound (1.1) at two half-integer
   points per interval, and the Riemann hypothesis to discharge (1.1)'s
   hypothesis. Each is supplied at the strength used (section 6).
8. **Computation — Inapplicable.** The proof uses no computation; its numerical
   facts ($e^3>20$, $e^{0.7}>2$, $e^2<7.4$, $e>2$) are elementary, and I checked
   them by hand (section 6).
9. **Reproduction — Inapplicable.** The subject states no rerun command or
   coverage claim, and the card has no evidence folder.
10. **Source and verdict fidelity — Pass, with one unconfirmable remark.** The
    quotations "Under the assumption that the Riemann hypothesis is true"
    (Axler, line 242) and "if the Riemann Hypothesis holds" (Chahal et al.,
    line 127) are verbatim. Both restatements give $<$, the constant
    $1/(8\pi)$ and $x\ge2657$, and cite Schoenfeld's 1976 paper (Axler's [33],
    line 733, as "[33, Corollary 1]"; Chahal et al.'s [19], line 516, without a
    label). Axler's $\pi(x)$ counts primes not exceeding $x$ (line 62), and his
    $\operatorname{li}$ is the principal value from $0$ (lines 72–74); Chahal
    et al.'s $\operatorname{li}$ starts at $2$ (lines 63–67). Büthe's
    introduction states the bound with $\le$ for $x>2657$, citing [Sch76],
    which is Schoenfeld's paper. The proof's remark that Büthe's Section 7
    count gives a prime at $x$ the weight $1/2$ uses $\chi^*$, which Section 7
    does not define; I could not confirm it, and nothing rests on it. The
    subject contains no verifier quotation.

### Canonical failure modes

11. **"Almost all" quietly upgraded to "all" — Not present.** No density or
    almost-all statement is used; (2.1) holds for every $h$ in its range and
    every $n\ge5315$.
12. **Induction that presupposes termination — Inapplicable.** The proof has no
    induction.
13. **Probabilistic or averaging heuristics presented as proofs — Not
    present.** The integral $\int N(h)h^{-2}\,dh$ is an exact identity for the
    actual counts, not an average.
14. **Circular use of a statement equivalent to the claim — Not present.** See
    row 2.
15. **Exceptional sets dropped from density arguments — Inapplicable.** There
    is no density argument.
16. **Finite verification cited as more than base-case coverage —
    Inapplicable.** There is no finite verification.
17. **Convergence of a relaxed or averaged system standing in for the actual
    objects — Inapplicable.** No relaxed or averaged system is used; every
    bound is on $N(h)$ itself.

### Named patterns

18. **Model-class transport instead of entailment — Inapplicable, with the
    analogous check done.** No axiom system or certificate class is
    classified. The one transfer between formulations, Mathlib's
    `RiemannHypothesis` to the classical hypothesis the restatements assume, is
    checked by entailment (section 4, step 1).
19. **Uniformity over an infinite family asserted from finitely many instances
    — Not present.** No constant is verified on finitely many $n$ and then
    claimed for all; every bound is proved for all $n\ge e^{20}$.
20. **Extremal claims are audited in the claim's own units — Pass.** See row
    6.
21. **Consequence sentences are claim surfaces — Pass.** (B) and (C) were
    attacked separately from the display (section 5, attack 4). The phrasing
    "Consequently $\liminf f(n)\ge1/2$" states exactly what is proved and
    smuggles no quantifier.
22. **Carry hypotheses actually used by a quantified argument — Pass.** The
    hypotheses used are $n\ge5315$ for (2.1), $1\le h\le n/2$, $0<a<b$ for
    (3.1), and $n\ge e^{20}$ for section 4, each stated where used. The proof's
    closing sentence lists the three uses of $n\ge e^{20}$, and the list is
    complete. The Riemann hypothesis is not a hypothesis of the claim; it is
    discharged by the second premise. That reliance is stated in the proof
    page's description and section 1, not in the card's kept Statement
    (section 7, limitation 2).
23. **A composition inherits its unproved premises — Pass, with the premises
    recorded.** The two consumed external clauses are stated exactly in
    section 6 with their hypotheses, ranges and reading depth. Neither is
    proved in this review; both stand as external premises under the corpus's
    rules, which section 6 records.
24. **Reproducibility notes are claims — Inapplicable.** The subject contains
    no rerun instruction, pass count or harness-coverage line.
25. **Verifier quotations are claims — Inapplicable to this reviewer.** The
    kept subject quotes no verifier ruling; the card's standing text, where
    such quotations would sit, is outside my subject, and the rule assigns this
    check to the grader or integrator. The second premise's standing
    characterizes an external verification record; I could not check it, as
    section 6 records.
26. **Verdict words spelled in full — Pass.** This report writes its verdict in
    full.
27. **Certified-bracket functions fail loudly — Inapplicable.** No numerical
    routine is used.
28. **A harness leg with no failing input is decoration — Inapplicable.** There
    is no harness.
29. **A gate that reads caches instead of re-running is defective —
    Inapplicable.** There is no gate.

## 4. Weakest steps

Throughout, $n$ is an integer, $L=\log n$, $N(h)$ is the number of primes $p$
with $n-h\le p\le n-1$, $H_0=\sqrt n\,L^3$ and $E_n=\sqrt n\,L/(4\pi)$, as in
the proof.

### Step 1: the interface to Schoenfeld's corollary and its hypothesis

What section 2 of the proof consumes is this: for each integer $n\ge5315$ and
each integer $m$ with $1\le m\le n/2$, put $x=n-m-\frac12$ and $y=n-\frac12$;
then $|\pi(t)-\operatorname{li}(t)|<\frac1{8\pi}\sqrt t\log t$ at $t=x$ and at
$t=y$. I re-derived that the stated premise supplies exactly this.

- **Range.** $x\ge n-\frac n2-\frac12=\frac{n-1}2\ge2657$ for $n\ge5315$. Since
  $x$ is a half-integer, in fact $x\ge2657.5$, and $y>x$. So both points lie in
  the range of all three restated forms: $x\ge2657$ (Axler, Chahal et al.) and
  $x>2657$ (Büthe). In section 4, where $n\ge e^{20}$, both points exceed
  $2.4\cdot10^8$.
- **Counting convention.** No integer, so no prime, sits at a half-integer.
  Counting primes $\le t$, primes $<t$, or giving a prime at $t$ the weight
  $1/2$ all give the same value at $t=x$ and $t=y$. The primes in $[n-m,n-1]$
  are exactly the primes in $(x,y]$, so this count is $\pi(y)-\pi(x)$ under any
  of these conventions.
- **Base point of $\operatorname{li}$.** Both points exceed $1$, so under either
  definition (principal value from $0$, or integral from $2$),
  $\operatorname{li}(y)-\operatorname{li}(x)=\int_x^y dt/\log t$. Subtracting
  the two instances cancels the base point. The proof therefore needs (1.1)
  under one fixed definition only, and it does not need to know which is
  Schoenfeld's.
- **Strictness.** If only Büthe's non-strict form held, the count would satisfy
  $|N-\int_x^y dt/\log t|\le\frac1{8\pi}(\sqrt x\log x+\sqrt y\log y)$, and the
  right side is still strictly below $\frac2{8\pi}\sqrt n\log n=E_n$ because
  $\sqrt t\log t$ is increasing and $y<n$. So (2.1) is unchanged.
- **Hypothesis.** The restatements assume the Riemann hypothesis. The classical
  hypothesis says that every zero of the meromorphic function $\zeta$ other
  than $-2,-4,-6,\ldots$ has real part $1/2$. The premise page quotes Mathlib's
  definition: every $s$ with `riemannZeta s = 0`, not of the form $-2(k+1)$ for
  a natural $k$, and with $s\ne1$, has $\operatorname{Re}s=1/2$. Entailment:
  take a zero $\rho$ of $\zeta$ that is not trivial. Then $\rho\ne1$, because
  $\zeta$ has a pole at $1$. Granted that Mathlib's `riemannZeta` equals $\zeta$
  on $\mathbb C\setminus\{1\}$, `riemannZeta` vanishes at $\rho$, and Mathlib's
  statement gives $\operatorname{Re}\rho=1/2$. So Mathlib's hypothesis implies
  the classical one. The value Mathlib gives at $s=1$ plays no part in this
  direction, so the proof's remark about it is harmless and not load-bearing.
  Any narrower formulation, such as "zeros in the critical strip lie on the
  critical line", follows a fortiori.

**Composition.** This step supplies the two-point inequality that section 2
uses and nothing more. No other clause of either premise is consumed.

### Step 2: prime counts in backward intervals, (2.1)

Fix an integer $n\ge5315$ and a real $h\in[1,n/2]$, and let $m=\lfloor h\rfloor$.
A prime $p\le n-1$ has $n-p$ a positive integer, so $n-p\le h$ holds exactly
when $n-p\le m$. Hence $N(h)$ is the number of primes in $[n-m,n-1]$, which is
$\pi(y)-\pi(x)$ with $x,y$ as in step 1. By step 1,

$$
\Bigl|N(h)-\int_x^y\frac{dt}{\log t}\Bigr|
<\frac1{8\pi}\bigl(\sqrt x\log x+\sqrt y\log y\bigr)
<\frac{2\sqrt n\log n}{8\pi}=E_n,
$$

because $t\mapsto\sqrt t\log t$ has derivative $(\log t+2)/(2\sqrt t)>0$ for
$t\ge1$ and $x<y<n$. The interval $[x,y]$ has length $m$ and lies in
$[\frac{n-1}2,n)\subset[\frac n4,n)$ for $n\ge2$, so on it
$L-2\log2\le\log t<L$, with $L-2\log2>0$ since $n>4$. Therefore
$\frac mL<\int_x^y\frac{dt}{\log t}\le\frac m{L-2\log2}$. With $h-1<m\le h$:

- lower side: $N(h)>\frac mL-E_n>\frac{h-1}L-E_n$;
- upper side: $N(h)<\frac m{L-2\log2}+E_n\le\frac h{L-2\log2}+E_n$.

This is (2.1), for every real $h\in[1,n/2]$.

**Composition.** Section 4 uses (2.1) only for $h\in[H_0,n/2]$. That interval
lies in $[1,n/2]$ when $H_0\ge1$ (clear) and $H_0<n/2$. The second condition
says $2L^3<\sqrt n$, that is $g(L)=\frac L2-3\log L-\log2>0$. Since
$g'(L)=\frac12-\frac3L>0$ for $L>6$, and
$g(20)=10-3\log20-\log2\approx0.320>0$, it holds for all $L\ge20$.

### Step 3: partial summation, the direction of each bound, and the constant

**Identity (3.1).** For $0<a<b$ and a distance $d\in(a,b]$,
$\frac1d=\frac1b+\int_a^b\mathbf 1[d\le h]\,h^{-2}\,dh$, because
$\frac1d-\frac1b=\int_d^bh^{-2}\,dh$. Sum over the finitely many primes with
$n-p\in(a,b]$. Since $N(h)$ counts the primes with $1\le n-p\le h$, and $a>0$
excludes $p\ge n$, there are $N(b)-N(a)$ such primes, and for $h\in[a,b]$
exactly $N(h)-N(a)$ of them have $n-p\le h$. So the sum is
$\frac{N(b)-N(a)}b+\int_a^b\frac{N(h)-N(a)}{h^2}\,dh$, and using
$\int_a^bN(a)h^{-2}\,dh=N(a)(\frac1a-\frac1b)$ this equals
$\frac{N(b)}b-\frac{N(a)}a+\int_a^b\frac{N(h)}{h^2}\,dh$. This is an exact
identity.

**Direction of each bound.** Let $n\ge e^{20}$. Every term of $f(n)$ is
positive, so $f(n)\ge S$, the sum over primes with $H_0<n-p\le n/2$. By (3.1),
$S=\frac{N(n/2)}{n/2}-\frac{N(H_0)}{H_0}+\int_{H_0}^{n/2}\frac{N(h)}{h^2}\,dh$.
The first term is non-negative and is dropped. The second is subtracted, so it
needs an upper bound for $N(H_0)$; the proof uses the upper side of (2.1),
giving $\frac{N(H_0)}{H_0}<\frac1{L-2\log2}+\frac{E_n}{H_0}$. The third is
added, so it needs a lower bound for $N(h)$; the proof uses the lower side.
With $J=\int_{H_0}^{n/2}h^{-2}\,dh=\frac1{H_0}-\frac2n\in(0,\frac1{H_0}]$ and
$\int_{H_0}^{n/2}\frac{h-1}{h^2}\,dh=\log\frac n{2H_0}-J$,

$$
\int_{H_0}^{n/2}\frac{N(h)}{h^2}\,dh
\ge\frac1L\Bigl(\log\frac n{2H_0}-J\Bigr)-E_nJ
\ge\frac1L\Bigl(\log\frac n{2H_0}-\frac1{H_0}\Bigr)-\frac{E_n}{H_0}.
$$

Each side of (2.1) is used in the right direction.

**Assembly.** $\log\frac n{2H_0}=L-\log2-\frac L2-3\log L=\frac L2-3\log L-\log2$;
$\frac{2E_n}{H_0}=\frac{2\sqrt nL}{4\pi\sqrt nL^3}=\frac1{2\pi L^2}$; and
$\frac1{LH_0}=\frac1{\sqrt nL^4}$. So

$$
f(n)>\frac12-\frac{3\log L+\log2}L-\frac1{L-2\log2}-\frac1{2\pi L^2}
-\frac1{\sqrt nL^4}=\frac12-\frac{3\log L+B}L,
$$

with $B=\log2+\frac L{L-2\log2}+\frac1{2\pi L}+\frac1{\sqrt nL^3}$, which is
(4.1).

**The constant.** For $L\ge20$: $\log2<0.7$;
$\frac L{L-2\log2}=1+\frac{2\log2}{L-2\log2}<1+\frac{1.4}{18.6}<1.076$;
$\frac1{2\pi L}\le\frac1{40\pi}<0.008$; and $\sqrt nL^3\ge8000\,e^{10}$, so the
last term is below $10^{-7}$. Hence $B<1.8$; at $L=20$ it is about $1.776$, and
it decreases in $L$. Since $\log L\ge\log20>2>B$ (because $e^2<7.4<20$),
$3\log L+B<4\log L$, and

$$
f(n)>\frac12-\frac{4\log\log n}{\log n}\qquad(\text{every integer }n\ge e^{20}).
$$

This gives (A) with $C=4$ and $n_0=\lceil e^{20}\rceil$, with a strict
inequality, which is stronger than the stated $\ge$.

## 5. Strongest attack

### Attack 1 (strongest): the external premise is not what the proof needs

The proof's only analytic input is Schoenfeld's Corollary 1, which neither the
proof's author nor I read at its source. The three restatements differ in
convention: two give $<$ for $x\ge2657$, one gives $\le$ for $x>2657$; Axler's
$\pi$ counts primes $\le x$ while Büthe's Section 7 uses a starred indicator;
Axler's $\operatorname{li}$ is the principal value from $0$ while Chahal et
al.'s starts at $2$, so the two restatements cannot both be Schoenfeld's
literal statement. I tried to make each difference matter.

**It fails.** Step 1 of section 4 shows that the proof applies the bound only
at half-integers above $2657$ and only through differences. At those points
every counting convention agrees, every restated range applies, the base point
of $\operatorname{li}$ cancels, and the strict and non-strict forms give the
same (2.1). The hypothesis transfer from Mathlib's formulation is an
entailment.

I then pressed the remaining risk: that the constant $1/(8\pi)$ or the
threshold $2657$ is misreported in all three restatements, for example because
of something in the corrigendum that nobody here read. Two facts defeat this.

- Büthe's own Theorem 2, read at its source in Section 7, states (7.2):
  $|\pi(x)-\operatorname{li}(x)|\le\frac{\sqrt x}{8\pi}\log x$ for $x>2657$,
  whenever the Riemann hypothesis holds for $0<\operatorname{Im}\rho\le T$ and
  $4.92\sqrt{x/\log x}\le T$. Under the full hypothesis the condition holds at
  every $x$, so Büthe states, as his own theorem, the inequality step 1
  consumes. I read this statement but did not verify its proof.
- The claim as stated, with unspecified $C$ and $n_0$, does not need
  Schoenfeld's constants at all. Suppose only that
  $|\pi(x)-\operatorname{li}(x)|\le K\sqrt x\log x$ for all $x\ge x_0$, for some
  absolute $K$ and $x_0$; this is von Koch's form of the consequence of the
  Riemann hypothesis. Re-running sections 2–4 with $E_n$ replaced by
  $2K\sqrt nL$ changes only $\frac{2E_n}{H_0}$ to $\frac{4K}{L^2}$ and the
  threshold to $n\ge\max(2x_0+1,e^{20})$, and still gives
  $f(n)>\frac12-\frac{3\log L+O(1)}L$, which is (A) for some absolute $C$ and
  $n_0$. Only the proof's explicit $C=4$ and $n_0=\lceil e^{20}\rceil$ depend on
  Schoenfeld's exact constants.

So the interface survives, and the claim does not hinge on the exact
constants.

### Attack 2: the unconditional form rests on the Riemann hypothesis

The Riemann hypothesis is load-bearing. The argument needs the prime number
theorem in intervals as short as about $\sqrt n(\log n)^3$, and, as far as I
know, unconditional results give it only in intervals of length about
$n^{7/12}$ or more, which by the same method would give a constant below
$1/2$. So the claim's unconditional form stands or falls with the second
premise. Within this review's scope the premise is an accepted external
result: `docs/anatomy.md`, section "Tiers", names this Lean development as
accepted under the named exception for external Lean proofs, and the premise's
standing records that acceptance. I cannot check that acceptance and do not
certify the Lean proof. What I can check is the interface, and it holds
(step 1). This attack does not refute the claim or its proof under the corpus's
rules; it is recorded as limitation 1 in section 7.

### Attack 3: a numerical counterexample

The explicit bound is trivially true over a long initial range. Its right side
is $\le0$ exactly when $L\le8\log L$, which holds for $20\le L\le$ about
$26.08$, that is for $e^{20}\le n\lesssim2\cdot10^{11}$. Above that range,
heuristics put typical values of $f(n)$ near $1$, not near $1/2$. In any case,
(A) with unspecified constants cannot be refuted by finitely many values. No
computational attack is available, and none was needed: the proof is
deductive.

### Attack 4: the consequence sentences, attacked on their own

- **(B), $\liminf f(n)\ge1/2$.** For every integer $n\ge n_0$,
  $f(n)\ge\frac12-C\frac{\log\log n}{\log n}$, and the right side tends to
  $1/2$. The limit inferior of $f$ is at least the limit of a lower bound that
  holds for all large $n$. It survives.
- **(C), the problem's questions.** The problem's first question is "Is it
  true that $\liminf f(n)=1$ and $\limsup f(n)=\infty$?", and its second is
  whether $f(n)=o(\log\log n)$. The card's phrase "the quantity that the first
  question of Problem 950 asks to equal $1$" picks out $\liminf f(n)$ correctly
  whether "the first question" means the whole first sentence or its first
  part. A lower bound of $1/2$ for the limit inferior neither proves nor
  refutes $\liminf f(n)=1$, says nothing about the limit superior, and, being a
  lower bound by a constant, says nothing about $f(n)=o(\log\log n)$. So "does
  not decide" is true for each. **Nit:** the card counts three questions
  ("that question, the question on $\limsup f(n)$, or whether ..."), while the
  problem page asks two, the first a conjunction. This re-partition changes no
  truth value and is not a defect.

### Other sentences of the card and proof page

- **Card title** ("at least $1/2-o(1)$") and **proof title**: true; they are
  (A) in asymptotic form.
- **Card description**: "at least $1/2-O(\log\log n/\log n)$, so its limit
  inferior is at least $1/2$" is (A) and (B). "From the prime number theorem in
  intervals of length $\sqrt n(\log n)^3$" is a fair summary of the method:
  (2.1) at $h\ge H_0$ is that theorem with relative error $O(1/L)$ at $h=H_0$.
  It does not name the Riemann hypothesis (limitation 2).
- **Proof description**: matches the proof, including "$n\ge e^{20}$" and the
  distance range "from $\sqrt n(\log n)^3$ to $n/2$".
- **Proof, opening**: "$C=4$ and $n_0=\lceil e^{20}\rceil$ serve" is true
  (step 3). "$N(h)$ is a nondecreasing step function of $h$ with finitely many
  jumps" is true: it jumps only at the integers $n-p$.
- **Proof, section 1**: the descriptions of Axler's and Chahal et al.'s
  displays, their $<$ and $x\ge2657$, Axler's "[33, Corollary 1]" and his
  definition of $\pi$, and Büthe's $\le$ for $x>2657$ all match the sources
  (row 10). The remark on Büthe's Section 7 weight is unconfirmed and not
  load-bearing. "Only differences ... with $2657\le x<y$ enter" is true. The
  statement of the Riemann hypothesis and the description of Mathlib's
  definition match the premise page's quotation. "Hence (1.1) holds without
  hypothesis" holds given the second premise.
- **Proof, closing sentence**: the three uses of $n\ge e^{20}$ it lists are the
  only ones; I found no other use.

## 6. Premises

**Consumed native claims: none.** The card's `depends_on` is `[]`. The proof
names one native claim, L296 itself, as the statement it proves. The kept texts
of the premise pages and of the problem page cite no native claim. There is no
ledger standing to check and no batch acceptance order.

### Premise 1: Schoenfeld's Corollary 1

- **Source.** L. Schoenfeld, *Sharper bounds for the Chebyshev functions
  $\theta(x)$ and $\psi(x)$. II*, Math. Comp. 30 (1976), no. 134, 337–360,
  Corollary 1. Its page in the paper is not known.
- **Statement used.** If the Riemann hypothesis holds, then
  $|\pi(x)-\operatorname{li}(x)|<\frac1{8\pi}\sqrt x\log x$ for every real
  $x\ge2657$.
- **Hypothesis and discharge.** The Riemann hypothesis, discharged by premise
  2 through the entailment in section 4, step 1.
- **Range and specialization used.** Only at $x=n-m-\frac12$ and
  $y=n-\frac12$, half-integers, with $n\ge5315$ and $1\le m\le n/2$, so
  $x\ge2657.5$; in the main argument $n\ge e^{20}$ and both points exceed
  $2.4\cdot10^8$. The two instances are subtracted, so only differences of
  $\operatorname{li}$ and of $\pi$ enter.
- **Reading depth: unread** at the source. Schoenfeld's paper and its
  corrigendum are outside my read set. I checked the statement against three
  concordant secondary statements: Axler, transcription lines 242–246, display
  (3.4), "[33, Corollary 1]", with [33] at line 733 being Schoenfeld's paper,
  $\pi$ defined at line 62 and $\operatorname{li}$ at lines 72–74; Chahal et
  al., transcription lines 127–133, display (1.8), "as shown by Schoenfeld
  [19]", with [19] at line 516 and $\operatorname{li}$ at lines 63–67; and
  Büthe, arXiv:1410.7015v4, Section 1, with [Sch76] in the reference list. As
  corroboration, I read the statement of Büthe's own Theorem 2, (7.2), in
  Section 7, which under the full Riemann hypothesis gives the same bound with
  $\le$ for $x>2657$; I did not verify its proof. I took the location of
  Axler's display in his §3.1 from the assignment's locator; I read the listed
  lines but not the section heading.
- **Standing**, as `04_premise_standing.txt` gives it: "Unread at the source:
  the statement is taken from two papers on the library's cards that restate
  it with a citation ... The corrigendum (Math. Comp. 30 (1976), 900) was not
  read, and nothing here is independently reviewed."

### Premise 2: the Lean theorem `riemannHypothesis`

- **Source.** `theorem riemannHypothesis` in `src/Main.lean` of the
  development on the premise's source card (not in my read set), whose type is
  Mathlib's `RiemannHypothesis`.
- **Statement used.** As quoted on the premise page:
  `∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2`.
  In words: every zero of `riemannZeta` other than $-2,-4,-6,\ldots$ and other
  than $s=1$ has real part $1/2$.
- **Hypothesis.** None; it is used as a proved theorem.
- **Use.** Only to discharge premise 1's hypothesis. It implies the classical
  Riemann hypothesis, granted that Mathlib's `riemannZeta` equals $\zeta$ on
  $\mathbb C\setminus\{1\}$ (section 4, step 1). It is used at no particular
  range.
- **Reading depth: unread** at the source. The Lean development and Mathlib are
  outside my read set. I checked the statement only through the premise page's
  quotation of the declaration and of Mathlib's definition, and checked its
  fidelity to the classical hypothesis by entailment.
- **Standing**, as `04_premise_standing.txt` gives it: "Accepted on the public
  verification records named on the source card, without a rebuild or kernel
  replay here. The joint statement of the Lean FRO and the Mathlib Initiative
  certifies this theorem's statement and proof." `docs/anatomy.md`, section
  "Tiers", names this development as accepted under the named exception for
  external Lean proofs, with no tier conferred. I did not and could not check
  the records it rests on.

### Explicit assumptions and classical facts used without proof

1. Premise 1 as stated above.
2. Premise 2 as stated above.
3. Mathlib's `riemannZeta` is the Riemann zeta function on
   $\mathbb C\setminus\{1\}$. The proof uses this implicitly when it identifies
   Mathlib's `RiemannHypothesis` with the hypothesis of the restatements.
4. For $1<x<y$, $\operatorname{li}(y)-\operatorname{li}(x)=\int_x^y dt/\log t$
   under either definition of $\operatorname{li}$; this is the definition.
5. Numerical facts, each checked by hand:
   $e^3>\sum_{k=0}^{8}3^k/k!\approx20.009>20$;
   $e^{0.7}>1+0.7+0.245+0.0572+0.0100>2.012>2$; $e<2.7183$, so
   $e^2<7.390<7.4$; $e>2$; and $e^{20}>2^{20}>5315$.
6. $\log\log n/\log n\to0$ as $n\to\infty$.
7. The monotonicity of $\sqrt t\log t$ on $[1,\infty)$ and of
   $g(x)=\frac x2-3\log x-\log2$ on $[6,\infty)$, and the partial-summation
   identity (3.1). The proof proves each inline, and I re-derived each.

The premise page's mention of von Koch's 1901 theorem is context and is not
consumed.

## 7. Verdict and limitations

**Verdict: refutation-failed.**

The proof establishes the statement exactly as stated. It proves (A) in the
explicit form $f(n)>\frac12-\frac{4\log\log n}{\log n}$ for every integer
$n\ge e^{20}$, so $C=4$ and $n_0=\lceil e^{20}\rceil$ serve. (B) follows. (C)
is accurate. I found no error, no counterexample, no unproved load-bearing step
inside the proof, and no failure of any of the twenty-nine checklist items.

Limitations:

1. **External premises are not verified here.** Schoenfeld's Corollary 1 is
   unread at its source; its statement rests on three concordant secondary
   statements, corroborated by the statement of Büthe's Theorem 2. The Lean
   theorem `riemannHypothesis` is accepted by the corpus's named exception, and
   I did not examine it or its verification records. The claim's unconditional
   form depends on the Riemann hypothesis being a theorem. If that premise's
   acceptance were withdrawn, this proof would establish the statement only
   under the Riemann hypothesis.
2. **Where the reliance on the Riemann hypothesis is visible.** The proof
   page's description and its section 1 state it. The card's kept `statement:`
   field, Statement section and description do not mention it. Whether the
   card's standing text, which is outside my subject, discloses it is for the
   grader or integrator to check.
3. **Mathlib identification.** I assumed, without reading Mathlib, that
   `riemannZeta` is the Riemann zeta function away from $s=1$.
4. **Büthe's counting convention.** The proof's remark that Büthe's Section 7
   count weights a prime at $x$ by $1/2$ could not be confirmed within the read
   set. It is not load-bearing.
5. **Wording nit.** The card's Statement section treats the problem as three
   questions where the problem page asks two, the first a conjunction. No truth
   value changes.
6. **Out of scope.** The card's status, tier and standing text, and any
   verifier quotation in them, were outside my subject.
