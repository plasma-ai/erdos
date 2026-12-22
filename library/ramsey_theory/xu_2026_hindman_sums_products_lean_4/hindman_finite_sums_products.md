---
name: ramsey_theory/xu_2026_hindman_sums_products_lean_4/hindman_finite_sums_products
title: HindmanSumsProducts.hindman_finite_sums_products
desc: |
  For every finite coloring and every $m$, some set of $m$ positive
  integers has all its nonempty subset sums and products in one color.
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

***

**Source.** [[ramsey_theory/xu_2026_hindman_sums_products_lean_4/_index|Yao Xu]],
revision of 10 October 2026,
[`HindmanSumsProducts/Main.lean` lines 14–17](https://github.com/cadamcat/hindman-sums-products-lean4/blob/3064cac5f9133a968482886ab1c7a1d69c16207f/HindmanSumsProducts/Main.lean#L14-L17).
The comparison statement is in
[`Challenge.lean` lines 18–20](https://github.com/cadamcat/hindman-sums-products-lean4/blob/3064cac5f9133a968482886ab1c7a1d69c16207f/Challenge.lean#L18-L20).

**Statement.** For all natural numbers $r$, maps
$\chi\colon\mathbb N_0\to\{0,\ldots,r-1\}$ and natural numbers $m$,
there are a set $A$ of exactly $m$ positive integers and a color $c$
such that

$$
\chi\Bigl(\sum_{b\in B} b\Bigr)=\chi\Bigl(\prod_{b\in B} b\Bigr)=c
\qquad(\varnothing\ne B\subseteq A).
$$

Lean's `Finset ℕ` enforces distinct inputs. One color works for
both operations and for every subset tested, including each singleton
and the whole set when $m>0$. Any coloring of the positives extends
to zero when $r>0$. All sums and products tested are positive, so the
choice at zero has no effect. With $r=0$ there is no coloring. Size
zero permits the empty set, and size one needs only a singleton.

**Proof pointer.** Line 17 of `Main.lean` applies `main_of_principles` in
`Framework.lean` to `Prediction.prediction_principle`. The framework
combines chain selection with alignment. Its `alignment_principle`
calls OpenAI's `OAI.SourceMenuLiteral.charted_finite_menu_alignment`
directly. The prediction argument passes from the cyclic inverse theorem
`OAI.Erdos3.exists_cyclicNativeInverse_positive` to linear orbits
in `InverseBridge/`. For the two concatenation steps of Section 5
of [[ramsey_theory/openai_2026_monochromatic_finite_sums_products_positive_integers/theorem_1_1|the manuscript]],
`Concatenation.lean` proves and uses the subgroup box-norm result
of Kravitz, Kuca and Leng
([Section 6](https://arxiv.org/abs/2407.08636)).
Xu's [mathematical guide](https://github.com/cadamcat/hindman-sums-products-lean4/blob/3064cac5f9133a968482886ab1c7a1d69c16207f/docs/mathematics.md)
maps the modules to the paper.

**Read status.** Proof verified for
`HindmanSumsProducts.hindman_finite_sums_products`. The
[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.34.1` and the
[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
are dated 22 December 2026. The
[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/statement_fidelity/report|review]]
checks the order of quantifiers, positivity, subset convention and
exact size against the problem and the common-color clause of
Theorem 1.1.

**Bears on.** This gives arbitrarily large finite sets as required
in [[../wiki/problems/ramsey_theory/E0172/_index|Problem 172]].
Conversely, restricting a larger witness to any $m$ elements preserves
all the tests. Different subsets can yield the same value. For instance,
in a constant coloring $\{2,3,4\}$ is a witness with $2+4=2\cdot3$.
The statement gives no growth inequalities, output counts or exact
intersection of the sets of sums and products. It makes no assertion
about an infinite witness.
