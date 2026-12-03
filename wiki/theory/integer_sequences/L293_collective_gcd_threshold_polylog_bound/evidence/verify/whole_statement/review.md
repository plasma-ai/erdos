---
name: theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/review
title: "Whole-claim review of L293: A polylogarithmic bound for the collective gcd threshold"
desc: |
  The reviewer's report of 2026-11-25 on L293's statement and proof as they
  stood at 2026-11-25T19:22:28Z: verdict refutation-failed, with four minor
  findings, none of which affects the statement or the proof, a sampled
  exact check kept under util/, and five limitations.
created: 2026-11-25T22:08:38Z
updated: 2026-11-26T21:44:44Z
---

# Whole-claim review of L293: A polylogarithmic bound for the collective gcd threshold

***

Verdict: **refutation-failed**.

## 1. Subject and independence

**Reviewer.** An independent whole-claim reviewer under `docs/verification.md`,
charged by the assignment to refute L293. The reviewer worked in a fresh
context started for this review only, was given only the assignment, took no
part in writing the claim, its proof, the premise pages or the problem page,
and has not seen the context in which they were written. Disclosed model:
Claude Opus 5.5 (`claude-opus-5-5`). A grader distinct from the reviewer, the
author and the preparer grades this report; this report grades nothing.

**Date of examination.** 2026-11-25 (UTC).

**Frozen subject.** The text of these repository-relative paths of the corpus
at its freeze, 2026-11-25T19:22:28Z (UTC committer time):

- `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index.md`
  (claim card)
- `wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_proof.md`
  (proof)
- `library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1.md`
  (premise page 1, the published theorem)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
  (premise page 2)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
  (premise page 3)
- `wiki/problems/integer_sequences/E0770/_index.md` (problem page)

