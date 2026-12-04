---
name: theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/review
title: "Whole-claim review of L298: large prime factors in intervals of length k beyond x^(2/3)"
desc: |
  The reviewer's report of 2026-11-25 on L298's statement and proof as they
  stood at 2026-11-25T13:23:02Z: verdict refutation-failed, with findings F1
  to F5, none of which changes the verdict, a sanity script kept under util/,
  and its limitations on the two external premises.
created: 2026-11-25T14:24:59Z
updated: 2026-12-04T04:48:48Z
---

# Whole-claim review of L298: large prime factors in intervals of length k beyond x^(2/3)

***

Verdict: **refutation-failed** (section 7).

## 1. Subject and independence

**Reviewer.** An independent reviewer under a refutation charge. The reviewer
is an instance of Claude Opus 5.5 (model id `claude-opus-5-5`), started in a
fresh context for this one review and given only the assignment. The reviewer
took no part in writing the claim card, its proof, the two premise pages or the
two problem pages, and has not seen the context in which they were written. A
grader distinct from the reviewer and from the claim's author grades this
report.

**Frozen subject.** The text of these six pages of the corpus repository as they
stood at the freeze, 2026-11-25T13:23:02Z:

- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index.md` (the claim card)
- `wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_proof.md` (the proof)
- `library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md` (premise page)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md` (premise page)
- `wiki/problems/primes/E1184/_index.md` (problem page)
- `wiki/problems/factorials_binomials/E0685/_index.md` (problem page)

I read this subject only through the supplied frozen extraction,
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/assets/whole_statement/extraction/`
(files `index.txt` and `01_card.txt` to `06_problem.txt`). The extraction is
fixed text, so what I read is the frozen text of those paths under the cut that
`index.txt` describes. The claim's statement is the card's `statement` field and
its section "Statement", with the card's and the proof's titles and
descriptions. The conventions are the statement's own (natural logarithms;
$P(m)$ the largest prime factor, $P(1)=1$; $\rho$ Dickman's function) and the
problem pages' notation ($f(n,k)$; $\omega(\binom nk)$; $\sum_{k<p<n}1/p$).

**External versions read.**

1. C. Axler, *New estimates for some functions defined over primes*, Integers
   18 (2018), Paper A52, in the corpus's held transcription
   `library/primes/axler_2018_new_estimates_some_functions_defined_over_primes/axler_2018_new_estimates_some_functions_defined_over_primes.md`
   at the freeze: line 15 (heading of §1); lines 60–76 (the paragraph of
   line 62 that defines $\pi(x)$, identity (1.6), and the definition of
   $\operatorname{li}$ at lines 70–74); lines 205–249 (heading of §3.1 at
   line 207, the proof of Theorem 2 that precedes display (3.4), display (3.4)
   at lines 242–246, and the statement of Lemma 2 that follows it at line 248);
   line 685 (heading of the references) and line 733 (entry [33]).
2. B. Chahal, E. Elma, N. Fellini, A. Vatwani and D. N. T. Vo, *On the second
   Hardy–Littlewood conjecture*, arXiv:2503.02766v1, in a transcription of the
   preprint, which the library does not hold: the heading of §1; the definition
   of $\operatorname{li}$ in §1; display (1.8) in §1, with the first line of
   Corollary 1.2 after it; the heading of the references and entry [19].

3. J. Büthe, *Estimating $\pi(x)$ and related functions under partial RH
   assumptions*, arXiv:1410.7015v4 (journal reference Math. Comp. 85 (2016),
   2483–2498): the abstract page <https://arxiv.org/abs/1410.7015v4>, for its
   title, journal reference and the `[v4]` line (25 May 2022) only; and
   <https://arxiv.org/html/1410.7015v4>, Section 1 (anchor `#S1`) and Section 7
   (anchor `#S7`) only.

**Date of examination.** 2026-11-25 (UTC).

**Allowed material.** The assignment; the extraction index and the six
extraction files, in full; the two transcriptions at the listed lines with
their surrounding paragraphs, by the commands the assignment gives (the library
does not hold the transcription of Chahal et al.'s preprint); the two
arXiv URLs, at the listed sections; and `docs/verification.md` in full and
`docs/anatomy.md` for its sections "Tiers" and "Claims", by the two `git show`
commands the assignment gives.

**Material actually read.**

- The assignment, in full.
- The extraction index and all six extraction files, in full.
- `docs/verification.md` at the freeze, in full.
- `docs/anatomy.md` at the freeze: its sections "Claims" and "Tiers" in full;
  a list of the page's section headings, which I printed to find those two
  sections; and an automatic preview of the page's first 2 KB (its
  frontmatter and opening paragraphs on the repository layout), which the
  tool output showed. None of this holds text about the subject. The section
  "Tiers", which the assignment allows, contains one sentence on the Lean proof
  of the Riemann hypothesis: that it is accepted as a named exception on a
  published verification record, with no tier conferred. That agrees with the
  premise standing in `04_premise_standing.txt`.
- The two transcriptions, at the line ranges listed under "External versions
  read"; the library does not hold the transcription of Chahal et al.'s
  preprint. To read them by line number, I saved each `git show` output to a
  file in my scratch directory and opened only those ranges. The files hold the
  whole transcriptions, but I opened nothing else in them.
