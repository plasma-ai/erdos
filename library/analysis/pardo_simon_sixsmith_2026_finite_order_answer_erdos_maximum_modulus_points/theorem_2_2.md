---
name: analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_2_2
title: "Theorem 2.2 and approximation on the domains in §4"
desc: |
  The universal error bound of Theorem 2.2 fails. A uniform estimate and a
  continuous choice of approximants hold for the domains used in §4.
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:37:16Z
---

***

**Source.** Pardo-Simón and Sixsmith,
[[analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/_index|arXiv:2607.09462v1]],
Definition 2.1, Theorem 2.2 and (2.3), pp. 3–4, and Observation 2.3,
p. 4.

**Statement examined.** Put $H=\{u+iv:u>-14\log^+|v|\}$. Let $V$
be simply connected, disjoint from its nonzero $2\pi i$-translates,
and let $G:V\to H$ be conformal onto $H$, with $G(-1)=1$ and
$\Re G^{-1}(w)\to+\infty$ as $w\to\infty$ in $H$. Put $T=\exp V$
and $g(e^z)=\exp G(z)$ on $T$. The theorem asserts that one
constant $M$ works for all such models. Each is to admit an entire
$f$ in the Eremenko–Lyubich class with, for $|\zeta|>1$,

$$
|f(\zeta)-g(\zeta)|\le M/|\zeta|\quad(\zeta\in T),\qquad
|f(\zeta)|\le M/|\zeta|\quad(\zeta\notin T).
$$

It also allows real symmetry when $T$ is symmetric and the lifted
map is real at real points of $T$.

**Counterexample to uniformity.** For $L>3$ start with the half-strip
$x>-2$, $|y|<1$. Cut slits along $0\le x\le L$ at $y=\pm1/2$ and
join them to the outer walls at their right ends by vertical cuts.
The long side rectangles open
only on the left. For the normalized symmetric map to the strip
$|\Im z|<1/2$, the central crosscut at $x=1$ has real coordinates
bounded above uniformly in $L$. The central path has fixed clearance
and reflection across the straight slit segments gives a uniform
derivative bound near the ends of the cut. Both side rectangles
map to the left of this cut. There $G$ is bounded independently
of $L$, so $|g|$ has a positive uniform lower bound. At the boundary
point $\exp(L+3i/4)$ continuity and the two estimates would give
an upper limit $2Me^{-L}$ from inside, impossible as $L\to\infty$.

**What suffices in §4.** In
[Rempe-Gillen, arXiv:1106.3439v3](https://arxiv.org/abs/1106.3439v3),
Corollary 4.5 bounds a Cauchy integral on both sides of a contour.
The construction adds $g$ only on the right side inside $T$.
Theorem 1.7 gives an asymptotic for each individual model. Neither
alone gives the universal estimate above.

The §4 chambers open on the right and have bounded horizontal length.
Applying [Pardo-Simón and Sixsmith, arXiv:1911.05408v2](https://arxiv.org/abs/1911.05408v2),
Theorem 5.1, to separating cuts in $V$ and $\log H$ gives
$|G(z)|\gg e^{x/2}$ for large $x=\Re z$. On the omitted side,
writing $v=\Im G(z)$, one has $\Re G(z)\le1-13\log^+|v|$.
Thus $|g(e^z)|=O(e^{-13x/2})$ there. This restores the required
error bound for these domains. In fact the comparison needs the
lower bound for $|f|$ only where $\Re G>1$.

The reviewer also checked the uniform integral estimates against
Rempe-Gillen's Theorem 2.1. Symmetry and the unique right end
identify the normalization with a fixed interior point and positive
derivative. Kernel convergence, dominated convergence of the
integrals in a left half-plane and local boundedness on the whole
plane give a continuous choice of entire functions for the closed
product of positive gate intervals.

**Bears on.** This is the restricted argument used in
[[analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_1_1|Theorem 1.1]]
for [[../wiki/problems/analysis/E1117/_index|Problem 1117]].

**Read status.** Proof partially verified. The general estimate
is **refuted-as-stated**. The
[[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/report|first review]]
and [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|first grade]]
give the witness and the proof for the restricted family, including
the crosscut, normalization and parameter-continuity checks.
