---
name: problems/distance_problems/E0655
title: Problem 655
desc: |
  Asks whether $n$ points in the plane determine at least $(1+c)n/2$ distinct
  distances when no circle centered at one of them contains three others.
tags:
- Geometry
- Distances
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T22:56:30Z
---

# Problem 655

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0655/claims/_index|claims/]]: The 1 claim page of Problem 655, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $x_1,\ldots,x_n\in \mathbb{R}^2$ be such that no circle whose
centre is one of the $x_i$ contains three other points. Are there at least

$$
(1+c)\frac{n}{2}
$$

distinct distances determined between the $x_i$, for some constant $c>0$ and all
$n$ sufficiently large?

**Status.** No for the printed question.
[[problems/distance_problems/E0655/claims/2025_04_24_hunter|Zach Hunter's regular polygon]]
satisfies the circle condition and determines only $\lfloor n/2\rfloor$
distances for every $n\ge3$. Bloom's catalog labeled the problem OPEN
and flagged the original source as ambiguous. The erdosproblems.com
commentary suggests that a general-position hypothesis was intended.
With no three points on a line and no four on a circle, the answer is yes.
This follows from
[[problems/distance_problems/E0098/claims/2026_12_15_thverg|ThVerg's answer to Problem 98]].
Max Guillabert and C. Camelo were the first known to claim
[a proof of this version](https://github.com/max-otc/crx-erdos-655), on
5 December 2026.

**Source.** [erdosproblems.com/655](https://www.erdosproblems.com/655), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #655,
https://www.erdosproblems.com/655.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/655.lean).

## Current assessment

- **Printed statement.** The center of the regular polygon's circumcircle
  is absent from the vertex set. Each chord length occurs in two directions
  from each vertex, except for the single diameter when $n$ is even.
  Every vertex gives the same list of $\lfloor n/2\rfloor$ distances. From
  any one of $n$ distinct points satisfying the hypothesis, the $n-1$
  others give at least $\lceil(n-1)/2\rceil=\lfloor n/2\rfloor$ distances.
  Thus Hunter's example attains the exact minimum, as
  [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/theorem_3_1|Chojecki's Theorem 3.1]]
  shows.
- **Corrected versions.** erdosproblems.com presumes that points in general
  position, no three on a line and no four on a circle, were meant. The Status
  answers that version. Adding only no three on a line, or only convex position,
  does not repair the statement, since the regular polygon still qualifies.
  Chojecki traces the $n/2$ scale to Erdős's 1988 question whether, with no four
  points on a circle and every circle centered at a point holding at most two
  others, some point sees more than $(1+c)n/2$ distances; the note lists that
  question as open.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/_index|chojecki_2026_erdos_problem_655_natural_repairs_exact]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/corollary_3_2|chojecki_2026_erdos_problem_655_natural_repairs_exact / corollary_3_2]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/lemma_2_1|chojecki_2026_erdos_problem_655_natural_repairs_exact / lemma_2_1]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/proposition_5_1|chojecki_2026_erdos_problem_655_natural_repairs_exact / proposition_5_1]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/theorem_3_1|chojecki_2026_erdos_problem_655_natural_repairs_exact / theorem_3_1]]

<!-- END problem library links -->
