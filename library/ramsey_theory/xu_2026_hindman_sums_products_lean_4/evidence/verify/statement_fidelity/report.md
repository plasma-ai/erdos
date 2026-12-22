---
name: ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/statement_fidelity/report
title: "Problem 172 — statement fidelity"
desc: |
  Review for Problem 172. For every finite coloring and prescribed finite size
  the target gives a set of that many positive integers. All nonempty subset
  sums and products share one color. This is the full finite question and the
  common-color clause of Theorem 1.1. It omits the separation inequalities,
  the distinct output counts and intersection of Corollary 1.2, and any
  infinite case.
created: 2026-12-22T04:59:06Z
updated: 2026-12-22T04:59:06Z
---

# Problem 172 — statement fidelity

***

## Subject and independence

I reviewed the statement independently (GPT-6) on 2026-12-22 at 03:17 UTC.
The extraction was frozen on 2026-12-22 at 03:12:54 UTC. The question is whether
`HindmanSumsProducts.hindman_finite_sums_products` gives the full finite
coloring statement and which parts of the stronger source results it states.

The subject is the declaration in `Challenge.lean` selected by `Challenge.json`
in `erdos_172_formalization.tar.gz`, identified in the extraction as
`cadamcat/hindman-sums-products-lean4` at
`3064cac5f9133a968482886ab1c7a1d69c16207f` (Lean 4.34.1). The named solution
module is `HindmanSumsProducts.Main`. I compared the following excerpts.

- `wiki/problems/ramsey_theory/E0172/_index.md`, lines 25–34.
- `wiki/problems/ramsey_theory/E0172/claims/2026_10_06_openai.md`,
  lines 33–52 and 114–120.
- `library/ramsey_theory/openai_2026_monochromatic_finite_sums_products_positive_integers/theorem_1_1.md`,
  lines 16–38, and `corollary_1_2.md` in the same directory, lines 16–31.

I had a fresh context, had no role in constructing the subject, and had
neither worked from it nor seen the author's reasoning or any prior verdict.
The permitted material for each assigned problem was the frozen
`subject.md`, `Challenge.lean`, `Challenge.json`, `verification.md` and license
notices. I read those four files and `NOTICE` for this problem. The extraction
stayed unchanged. No excluded material, search result or substantive
communication reached the review. This report contains the independent
reasoning in full.

## Restatement

For every natural number of labels $r$, every function from the naturals
including zero to `Fin r`, and every natural $m$, there is a finite set
$A$ of exactly $m$ positive naturals and one label $c$. For every
nonempty subset $B$ of $A$, the sum of its members and the product of its
members both have label $c$.

## Attacks and weakest points

1. **Zero and the palette.** Could the extra argument at zero or an
   impossible choice of color invalidate the translation? When $r=0$ there
   is no input coloring, since its value at zero would inhabit the empty
   type. For $r\ge 1$ any coloring of the positive integers extends by any
   label at zero. Conversely restrict the Lean function to positive inputs.
   Every factor and summand is positive and each subset is nonempty, so both
   evaluations survive either operation. Relabeling `Fin r` by $i\mapsto i+1$
   gives the source palette. Surjectivity is unnecessary. For $m=0$ take
   the empty set and any available label. For $m=1$ take any positive
   singleton and its color.
2. **Distinct inputs and all subsets.** A repeated entry in an indexed
   list could falsely meet a size requirement. A `Finset ℕ` of cardinality
   $m$ has $m$ different elements. Sorting it gives the strictly
   increasing enumeration in the source. Taking images of index subsets
   under that enumeration gives exactly the subsets in the target, each
   element contributing once. Inclusion allows the whole set. Nonemptiness
   excludes the empty sum and product. A singleton tests its own element
   under both operations. The common label is chosen before the universal
   subset quantifier, ruling out separate colors by subset or operation.
3. **Exact size versus unbounded size.** A witness of size at least $m$
   restricts to any $m$ members since every tested subset was already
   tested in the larger set. Conversely exact sizes give unbounded sizes.
   The label and witnesses may vary with the size.

### Strongest attack

Distinct inputs need not give distinct outputs. In a constant coloring,
`{1, 2}` qualifies with only three different values since the product is 2.
Even above 1, `{2, 3, 4}` gives $2+4=2\cdot 3=6$ outside the singleton set.
`{2, 3, 5}` repeats a subset sum, and `{2, 3, 6}` repeats a subset product.
These witnesses defeat an interpretation requiring every qualifying set to
have all the corollary's properties. The problem's distinctness condition
concerns the elements used. Even if the two-element
example is required to give four different values, take a size-three witness
and discard 1 if present. Choose $2\le x<y$ among the remaining elements.
Then $(x-1)(y-1)>1$, so $xy>x+y>y>x$, all in the common color.

## Checklist and premises

- **Quantifiers, scope and uniformity.** They match for every finite palette,
  coloring and prescribed size by the reductions above. There is no
  exceptional set, asymptotic bound or infinite-sequence conclusion.
- **Circularity and model changes.** The two domain conversions and the
  subset correspondence are independent of any existence theorem.
- **Extrema, consequences and composition.** Exact input cardinality is
  enforced. Theorem 1.1 adds real parameters $R\ge 2,D\ge 1$, an initial lower
  bound and growth relative to preceding sums and products. None appears
  in the challenge. Corollary 1.2 adds two counts of $2^m-1$ and
  intersection exactly $A$, which by inclusion-exclusion give union
  size $2(2^m-1)-m$. The challenge specifies none of these output
  conditions. The claim excerpt describes this distinction accurately.
- **Finite or statistical overreach, computation and reproduction.** The
  examples test meanings only. No sampled inference, computation, executable
  check or reproduction claim is used.
- **Source and verdict fidelity.** I checked the listed statements as
  supplied, assuming ordinary Lean and Mathlib meanings of finite sets,
  naturals and finite sums and products. No local claim, external theorem
  or other review is a premise. No source proof was examined.

## Verdict

**Full match for Problem 172** under its stated positive-integer,
nonempty-subset convention. The target covers the monochromaticity part
of Theorem 1.1. Its wording omits separation and the additional conditions
of Corollary 1.2. This finding applies only to the challenge statement.
The placeholder proof, solution, build, axiom closure and replay are outside
this review. It assigns no grade, acceptance or tier.
