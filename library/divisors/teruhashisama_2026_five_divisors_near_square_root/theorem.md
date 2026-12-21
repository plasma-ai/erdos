---
name: divisors/teruhashisama_2026_five_divisors_near_square_root/theorem
title: Theorem on five divisors near the square root
desc: |
  Teruhashisama claims that for each fixed $C>0$ a sufficiently large
  integer has at most five divisors in the fourth-root window.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/teruhashisama_2026_five_divisors_near_square_root/_index|Teruhashisama]],
`PROOF.md`, opening theorem, and `Erdos887.catalog_five_upper_bound` in
the archive's `lean/geometry/WindowExactUpper.lean`.

**Statement.** For each real $C>0$, the note claims a threshold $N(C)$
such that every integer $n\ge N(C)$ has at most five divisors in
$(\sqrt n,\sqrt n+Cn^{1/4})$. In Lean the strict bounds on the divisors
use a floor on the left and a ceiling on the right, an equivalent count.

**Proof pointer.** Sections 1–3. Six divisors give six strictly increasing
integers $d+n/d$ in an interval of length $C^2$. Fix their offsets from
the first. The six differences $d-n/d$ then give a point on a surface in
$\mathbb P^6$ cut out by four quadrics. The proof applies OpenAI's
truncated Vojta inequality to confine rational points to a proper closed
subset. Siegel's theorem reduces an infinite family to a curve with at
most two points at infinity. A Riemann–Hurwitz count would require four
poles where the local orders allow at most two.

**Read status.** Claims checked. The theorem, proof outline and Lean
conclusion were read on 2026-12-20. No proof verification or build.

**Bears on.** This gives the claimed affirmative answer to
[[../wiki/problems/divisors/E0887/_index|Problem 887]].