- The arXiv abstract page and HTML page, fetched once each on 2026-11-25,
  4 seconds apart, with a generic User-Agent, into a scratch directory. A
  scratch script printed only the abstract page's title, journal reference and
  version line, and the text of the HTML page's sections `#S1` and `#S7`. I
  read nothing else of either page.

**Exclusions and exposure.** I read no other text of the corpus, ran no git
command on the corpus other than the four `git show <commit>:<path>` commands,
made no web search, followed no link in the extraction or the transcriptions,
and read nothing about who checked the claim, its premises or the Lean
development, except the allowed sentence of `docs/anatomy.md` "Tiers" noted
above. I received no excluded material. Background knowledge, disclosed for the
grader: from general training I know the usual statement of Schoenfeld's
Corollary 1 (1976) and the text of Mathlib's definition `RiemannHypothesis` and
of its `riemannZeta`. This is general mathematical knowledge, not knowledge
about this claim. My training predates the stated release of the Lean proof of
the Riemann hypothesis, so I have no knowledge of that development beyond the
premise pages.

**Code kept.** One file,
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/util/l298_sanity.py`
(standard-library Python, no network, no inputs). Rerun it from the report's
folder with `python3 -I util/l298_sanity.py`, or from the repository root
with its repository path:
`python3 -I wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/util/l298_sanity.py`.
It has three parts:

- Part 1 checks, in exact rational arithmetic, each numerical inequality that
  the proof's constants rest on (Sections 2, 7, 8 and 9).
- Part 2 counts $N(x,k)$ by sieving the block $(x,x+k]$ with the primes up to
  $\sqrt{x+k}$. This route does not use the proof's cofactor representation.
  It prints the normalized error $(N-k\log\frac{\log x}{\log k})\log x/k$ at
  seven points $(x,k)$ with $10^6\le x\le3\cdot10^9$.
- Part 3 checks, at $n=10^7$ and $k=\lfloor n^{e}\rfloor$ for
  $e=0.75,0.80,0.85$, that the number of primes $p>k$ dividing $\binom nk$,
  found by Legendre's formula over all primes up to $n$, equals $N(n-k,k)$
  from the sieve. This is the counting step of Section 9.

It exits nonzero if any Part 1 inequality fails, any Part 2 normalized error
reaches 2 in absolute value, or any Part 3 count differs. On 2026-11-25 every
check passed. The Part 2 normalized errors were 0.57 to 0.79, and the Part 3
counts agreed exactly. Parts 2 and 3 run far below the proved range
$x\ge(8/\delta)^{8/\delta}$, so they are sanity checks on the main term and on
the counting step, not part of the verification. The verdict rests on the
mathematical review below.

**Assignment defects.** None material. I agree that the subject consumes no
native claim: the card's `depends_on` is `[]`, and neither the card nor the
proof cites a native claim other than L298 itself. One limit of the read set:
Büthe's Section 7 defines his $\pi(x)$ through a function
$\chi^*_{[0,x]}$ that is defined outside the allowed sections. So the proof's
sentence that this $\pi(x)$ gives a prime at $x$ the weight $\frac12$ can be
checked only in part (finding F5). That sentence is not load-bearing.

## 2. Restatement

Logarithms are natural. For an integer $m\ge1$, $P(m)$ is its largest prime
factor, with $P(1)=1$. Put
$N(x,k)=\#\{m\in\mathbb Z: x<m\le x+k,\ P(m)>k\}$ for real $x$ and integer
$k\ge1$.

**Display.** For each $\delta$ with $0<\delta<\frac16$ there are numbers
$x_0(\delta)$ and $C(\delta)$, depending only on $\delta$, with this property.
For every real $x\ge x_0(\delta)$ and every integer $k$ with
$x^{2/3+\delta}\le k\le x^{1-\delta}$, both bounds inclusive,
$$\Bigl|N(x,k)-k\log\frac{\log x}{\log k}\Bigr|\le C(\delta)\frac{k}{\log x}.$$
This holds for all such $x$ and $k$, with no exceptional set. The statement is
unconditional: no hypothesis such as the Riemann hypothesis appears in it.

**(a)** Fix $\alpha$ with $1<\alpha<\frac32$. Let $f(n,k)$ be the number of
$i\in\{1,\dots,k\}$ with $P(n+i)>k$. Take pairs $(n,k)$ of positive integers
with $k\to\infty$ and $n=k^{\alpha+o(1)}$, that is,
$\log n/\log k\to\alpha$. Then $f(n,k)/k\to1-\rho(\alpha)$, where $\rho$ is
Dickman's function. Since $\rho(u)=1-\log u$ on $[1,2]$, the limit is
$\log\alpha$. The statement says this is the assertion of Problem 1184 for
these $\alpha$.

**(b)** Fix $\epsilon$ with $0<\epsilon<\frac13$. There are $K(\epsilon)$ and
$n_0(\epsilon)$ such that for every integer $n\ge n_0(\epsilon)$ and every
integer $k$ with $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$,
$$\Bigl|\omega\Bigl(\binom nk\Bigr)-k\sum_{k<p<n}\frac1p\Bigr|\le\frac{K(\epsilon)}{\log n}\,k\sum_{k<p<n}\frac1p,$$
where $\omega$ counts distinct prime factors. The bound is uniform in $k$ over
that range. The statement says this is the asymptotic of Problem 685 in that
range of $k$. The range of $k$ is empty for $\epsilon>\frac16$.

## 3. Checklist

**Erdos audit checklist (ten items).**

1. **Quantifiers and scope: pass.** The display is proved for every real
   $x\ge x_0(\delta)$ and every integer $k$ in the closed range, with explicit
   $x_0(\delta)=(8/\delta)^{8/\delta}$ and $C(\delta)=2$. No "almost all" is
   involved. I checked these boundary cases:
   - real, non-integer $x$, by applying (1.1) at real points as Axler states it;
   - the boundary cofactor $a=A+1$ (Section 4);
   - primes at the ends of $(x/a,(x+k)/a]$, where the strict lower end matches
     $\pi(v)-\pi(u)$;
   - $P(m)=k$, which the strict inequality $P(m)>k$ excludes, and which the
     representation also excludes, since it counts only primes $q>k$;
   - square factors $q^2\mid m$ with $q>k$ (Section 3);
   - both ends of the $k$-range.

   In (a), the proof reads the problem's hypothesis as sequences
   $(n_j,k_j)$. This is equivalent to the uniform reading: a uniform failure
   would give a sequence that contradicts the sequential statement. The proof
   gives a full limit, not a liminf or a limsup. In (b), the bound is uniform
   in $k$ for every $n\ge N_0(\epsilon)$. For $\epsilon\in[\frac16,\frac13)$
   the range is vacuous or a single point (finding F4); this is not an error.
2. **Circularity: pass.** Nothing equivalent to the display or to (a) or (b) is
   assumed. The inputs are Schoenfeld's Corollary 1, the Lean theorem
   `riemannHypothesis`, and the named classical facts. There is no induction.
3. **Model and convention changes: pass.** I found four convention shifts, and
   each is handled by a proved transfer.
   - Axler normalizes $\operatorname{li}$ from 0 and Chahal et al. from 2. Only
     differences $\int_u^v dt/\log t$ with $u\ge2657$ enter, and these are the
     same under both.
   - Büthe states the bound with $\le$ for $x>2657$ and a possible
     half-weight count. The proof's alternative reading covers this with
     $C=\frac94$, and I re-derived it (section 4, W1).
   - The Riemann hypothesis that Schoenfeld assumes is discharged by Mathlib's
     `RiemannHypothesis`. I checked the entailment by its content, not by its
     name (pattern 1 below).
   - $f(n,k)=N(n,k)$ holds exactly by the substitution $m=n+i$.
4. **Finite and statistical overreach: pass.** No finite verification,
   sampling or heuristic is used in the proof. My own numerical runs are not
   used as proof.
5. **Uniformity: pass.** $C(\delta)=2$ does not depend on $\delta$, and
   $x_0(\delta)$ is explicit. In (b), the implied constant
   $2(C_1+C_2)/\epsilon$ and the threshold $N_0(\epsilon)$ depend only on
   $\epsilon$ and the absolute constants $c_{\mathrm{Ch}}$ and $c_M$. In (a),
   $\delta$ depends only on $\alpha$. All sums are finite, and no limit is
   exchanged with a sum.
6. **Extremal conclusions: not applicable.** The claim states an upper bound on
   an error term. It makes no infimum, supremum, attainment or sharpness
   claim.
7. **Consequences and composition: pass, with nits.** I checked (a) and (b)
   separately against the exact questions in `05_problem.txt` and
   `06_problem.txt` (section 4, W3, and section 5). Each premise is consumed at
   the strength its page states. "Consequently" before (b) leaves implicit
   that (b) also needs Chebyshev's bound, Mertens' theorem and a divisibility
   bijection. The proof supplies all three, and they are true. The nits are
   F2 to F4.
8. **Computation: not applicable to the subject.** The subject holds no code
   and cites no computer calculation. My own script uses exact rational
   arithmetic for the constants and exact integer sieving, and it exits
   nonzero on failure.
9. **Reproduction: not applicable to the subject.** The subject states no
   rerun command or coverage claim. My script recomputes everything from
   scratch and reads no cached output.
10. **Source and verdict fidelity: pass, with one sentence unverifiable and
    two limits recorded.** I checked these sentences against the sources:
    - Axler's display (3.4) cites "[33, Corollary 1]", and entry [33] is
      Schoenfeld's paper.
    - Axler states the hypothesis as "Under the assumption that the Riemann
      hypothesis is true".
    - Axler writes $<$, $\frac1{8\pi}\sqrt x\log x$, and "holds for every
      $x\geq2{,}657$".
    - Axler defines $\pi(x)$ as "the number of primes not exceeding $x$".
    - Axler defines $\operatorname{li}$ as a principal value from 0.
    - Axler calls the corollary "An explicit version of von Koch's result".
    - Chahal et al.'s display (1.8) has $<$ and $x\geqslant2657$, the words
      "if the Riemann Hypothesis holds", and the citation "as shown by
      Schoenfeld [19]" without a label. Entry [19] is Schoenfeld's paper.
    - Chahal et al. define $\operatorname{li}(x)=\int_2^x du/\log u$. It is
      smaller than Axler's by $\operatorname{li}(2)=1.045\ldots$.
    - Büthe's introduction states the bound with $\le$ for $x>2657$ and says it
      "is implied by the Riemann hypothesis [Sch76]".
    - The proof says Büthe's Section 7 $\pi(x)$ gives a prime at $x$ the weight
      $\frac12$. I could check this only in part (F5). It is not
      load-bearing.

    The premise page's citation of von Koch (Acta Math. 24 (1901)) and the
    corrigendum it mentions are outside my read set and are not load-bearing.

**Canonical failure modes (seven).**

1. **"Almost all" quietly upgraded to "all": not present.** No density or
   almost-all step occurs. Every count is exact (Section 3's bijection) or
   bounded for every $x$ and $k$ in range.
2. **Induction that presupposes termination: not applicable.** The proof
   contains no induction.
3. **Probabilistic or averaging heuristics presented as proofs: not present.**
   Dickman's function enters only through its defining equation on $[1,2]$.
   No heuristic density of smooth numbers is used.
4. **Circular use of a statement equivalent to the claim: not present.** See
   Erdos item 2.
5. **Exceptional sets dropped from density arguments: not present.** There is
   no density argument and no exceptional set. The decomposition (3.1) is an
   exact identity.
6. **Finite verification cited as more than base-case coverage: not present.**
   The proof contains no finite verification.
7. **Convergence of a relaxed or averaged system standing in for the actual
   objects: not present.** Prime counts in the intervals
   $(x/a,(x+k)/a]$ are replaced by $\int dt/\log t$ only through the explicit
   two-sided bound (1.2). The sum $S$ is replaced by its integral only through
   the explicit bounds of (6.1). Both are proved transfers.

**Named patterns (twelve).**

1. **Model-class transport instead of entailment: pass.** The pattern is about
   classifying axiom systems, which does not occur here. Its entailment
   discipline does apply to discharging Schoenfeld's hypothesis.
   - Mathlib's `RiemannHypothesis`, as quoted on the premise page, says every
     $s$ with `riemannZeta s = 0`, $s\notin\{-2,-4,\dots\}$ and $s\ne1$ has
     $\operatorname{Re}s=\frac12$.
   - A zero $\rho$ with $0<\operatorname{Re}\rho<1$ is neither a negative even
     integer nor 1. So the quoted proposition entails the critical-strip form
     of the Riemann hypothesis, which is what Schoenfeld assumes.
   - This needs Mathlib's `riemannZeta` to agree with the classical $\zeta$ on
     $\mathbb C\setminus\{1\}$. The premise page asserts this ("the Riemann
     hypothesis in its usual sense"). I record it as an explicit assumption
     (section 6), consistent with my background knowledge of Mathlib.
2. **Uniformity over an infinite family asserted from finitely many instances:
   not present.** Every constant is proved for the whole family:
   $C(\delta)=2$ for all $\delta$, and the (b) constant for all $\epsilon$
   with stated dependence.
3. **Extremal claims audited in the claim's own units: not applicable.** The
   claim has no extremal sentence.
4. **Consequence sentences are claim surfaces: pass, with nits.** I attacked
   each of these on its own:
   - part (a), and its sentence "the assertion of Problem 1184 for these
     $\alpha$";
   - part (b), and its sentence "the asymptotic of Problem 685 in that range
     of $k$";
   - the card description's "gives Problem 1184 for 1 < alpha < 3/2 and
     Problem 685 for n^(2/3+eps) <= k <= n^(1-eps)".

   Each holds as a partial result for the stated range. None claims to settle
   either problem in full. The nits are F4 (vacuous $\epsilon$ range) and the
   "Consequently" remark under Erdos item 7.
5. **Carry hypotheses actually used by a quantified argument: pass.** The
   argument uses $x\ge x_0(\delta)$ and $x^{2/3+\delta}\le k\le x^{1-\delta}$
   for four things: $k^2\ge x+k$, $A\ge1$, $x/a\ge k>2657$, and the error
   budget. Both hypotheses are in the statement. No boundedness or
   realizability hypothesis is used.
6. **A composition inherits its unproved premises: pass at the interface, with
   a limitation.** The clause consumed is (1.1) without hypothesis, for every
   real $t\ge2657$.
   - Schoenfeld's Corollary 1 supplies the implication from the Riemann
     hypothesis. The paper is unread, and the implication is checked through
     two restatements and Büthe.
   - The Lean premise supplies the antecedent, and its page asserts exactly
     the proposition consumed.

   The statement is unconditional, so it inherits the standing of the Lean
   premise. That premise's correctness is outside this review's charge
   (section 6).
7. **Reproducibility notes are claims: not applicable to the subject.** The
   subject has no rerun lines or "N/N checks pass" lines. My own rerun line
   (section 1) was run verbatim and passed.
8. **Verifier quotations are claims: not applicable to the reviewer.** The
   card's standing text is outside my subject, and this check is the
   grader's. One proof sentence characterizes the premise's acceptance: "The
   library accepts this theorem on the public verification records named on
   its source card". It agrees with `04_premise_standing.txt`. I could not
   read the records themselves.
9. **Verdict words spelled in full: complied.** The verdict is written
   **refutation-failed** in full everywhere in this report.
10. **Certified-bracket functions fail loudly: not applicable.** The subject
    has no numeric routine. My script has no iteration cap or bracketing
    routine, and its constant checks are exact rationals.
11. **A harness leg with no failing input is decoration: not applicable to the
    subject.** For my own legs, each has a named failing input:
    - Part 1 fails if any listed inequality is false.
    - Part 2 fails if a normalized error reaches 2.
    - Part 3 fails if the Legendre count differs from the sieve count.
12. **A gate that reads caches instead of re-running is defective: not
    applicable to the subject.** My script regenerates every quantity on each
    run and reads no stored output.

## 4. Weakest steps

**W1. The external interface: (1.1) to (1.2), the hypothesis discharge, and the
alternative reading.** This is where the proof meets material it does not
prove.

- *What is used.* The proof uses $|\pi(t)-\operatorname{li}(t)|<\frac1{8\pi}\sqrt t\log t$
  for real $t\ge2657$, where $\pi(t)$ is the number of primes $\le t$.
- *From (1.1) to (1.2).* $\operatorname{li}$ is an antiderivative of
  $1/\log t$ on $(1,\infty)$ under either normalization. So for
  $2657\le u<v$,
  $\pi(v)-\pi(u)-\int_u^v dt/\log t=[\pi(v)-\operatorname{li}(v)]-[\pi(u)-\operatorname{li}(u)]$.
  Its absolute value is less than
  $\frac1{8\pi}(\sqrt u\log u+\sqrt v\log v)\le\frac1{4\pi}\sqrt v\log v$,
  because $t\mapsto\sqrt t\log t$ has derivative $(\log t+2)/(2\sqrt t)>0$.
- *Where it is applied.* The proof applies (1.2) at $u=x/a$ and
  $v=(x+k)/a$ for $1\le a\le A=\lfloor x/k\rfloor$. Here
  $u\ge x/A\ge k\ge e^{8}>2824>2657$. The bound $k\ge e^8$ comes from
  $\log k\ge\frac23\log x\ge8$, since $\log x\ge12$.
- *Real points.* $u$ and $v$ need not be integers. Axler's (3.4) is stated for
  every real $x\ge2657$ with $\pi(x)$ the number of primes not exceeding $x$.
  That is the form the proof uses.
- *Discharge.* Both restatements assume the Riemann hypothesis. Its
  critical-strip form follows from the quoted Mathlib definition, as shown in
  pattern 1.
- *Alternative reading.* Suppose the source gave only Büthe's form: $\le$, for
  $t>2657$, and possibly a count $\pi_B$ that gives a prime at $t$ weight
  $\frac12$.
  - Then $|\pi(t)-\operatorname{li}(t)|\le\frac1{8\pi}\sqrt t\log t+\frac12$.
  - So (1.2) holds with $\le$ and $+1$, and each $|E_a|$ grows by at most 1.
  - $\sum|E_a|$ therefore grows by at most
    $A\le x/k\le x^{1/3-\delta}<x^{1/3}$.
  - Since $x^{1/3}>x^\delta\ge18L^2\ge4L$, we get
    $x^{1/3}<x^{2/3}/(4L)\le k/(4L)$.
  - The total in (7.1) is then less than $\frac54\cdot\frac kL+\frac kL=\frac94\cdot\frac kL$.
- *A second source for the bound.* Büthe's own Theorem 2, read in Section 7,
  gives (7.2) $|\pi(x)-\operatorname{li}(x)|\le\frac{\sqrt x}{8\pi}\log x$ for
  $x>2657$ whenever the Riemann hypothesis holds up to height
  $T\ge4.92\sqrt{x/\log x}$. Under the full Riemann hypothesis this holds for
  every $T$, so the bound holds for every $x>2657$. This gives the bound in
  exactly the form the alternative reading handles, independently of the two
  restatements of Schoenfeld.
- *Conclusion.* The interface holds even if Schoenfeld's own wording differs
  from the restatements in the direction of $\le$, in the open range, or in a
  half-weight count.

**W2. The error budget at the $x^{2/3}$ threshold (Sections 2, 5, 6 and 7).**
This is the only place where the exponent $\frac23$ enters, and the margins are
explicit.

- *The constants (Section 2).* With $L=\log x\ge u_1=(8/\delta)\log(8/\delta)$
  and $w=\log(8/\delta)>3$:
  - $\phi(u)=\delta u-2\log u-\log18$ is nondecreasing for $u\ge2/\delta$, and
    $u_1\ge2/\delta$.
  - $\phi(u_1)=6w-2\log w-\log18\ge4w+2-\log18>11$, so $x^\delta\ge18L^2$.
  - $L\ge u_1>144\ge12$.
- *The prime-count errors.*
  - $\sum_{a\le A}|E_a|<\frac1{4\pi}\sqrt{2x}\cdot\frac{13}{12}L\cdot(2\sqrt A-1)<\frac{13\sqrt2}{24\pi}\cdot\frac{xL}{\sqrt k}$.
  - Numerically, $\frac{13\sqrt2}{24\pi}=0.2438\ldots<\frac14$.
  - Since $k^{3/2}\ge x^{1+3\delta/2}$, we have
    $x/\sqrt k=kx/k^{3/2}\le kx^{-3\delta/2}\le kx^{-\delta}$.
  - So the sum is less than $\frac14kLx^{-\delta}\le\frac k{72L}$.
  - This shows why $k\ge x^{2/3+\delta}$ is needed: the
    $\sqrt{x/a}\log x$ errors, summed over $a\le x/k$, give $xL/\sqrt k$,
    and this must be $o(k/L)$.
- *The other three terms.*
  - $B\le k^2/x\le kx^{-\delta}\le k/(216L)$.
  - $\sum D_a\le\frac{k^2/x}{(\log k)^2}(1+\log A)\le\frac{39}{16}\cdot\frac{kx^{-\delta}}L\le\frac{39}{288}\cdot\frac k{L^3}$.
  - $k\eta<\frac{2k^2}{x\log k}\le\frac{3kx^{-\delta}}L\le\frac k{6L^3}$.
  - Each is below $k/(4L)$ at $L\ge12$.
- *The main term (Section 6).* The sum-integral comparison gives
  $kS=k\log\frac{\log x}{\log k}-k\eta+k\theta/L$ with $\theta\in[0,1]$. It
  rests on $g(t)=1/(t\log(x/t))$ decreasing on $[1,A]$. The derivative of
  $t\log(x/t)$ is $\log(x/t)-1\ge\log k-1>0$.
- *Total.* The four error terms plus the $k/L$ allowance for $\theta$ give
  less than $2k/L$. My Part 1 script checks every numerical inequality here in
  exact rationals.
- *Numerical shape.* My Part 2 sieve, at $x\le3\cdot10^9$, far below
  $x_0$, gives a normalized error near $0.57$. This is close to Euler's
  constant, which is what $\theta$ approaches since
  $\sum_{a\le A}1/a-\log A\to\gamma$. It is consistent with $\theta\in[0,1]$
  and with the main term.

**W3. The composition of part (b) (Section 9).** Part (b) is the consequence
with the most steps.

- *Choice of $x$.* Take $\delta=\epsilon/2$, $x=n-k$ and $\Lambda=\log n$.
  For $n\ge2(16/\epsilon)^{16/\epsilon}$ we have $n^\epsilon\ge4$, so:
  - $k\le n/4$;
  - $x\ge\frac34n\ge x_0(\delta)$;
  - $k\ge n^{2/3+\epsilon}\ge x^{2/3+\delta}$;
  - $k\le n^{1-\epsilon}\le\frac12n^{\epsilon/2}n^{1-\epsilon}\le x^{1-\delta}$.

  So (7.2) applies at $(x,k)$.

- *From $\log x$ to $\log n$.*
  - $0\le\log n-\log x=-\log(1-k/n)\le2k/n\le\frac12$.
  - By the mean value theorem, $0\le\log\Lambda-\log\log x\le\frac{1/2}{\log x}\le\frac6{11\Lambda}$.
  - So $|N(x,k)-k\log(\Lambda/\log k)|<(\frac{24}{11}+\frac6{11})\frac k\Lambda<\frac{3k}\Lambda$.
  - Under the alternative reading, $C=\frac94$ gives
    $\frac{27}{11}+\frac6{11}=3$ exactly. The inequality stays strict
    because (7.2) is strict (F3).
- *The bijection.*
  - $k!\binom nk=n(n-1)\cdots(n-k+1)$, and a prime $p>k$ does not divide $k!$.
    So $p\mid\binom nk$ exactly when $p$ divides a member of the block
    $\{n-k+1,\dots,n\}$.
  - The members differ by less than $p$, so $p$ divides at most one of them.
  - $k^2\ge x+k=n$, so each member with $P(m)>k$ has exactly one prime factor
    above $k$.
  - Hence the primes above $k$ that divide $\binom nk$ are in bijection with
    the members counted by $N(x,k)$.

  My Part 3 check confirms this count exactly at three $(n,k)$ by Legendre's
  formula, a route independent of the argument.

- *Small primes.* The primes up to $k$ that divide $\binom nk$ add between 0
  and $\pi(k)\le\frac32c_{\mathrm{Ch}}k/\Lambda$.
- *Mertens' theorem.* Applied at $n-1$ and at $k$, it gives
  $|\sum_{k<p<n}1/p-\log(\Lambda/\log k)|\le(1+3c_M)/\Lambda$, using
  $\frac{12}{11}+\frac32<3$ and $\log\Lambda-\log\log(n-1)\le1/\Lambda$.
- *Lower bound on the sum.*
  - $\log k\le(1-\epsilon)\Lambda$ gives
    $\log(\Lambda/\log k)\ge-\log(1-\epsilon)\ge\epsilon$.
  - With $\Lambda\ge2C_2/\epsilon$, $\sum_{k<p<n}1/p\ge\epsilon/2$.
  - So $(C_1+C_2)k/\Lambda\le\frac{2(C_1+C_2)}{\epsilon\Lambda}\cdot k\sum_{k<p<n}1/p$.
    This is (b) with $K(\epsilon)=2(C_1+C_2)/\epsilon$.
- *Against Problem 685.* The problem asks for
  $(1+o(1))k\sum_{k<p<n}1/p$ uniformly for $n^\epsilon<k\le n^{1-\epsilon}$,
  with $n$ large depending on $\epsilon$. The claim gives this, with the
  stronger error $O_\epsilon(1/\log n)$, on the subrange
  $[n^{2/3+\epsilon},n^{1-\epsilon}]$. That is what "in that range of $k$"
  says.
- *Part (a) against Problem 1184.* For fixed $\alpha\in(1,\frac32)$, the
  proof's $\delta=\frac12\min(\frac1\alpha-\frac23,1-\frac1\alpha)$ lies in
  $(0,\frac1{12}]$. Eventually $k$ lies in $[n^{2/3+\delta},n^{1-\delta}]$
  and $n\ge x_0(\delta)$. Then $f(n,k)=N(n,k)$ and
  $|f/k-\log(\log n/\log k)|<2/\log n\to0$, so $f/k\to\log\alpha=1-\rho(\alpha)$.
  This answers the problem's question affirmatively for exactly these
  $\alpha$, as the claim says.

## 5. Strongest attack

**The attack.** I tried to break the external interface that makes the claim
unconditional. Is the inequality the proof consumes what the source states,
under a hypothesis that the proof actually discharges, at every point where the
proof uses it? The inequality consumed is strict, holds for all real
$t\ge2657$, uses the standard prime count, and is used through differences of
$\operatorname{li}$. I pressed on five points.

1. **Schoenfeld's paper is unread.** The two restatements might share a
   transcription error. They might also differ from the original in the
   strictness of the inequality, in its range, or in the normalization of
   $\pi$ or $\operatorname{li}$.
2. **The restatements disagree on $\operatorname{li}$.** They state the same
   constant with $\operatorname{li}$ normalized differently, so they cannot
   both be verbatim.
3. **Büthe states a different inequality.** He has $\le$, the open range
   $x>2657$, and a $\pi$ defined through $\chi^*$.
4. **The discharge might not match.** The proof replaces Schoenfeld's
   hypothesis with a Lean proposition about Mathlib's `riemannZeta`, which
   excludes $s=1$.
5. **Points 1 to 4 also bear on Section 9.** Part (b) inherits the same bound
   through (7.2), with a margin I had to recompute.

**Why it failed.**

- Point 2 is harmless because only differences
  $\operatorname{li}(v)-\operatorname{li}(u)$ with $u\ge2657$ enter, and these
  are the same under both normalizations.
- Points 1 and 3 are covered by the proof's alternative reading. I re-derived
  it (W1): every deviation in the direction of Büthe's form costs at most
  $\frac12$ per endpoint, hence at most $A<k/(4L)$ in total, and gives
  $C=\frac94$. The statement leaves $C(\delta)$ free, so the display survives.
- Independently of the restatements, Büthe's own Theorem 2, read in Section 7,
  proves the needed bound for every $x>2657$ once the Riemann hypothesis holds
  to every height.
- For point 4, the quoted Mathlib proposition entails the critical-strip
  Riemann hypothesis. The excluded point $s=1$ is not in the critical strip, so
  the exclusion costs nothing in that direction.
- For point 5, I recomputed (9.2) under $C=\frac94$:
  $\frac{12}{11}\cdot\frac94+\frac6{11}=3$, still strict. In any case, (b)
  needs only $O(k/\Lambda)$ there.

**Other attacks, each of which failed.**

- *Boundary cofactor.* A counterexample at the boundary cofactor $a=A+1$
  cannot exist: at most $k^2/x$ primes lie in $(k,k+k^2/x)$.
- *Non-integer $x$, and $k$ at either end of its range.* Every inequality of
  Sections 2 to 7 holds for real $x$ and for both closed ends of the range.
- *A second prime factor above $k$.* Excluded by $k^2\ge x+k$ from (2.4).
- *Problem 1184's hypothesis.* Reading $n=k^{\alpha+o(1)}$ with $n\to\infty$
  instead of $k\to\infty$ is equivalent for fixed $\alpha>1$.
- *Uniformity in (b).* The constant and the threshold depend only on
  $\epsilon$ and absolute constants.
- *Mertens at $n-1$.* The shift from $\log\log(n-1)$ to $\log\Lambda$ costs
  at most $1/\Lambda$.
- *A wrong main term.* My sieve found the count within $0.8\,k/\log x$ of the
  main term at every sampled point. These points are far below $x_0$, so they
  could not refute the claim, but they show no sign of a wrong main term.

**Defects found.** None in the statement or the body of the proof. The nits
and limitations are listed in section 7.

## 6. Premises

**Native claims consumed: none.** The card's `depends_on` is `[]`. Neither the
card nor the proof uses a native claim. I agree with the assignment's list, so
no ledger standing applies and no batch order is needed.

**Premise 1: Schoenfeld, Corollary 1** (Math. Comp. 30 (1976), 337–360; page
`library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md`).

- *Interface.* Under the Riemann hypothesis,
  $|\pi(t)-\operatorname{li}(t)|<\frac1{8\pi}\sqrt t\log t$ for every real
  $t\ge2657$, with $\pi(t)$ the number of primes $\le t$.
- *Where it is used.* Only through (1.2), at $u=x/a$ and $v=(x+k)/a$ with
  $k\le u<v\le x+k$ and $u\ge e^8>2657$, in Section 5. Section 9 uses it again
  at $x=n-k$. The alternative reading ($\le$, $t>2657$, half-weight count) is
  also covered, with $C=\frac94$.
- *Reading depth.* The source paper is unread; it is not in my read set.
  At the restatements, claims checked: Axler (3.4) in §3.1 with its hypothesis,
  range, $\pi$ and $\operatorname{li}$, and its citation [33], at the
  transcription lines listed in section 1; Chahal et al. (1.8) with its
  hypothesis, range, citation [19] and $\operatorname{li}$; Büthe, Section 1
  and Theorem 2 of Section 7. I read Büthe's proof of Theorem 2 but did not
  verify it, since it relies on propositions in sections outside my read set.
- *Standing* (from `04_premise_standing.txt`): "Unread at the source"; the
  statement is taken from the two restatements, both with $<$ and
  $x\ge2657$; Büthe states it with $\le$ for $x>2657$; the corrigendum was not
  read; "nothing here is independently reviewed".

**Premise 2: `theorem riemannHypothesis`** (page
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`).

