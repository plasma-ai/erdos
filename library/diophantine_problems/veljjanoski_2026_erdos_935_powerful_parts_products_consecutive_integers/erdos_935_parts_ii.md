---
name: diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/erdos_935_parts_ii
title: "erdos_935.parts.ii: the infinite limsup by cubing a Pell unit"
desc: |
  Veljjanoski states that for every fixed $\ell\ge2$ the powerful part of
  $n(n+1)\cdots(n+\ell)$ exceeds every multiple of $n^2$ infinitely often.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Veljjanoski claims that for every integer $\ell\ge2$ and real $C$, there
are arbitrarily large positive integers $n$ such that

$$
C n^2<Q_2\left(\prod_{m=n}^{n+\ell}m\right).
$$

Here `Erdos367.B 2` retains each full prime power whose exponent is at least
two. The Lean statement uses `∃ᶠ` at infinity, so the bound must be exceeded
beyond every starting index.

**Source.**
[[diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/_index|Daniel Veljjanoski]],
`Erdos935Proof.parts_ii` in `FcProofs/Erdos935.lean` and the registered
`Solution.lean`, lines 112–155, exported as `Erdos935.erdos_935.parts.ii`
at lines 206–209.

## Proof pointer

Starting with $3+\sqrt8$, `exists_pell` iterates cubing. After $k$ steps
the coefficients satisfy $x^2=8y^2+1$, $y>k$ and $3^{k+1}\mid x$, since the
new first coefficient is $x(x^2+24y^2)$. Set $n=x-1$. Then
$n(n+2)=8y^2$, so for $k\ge1$ the first three factors have the powerful
divisor $8y^2\,3^{k+1}$. The lemma `le_B_two` bounds this divisor by the
powerful part of the whole product. The construction uses Mathlib and has
no abc hypothesis.

**Read status.** Claims checked. Both statements and the steps in
`exists_pell` and `parts_ii` were read on 2026-12-20. No proof was verified
here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks
  in part (ii) whether $Q_2(n(n+1)\cdots(n+\ell))/n^2$ has infinite limsup.
