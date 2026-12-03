---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/growth_rate
title: The growth rate of the largest set without r equal pairwise gcds
desc: |
  For r >= 3, f_r(N) <= N^(c/log log N) for large N, and
  log f_r(N) log log N / log N tends to log b_r, with b_r the optimal
  exponential base for uniform families without an r-sunflower; stated and
  proved in the separate Lean formalization.
created: 2026-12-02T23:16:00Z
updated: 2026-12-03T06:58:25Z
---

***

## Statement

Fix $r\ge3$.

**The extremal function.** $f_r(N)$ is the largest size of a set
$A\subseteq\{1,\ldots,N\}$ no $r$-element subset of which has all its pairwise
greatest common divisors equal.

**The sunflower constant.** A family of sets is $r$-sunflower-free if no $r$
of its members have all their pairwise intersections equal. $b_r$ is the
supremum of $\lvert F\rvert^{1/m}$ over $m\ge1$ and $r$-sunflower-free finite
families $F$ of $m$-element sets of natural numbers.

**Theorem.**

1. There is $c>0$ such that $f_r(N)\le N^{c/\log\log N}$ for all sufficiently
   large $N$.
2. $\displaystyle\frac{\log f_r(N)\,\log\log N}{\log N}\to\log b_r$ as
   $N\to\infty$.

Item 2 says $f_r(N)=N^{(\log b_r+o(1))/\log\log N}$. It needs $b_r$ to be
finite, which is the fixed-base sunflower bound; and $b_r\ge2$, so the limit
is positive.

**Source.** The separate formalization identified on the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/_index|source card]]:
`Solution.lean` exports `Erdos535.erdos_535` (item 1) and
`Erdos535.erdos_535_sharp` (item 2). In `Challenge.lean`, `f r N` is a supremum
of the attainable sizes, a maximum since they are at most $N$, and its
definition and the statement of `erdos_535` are copied from the
formal-conjectures file for the problem; `optimalBase r` is Mathlib's supremum
of the set of attainable roots (`baseCandidates`), which is the mathematical
supremum once that set is bounded above; and `normalizedLog r N` is the
quotient of item 2, with Lean's conventions $\log0=0$ and $x/0=0$ at small
$N$, which do not affect the limit.

**Whose result.** Item 1 is the bound Erdős conjectured. The source's README
says that it follows from Erdős's 1964 reduction and OpenAI's sunflower
theorem of November 2026 and that two earlier public Lean files prove it, and
that item 2 is Plasma AI's, with its lower bound from Abbott's 1966 product
construction. The source card gives the account in full.

**Proof pointer.** `Erdos535/Layers.lean` encodes an integer by its
prime-power layers; `FiniteBound.lean`, `Cutoff.lean` and `UpperAsymptotic.lean`
prove the bound for the part of an integer at small primes, and `Transfer.lean`
and `SharpUpper.lean` turn a sunflower bound into the upper bounds for
$f_r(N)$. `Lower.lean` and `Lower/` prove the product construction and the
lower bound, and `SharpLimit.lean` the limit. `FinalAssembly.lean` supplies the
sunflower bound from the vendored OpenAI theorem. Sections 1 to 3 of the
project's `blueprint/proof.md` describe the steps.

**Read depth.** Claims checked: the two target statements and the definitions
they use were read clause by clause in `Challenge.lean` on 2026-12-02 against
the Statement above. The proofs were not read line by line.
The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/comparator_record|mechanical record]]
gives Comparator's acceptance of the targets, with the three standard axioms,
and the build of the pinned tree. The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-03. Together they support acceptance of
this external result, with no numerical tier.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0535/_index|Problem 535]]: the upper
  bound Erdős conjectured, and the limit of the normalized logarithm that his
  1964 paper asks about, identified as $\log b_r$. The value of $b_r$ is not
  addressed.