- *Interface.* Its type is Mathlib's `RiemannHypothesis`: every complex $s$
  with `riemannZeta s = 0`, $s\notin\{-2,-4,\dots\}$ and $s\ne1$ has
  $\operatorname{Re}s=\frac12$. It is used once, to discharge Premise 1's
  hypothesis, and it is used without a range restriction.
- *Reading depth.* The source, the Lean development, is unread. I checked the
  declaration and definition as the premise page quotes them, for entailment
  of the critical-strip Riemann hypothesis (section 3, pattern 1).
- *Standing* (from `04_premise_standing.txt`, verbatim): "Accepted on the
  public verification records named on the source card, without a rebuild or
  kernel replay here. The joint statement of the Lean FRO and the Mathlib
  Initiative certifies this theorem's statement and proof." The allowed
  section "Tiers" of `docs/anatomy.md` records this as a named exception that
  confers no tier.

**Explicit assumptions.**

- *Classical inputs named in the proof's Section 1.* All are standard and
  true, and none is used beyond its stated form.
  - Euclid's lemma.
  - Mertens' theorem:
    $\sum_{p\le t}1/p=\log\log t+M+r(t)$ with $|r(t)|\le c_M/\log t$ for
    $t\ge2$.
  - Chebyshev's bound: $\pi(t)\le c_{\mathrm{Ch}}t/\log t$ for $t\ge2$.
  - Dickman's function: continuous, $\rho=1$ on $[0,1]$,
    $u\rho'(u)=-\rho(u-1)$, hence $\rho(u)=1-\log u$ on $[1,2]$.
