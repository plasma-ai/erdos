---
name: distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_654
title: The Aletheia counterexample in Lean
desc: |
  For every $m\ge10$ there are $4m$ points with no four concyclic and
  fewer than $3m$ distinct distances from each point, disproving the
  proposed asymptotic bound.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** Account ukniusanqian-alt,
[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/_index|Erdős Problem 654]],
[Justin Sun Prize submission](https://github.com/TheJustinSunPrize/awards/pull/5516)
of 31 October 2026 and
[Palomar entry PALOMAR-2026-11-03-000009](https://palomar-registry.org/entry?id=PALOMAR-2026-11-03-000009&version=1),
version 1, 3 November 2026. The
[registered version](https://github.com/ukniusanqian-alt/erdos654-lean/tree/3146ec1b4c120e366c10bbb92dec8de596cd7aa1)
credits the mathematics to Aletheia and Feng et al. and the formalization
to Claude (Fable 5.1) under the direction of the repository owner. Its
`LICENSE` gives Apache-2.0.

**Statement.** In `Challenge.lean`, `Erdos654.erdos_654.variants.feng`
states that for every integer $m\ge10$ some $4m$ points in the Euclidean
plane have no four on a circle and each determine fewer than $3m$ distinct
distances to the others. Thus the eventual lower bound $(1-\varepsilon)n$
for every $\varepsilon>0$ fails, the conclusion of `erdos_654.parts.i`
for [[../wiki/problems/distance_problems/E0654/_index|Problem 654]].

**Proof pointer.** The README points to `Erdos654Proof.feng` and
`Erdos654Proof.parts_i` in `JspLean/Erdos654.lean`. The sets on the axes
are $(\pm2^j,0)$ and $(0,\pm3^j)$ for $1\le j\le m$. The signed products
of the two intercepts on each axis would have to agree for four concyclic
points, contrary to parity. Reflection pairs the $2m$ sites on the opposite
axis into $m$ pairs at equal distances from the pin.

**Read status.** Proof verified for both targets. On 22 December 2026
Plasma AI rebuilt the registered development with Lean 4.35.0. Comparator
accepted `Solution.lean` against `Challenge.lean`, and the
[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence/verify/replay_receipt|kernel replay]]
checked each full dependency closure. The
[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
covers the existence bound and the negative answer to the first
question. The targets specify no coordinates. The construction in the
proof uses exponents $1,\ldots,m$, while Feng et al. use $10,\ldots,m+9$.
