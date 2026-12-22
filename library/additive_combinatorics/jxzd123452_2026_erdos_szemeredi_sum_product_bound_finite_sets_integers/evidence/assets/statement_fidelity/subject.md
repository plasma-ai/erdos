# Mathematical subject for Problem 52

Frozen 2026-12-22T02:38:51Z.

Registry PALOMAR-2026-12-18-000108-v1. Repository jxzd123452/erdos-52-lean at 82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef. Archive member Challenge.lean.

Targets Erdos52Registry.integer_sum_product.

Source wiki/problems/additive_combinatorics/E0052/_index.md lines 25–30

**Statement.** Let $A$ be a finite set of integers. Is it true that for every
$\epsilon>0$

$$
\max( \lvert A+A\rvert,\lvert AA\rvert)\gg_\epsilon \lvert A\rvert^{2-\epsilon}?
$$

Source wiki/problems/additive_combinatorics/E0052/claims/2026_12_14_jxzd123452.md lines 32–36

**Claim.** The account jxzd123452 claims that for every $\epsilon>0$
there is a $C_\epsilon>0$ such that every nonempty finite
$A\subset\mathbb Z$ has
$\max(|A+A|,|AA|)\ge C_\epsilon|A|^{2-\epsilon}$.
The registered form takes $0<\epsilon<1$ and includes the empty set.

Source library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product.md lines 18–27

**Statement.** For every real $0<\epsilon<1$ there is a real
$C_\epsilon>0$ such that for every finite $A\subset\mathbb Z$,

$$
C_\epsilon |A|^{2-\epsilon}
\le\max\bigl(|\{a+b:a,b\in A\}|,|\{ab:a,b\in A\}|\bigr).
$$

There is no sign restriction. The images count distinct values and the
two entries need not differ.

Source library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/sum_product_all_positive.md lines 18–25

**Statement.** For every real $\epsilon>0$ the author claims that some
$c>0$ satisfies

$$
c|A|^{2-\epsilon}\le\max(|A+A|,|AA|)
$$

for all finite nonempty $A\subset\mathbb Z$.
