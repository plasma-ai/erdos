---
name: number_theory/liu_2026_number_theory_notes/evidence/verify/statement_fidelity/report
title: "Problem 323 — whole-statement fidelity review"
desc: |
  Review for Problem 323. The grade covers both lower bounds for fixed integer
  parameters and the whole Lean result page. The constants and thresholds may
  depend on those parameters and, on the diagonal, on the positive real error
  parameter. The review accounts for real cutoffs by flooring. The separate
  claim has only partial coverage. The positive asymptotic coefficient for
  fewer summands than the exponent and the separate density-zero variant are
  outside the checked statement.
created: 2026-12-22T04:25:22Z
updated: 2026-12-22T04:25:22Z
---

# Problem 323 — whole-statement fidelity review

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the frozen extraction
at 03:54 UTC on 2026-12-22. The freeze time was 03:50:33 UTC that day.
The question was whether
`JSP269.erdos_323`, including `JSP269.f` and every hypothesis, gives both
affirmative answers for fixed integer parameters and how much of the separate
claim it states.

The reviewer had a fresh, isolated context, had no role in constructing the
subject and read only the permitted frozen material. The readings were
`docs/verification.md`, the following extracts in `subject.md` and the two
comparison files. The subject was unchanged. There was no exposure to other
reviews, author discussions, outside searches or proof material.

- `wiki/problems/diophantine_problems/E0323/_index.md`, lines 30–44 (Statement).
- `wiki/problems/diophantine_problems/E0323/claims/2026_12_12_liu.md`,
  lines 33–37 (Claim).
- Under `library/number_theory/liu_2026_number_theory_notes/`,
  `erdos_323_lean.md`, lines 22–30 (result), and
  `evidence/assets/comparator/`, files `Challenge.lean` and `comparator.json`.

## Restatement

`comparator.json` lines 2–7 select just `JSP269.erdos_323` against module
`Challenge` for `JSP269.Solution`. The definition list is empty. The theorem
nevertheless uses `JSP269.f` directly. Lines 17–26 of `Challenge.lean` import
Mathlib and define $F_{k,m}(x)$ for natural $k,m,x$ as the number of distinct
nonnegative integers at most $x$ representable as a sum of exactly $m$ powers
of nonnegative integers with common exponent $k$.

Lines 28–32 assert the conjunction of these statements.

1. For each integer $k\ge1$ and each real $\epsilon>0$ there are
   $c=c(k,\epsilon)>0$ and a natural $X=X(k,\epsilon)$ such that every natural
   $x\ge X$ satisfies $F_{k,k}(x)\ge c x^{1-\epsilon}$.
2. For each integer pair $1\le m<k$ there are $c=c(k,m)>0$ and a natural
   $X=X(k,m)$ such that every natural $x\ge X$ satisfies
   $F_{k,m}(x)\ge c x^{m/k}$.

There is no other premise. In lines 29–30, using $k$ as an argument of `f`
fixes its type to $\mathbb N$. The real zero fixes $\epsilon$ to $\mathbb R$.
In line 32 both sides of the division are real, so even $m=1,k=2$ gives
a square root. There is no truncation of $1-\epsilon$ for $\epsilon>1$.

## Weakest steps

1. **What gets counted.** The set in line 26 lies in $\{0,\ldots,x\}$, so
   `.ncard` gives its finite cardinality. Each function on `Fin m` is an
   ordered list of $m$ bases, with indices shifted by one from the result
   page. The sum uses every index. Repetition and zero are allowed. Permuting
   the list or obtaining the same sum in a different way gives just one set
   member, since the function is existentially quantified. Negative integers
   cannot occur as sums. Even if negative bases giving nonnegative powers
   are allowed, taking absolute values preserves each such power. The
   all-zero list includes zero. For $k=m=1$ the count is $x+1$.
2. **Direction and strength.** At `atTop` on naturals the displayed Big O
   means that eventually $|x^a|\le C |F_{k,m}(x)|$ for one real $C$.
   Restricting to $x\ge1$ makes the left side positive and the count
   nonnegative, forcing $C>0$. Taking $c=1/C$ gives precisely the lower
   bound, and the reciprocal substitution works in reverse. No value of
   a real power at zero matters.
