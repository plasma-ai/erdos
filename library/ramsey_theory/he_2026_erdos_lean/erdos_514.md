---
name: ramsey_theory/he_2026_erdos_lean/erdos_514
title: Erdos514.erdos_514
desc: |
  HongJin HE's Lean statement gives every transcendental entire function a
  path to infinity on which its modulus outgrows every power of the radius.
  It covers the first question of Problem 514.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** HongJin HE,
[[ramsey_theory/he_2026_erdos_lean/_index|erdos-lean]],
[`ErdosLean/Erdos514`](https://github.com/hongjin-he/erdos-lean/tree/b932841ff3d80f369a5a9308b6b3e88a78dd37ee/ErdosLean/Erdos514),
18 September 2026 UTC. The repository's `LICENSE` gives Apache-2.0
(read 20 December 2026). HE's
[Justin Sun Prize submission](https://github.com/TheJustinSunPrize/awards/pull/1356)
of 18 September credits Claude with assistance and claims credit only
for the formalization.

**Statement.** In `Statement.lean`, `Erdos514Statement` says that for every
$f:\mathbb C\to\mathbb C$ complex differentiable everywhere and unequal
as a function to any polynomial, there is a continuous
$\gamma:\mathbb R\to\mathbb C$ with $|\gamma(t)|\to\infty$ and

$$
\left|f(\gamma(t))/\gamma(t)^n\right|\to\infty
\quad(t\to+\infty)
$$

for every $n\in\mathbb N$. One path works for all $n$. This addresses
only the first question of
[[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** In `Main.lean`, `erdos_514` takes a path through nested
regions for successive Taylor shifts. For each $n$, `ratio_bound` gives
an eventual lower bound $|\gamma(t)|-C_n$ on the displayed modulus.

**Read status.** Claims checked against `Statement.lean` and the final
argument in `Main.lean` on 20 December 2026. The component proofs were
not checked. Nothing was built or replayed here.
