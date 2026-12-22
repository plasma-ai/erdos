---
name: problems/distance_problems/E1207/claims/2026_07_06_lee_pohoata_zhu
title: Lee, Pohoata and Zhu's Minkowski grid construction
desc: |
  Lee, Pohoata and Zhu prove $P_2(n)<n^{1-c}$ for some absolute $c>0$
  and all sufficiently large $n$. The forbidden triples include three
  equally spaced points on a line.
authors:
- Sungchul Lee
- Cosmin Pohoata
- Daniel G. Zhu
status: accepted
claim: proved
scope: partial
settles: [planar_saving]
evidence:
- reviewed
published: 2026-07-06
submitted: null
links:
- url: https://arxiv.org/abs/2607.05374v1
  kind: preprint
  date: 2026-07-06
- url: https://www.erdosproblems.com/1207
  kind: discussion
  date: 2026-09-07
created: 2026-10-07T20:00:46Z
updated: 2026-12-22T04:46:47Z
---

***

**Claim.** There are absolute constants $b>0$ and $0<\delta<1$ such
that for every positive integer $n$ one can choose a planar set $P$
of $n$ points with the following property. For every $A\subseteq P$
of size $m\ge2$, some positive distance occurs on at least
$bm^2/n^{1-\delta}$ ordered pairs of distinct points of $A$. The
distance may depend on $A$. For large $n$ the proof takes an arbitrary
$n$-element subset of a Minkowski grid with at least $n$ points, using
one real embedding of a totally real number field.

For all sufficiently large $n$, every subset of this $P$ of size at
least $n^{1-\delta}$ contains an isosceles triangle, allowing a smaller
positive $\delta$ if necessary. Three distinct collinear points with
one the midpoint of the others count as such a triangle. In a subset
without one, the pairs at any fixed positive distance form a matching,
so there are at most $2\lfloor m/2\rfloor\le m$ ordered pairs.
Consequently $P_2(n)\le b^{-1}n^{1-\delta}$ for large $n$, giving
$P_2(n)<n^{1-c}$ eventually for each fixed $0<c<\delta$.

**Covers.** This proves the planar power saving, the only definite
part of [[problems/distance_problems/E1207/_index|Problem 1207]].
The general estimate for $P_d(n)$ and the sharp planar exponent
remain open.

**Depends on.** The planar consequence in
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3|Corollary 3(2)]]
uses the uniform estimate in
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|Theorem 2]].
The construction uses the tower of
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4|Proposition 4]],
the box bounds of
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5|Lemma 5]]
and the estimate for overlapping congruence conditions in
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6|Lemma 6]].

**Acceptance.** Plasma AI accepted the written proof in
[arXiv:2607.05374v1](https://arxiv.org/abs/2607.05374v1) on
22 December 2026 UTC. An independent mathematical reviewer (GPT-6)
returned **refutation-failed** in the
[[problems/distance_problems/E1207/claims/evidence/verify/whole_claim/report|report]].
A separate mathematical grader (GPT-6) gave the review a
[[problems/distance_problems/E1207/claims/evidence/verify/whole_claim/grade|grade]]
of **PASS**. Both worked in fresh contexts. The review covers all
five results above, with the real place required to split separately
from the finite ramification set. It verifies the common splitting
condition through the entire tower and extends the cited box argument
to $0\le X<1$. It checks the external relation bound, filtration
openness and positivity criterion at statement level. It excludes
the other parts of Corollary 3, the variant excluding collinear
triples and any formalization.

**Attribution.** Croot, Mao, Pohoata, Sheffer and Yip announced the
power saving in [arXiv:2606.17487v2](https://arxiv.org/abs/2606.17487v2),
p. 35, (18), and deferred its proof. This claim concerns the uniform
construction in the joint paper of 6 July 2026. Page 3 attributes the
question to Erdős [Er80, p. 110]. Page 4 credits ChatGPT with helping
Lee discover the related construction for subsets with a repeated
distance. The erdosproblems.com remark of 7 September 2026 credits
Lee, Pohoata and Zhu, assisted by ChatGPT, with the planar answer.