- *Implicit in the hypothesis discharge.* Mathlib's `riemannZeta` agrees
  with the classical $\zeta$ on $\mathbb C\setminus\{1\}$. The premise page
  asserts this, and it is consistent with my background knowledge.
- *Elementary facts.*
  - $\log(1+s)\le s$ for $s\ge0$.
  - $-\log(1-s)\le2s$ for $0\le s\le\frac12$.
  - The mean value theorem.
  - Comparison of a monotone sum with its integral.
- *Inherited antecedent.* The claim is unconditional only through Premise 2.
  If that premise were withdrawn, the same proof would establish the claim
  conditional on the Riemann hypothesis, unchanged.

## 7. Verdict and limitations

**Verdict: refutation-failed.** Attacks on the display, on each consequence
sentence, on the premise interfaces, and on each sentence of the titles and
descriptions found no counterexample, no real error in the proof, and no
unproved load-bearing step. The proof establishes the statement exactly as
stated: the displayed estimate with $C(\delta)=2$ and
$x_0(\delta)=(8/\delta)^{8/\delta}$ (or $C(\delta)=\frac94$ under Büthe's
reading), part (a), and part (b), with every quantifier and range.

**Findings that do not change the verdict**, for the integrator:

- **F1 (proof description).** The proof's `desc` says "the sum over the
  cofactors gives k log(log x / log k)". In fact
  $k\sum_{a\le A}1/(a\log(x/a))=k\log\frac{\log x}{\log k}-k\eta+k\theta/\log x$
  with $\theta\in[0,1]$. The $\theta$ term is of exact order $k/\log x$ (my
  sieve finds $\theta\approx0.57$), not $o(k/\log x)$. Read literally, the
  description understates the error. The body is correct. A fix would read
  "gives k log(log x / log k) + O(k / log x)".
