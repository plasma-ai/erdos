---
name: problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/grade
title: Problem 311 · Grade of the rational specialization review
desc: |
  Grade of 22 December 2026. PASS for the focused review of the
  theorem's meaning over the rationals and its use in Lemma 1.
created: 2026-12-22T05:12:08Z
updated: 2026-12-22T05:12:08Z
---

# Problem 311 · Grade of the rational specialization review

***

**PASS** for the focused report in `report.md`, examined by the independent
grader (GPT-6) on 2026-12-22 at 05:07 UTC. The subject in `subject.md`
was frozen on 2026-12-22 at 05:01 UTC. I accept **refutation-failed**
for the implication from `Arithmetic.V.SharpForm.towerCondition_5` to
Lemma 1 in `lemma.md` and for the mathematical restatement in `tower.md`
lines 10–45.

## Independence and contract

I had a fresh grading context, separate from the author and the independent
reviewer (GPT-6), and no part in constructing the argument or the report.
I used only the assignment, `verification.md`, the report and the frozen
reading copies. The reviewer identifies the editions, excerpts, actual
reading, date, separation from authorship and lack of outside exposure.
The supplied material contains the argument under test and the definitions
and references needed to assess it. I found no excluded advocacy, prior
verdict or unresolved exposure.

The report states all quantifiers and conventions, gives individual
checklist findings, reconstructs the three essential steps and tests a
case in which the local contribution is negative. It identifies ordinary
background facts and checks the external premises at statement depth.
There are no local theorem dependencies or computations to reproduce.
The report meets the focused review contract.

## Independent checks

- In `AdjoinRange.lean.txt` 44 and `TowerCondition.lean.txt` 12–29, the
  suffixed theorem expands through `ArithmeticCondition_599` to
  `MvPolynomialCardCondition_34`. I checked the bindings in `references.tsv`
  against the definitions. The same fourth tower from `Tower.lean.txt`
  8–10 sets the exception bound and the additive error apart from the
  log discriminant. Its argument is $2^{10^4(n+d+1)^3}(\beta+1)$.
  The exception precedes both universal place choices. Only base heights
  occur. `Point.lean.txt` 23–27 tests the selected values once per finite
  place, independently of the determinant's absolute value.
- In `Mathlib.txt`, the rational integer ring equivalence, finite place
  equivalence and ideal norm identify one place per positive prime with
  norm $\#(\mathbb Z/p\mathbb Z)=p$. As an independent normalization
  check, at $p$ all other finite places evaluate $p$ to one by
  `FinitePlace` 296–300 and 389–391. The one real place has weight one.
  The product formula in `Height/Basic` 78–89 with the instance in
  `Height/NumberField` 49–83 forces $w_p(p)=1/p$, giving
  $w_p(q)=p^{-\operatorname{ord}_p(q)}$ by factorization for nonzero
  rationals. The field degree and discriminant are one. The rational
  height formula at 547–551 gives $\log |x_i|$ on nonzero integers.
  Outside $S$ and the prime divisors of $\prod_i x_i$ the base
  contribution vanishes, so the finite-support sum is genuine.
- `Bounded.lean.txt` 19–26 and `Tangent.lean.txt` 12–18 support the
  report's graph. Its ordered equations have degree one, coefficient sum
  $1+|a|+|b|$, and identity auxiliary Jacobian even with an empty
  index set. Renaming the optional variable separately for each equation
  gives the stated derivatives, which cancel in every tangent direction.
  Fixed $t,T$ suffice for the chosen $\beta$. Bounds on exponents and
  integer coefficients give finitely many exception factors. Their product
  with the nonzero forms is nonzero and excludes every zero denominator.
- Expanding along column $k$ leaves a diagonal minor with entries
  $v_k/y_j$, where $y_j=v_kx_j-v_jx_k$. This proves nonvanishing
  over $\mathbb Q$ even for a pivot divisible by $p$. In units of
  $\log p$, the excess over the proposed lower bound is exactly
  $$
  \operatorname{ord}_p(x_k)+\sum_{j\ne k}(\operatorname{ord}_p(y_j)-1)
  +(t-1)(\operatorname{ord}_p(Q_T)-\operatorname{ord}_p(v_k))\ge0.
  $$
  The report's $T=\{0,p\}$ example attains zero excess and pays
  $-\log p$ locally. The progression argument keeps this attack
  available outside the exceptional set. Summing over distinct primes
  costs at most $(t-1)\log Q_T$ even with varying labels. Off $S$
  integral valuations cover the charge. The real contribution is at
  least $-tH$, and $t2^{-\beta}\le1$ bounds the height term by
  $H$. This yields (1) with the stated uniform constant.

## Source link and limits

I checked both the import path through `LogGt`, `LogCondition` and
`ValueHNSupportIdentity` and the declaration references from
`VojtaConjectureProof.theoremProved` through `vojtaExplicit` and
`Arithmetic.V.SharpForm.adjoinRange` to the cited theorem. The latter
path is explicit in the target at lines 4–5, `VojtaConjecture` 310–315
and `AdjoinRange` 50. It establishes a source dependency only. The
deduction assumes the external theorem. This grade does not establish
its proof, a checker result, the complete dependency closure, an
interpretation of the full target or any further claim of the paper.
