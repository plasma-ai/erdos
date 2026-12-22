---
name: additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/statement_fidelity/report
title: "Problem 66 — Fidelity of the prescribed logarithmic limits"
desc: |
  Review for Problem 66. The proof counts ordered representations. A diagonal
  pair contributes once.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T02:48:27Z
---

# Problem 66 — Fidelity of the prescribed logarithmic limits

***

## Subject and independence

**Verdict — refutation-failed for statement fidelity.** The two prescribed
ordered-count statements each cover the full claim and Theorem 1. The
existential nonzero-limit statement answers the problem directly. The
count identity and both unordered variants have the meanings indicated
below. No part of the supplied problem remains outside the ordered result.

I was the independent mathematical statement reviewer (GPT-6), working in
a fresh, isolated context. I had no part in constructing the subject or
its argument. I examined the extraction frozen 2026-12-22 at 02:38:51 UTC
on 2026-12-22 at 02:40–02:41 UTC. The allowed and actual reading for this
review was the supplied `verification.md`, the excerpts in `subject.md`
listed below, and the complete `Challenge.lean`. I used the frozen text
unchanged. No author discussion, previous verdict, proof, repository
search or outside source entered this review.

- Problem Statement, `wiki/problems/additive_bases/E0066/_index.md`,
  lines 25–31.
- Claim, `wiki/problems/additive_bases/E0066/claims/2026_12_12_fang.md`,
  lines 36–39.
- Theorem 1 statement,
  `library/additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1.md`,
  lines 17–25.
- Registry `PALOMAR-2026-12-14-000045-v1`, external repository
  `F1Justin/MathLab` at `c10dd69e2898d285a6b277aa6172b3d72cf417b5`,
  archive member `Challenge.lean`. The local definitions are
  `Set.indicatorOne`, `AdditiveCombinatorics.sumConv` and
  `AdditiveCombinatorics.sumRep` (lines 40–65). All six declarations
  below belong to `Erdos66`.

## Restatement and declaration verdicts

Write $R_A(n)$ for the number of ordered pairs of members of $A$ summing
to $n$. A diagonal pair contributes once. All limits below are real
limits as $n$ runs through the entire natural number tail, and $\log$ is
the natural logarithm.

- **`prescribed_ncard` (75–79) — full claim.** For every real $c>0$
  there is an infinite $A\subseteq\mathbb N$ whose elements are all
  positive, with $R_A(n)/\log n\to c$. The numerator is the cardinality
  of the indicated subset of the ordered product.
- **`sumRep_eq_ncard` (83–84) — exact identity.** For every natural
  number set $A$ and every natural $n$, the indicator convolution equals
  $R_A(n)$. No infinitude, positivity or large-$n$ condition is imposed.
  This identity alone gives no existence assertion.
- **`prescribed_sumRep` (88–90) — full claim.** For each real $c>0$
  one infinite, strictly positive set realizes the limit $c$ with the
  indicator convolution as numerator. The witness may depend on $c$ and
  must work for the whole limit.
- **`erdos_66` (94–95) — full problem.** There exist a natural number
  set $A$ and a real $c\ne0$ with the indicated convolution ratio tending
  to $c$. The problem asks for existence. This declaration alone does
  not prescribe every positive $c$.
- **`prescribed_unordered` (99–102) — additional consequence.** For
  each real $c>0$ some positive set gives limit $c$ when only $a\le b$
  is counted, retaining the diagonal.
- **`prescribed_strict` (106–109) — additional consequence.** The same
  quantifiers apply to the count with $a<b$, excluding the diagonal.
  Each unordered declaration has its own existential witness. Neither
  variant is a separate assertion in the supplied Theorem 1 excerpt.

## Weakest steps

1. **The count in the infinite product.** For fixed $n$, every pair of
   naturals with sum $n$ lies in $\{0,\ldots,n\}^2$. Indeed, the
   antidiagonal lists $(a,n-a)$ exactly once for each $0\le a\le n$.
   Thus the subset counted by `.ncard` is finite even when $A$ is
   infinite. The convention assigning zero to the natural cardinality
   of an infinite set cannot intervene. The result type of `sumRep`
   specializes the indicator product and sum to natural numbers. The
   product contributes one precisely when both coordinates belong to
   $A$, and zero otherwise. This gives the identity pointwise, including
   $n=0$ where the sole candidate is $(0,0)$.