The claim has no evidence folder at the freeze. I read the subject only
through the supplied extraction,
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/assets/whole_statement/extraction/`
(`index.txt`, `01_card.txt`, `02_proof.txt`, `03_premises.txt`,
`04_premise_standing.txt`, `05_problem.txt`). I did not open these pages in any
checkout, at any commit. What I read is therefore the frozen text as the
preparer cut it; I could not and did not compare the cut with the repository.

**Claim scope and convention.** The claim is the card's `statement:` field
together with the card's Statement section, including its closing sentence on
Problem 770; the card's title and description were checked against it.
Logarithms are natural; $n$ is an integer with $n\ge2$; $h(n)$ and $P(n)$ are
as the statement defines them, with the gcd taken over the whole list. The
third question of Problem 770 is read as the problem page's Formulation states
it.

**External versions relied on** (as section 3.2 of the assignment gives them):

1. Y. Lamzouri, X. Li and K. Soundararajan, "Conditional bounds for the least
   quadratic non-residue and related problems", arXiv:1309.3595 version 1
   (13 September 2013) and version 3 (8 December 2016), read at
   <https://arxiv.org/abs/1309.3595v3>, <https://arxiv.org/html/1309.3595v3>
   and <https://arxiv.org/html/1309.3595v1>. The journal version (Math. Comp.
   84 (2015), no. 295, 2391--2412) was not used.
2. The Lean development <https://github.com/leanprover-community/riemann-hypothesis>
   at commit `40e56bab026552e089d7afcfeff08d2defb9c005` (Lean `v4.33.1`,
   Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`) and at commit
   `fcb6eac7534875d32d68030967e2deae6d686151` (Lean `v4.37.0-rc1`, Mathlib
   revision `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`), and Mathlib
   (<https://github.com/leanprover-community/mathlib4>) at those two
   revisions.

**Allowed material** (assignment section 3.3): the assignment; the six
extraction files; the three arXiv pages above; `src/Main.lean`,
`src/Statements.lean`, `lean-toolchain` and `lake-manifest.json` of the Lean
development at each of the two commits; Mathlib's
`Mathlib/NumberTheory/LSeries/RiemannZeta.lean`,
`Mathlib/NumberTheory/LSeries/DirichletContinuation.lean` and
`Mathlib/NumberTheory/DirichletCharacter/Basic.lean` at each of the two
revisions, and other Mathlib `.lean` files needed to resolve names; and
`docs/verification.md` (in full) and `docs/anatomy.md` (sections "Tiers" and
"Claims") as the frozen commit's `git show` prints them.

**Material actually read.**

- The assignment, in full; the six extraction files, in full.
- `docs/verification.md`, in full; `docs/anatomy.md`, sections "Claims" and
  "Tiers" (see Exposure below for the rest of that command's output I saw).
- The three arXiv pages, fetched once each at the exact URLs, at least 3
  seconds apart, with a generic User-Agent. The two HTML pages were converted
  to plain text locally (each formula kept as its LaTeX source). I read
  version 3 from the start through the opening of §4 and its acknowledgments,
  and compared versions 1 and 3 by a full text diff.
- The eight Lean-development files, each in full.
- Mathlib: `RiemannZeta.lean` lines 1--215 at revision `0df444a3…`, and a full
  diff of that file between the two revisions; `DirichletContinuation.lean`
  lines 1--110 at `0df444a3…`, and the cited declarations located at
  `31ce06ea…`; in `DirichletCharacter/Basic.lean`, the definitions of
  `DirichletCharacter`, `conductor` and `IsPrimitive` at both revisions. No
  other Mathlib file was opened.

**Independent reasoning and code.** The review is mathematical. One sampled
exact computation was run as an attack; it is not used as proof of anything
asymptotic. Its code is
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/util/sampled_checks.py`
(in the record's folder: `util/sampled_checks.py`). It computes $h(n)$
and $P(n)$ in exact integer arithmetic from their definitions for every
$2\le n\le N$, exits 1 if $P(n)\le h(n)\le n+1$ fails for any such $n$ or if
the problem page's sample values $h(2)=3$, $h(3)=3$, $P(3)=2$, $h(86)=5$,
$P(86)=3$ are not reproduced, and reports for information the number of
$n\le N$ with $h(n)>\max\{P(n),\lfloor(4+10^{-6})(\log n)^2\rfloor\}$ (floors
certified with 50-digit decimal logarithms; the script raises if a floor is
within $10^{-20}$ of an integer). Rerun from the record's folder with
`python3 -I util/sampled_checks.py 20000` (about 17 seconds). Output
on 2026-11-25: both checks pass; $h(n)=P(n)$ for 9784 of the 19999 values of
$n$; no $n\le20000$ has $h(n)$ above the stated maximum; the largest
$h(n)/(\log n)^2$ among $n\ge3$ with $h(n)>P(n)$ is $2.4856$, at $n=3$. Each
check can fail: check 1 fails at every even $n$ if $h$ is computed under the
pairwise reading ($h=2<P(n)$), and check 2 failed, with exit 1, on a wrong
expected value during development.

**Exposure.** No message was sent or received about the subject, no web search
was made, and nothing about Problem 770, L293, the bound, the Lean development
or any review was read beyond the allowed material. Two incidental exposures,
both mathematically empty: (1) a directory listing of the review folder showed
a file named `grading_task.md` beside the assignment; I did not open it and
know nothing of its content; (2) while locating the two named sections of
`docs/anatomy.md`, I saw the page's front matter, its opening paragraphs and
its list of section headings, all part of the allowed command's output. The
session's standing instructions were general working rules with no content
about this subject.

**Assignment defects.** None found. Section 7 below records two limits of the
commissioned read set (the corrigendum and the Lean development's imported
modules), which I treat as limitations, not defects.

## 2. Restatement

For an integer $n\ge2$ and an integer $M\ge2$ let
$D_n(M)=\gcd(2^n-1,3^n-1,\ldots,M^n-1)$, the gcd of all members of the list
together (not pairwise coprimality). Let $h(n)$ be the least $M\ge2$ with
$D_n(M)=1$, and $P(n)$ the largest prime $p$ with $p-1\mid n$. The claim
asserts, with natural logarithms:

1. **Lower bound, for every $n$.** For every integer $n\ge2$, $h(n)$ exists
   and $P(n)\le h(n)$.
2. **Upper bound, eventual, for each $A$.** For every real $A>4$ there exists
   an integer $n_0(A)$, depending only on $A$ (existence only; no value is
   claimed), such that every integer $n\ge n_0(A)$ satisfies
   $h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$.
3. **Consequence.** For every real $\epsilon>0$ there exists $n_1(\epsilon)$,
   depending only on $\epsilon$, such that every integer
   $n\ge n_1(\epsilon)$ with $P(n)>n^\epsilon$ has $h(n)=P(n)$.
4. **Consequence on Problem 770.** Item 3 answers yes to the third question as
   the problem page's Formulation states it: "For every fixed $\epsilon>0$, is
   it true for all sufficiently large $n$ that $P(n)>n^\epsilon$ implies
   $h(n)=P(n)$?", where the Formulation's $h$ and $P$ are the claim's.

The statement is unconditional. Its proof rests on a published theorem
conditional on GRH and RH, whose hypotheses the proof discharges by two Lean
theorems that the corpus accepts on public verification records. The title
and description summarize items 2 and 3.

## 3. Checklist

Rows E1--E10 are the Erdos audit checklist (assignment 4.4); F1--F7 the
canonical failure modes and N1--N12 the named patterns of the shared
checklist (assignment 4.2).

| Row | Item | Verdict | Reason |
| --- | --- | --- | --- |
| E1 | Quantifiers and scope | Pass | The lower bound is proved for every $n\ge2$ (proof §1), including $P(n)=2$; $h(n)$ is shown to exist for every $n\ge2$ ($D(n+1)=1$, §3). The upper bound is eventual, as stated, with $n_0(A)$ depending only on $A$ (§5); $n_1(\epsilon)$ depends only on $\epsilon$ (§7). No "almost all" appears. Boundary cases checked: $n=2,3$; $P(n)=2$ (odd $n$); small $n$ with $M\le1$, which (C1) excludes. Nits on the title and description are in section 7. |
| E2 | Circularity | Pass | Nothing equivalent to the bound or to $h(n)=P(n)$ is assumed. The external theorem concerns the least prime outside a proper subgroup and was proved independently of the claim; the Lean theorems concern zeros of $L$-functions. |
| E3 | Model and convention changes | Pass | $H$ is the actual kernel of $x\mapsto x^n$ on $\mathbf F_q^\times$, and $G=(\mathbb Z/q\mathbb Z)^*=\mathbf F_q^\times$ for prime $q$. The paper's GRH (zeros of the completed $\xi(s,\chi)$) and the Lean statement (zeros of Mathlib's `LFunction` in $0<\operatorname{Re}s<1$) differ in form; I re-derived the transfer (section 4, W2), including the identification of Mathlib's `LFunction` and `riemannZeta` with the classical functions. Logarithms are natural in both the claim and the paper. The claim's $h$ uses the collective gcd, as the Formulation does. |
| E4 | Finite and statistical overreach | Pass | The proof uses no finite cases and no heuristic; it states that no computation is involved, which is true. My sampled computation is reported as an attack only. |
| E5 | Uniformity | Pass | The external bound $\ell\le(\log q)^2$ holds uniformly for every integer $q\ge3000$ and every proper subgroup $H$, with no hidden "$q$ large"; I checked this in the statement and in §3.2 of the paper (it needs only $X\ge64$, which $q\ge3000$ gives). $X_0$ from the prime number theorem is absolute. $N_4$, hence $n_0(A)$, depends on $A$ only; $N_\epsilon$ and $n_1(\epsilon)$ on $\epsilon$ only, with $A=5$ fixed. |
| E6 | Extremal conclusions | Pass | The only extremal objects are the minimum $h(n)$ and the maximum $P(n)$; both are shown to exist ($2\le P(n)\le n+1$; $D(n+1)=1$). The claim makes no sharpness claim; in particular it does not claim that $A>4$ is necessary. |
| E7 | Consequences and composition | Pass | Item 3 follows from item 2 with $A=5$ and item 1 (§7, re-derived). Item 4 matches the Formulation's third question word for word in quantifiers and objects. Every hypothesis of the external theorem is discharged at the strength its proof uses (sections 4 and 6). |
| E8 | Computation | Not applicable to the subject | The proof has no computation. My own sampled check uses exact integer arithmetic, certifies each floor or raises, and exits nonzero on failure. |
| E9 | Reproduction | Not applicable to the subject | The subject states no rerun command or coverage claim. My check was run fresh from source; its rerun command is in section 1. |
| E10 | Source and verdict fidelity | Pass, with nits | The quotations of Theorem 1.1 (opening sentence and part (2)), of the §2 GRH sentence and of the hypotheses of Lemmas 2.1--2.4 match arXiv v1 and v3 verbatim; v1 and v3 agree on Theorem 1.1, §2 and §3. The v3 acknowledgment is paraphrased faithfully (nit: the source says "previous version", which is v2). The quoted Lean declarations and the definitions of `DirichletLZerosOnLine` and Mathlib's `RiemannHypothesis` match at both commits and both revisions. Not checkable within the allowed reading, and not load-bearing: "The paper is a refereed journal article", and the corrigendum. The subject quotes no verifier. |
| F1 | "almost all" upgraded to "all" | Not applicable | No almost-all statement occurs in the claim, the proof or the external theorem as used. |
| F2 | Induction presupposing termination | Not applicable | There is no induction. The existence of the least $M$ is proved directly by exhibiting $D(n+1)=1$. |
| F3 | Probabilistic or averaging heuristics as proofs | Pass | None used. The paper's explicit formulas are exact identities with $|\theta|\le1$ error terms, not heuristics. |
| F4 | Circular use of an equivalent statement | Pass | As E2. |
| F5 | Exceptional sets dropped from density arguments | Not applicable | No density argument occurs; the claim says nothing about the densities of the first question of Problem 770. |
| F6 | Finite verification cited as more than base cases | Not applicable | No finite verification is cited. |
| F7 | Relaxed or averaged system standing in for actual objects | Pass | The argument works with the actual subgroup and the actual $L$-functions; the Lean-to-classical transfer is proved, not assumed (W2). |
| N1 | Model-class transport instead of entailment | Not applicable | No axiom systems or certificate classes are classified. The nearest analogue, Lean statement versus the paper's GRH, was checked by entailment, not by resemblance (W2). |
| N2 | Uniformity asserted from finitely many instances | Pass | No constant is fitted to instances; dependences are stated (E5). |
| N3 | Extremal claims audited in the claim's own units | Not applicable | The claim has no sharpness, infimum or attainment sentence. |
| N4 | Consequence sentences are claim surfaces | Pass | Attacked separately: the $\epsilon$ consequence (section 5), the Problem 770 sentence against the Formulation and Statement (modified), and the consequence clause of the description (nit, section 7). |
| N5 | Carry hypotheses actually used | Pass | Each used hypothesis is carried: $q$ prime, $q\ge3000$ (from $M\ge3000$), $H$ proper (by supposition, then refuted), $r\le\pi(M)$, $\pi(M)\ge M/(2\log M)$. No inventory property is involved. |
| N6 | A composition inherits its unproved premises | Pass, with stated boundary | Every clause the proof consumes from the paper is in its statement, and its GRH and RH hypotheses are discharged (W2). The unconditional conclusion rests on accepting the two Lean theorems on the corpus's recorded standing (section 6); this reviewer did not and could not rebuild them. |
| N7 | Reproducibility notes are claims | Pass | The subject's only such notes are "It is not computed" ($n_0(A)$) and "No computation is involved"; both are true of the proof. |
| N8 | Verifier quotations are claims | Not applicable to this reviewer | The subject contains no characterization of a verifier's ruling on L293. The proof's sentence on library acceptance of the Lean theorems agrees with `04_premise_standing.txt` and `docs/anatomy.md` "Tiers"; the grader checks standing text. |
| N9 | Verdict words spelled in full | Pass | This report writes **refutation-failed** in full. |
| N10 | Certified-bracket functions fail loudly | Not applicable to the subject | The subject has no numeric routine. My script raises on an uncertified floor. |
| N11 | A harness leg with no failing input is decoration | Not applicable to the subject | The subject has no harness. Each leg of my check has a named failing input (section 1). |
| N12 | A gate that reads caches instead of re-running | Not applicable to the subject | The subject has no gate. My check recomputes everything on each run. |

## 4. Weakest steps

### W1. The external input (4.1): $q\mid D(M')$, $M'\ge3000$, $H$ proper $\Rightarrow\log q>\sqrt{M'}$

This is the only step that leaves elementary number theory. Re-derivation. Let
$M'\ge3000$, let $q$ be a prime dividing $D(M')$, let
$H=\{x\in\mathbf F_q^\times:x^n=1\}$, and suppose $H\ne\mathbf F_q^\times$.

- $q>M'$: if $q\le M'$ then $q^n-1$ is in the list, so $q\mid q^n-1$ and
  $q\mid1$.
- Hypotheses of Theorem 1.1 (v3 §1.1): $q$ is an integer $\ge3000$; $H$ is a
  proper subgroup of $(\mathbb Z/q\mathbb Z)^*=\mathbf F_q^\times$; for part
  (2), the only prime dividing $q$ is $q$, and $q>(\log q)^2$ because
  $e^t>t^2$ for $t>0$ (the minimum of $e^t/t^2$ on $(0,\infty)$ is
  $e^2/4>1$).
- Conclusion of part (2): a prime $\ell\le(\log q)^2$ whose residue is not in
  $H$. Since $\ell\le(\log q)^2<q$, the residue is a unit. Every $k\in[1,M']$
  has $k^n\equiv1\pmod q$ (for $k\ge2$ because $q\mid k^n-1$), so all primes
  $\le M'$ lie in $H$; hence $\ell>M'$, so $(\log q)^2>M'$ and
  $q>e^{\sqrt{M'}}$.

Composition: §5 uses (4.1) only with $M'=M=\lfloor A(\log n)^2\rfloor\ge3000$
(condition (C1)), to place every product of $r\le\sqrt M/\log M$ primes
$\le M$ in $[2,q-1]$: such a product is at most $M^r=e^{r\log M}\le
e^{\sqrt M}<q$. The exponent matches exactly: the constant $1$ in
$\ell\le(\log q)^2$ is what allows $r$ up to $\sqrt M/\log M$.

I also checked the paper's proof of part (2) (v3 §3 opening and §3.2, identical
in v1) line by line, given Lemmas 2.1--2.4. With $\chi$ nonprincipal modulo
$q$ and trivial on $H$, and supposing all primes $\le X$ lie in $H$ with
$X\ge(\log q)^2\ge(\log3000)^2>64$: (3.4) follows from Lemma 2.1 since
$\chi(n)=1$ on prime powers $n\le X$; Lemma 2.4 gives
$\sum_{n\le X}\frac{\Lambda(n)}n(1-\frac nX)\ge\log X-\frac85$ (as
$1+\gamma+2|B|/8<1.59$); Lemma 2.3 then bounds $|\operatorname{Re}B(\tilde\chi)|$,
using $(1-X^{-1/2})^{-2}\le1+\frac5{2\sqrt X}$ for $X\ge64$ (convexity, checked
at $X=64$: $1.3061\le1.3125$), $E_{\mathfrak a}(X)\le0.1390$ (in fact
$E_0(X)<-0.89$, $E_1(X)<-0.27$), and the step to
$\frac{\log q}2-\frac{\log X}2-\frac47$ (the difference is decreasing in $X$
and equals $-0.026$ at $X=64$); Lemma 2.2 and $\log q\le\sqrt X$ give (3.5).
Then (3.4) minus (3.5) is at least
$\sqrt X(\frac17-2|B|)+(2-\log2\pi)\log X+\frac17-2|B|>0$ with
$|B|=0.02309\ldots$, the contradiction. The only $L$-functions used are $\zeta$
(Lemmas 2.1, 2.4, under RH) and the primitive $\tilde\chi$ inducing $\chi$
(Lemmas 2.2, 2.3, under GRH, which require modulus $\ge3$); for prime $q$,
$\tilde\chi=\chi$ has modulus $q$. The proof page's account of the interface
is correct.

### W2. Discharging the paper's GRH and RH by the two Lean theorems

The paper's GRH (v3 §2) is a statement about the completed function
$\xi(s,\chi)=(q/\pi)^{s/2}\Gamma(\frac{s+\mathfrak a}2)L(s,\chi)$ of a primitive
$\chi$: its zeros, "precisely the non-trivial zeros of $L(s,\chi)$", are
$\frac12+i\gamma_\chi$. The Lean theorem `LFunction_eq_zero_re` has type
`DirichletLZerosOnLine`: for every $N$ with `NeZero N`, every
`χ : DirichletCharacter ℂ N` and every $s$ with $0<\operatorname{Re}s<1$ and
`DirichletCharacter.LFunction χ s = 0`, $\operatorname{Re}s=1/2$. Re-derivation
of the transfer for $\chi$ primitive modulo $q\ge3$:

1. Mathlib's `LFunction χ` is the classical $L(s,\chi)$ on all of $\mathbb C$:
   it equals `LSeries (χ ·) s` $=\sum_{n\ge1}\chi(n)n^{-s}$ for
   $\operatorname{Re}s>1$ (`LFunction_eq_LSeries`) and is entire for
   $\chi\ne1$ (`differentiable_LFunction`); a primitive character of modulus
   $\ge3$ is not the trivial `MulChar`, so the identity theorem applies.
2. In $\operatorname{Re}s>0$ the factor $(q/\pi)^{s/2}\Gamma(\frac{s+\mathfrak
   a}2)$ is finite and nonzero ($\Gamma$ has no zeros and its poles are at
   $s=-\mathfrak a-2k\le0$), so there the zeros of $\xi$ and $L$ coincide.
3. $L(s,\chi)\ne0$ for $\operatorname{Re}s\ge1$ (Euler product; classical
   nonvanishing on $\operatorname{Re}s=1$), so $\xi(s,\chi)\ne0$ there.
4. For $\operatorname{Re}s\le0$, $\xi(s,\chi)=\epsilon_\chi\xi(1-s,\bar\chi)$
   with $|\epsilon_\chi|=1$, $\bar\chi$ primitive and
   $\operatorname{Re}(1-s)\ge1$, so $\xi(s,\chi)\ne0$ by step 3.
5. Hence every zero of $\xi(s,\chi)$ is a zero of `LFunction χ` with
   $0<\operatorname{Re}s<1$, and the Lean theorem (with $N=q$) gives real part
   $1/2$.

Two checks that the Lean statement is not in tension with known zeros: the
trivial zero $L(0,\chi)=0$ of an even primitive $\chi$ is not a zero of $\xi$
(the pole of $\Gamma(s/2)$ cancels it) and lies outside the open strip; for an
imprimitive character the extra Euler factors $1-\tilde\chi(p)p^{-s}$ vanish
only on $\operatorname{Re}s=0$, also outside the strip.

RH: the paper's $\rho$ are the zeros of $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$,
that is the zeros of $\zeta$ other than $-2,-4,\ldots$ (cancelled by poles of
$\Gamma(s/2)$), with $s=0$ and $s=1$ excluded ($\zeta(0)=-1/2$; the pole at 1).
Mathlib's `riemannZeta` agrees with the classical $\zeta$ on
$\mathbb C\setminus\{1\}$ (`zeta_eq_tsum_one_div_nat_cpow` for
$\operatorname{Re}s>1$, `differentiableAt_riemannZeta` for $s\ne1$, identity
theorem on a connected open set). `RiemannHypothesis` quantifies over every
zero other than $-2(n+1)$, $n\in\mathbb N$, and $s=1$, so every $\rho$ has
real part $1/2$. Both lemmas that assume RH (2.1 and 2.4) use only this.

Composition: with GRH for the primitive characters modulo prime $q$ and RH,
Theorem 1.1(2) holds for prime $q\ge3000$, so (4.1) holds for every $M'\ge3000$
without hypothesis, given the accepted Lean theorems.

### W3. The count: $|S|>n$ for $n\ge n_0(A)$, which is where $A>4$ enters

Re-derivation. Let $M=\lfloor A(\log n)^2\rfloor$ and
$r=\lfloor\sqrt M/\log M\rfloor$, and assume (C1)--(C4). $S$, the set of
products of $r$ distinct primes $\le M$, has $\binom{\pi(M)}r$ elements by
unique factorization ($1\le r\le\pi(M)$ by (C3)). Each factor of
$\binom Nr=\prod_{i<r}\frac{N-i}{r-i}$ is at least $N/r$ since
$r(N-i)-N(r-i)=i(N-r)\ge0$, so $|S|\ge(\pi(M)/r)^r\ge(\sqrt M/2)^r$, using
$\pi(M)\ge M/(2\log M)$ and $r\le\sqrt M/\log M$. Let $q$ be a prime dividing
$D(M)$. If $H$ were proper, then by W1 and (3.3) $S$ would map injectively
into $H$, so $|S|\le|H|=\gcd(n,q-1)\le n$, while (C4) gives
$\log|S|\ge r\log(\sqrt M/2)>\log n$. So $H=\mathbf F_q^\times$, $q-1\mid n$
and $q\le P(n)$ (5.3).

Why (C4) holds eventually exactly when $A>4$ is used: with
$r>\sqrt M/\log M-1$ and $\log(\sqrt M/2)=\frac12\log M-\log2>0$,
$$
r\log\tfrac{\sqrt M}2>\tfrac{\sqrt M}2-\tfrac{(\log2)\sqrt M}{\log M}-\tfrac{\log M}2+\log2>\tfrac{\sqrt M}2\,g(M),
\qquad g(t)=1-\tfrac{2\log2}{\log t}-\tfrac{\log t}{\sqrt t},
$$
(I re-expanded the product; the last step drops $+\log2$), and
$\sqrt M>\log n\sqrt{A-(\log n)^{-2}}$, so the left side exceeds
$\Phi(n)\log n$ with $\Phi(n)\to\sqrt A/2$. The bound $g(t)>0$ for
$t\ge3000$ was checked by hand: $e^8<2.72^8=2996.07$, so $\log3000>8$;
$2^{10}=1024<2.7^7=1046.0$, so $2\log2<1.4$; $2.718^4=54.58$, so $\log54<4$
and $\log t/\sqrt t\le2\log54/54<0.15$. (C1) holds exactly for
$n\ge\exp\sqrt{3000/A}$ because $3000$ is an integer; (C2) from the prime
number theorem (Chebyshev's bound would also do); (C3) from $\sqrt t>\log t$
(minimum $2-\log4>0$ at $t=4$) and $\sqrt M\ge2$. So the set of $N$ beyond
which (C1)--(C4) all hold is nonempty and $n_0(A)$, its least element, exists.

Composition into §6: with $M^*=\max\{P(n),M\}\ge M$, a prime $q\mid D(M^*)$
divides $D(M)$ (0.1), so $q\le P(n)\le M^*$ by (5.3), against $q>M^*$ (2.1).
So $D(M^*)=1$ and $h(n)\le M^*$.

## 5. Strongest attack

**The attack: the threshold $A>4$ is exactly calibrated, so any slack in the
external constant, in its range, or in the count breaks the upper bound as
stated.** The count gives $\log|S|\approx r\cdot\frac12\log M\approx\frac12\sqrt M$,
and $\sqrt M\approx\sqrt A\log n$, so $|S|\approx n^{\sqrt A/2}$; the
argument closes iff $\sqrt A/2>1$. If the published bound were
$\ell\le c(\log q)^2$ with $c>1$ (as in Bach's explicit bounds $2(\log q)^2$
and $3(\log q)^2$, which §1.1 of the paper recalls), (4.1) would only give
$\log q>\sqrt{M/c}$, $r$ would have to shrink to $\sqrt{M/c}/\log M$, and the
same count would need $A>4c$. So I attacked each place where a constant or a
range could leak.

1. **The constant and form of part (2).** Read verbatim at v1 and v3: "there
   is a prime $\ell\leq(\log q)^{2}$ with $\ell$ not lying in the subgroup
   $H$", with no $B(q)$ term and no $o(1)$. Logarithms are natural (the
   paper's constants $\log2\pi$, $e^\gamma$ and $\psi_0(1)=-\gamma$ fix this).
   Failed to break.
2. **A hidden "q sufficiently large".** The theorem says "Let $q\geq3000$ be an
   integer". In §3.2 the only largeness used is $X\ge64$, implied by
   $X\ge(\log3000)^2=64.1\ldots$, and the final contradiction has a positive
   margin for every such $X$ (W1). The claim's $q$ satisfies $q>M\ge3000$.
   Failed to break.
3. **A hidden input beyond GRH/RH, or a character the Lean theorem does not
   reach.** §3.2 uses Lemmas 2.1--2.4 only (Lemma 3.1 is not needed because
   $q$ has no prime factor below $X$); the lemmas' hypotheses are RH and GRH
   for one primitive character of modulus $q\ge3$. The Lean theorem covers
   every character of every modulus, and the transfer to the $\xi$-form holds
   (W2). The error acknowledged in v3 is in Lemma 6.1 and affects Theorems 1.2
   and 1.3; Lemma 6.1 is used only in §6, and §§1.1, 2 and 3 are identical in
   v1 and v3. Failed to break.
4. **Losses in the count.** The floor in $r$ (a loss of at most one factor),
   the factor $2$ in $\pi(M)\ge M/(2\log M)$ (base $\sqrt M/2$ instead of
   $\sqrt M$) and the floor in $M$ each cost a relative $o(1)$ in
   $\log|S|/\log n$, which (5.1)--(5.2) absorb: $\Phi(n)\to\sqrt A/2$
   exactly. The requirement $s<q$ for $s\in S$ is met with no room to spare
   but met: $r\log M\le\sqrt M<\log q$. Failed to break.
5. **The consequences.** For fixed $\epsilon$, $P(n)>n^\epsilon>5(\log n)^2\ge
   \lfloor5(\log n)^2\rfloor$ for $n\ge N_\epsilon$, so the maximum is $P(n)$
   and the two bounds pinch. For $\epsilon\ge1$ the hypothesis forces
   $P(n)=n+1$, and for $\epsilon$ large it is vacuous since $P(n)\le n+1$;
   the statement holds in both cases. Against the problem page: the
   Formulation's $h$ (least $M\ge2$, collective gcd, $n\ge2$) and $P$ are the
   claim's; its third question quantifies "for every fixed $\epsilon>0$ ...
   for all sufficiently large $n$", which is item 3 exactly; Statement
   (modified) agrees; the original Statement's "the greatest prime such that
   $p-1\mid n$ and $p>n^\epsilon$" is equivalent to $P(n)>n^\epsilon$.
   Failed to break.
6. **The finite clause.** $P(n)\le h(n)$ for every $n\ge2$ is refutable by one
   $n$. The proof is a two-line Fermat argument, and the sampled exact check
   confirms it, with $h(n)\le n+1$, for all $2\le n\le20000$. Failed to break.

No counterexample, error or unproved load-bearing step was found. The attack
failed because the external theorem supplies exactly the constant $1$ for
every integer $q\ge3000$, its proof needs only RH and GRH for primitive
characters, and the count's lower-order losses are all $o(\log n)$.

## 6. Premises

**Native claims.** No native corpus claim is consumed. The card's `depends_on`
is `[]`, and neither the kept card text nor the proof uses any other L-claim;
I found none in the subject. No batch order applies.

**External premise 1: Lamzouri--Li--Soundararajan, Theorem 1.1(2).**

- Source and version: arXiv:1309.3595 v1 and v3 (HTML); identical in the cited
  parts.
- Statement and locator: v3 §1.1, Theorem 1.1: "Assume GRH. Let $q\geq3000$ be
  an integer, and let $H$ be a proper subgroup of
  $G=({\mathbb Z}/q{\mathbb Z})^{*}$." Part (2): "Suppose $q$ is not divisible
  by any prime below $(\log q)^{2}$. Then there is a prime $\ell\leq(\log
  q)^{2}$ with $\ell$ not lying in the subgroup $H$." GRH in the form of §2
  (paragraph after the definition of $\xi(s,\chi)$, before (2.3)). Lemmas
  2.1 and 2.4 ("Assume RH"), Lemmas 2.2 and 2.3 ("Assume GRH. Let $q\geq3$
  and let $\chi\pmod q$ be a primitive Dirichlet character"). Proof: §3
  opening paragraph and §3.2, displays (3.4) and (3.5).
- Hypotheses and discharge: $q\ge3000$ from $q>M'\ge3000$; $H$ proper by
  supposition; no prime factor of $q$ below $(\log q)^2$ since $q$ is prime
  and $q>(\log q)^2$; GRH and RH by premises 2 and 3 (W2).
- Specialization and range: $q$ prime with $q>M\ge3000$,
  $H=\ker(x\mapsto x^n)$, conclusion used as $\ell>M$, hence
  $q>e^{\sqrt M}$.
- Reading depth: **proof partially verified**. Statement, §2 convention and
  the statements of Lemmas 2.1--2.4 read clause by clause in v1 and v3; the
  §3 opening and §3.2 verified line by line, including every numerical
  inequality, given Lemmas 2.1--2.4; the proofs of Lemmas 2.2--2.4 read for
  structure (contour shift, where GRH or RH enters), their constants not
  verified; the paper gives no separate proof of Lemma 2.1. The journal
  version and the corrigendum were not read (outside the allowed reading).

**External premise 2: `LFunction_eq_zero_re`.**

- Source and version: `src/Main.lean` of the Lean development, line 10 at
  commit `40e56bab…` (`theorem LFunction_eq_zero_re : DirichletLZerosOnLine`,
  whose proof is one term, to be read in full at the source) and lines
  51--52 at commit `fcb6eac7…`; its type
  is defined in `src/Statements.lean`, lines 10--12 at `40e56bab…` and lines
  14--16 at `fcb6eac7…`, identically; its header line reads
  ```lean
  def DirichletLZerosOnLine : Prop :=
  ```
  and it says that for every N ≥ 1, every Dirichlet character χ modulo N with
  complex values and every complex s with 0 < Re s < 1 and L(s, χ) = 0
  (L(s, χ) Mathlib's `DirichletCharacter.LFunction χ s`), Re s = 1/2; its
  full text is to be read at the source. Mathlib names it uses:
  `DirichletCharacter` (an abbreviation for `MulChar (ZMod n) R`,
  `DirichletCharacter/Basic.lean` line 40 at
  `0df444a3…`, line 39 at `31ce06ea…`) and `DirichletCharacter.LFunction`
  (`DirichletContinuation.lean` line 61 at `0df444a3…`, line 60 at
  `31ce06ea…`; `LFunction_eq_LSeries` lines 75--77 / 74--75;
  `differentiable_LFunction` lines 98--100 / 97--98; `LFunction_modOne_eq`
  line 67 / 66). Toolchain pins as stated in section 1 (from `lean-toolchain`
  and `lake-manifest.json` at each commit).
- Hypothesis discharged: the paper's GRH for primitive characters of modulus
  $\ge3$ (W2), used for the single primitive character modulo prime $q$ in
  Lemmas 2.2 and 2.3.
- Reading depth: **claims checked**. The statement was read against its
  definition and Mathlib's definitions at both commits and revisions; the
  proof was not read and nothing was built (building is prohibited). The
  imported modules that supply the proof are outside the allowed reading; the
  reading that `RiemannHypothesis` and `DirichletCharacter.LFunction` in these
  files are Mathlib's rests on Lean's name resolution (`Main.lean` opens no
  namespace, and a second root declaration of the same name cannot be
  imported beside Mathlib's) and on the recorded standing.

**External premise 3: `riemannHypothesis`.**

- Source and version: `src/Main.lean`, line 4 at `40e56bab…`
  (`theorem riemannHypothesis : RiemannHypothesis`, whose proof is one term,
  to be read in full at the source)
  and lines 46--47 at `fcb6eac7…`. Its type is Mathlib's, defined in
  `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` lines 185--186 at both
  revisions, identically:
  ```lean
  def RiemannHypothesis : Prop :=
    ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
  ```
  with `riemannZeta` at line 121, `differentiableAt_riemannZeta` at line 139
  and `zeta_eq_tsum_one_div_nat_cpow` at line 207 of the same file (same
  lines at both revisions; the file differs between revisions only in imports
  and proof-tactic names).
- Hypothesis discharged: RH as used in Lemmas 2.1 and 2.4 (W2).
- Reading depth: **claims checked**, as for premise 2.

**Premises' standing, as `04_premise_standing.txt` gives it.**

- Premise page 1, Read status: "Claims checked: the theorem and the convention
  of §2 were read clause by clause at the HTML of arXiv v1 and v3, which
  agree; the proof of part (2) in §3.2 was read for which $L$-functions it
  uses, not checked line by line. The journal version was not compared, and
  the corrigendum that the source card names was not read. Nothing here is
  independently reviewed."
- Premise page 2, Read status: "Claims checked: the statement was read against
  the definition in `src/Statements.lean` and Mathlib's definitions of
  `DirichletCharacter.LFunction` and `riemannZeta`; the proof was not read,
  and nothing was built here." Standing: "Accepted on the public verification
  records named on the source card, without a rebuild or kernel replay here.
  For this theorem the record is the kernel checks, the axiom report and the
  independent rebuild on Sutherland's page; the joint certification of the
  Lean FRO and the Mathlib Initiative does not discuss it."
- Premise page 3, Read status: "Claims checked: the statement was read against
  Mathlib's definition of `RiemannHypothesis`; the proof was not read, and
  nothing was built here." Standing: "Accepted on the public verification
  records named on the source card, without a rebuild or kernel replay here.
  The joint statement of the Lean FRO and the Mathlib Initiative certifies
  this theorem's statement and proof."

`docs/anatomy.md` "Tiers" names this Lean proof of RH and of GRH for Dirichlet
$L$-functions as accepted under the named exception for external Lean proofs
on published verification records. The GRH theorem rests on a narrower
public record than the RH theorem; the grader decides whether that matters.

**Explicit assumptions** (used without proof in the proof or in my
re-derivations):

- The two Lean theorems, on their recorded standing (above).
- Lemmas 2.1--2.4 of the paper as stated, and the classical analytic facts the
  paper recalls in §2: Hadamard factorization and the functional equation
  $\xi(s,\chi)=\epsilon_\chi\xi(1-s,\bar\chi)$ with $|\epsilon_\chi|=1$.
- $L(s,\chi)\ne0$ for $\operatorname{Re}s\ge1$ and $\chi$ nonprincipal;
  $\Gamma$ has no zeros and its poles are the nonpositive integers; the
  identity theorem; $\zeta(0)=-1/2$.
- Existence of a nonprincipal character trivial on a proper subgroup (used
  inside the paper).
- Fermat's little theorem; $\mathbf F_q^\times$ is cyclic and $x^n=1$ has
  $\gcd(n,m)$ solutions in a cyclic group of order $m$; unique factorization.
- The prime number theorem, used only for $\pi(x)\ge x/(2\log x)$ for
  $x\ge X_0$.
- Numerical constants: $3000$ (from the theorem); $e^8<2996.1$;
  $2^{10}<2.7^7$; $e^4>54.5$; $e^2>4$; $2-\log4>0$; $|B|=0.02309\ldots$ and
  $\gamma=0.5772\ldots$ in my check of §3.2. All checked by hand.

## 7. Verdict and limitations

**Verdict: refutation-failed.** The proof establishes the statement exactly as
stated: the lower bound for every $n\ge2$, the upper bound for every real
$A>4$ and all $n\ge n_0(A)$ with natural logarithms, the consequence for every
fixed $\epsilon>0$, and the affirmative answer to the third question of
Problem 770 as its Formulation states it. The conclusion is unconditional
given the two Lean theorems on their recorded standing.

**Minor findings** (none affects the statement or the proof):

1. *Title.* "A polylogarithmic bound for the collective gcd threshold", read
   literally as a polylogarithmic bound on $h(n)$, is false: for every prime
   $p$, $n=p-1$ has $P(n)=n+1$, so $h(n)=n+1$. The statement's bound is
   $\max\{P(n),\lfloor A(\log n)^2\rfloor\}$; only the second term is
   polylogarithmic.
2. *Description.* Its last clause, "so P(n) > n^eps gives h(n) = P(n) for each
   fixed eps > 0", leaves "for $n\ge n_1(\epsilon)$" to the sentence's opening
   "all large n". Read for every $n$, it fails at $n=3$ for
   $\epsilon<\log2/\log3$ ($P(3)=2$, $h(3)=3$).
3. *Proof §5.* Conditions (C2)--(C4) involve $\log M$ and $r$, which are
   undefined when $M\le1$ (for example $n=2$ and $4<A<2/(\log2)^2$). The
   definition of $n_0(A)$ is unaffected, since such $n$ fail (C1).
4. *Proof §4, source remarks.* "Earlier version" paraphrases v3's "previous
   version" (v2). "The paper is a refereed journal article" and the
   corrigendum could not be checked within the allowed reading; neither is
   load-bearing.

**Limitations.**

- The Lean theorems were not built or replayed, and their proofs and imported
  modules were outside the allowed reading. The unconditional conclusion
  inherits their recorded standing.
- The paper's Lemmas 2.1--2.4 were taken as stated; only the deduction of
  Theorem 1.1(2) from them was verified line by line.
- The journal version and its corrigendum were outside the allowed reading.
  The risk to Theorem 1.1 is low on the evidence read: the v3 acknowledgment
  locates the known error in Lemma 6.1, which only §6 (Theorems 1.2 and 1.3)
  uses, and Theorem 1.1, §2 and §3 are identical in v1 (2013) and v3 (2016).
- The extraction was read as supplied; its fidelity to the repository at the
  freeze was not independently checked, as the assignment requires.
- The sampled computation covers $n\le20000$ only and bears on the
  asymptotic upper bound for information only.
