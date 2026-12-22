---
name: distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence/verify/statement_fidelity/grade
title: "Problem 654 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 654. The two targets disprove the near-linear estimate via
  orders divisible by four. They do not address the separate one-third bound.
created: 2026-12-22T03:10:26Z
updated: 2026-12-22T03:10:26Z
---

# Problem 654 — Grade of the statement fidelity review

***

**PASS** for both targets in [report.md](report.md). I uphold
**refutation-failed** for the first question and the stated bound at
orders $4m$. This is a partial answer to Problem 654.

## Scope and independence

I graded the report on 2026-12-22 at 02:44 UTC against the subject frozen
at 02:38:58 UTC that day. The statement reviewer (GPT-6) records a fresh,
isolated review, no role in authorship or prior reliance on the result,
and no exposure to excluded material. I was the independent grader
(GPT-6), distinct from the authors and reviewer, in a fresh context with
no part in preparing the subject or review. My complete allowed and
actual reading consisted of the supplied copies of `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for Problems 654, 1033
and 1139. I used only the Problem 654 material for this judgment. I saw
no excluded communications or outside material.

The comparison covers `wiki/problems/distance_problems/E0654/_index.md`
(lines 28–43), its `claims/2026_01_29_feng.md` (69–71 and 88–89),
and these excerpts under `library/distance_problems/`.

- `feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3.md`
  (26–40).
- `ukniusanqian_alt_2026_erdos654_lean/erdos_654.md` (25–30).

The registered statements are in archive member `Challenge.lean`
(`PALOMAR-2026-11-03-000009-v1`).

## Checks

For `Erdos654.erdos_654.variants.feng` the natural parameter starts at
$10$, so it covers every integer in the specified range. A finite set of
size $4m$ supplies distinct points, even if the question also allows lists
with repetitions. In the Euclidean plane, four distinct points on one
sphere force positive radius. Four on a line cannot lie on such a circle.
Thus `NoFourConcyclic` permits the collinear subsets in the displayed
example. The finite subsets of cardinality four test exactly the forbidden
configurations. For each center, `distinctDistancesFrom` erases it first
and counts the image. In particular, two other points equidistant from
the center contribute one distance, and the center contributes none.

The largest count on such a witness is at most $3m-1$. Any universal
guarantee is bounded by it, proving the selected strict inequality even
at $m=10$. The signed powers on the two axes would give $2m+2m$ distinct
points, and the two source assertions about them would suffice. The
report correctly tests the converse by translation. The type specifies
existence and cannot identify that particular set.

For `Erdos654.erdos_654.parts.i`, negation puts one positive real error
before every cutoff and allows the order and configuration to depend on
that cutoff. The failure at each center is a weak upper bound. At
$\varepsilon=1/4$ the witnesses meet even a strict upper bound for
arbitrarily large $4m$. A vanishing relative deficit would eventually
fall below this fixed error. The report therefore handles both the strict
sign and the restriction on orders. The bound leaves room for a lower
bound with a small positive $c$ above $1/3$ and gives no general estimate
of the optimal guarantee.

The report supplies the relevant checklist, attacks and limits for this
comparison. No computation or accepted theorem is needed to compare the
statements. I assumed the usual meanings of the imported operations.
I did not inspect a solution, check elaboration or verify a replay.
This grade certifies statement fidelity only and confers no tier.