2. **The asymptotic and its quantifiers.** The count is cast to a real
   before division. The input of `Real.log` is the real value of $n$.
   For every $\delta>0$, convergence from `atTop` to `𝓝 c` requires
   the ratio to be within $\delta$ of $c$ for every $n$ above some
   threshold. The threshold may be taken at least two. This removes
   both zero denominators and gives the same tail as integer $n\to+\infty$.
   On this tail the difference $R_A(n)/\log n-c$ tends to zero exactly
   when $R_A(n)=(c+o(1))\log n$. Dividing that difference by the fixed
   $c>0$ gives the relative error for $R_A(n)\sim c\log n$. Neither
   expression needs any uniformity in $c$.
3. **Infinitude, positivity and existence.** A finite $A$ has only
   finitely many pair sums, so all three counts would eventually be zero.
   A positive limit forces infinitude, as the result page states.
   Taking $c=1$ in the prescribed ordered result supplies a witness even
   if the problem reads $\mathbb N$ as the positive integers. In
   `erdos_66` alone a nonzero real limit is positive by eventual
   nonnegativity. Removing zero from a witness costs at most the pairs
   $(0,n)$ and $(n,0)$ for $n>0$, changing the ratio by at most
   $2/\log n\to0$. Thus the choice of convention for $\mathbb N$
   cannot change the answer.

## Strongest attempted refutation

I tested whether suppressing an order or counting the diagonal twice
could preserve the existence question while changing the prescribed
constant. Let $U$ and $S$ count the pairs with $a\le b$ and $a<b$,
respectively, and let $D$ indicate that $n$ is even and $n/2\in A$.
Swapping the coordinates pairs off every nondiagonal representation.
Consequently $R=2S+D=2U-D$, where $0\le D\le1$. For $A=\{1,2,3\}$
and $n=4$ the ordered count is three, the weakly ordered count two and
the strictly ordered count one. The convolution retains both $(1,3)$ and
$(3,1)$ and counts $(2,2)$ once.

The factor of two survives normalization. A witness for ordered limit $c$
has both unordered limits $c/2$. To obtain the requested unordered limit
$c$, use the ordered result at $2c$ and divide the identities by $\log n$.
The diagonal error vanishes. The two filtered statements allow precisely
this choice of witness. There is no requirement for one set to give the
same positive constant under all three conventions.

## Audit checklist

- **Quantifiers and scope — faithful.** Each prescribed parameter comes
  before the set, and the set precedes convergence. No set can vary with
  $n$. The limit includes all sufficiently large integers without density
  exceptions or a subsequence restriction.
- **Circularity — clear in the comparison.** The count identity follows
  from membership and the finite antidiagonal. The implications use
  neither a termination assumption nor the desired limit as a premise
  for identifying the count.
- **Model and conventions — faithful.** The indicator sum counts exact
  ordered representations. The two filters and their scaling are
  accounted for separately. There is no averaging or relaxed model.
- **Finite and statistical overreach — absent.** The example tests a
  distinction. The identities apply for every $n$ by pairing, with no
  sampling, independence or heuristic assumption.
- **Uniformity — faithful.** The diagonal bound is independent of $A,n$.
  The statements allow the witness and convergence rate to depend on $c$.
- **Extremal conclusions — inapplicable.** The prescribed limits are
  attained for each parameter in the statements. No optimum or extremal
  rate is claimed.
- **Consequences and composition — sufficient.** The ordered statements
  match the result and imply the existential question. Infinitude and
  the transfer to both unordered counts follow with the qualifications
  above.
- **Computation — inapplicable.** No numerical enclosure, finite search
  or test harness carries an inference.
- **Reproduction — inapplicable.** No rerun or cached computational
  result is asserted or used.
- **Source and verdict fidelity — confined to the supplied excerpts.**
  I compared all six declarations to the supplied mathematical texts.
  I did not check comments about verbatim agreement with another source
  or rely on an earlier ruling.

## Premises and limits

I used the ordinary meanings of the imported indicator, natural
antidiagonal, finite cardinality, natural logarithm and limit notation.
No local claim or external research theorem serves as an established
premise. The prescribed ordered result is the antecedent when deriving
the consequences. The challenge contains proof placeholders. I did not
inspect a solution, imported sources, build configuration, manifest,
elaborated declarations or replay evidence. The verdict concerns the
mathematical content of the supplied statements alone.
