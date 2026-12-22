---
name: problems/analysis/E1166/claims/evidence/verify/whole_claim/grade
title: "Grade for Problem 1166"
desc: |
  Grade for Problem 1166. The two local-time estimates give the almost-sure
  upper bound for the union of favorite sites.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:38:08Z
---

# Grade for Problem 1166

***

**PASS** for independence, the report contract and the mathematical assessment
in `report.md`. The verdict is **refutation-failed** for the whole mathematical
deduction on the two supplied hypotheses. This includes the almost sure
upper bound $3/\pi$ on the limit superior and the eventual exponent two.

## Scope and independence

I graded the report on 22 December 2026 UTC against `subject.md`, frozen on
22 December 2026 at 00:30 UTC. It gives the Statement and Formulation in
`wiki/problems/analysis/E1166/_index.md`, the complete claim and argument
in `wiki/problems/analysis/E1166/claims/2026_01_23_bloom.md` and the two
statements under Premise boundary.

I was the independent grader (GPT-6), distinct from the author and reviewer,
working in a fresh context with only the frozen subjects, reports and
verification rules for Problems 1166 and 97. The independent reviewer
(GPT-6) records isolation from authorship and prior use, a fresh context
and reading limited to those subjects and rules. Problem 97 supplies no
input or attack for this deduction. I found no evidence that excluded
material influenced the review.

The report restates the law, quantifiers, tie convention and conclusions.
All ten Erdős checklist items have explicit findings. The three derivations
and the path testing the counting convention address the main risks in
the proof. The argument is analytic and the example is checked by hand,
so no computational reproduction is required.

## Independent checks

Under both supplied statements the walk starts at the origin and has
independent uniform nearest-neighbour steps in the plane. Intersect the
two events of probability one. On each resulting path the Hao, Li, Okada
and Zheng limit superior of three gives a finite $N$ such that there are at
most three favourites at every time $k\ge N$. Infinitely many violations
would force a limit superior of at least four by integrality.

For any $n\ge N$, group the times from $N$ to $n$ by maximum local time
$r$. For each nonempty group take its last time $t$. Every favourite at
an earlier time in the group still has at least $r$ visits at $t$. Since
$T_t=r$, it belongs to $F(t)$. Thus the entire group contributes at most
three sites, even when the level continues beyond $n$. There are at most
$T_n$ groups because counting time zero gives $T_0=1$ and maxima never
decrease. Before $N$ every favourite is among at most $N$ visited sites.
Consequently $U_n\le N+3T_n$ for every $n$, including $n<N$.

Dividing by $(\log n)^2$ for $n\ge2$ eliminates the finite prefix in
the limit. The Erdős and Taylor upper bound gives a limit superior at
most $3/\pi<1$, hence even $U_n\le(\log n)^2$ eventually on each such
path. No optimality follows.

I checked the seven steps around the square. Including time zero gives
counts $(2,2,2,2)$ in order of first visit. Omitting it gives $(1,2,2,2)$.
The maximum stays two while the tie count changes. The supplied favourite
site premise explicitly includes time zero, so the proof needs no transfer
of that count.

Both external results are used exactly as stated in the excerpts. The
reviewer identifies their locators and leaves the original papers unread.
This grade verifies the implication only. It certifies neither original
theorem, publication history nor live standing of any dependency.