3. **Real cutoffs.** For real $t\ge2$ the count is exactly the count at
   $n=\lfloor t\rfloor$. Since $t/2\le n\le t$,
   $n^a\ge 2^{-\max(a,0)}t^a$ for either exponent, including zero and
   negative values. Thus the natural bound transfers to every sufficiently
   large real cutoff. Restriction gives the converse.

## Strongest attack — parameter dependence

Could $\gg_\epsilon$ and the unsubscripted $\gg$ require uniform bounds?
The Statement first fixes $m,k$, and the Claim explicitly permits dependence
on $k$ in the first bound and on $k,m$ in its second leading coefficient.
A uniform reading would change the question materially.

- If only the first constant must be independent of $k$, apply the first
  bound with $\epsilon/2$. Eventually $c(k,\epsilon/2)x^{\epsilon/2}\ge1$,
  so the constant can even be one if the cutoff may depend on $k$.
  A common positive constant **and** cutoff would fail for $\epsilon=1/2$
  at $x=2^k-1$ as $k$ grows. Only bases zero and one fit, giving $k+1$
  values against $\sqrt{2^k-1}$.
- Even allowing separate cutoffs, the second constant cannot be absolute.
  Each base is at most $N=\lfloor x^{1/k}\rfloor$. Sort the bases and add
  $i$ to the $i$th for $1\le i\le m$. The resulting strictly increasing
  list in $\{1,\ldots,N+m\}$ determines the sum, so there are at most
  $\binom{N+m}{m}$ distinct sums. For fixed $m,k$, division of this
  upper bound by $x^{m/k}$ gives
  $\prod_{i=1}^m((N+i)/x^{1/k})/m!\to1/m!$.
  Taking $k=m+1$ and then letting $m$ grow excludes a common positive
  lower constant.

Thus the fixed-parameter reading fits the supplied sources. The Lean
quantifiers would not give simultaneous uniform estimates.

## Checklist

- **Quantifiers and scope — matches.** The two branches exhaust the allowed
  pairs. Equality belongs only to the first. Both hold on full tails without
  exceptional sets, including $\epsilon=1$ in the first.
- **Circularity — absent in the translation.** The count needs no growth
  estimate or induction. Proof circularity lies outside this review.
- **Model and convention changes — resolved.** The finite set, integral
  powers and floor argument above preserve the objects and cutoffs.
- **Finite and statistical overreach — absent.** The comparisons hold
  symbolically. No sampling or averaging enters them.
- **Uniformity — matches for fixed parameters.** The attack above identifies
  exactly what stronger readings would require.
- **Extremal conclusions — inapplicable.** Neither bound specifies an optimal
  constant.
- **Consequences and composition — limited.** A positive asymptotic equivalent
  implies the second bound by taking half its coefficient eventually. The
  Lean target only bounds the ratio below. Even the multiset upper bound
  supplies no convergence assertion.
- **Computation — inapplicable.** This is a mathematical reading of the types.
- **Reproduction — inapplicable.** No run or cached result supports the review.
- **Source and verdict fidelity — matches the result page.** Both clauses
  agree with its lines 22–30. The stronger Claim is distinguished below.
  No prior verdict was supplied or used.

## Premises and limits

The reading assumes ordinary Mathlib meanings of the displayed notation.
No local claim, external theorem or proof of a growth estimate serves as a
premise. The extraction identifies `Erdos323/JSP269/Targets.lean` lines 20–21
and `Erdos323/JSP269/Solution.lean` lines 32–36 as upstream locations.
Those files and the toolchain were outside the reading set. Line 33 of
`Challenge.lean` is a placeholder. The configuration alone establishes
neither agreement with the upstream definitions nor successful replay.

## Verdict

**Full statement fidelity for Problem 323 under the fixed-parameter
convention.** Both lower bounds and the complete result-page statement
survive the attacks. **Partial coverage of the separate Claim.** For $m<k$,
the existence of a positive limit of $F_{k,m}(x)/x^{m/k}$ is absent from
the selected theorem. This review makes no judgment on the proof or on
whether that stronger limit holds.
