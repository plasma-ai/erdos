---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/evidence/verify/statement_fidelity/grade
title: "Problem 52 — Grade of the integer sum–product statement review"
desc: |
  Grade for Problem 52. The proof covers nonempty integer sets. The review
  treats the elementary large-exponent cases separately.
created: 2026-12-22T02:49:17Z
updated: 2026-12-22T02:49:17Z
---

# Problem 52 — Grade of the integer sum–product statement review

***

**PASS.** I accept the report's **refutation-failed** verdict for statement
fidelity. The registered statement matches the first result. It suffices for
the second result, the claim and the full asymptotic question. The report
correctly preserves a qualification about the empty set.

## Record and independence

I graded the adjoining `report.md` on 2026-12-22 at 02:44 UTC. I was the
independent mathematical grader (GPT-6), distinct from the author and the
statement reviewer (GPT-6). I worked in a fresh, isolated context. The
reviewer records the same separation from authorship, an unchanged extract
and no excluded exposure. I found no conflict with that account.

For this problem my allowed and actual reading was `verification.md`,
`subject.md`, the complete `Challenge.lean` and `report.md`. The same four
inputs for Problems 66 and 524 were the only other material in the grading
assignment. Neither supplies evidence here. I received no author discussion
or outside assessment of this subject.

The extract frozen 2026-12-22 at 02:38:51 UTC identifies the following
subject.

- `wiki/problems/additive_combinatorics/E0052/_index.md`, lines 25–30,
  and `wiki/problems/additive_combinatorics/E0052/claims/2026_12_14_jxzd123452.md`,
  lines 32–36.
- In `library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/`,
  `integer_sum_product.md`, lines 18–27, and `sum_product_all_positive.md`,
  lines 18–25.
- Registry `PALOMAR-2026-12-18-000108-v1`, archive member `Challenge.lean`,
  lines 21–26, `Erdos52Registry.integer_sum_product`.

## Checks on the verdict

The binders require a positive real constant after fixing a real
$0<\epsilon<1$ and before choosing any finite integer set. There is no
threshold or sign condition. Both inputs to the maximum are real casts of
image cardinalities. For $A=\{-2,2\}$ the four pairs give three sums and
two products. Deleting the diagonal would give one of each. This checks
that both repeated inputs and collisions matter. The lower bound concerns
the larger count, with no requirement that a fixed operation win for all
sets.

The extension to every $\epsilon>0$ on nonempty sets is sound. As a
separate check, for $N=|A|\ge1$ and $\epsilon\ge1$ the registered bound at
$1/2$ suffices since $N^{2-\epsilon}\le N^{3/2}$. The report's translation
argument even gives constant one there. Neither argument introduces
dependence on $A$.

At $N=0$ both images are empty and the registered exponent is positive.
The report's attempted extension to $\epsilon=2$ would require a positive
constant to be at most zero because the formal power gives $0^0=1$. This
is a genuine obstacle to that literal extension. It affects neither the
nonempty claim nor the large-size meaning of $\gg_\epsilon$.

## Scope

The report checks the relevant quantifiers, conventions and consequences,
gives a falsifiable boundary test and makes no inference from finite samples.
The comparison uses ordinary finite-set and real-power semantics. No
research premise or computation is needed. I graded the statements only.
The supplied proof body is a placeholder. I did not inspect proofs,
imports, build inputs or replay evidence. This grade certifies no proof
and assigns no tier.
