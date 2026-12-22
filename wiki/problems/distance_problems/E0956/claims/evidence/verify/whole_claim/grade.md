---
name: problems/distance_problems/E0956/claims/evidence/verify/whole_claim/grade
title: "Problem 956 — Grade of the written refutation review"
desc: |
  Grade for Problem 956. The construction gives the lower bound for disjoint
  convex translates with distance measured between sets.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 956 — Grade of the written refutation review

***

**PASS**. I sustain **refutation-failed** in `report.md` for the whole
growth-order claim in `subject.md`. For unordered pairs and a body that can
vary with $n$, the report establishes $h(n)=\Theta(n^{4/3})$. It answers
the particular power-growth question. The exact maximum as a function of
$n$, an optimal leading constant and the least threshold remain outside
the claim.

## Record and independence

I graded the report on 2026-12-22 at 01:00:29 UTC as an independent
mathematical grader (GPT-6). The subject was frozen at 00:54:37 UTC and
examined by the independent reviewer (GPT-6) at 00:55:19 UTC that day.
I worked in a fresh context, separate from both authorship and review.
My permitted and actual reading comprised `verification.md`, `subject.md`
and `report.md` for Problems 956 and 1201. Only the Problem 956 files
supply evidence here. The reviewer reports reading only the two subjects
and review rules in isolation. I find no excluded exposure or dependence
between the two arguments.

## Grounds for the grade

The restatement matches the problem and the narrower scope in lines 26–35.
The report addresses all ten checklist items, rederives three vulnerable
steps and tests the uniformity needed to maximize over bodies. No native
claim, computation or prior verdict enters the proof.

- **Realizing the grid.** Integrating the derivative bound gives coordinate
  bounds $W^3/2$ and $W^4$, strictly smaller than $a,b$ even at $m=2$.
  Projection onto $\nu(t)$ increases up to $t$ and decreases thereafter,
  with one-sided maxima at the endpoints. The reflected points have
  negative projections. Thus no convex combination lies closer than one
  to $\gamma(t)$, and $d(t)$ attains one. The identity $C-C=D$ transfers
  both the distance and the disjointness tests to the actual translates.
- **Counting.** Even at $l=m$, the smallest destination row is zero and
  the largest column is $2m-1$. The height gap identifies the lower
  center, and the horizontal displacement recovers $l$. This gives $m^4$
  distinct unordered pairs. Padding preserves them and gives
  $h(n)\ge n^{4/3}/256$ for $n\ge64$. Dividing by $n^{1+c}$ proves
  the strict inequality eventually for each fixed $0<c<1/3$.
- **Uniform upper bound.** I checked the attack on flat sides. Three
  centers on a face of $K=D+\overline B(0,1)$ would put an adjacent
  difference in $D$ by the half-length bound. For two translated
  boundaries, the two extreme slices therefore contribute at most four
  centers. The concave width at intermediate heights gives at most two isolated
  points or a segment, hence at most two more centers.
  Symmetry bounds edge multiplicity by six. The disk construction keeps
  incidence order while removing coincident arcs. Generic displacements
  exclude both extreme flat slices and the maximum width, leaving at most
  two meetings per pair of curves. With adjacent crossings removed,
  vertex sampling retains each crossing with probability $p^4$.
  Taking $p=n^{-1/3}$ in the planar bound gives at most $4n^{4/3}$
  simple edges, hence at most $(n+24n^{4/3})/2$ unit pairs.

The independent upper estimate removes reliance on the unread upper-bound
citation. The source attributions remain unchecked. This grade concerns
the dated written extracts alone. No repository location for a retained
subject was supplied, so this grade makes no separate claim about archival
coverage or a native tier.
