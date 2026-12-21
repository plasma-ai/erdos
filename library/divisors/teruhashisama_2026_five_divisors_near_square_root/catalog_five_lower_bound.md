---
name: divisors/teruhashisama_2026_five_divisors_near_square_root/catalog_five_lower_bound
title: Erdos887.catalog_five_lower_bound
desc: |
  The Lean archive claims arbitrarily large integers with at least five
  divisors in the fourth-root window with coefficient ten.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/teruhashisama_2026_five_divisors_near_square_root/_index|Teruhashisama]],
`lean/geometry/WindowCatalog.lean` in the archive,
`Erdos887.catalog_five_lower_bound`.

**Statement.** For every natural number $N$ the theorem asserts the
existence of a natural number $n\ge N$ with at least five divisors in
$(\sqrt n,\sqrt n+10n^{1/4})$.

**Proof pointer.** The theorem calls `Sharpness887.five_lower_bound` and
rewrites the count with the floor and ceiling endpoints.
`Sharpness.lean` credits m-czech's Pell family. It starts at $(33,19)$
and uses the relation $(u+2)(u+3)=3(w+1)(w+2)$.

**Read status.** Claims checked. Read the Lean statement and deduction
and the start of the Pell construction on 2026-12-20. No build or proof
verification.

**Bears on.** This would rule out $K=4$ in
[[../wiki/problems/divisors/E0887/_index|Problem 887]] and give sharpness
for the
[[divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|claimed upper bound]].
