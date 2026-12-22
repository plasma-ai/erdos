---
name: problems/ramsey_theory/E0129/claims/evidence/verify/whole_claim/grade
title: "Problem 129 — Grade of the exponential lower bound review"
desc: |
  Grade for Problem 129. The two-color case disproves the printed upper bound.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 129 — Grade of the exponential lower bound review

***

**PASS** on independence and the whole-claim report contract. I sustain
**refutation-failed** for the mathematical disproof in `report.md` beside
this grade. The proposed upper bound fails already for two colors.

## Record and scope

Graded 2026-12-22 00:57 UTC by an independent mathematical grader (GPT-6).
I had a fresh, isolated assignment, distinct from both authorship and
review. I had no role in constructing the proof or report. My allowed and
actual reading was `verification.md`, `subject.md` and `report.md` for each
of Problems 129 and 655. The other problem supplies no premise. The reviewer
records a separate fresh context, the two unchanged subjects and rules as
the full read set, and no exposure to advocacy, verdicts or outside material.
I find no conflict with those exclusions.

The report examined at 00:54 UTC covers the 2026-12-22 00:53 UTC freeze of
the Statement in `wiki/problems/ramsey_theory/E0129/_index.md` and the
Claim excerpt in
`wiki/problems/ramsey_theory/E0129/claims/2025_10_20_girao.md`.

## Grounds

1. Failure at order $N$ requires **one** coloring in which **every**
   $n$-set contains a triangle of **each** color. A different coloring
   for each set would fail this test. The report takes a union over all
   missing set-color pairs in one probability space.
2. The shared-edge attack identifies a real risk. Two triangles sharing
   an edge require only five prescribed edges. In the modular packing
   any two of $i,j,i+j$ determine the third, so no selected edge repeats.
   For $m=\lfloor n/3\rfloor\ge1$, $n\le5m$ proves the stated packing
   bound. The independent greedy check also works, since each chosen
   triangle removes at most $3(n-2)$ candidates including itself.
3. For fixed $r\ge2$, write $\lambda=-\log(1-r^{-3})$. Disjoint edge
   sets give a product for each fixed pair. The binomial estimate follows
   by taking the degree-$n$ term in $(1+n/N)^N$ for $N\ge n$. Even using
   $N^n$ sets, the failure probability is at most
   $r\exp(-\lambda n^2/50)$ for $N\le\exp(\lambda n/50)$. This is below
   one exactly when $n^2>50\log(r)/\lambda$. For $N<n$ there is no $n$-set,
   so every coloring defeats the defining property.
4. The minimum exists. Each selection from $1+r+\cdots+r^{s-1}$
   vertices leaves at least $1+r+\cdots+r^{s-2}$ for $s\ge2$.
   Among $r(n-1)+1$ labels, $n$ agree. The last vertex needs no forward
   edge, so its arbitrary label is harmless. A monochromatic clique misses
   another color. Restriction gives monotonicity, hence failure at
   $\lfloor A_r^n\rfloor$ implies $R>A_r^n$ for $A_r=e^{\lambda/50}$.
   Taking $\sqrt n>\log B/\log A_r$ defeats each proposed base $B>1$.

The report covers all ten checklist items, rederives the essential steps
and attacks both dependence and small orders. The lower bound is asymptotic.
Shrinking the base as indicated covers $n\ge2$ since $R\ge n$. At $n=1$
the minimum is one. A single color gives no finite minimum for $n\ge3$.
The extension concerns each fixed $r\ge2$, with no uniform base claimed.

There are no consumed ledger rows, external theorem premises or computations
to reproduce. The elementary packing suffices without a design theorem.
The grade covers the frozen mathematics only. It does not confirm the
external commentary, attribution, date or construction credited there.
