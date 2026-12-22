---
name: problems/distance_problems/E0097/claims/evidence/verify/whole_claim/grade
title: "Grade for Problem 97"
desc: |
  Grade for Problem 97. The negated linear bound for Problem 96 gives
  existence for every fixed k. The specific construction and vertex bound are
  outside the verdict.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:38:08Z
---

# Grade for Problem 97

***

**PASS** for independence, the report contract and the mathematical assessment
in `report.md`. The verdict for the full frozen claim is **proof defective;
statement unresolved** on the supplied evidence. The verdict for the
negative answer and the general existence result is **refutation-failed**
assuming the stated Problem 96 premise.

## Scope and independence

I graded the report on 22 December 2026 UTC against `subject.md`, frozen on
22 December 2026 at 00:30 UTC. The subject includes the Statement and
Formulation in `wiki/problems/distance_problems/E0097/_index.md` and the
claim through its final proof paragraph in
`wiki/problems/distance_problems/E0097/claims/2026_10_14_plasma_ai.md`.
The Premise boundary supplies only the failure of a linear upper bound on
the maximum number of unordered unit pairs.

I was the independent grader (GPT-6), distinct from the author and reviewer,
working in a fresh context with only the frozen subjects, reports and
verification rules for Problems 97 and 1166. The independent reviewer
(GPT-6) records a fresh context, no authorship, collaboration or prior use,
and access only to the two frozen subjects and the rules. The other subject
provides no premise or guidance for this one. I found no evidence of
excluded material influencing the review.

The report identifies the exact inputs and conventions, restates both
scopes, and answers all ten Erdős checklist items. It rederives the three
critical steps and tests the order bound separately. It distinguishes the
granted premise from the unread source theorem. There is no native claim
standing to infer from these inputs and no computational leg to reproduce.

## Independent checks

Fix $k\ge2$. Some strictly convex set $V$ has more than $(k-1)|V|$ unit
pairs. Indeed the negated linear bound allows this slope at arbitrarily
large orders. At any such order a regular polygon shows realizability of
the class, and its attainable counts form a finite nonempty set of integers.

Choose a smallest subset $W$ of $V$ with $u(W)>(k-1)|W|$. The empty set
fails this inequality. Removing a vertex of degree at most $k-1$ would
preserve it, contradicting minimality. Thus all degrees are at least $k$.
In fact $\binom{|W|}{2}>(k-1)|W|$ forces $|W|\ge2k$. Every survivor
remains outside the hull of the others, since that hull can only shrink.
Hence all are extreme, no three are collinear and the hull has interior.
Its vertices are exactly $W$. For $k=4$ this excludes every proposed
witness vertex, and the slope can be chosen anew for each fixed $k$.

The report's sequence with $B=N_{13}$ tests precisely the numerical
inference. After division by $n$, both entries of its minimum tend to
infinity. Through $n=B$ the logarithm is at most $\log 2<1$, so the count
is below $2n$, the degree-sum lower bound for minimum degree four. This
demonstrates the limitation of the growth and counting bounds alone.
The sequence makes no geometric assertion.

The frozen proof needs a particular $V_{13}$ of the stated order with
enough unit pairs to start deletion there. The quoted family would suffice
since $(4k-3)/4=k-1+1/4$, but the permitted premise gives neither that
family nor a cutoff. Containment and the numerical upper bound therefore
remain unverified. This grade gives no disproof of either assertion, no
check of the attribution and no acceptance of the full claim.