- **F2 (proof opening sentence).** "with $C(\delta)=2$" holds under the
  Axler/Chahal reading of (1.1). Under Büthe's reading, Section 7 proves only
  $\frac94$. The statement leaves $C(\delta)$ free, so this does not affect
  the claim.
- **F3 (Section 9 under Büthe's reading).** Section 1 says Section 7 shows that
  the conclusion survives Büthe's reading, but Section 9 is not re-checked
  under it. It survives with an exact margin:
  $\frac{12}{11}\cdot\frac94+\frac6{11}=3$, strict because (7.2) is strict.
- **F4 (statement (b)).** $\epsilon$ ranges over $(0,\frac13)$, but the
  $k$-range $[n^{2/3+\epsilon},n^{1-\epsilon}]$ is empty for
  $\epsilon>\frac16$ and holds at most one $k$ at $\epsilon=\frac16$. That part
  of the clause is vacuous, not false. $(0,\frac16)$ would be the natural
  range.
- **F5 (source characterization).** "the $\pi(x)$ of his Section 7 gives a
  prime at $x$ itself the weight $1/2$" cannot be fully checked in the
  allowed reading. Section 7 writes
  $\pi(x)=\sum_p\chi^*_{[0,x]}(p)$, but $\chi^*$ is defined elsewhere. The
  sentence is not load-bearing, because the proof's handling covers any count
  within $\frac12$ of the standard one at each point.

**Limitations.**

- The claim is unconditional only through the Lean theorem
  `riemannHypothesis`, which is accepted on external verification records.
  This review neither checks that theorem nor could check it. My training
  predates the theorem's stated release, so I cannot confirm it independently.
  I take it on its recorded standing, as the assignment directs.
- Schoenfeld's paper was not read. Its Corollary 1 is checked through two
  restatements and Büthe's Theorem 2.
- My numerical checks run far below $x_0(\delta)$. They test the shape of the
  main term and the counting step of (b), not the proved constants.
- Grading is the grader's.
