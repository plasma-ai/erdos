---
name: problems/distance_problems/E0655/claims/evidence/verify/whole_claim/grade
title: "Problem 655 — Grade of the regular polygon review"
desc: |
  Grade for Problem 655. The regular polygon refutes the printed question. It
  need not satisfy extra general-position conditions.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 655 — Grade of the regular polygon review

***

**PASS** on independence and the whole-claim report contract. I sustain
**refutation-failed** for the mathematical disproof in `report.md` beside
this grade. The answer to the printed question is no.

## Record and scope

Graded 2026-12-22 00:58 UTC by an independent mathematical grader (GPT-6).
My assignment was fresh and isolated. I was distinct from the author and
reviewer and had no role in constructing the proof or report. My allowed
and actual reading was `verification.md`, `subject.md` and `report.md` for
each of Problems 655 and 129. Problem 129 supplies no premise. The reviewer
records a separate fresh context, access only to the two unchanged subjects
and rules, and no exposure to advocacy, verdicts or outside material.
I find no conflict with those exclusions.

The report examined at 00:55 UTC covers the 2026-12-22 00:53 UTC freeze of
the Statement in `wiki/problems/distance_problems/E0655/_index.md` and
the Claim excerpt in
`wiki/problems/distance_problems/E0655/claims/2025_04_24_hunter.md`.

## Grounds

1. The strongest attack tests the common circumcircle. Its center is
   absent. For a vertex $v$ on the unit circle, the simultaneous equations
   $\|x\|=1$ and $\|x-v\|=t$ imply $x\cdot v=1-t^2/2$. As $v$ is a unit
   vector, the component perpendicular to $v$ has squared length
   $1-(1-t^2/2)^2$. There are at most two choices, including at most one
   at tangency. This checks every center and radius independently of the
   distance count.
2. Choosing unit circumradius is legitimate because any positive scaling
   preserves the multiplicities and count. For cyclic step $m$, subtracting
   the two unit vectors gives squared length $2-2\cos(2\pi m/n)$.
   The cosine is strictly decreasing on $[0,\pi]$,
   so each reduced step $s=\min(m,n-m)$ gives a distinct length.
   Every pair has such a step, and one vertex realizes all steps. This
   last fact and the common length formula justify the global count.
   Each nonzero step below $n/2$ contributes $n$ unordered pairs. The
   even antipodal step contributes $n/2$, giving $n(n-1)/2$ pairs in
   either parity.
3. For distinct points the circle condition forces at least
   $\lceil(n-1)/2\rceil$ lengths from any one point. The polygon attains
   that bound globally. Dividing by $n/2$ gives $1$ for even $n$ and
   $1-1/n$ for odd $n$. Both fall strictly below $1+c$ for every $c>0$
   at every $n\ge3$, so increasing the threshold cannot save the claim.

The report covers all ten checklist items and the essential deductions.
The circle condition concerns equal distances. A disk interpretation would
exclude all distinct configurations of size at least four. Including zero
as a self-distance would add only one value, insufficient for $n>2/c$.
The minimum is proved for distinct points. The counterexamples remain
admissible if repeated inputs are also allowed.

There are no consumed ledger rows, external theorem premises or computations
to reproduce. The line intersection argument also rules out three collinear
vertices. Forbidding four concyclic points would exclude these examples
for $n\ge4$. The grade settles no such modification and does not verify the
external attribution or any proposed intent behind the printed question.
