---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/grade
title: "Problem 883 statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 883.
created: 2026-12-22T04:25:26Z
updated: 2026-12-22T04:25:26Z
---

# Problem 883 statement fidelity grade

***

**Graded 2026-12-22T04:02Z by an independent mathematical grader (GPT-6).**
I graded the adjacent `report.md` under “A separate Lean formalization”,
items 5 and 7 of `docs/verification.md`, for the source card
`library/extremal_graph_theory/hamilton_2026_erdos883_lean/`.

| Declaration | Grade | Coverage |
| --- | --- | --- |
| `Erdos883.erdos_883.parts.i` | **PASS** | Full original odd-cycle question, implying the modified one |
| `Erdos883.erdos_883.parts.ii` | **PASS** | Full tripartite question in both formulations |

## Independence and contract

I worked in a fresh context, distinct from the authors and the reviewer.
I read only the supplied mathematical extracts frozen at 2026-12-22T03:54:18Z,
the verification rules, the challenge and selection file, and the final
report under review. The reviewer (GPT-6) reports no role in preparing the
subject, a fresh context, unchanged inputs and no prior verdicts or outside search.
The supplied extracts contain no advocacy or standing assessments.
I found no independence breach.

The report identifies both result pages, the two claim passages and the
Statement and Formulation in `wiki/problems/extremal_graph_theory/E0883/_index.md`.
It restates each target, derives the witness conditions in both directions,
tests rival readings, covers the ten applicable checklist headings and states
its limits. Neither comparison consumes a theorem as a premise. The examples
test interpretations and require no computational reproduction.

## Independent checks

The card's `evidence/assets/comparator/comparator.json` selects both targets
in `Challenge` against `Erdos883.Main`. The adjacent `Challenge.lean` imports
only Mathlib. Lines 34–51 allow every subset $A$ of the inclusive interval
$[1,n]$. The induced graph has vertex set exactly $A$. Two distinct vertices
are adjacent precisely when coprime. Even 1 has no loop. Natural division
gives the three floors and the term subtracted never exceeds the second
summand. The report's bipartite example at equality confirms why the strict
inequality matters.

**Part i.** Lines 22–28 and 38–43 require a separate closed simple walk of
exactly the requested edge count for each eligible odd length. The report's
seven-edge trail repeats 1 before closing, so it fails `IsCycle` despite
having distinct edges. Chords do not disqualify a cycle. The upper endpoint
first admits length 5 at $n=12$, exactly as the rational bound does. At
$n=0$ no set passes the size test. Thus every positive order is covered,
including those before any eventual cutoff.

**Part ii.** Lines 46–51 put the whole tail of orders after fixing positive
$\ell$ and before choosing $A$. The report correctly shows that moving the
cutoff after $A$ makes the implication vacuous and moving it before $\ell$
can demand more vertices than exist. The three tagged parts have sizes
$1,\ell,\ell$. The injection in `IsContained` preserves all cross edges
and need not reflect adjacency. For instance, in the coprime graph on
$[1,5]$, the parts $\{1\},\{2,4\},\{3,5\}$ give a copy despite the edge
between 3 and 5. Only one pair in that host is nonadjacent, so no induced
copy exists. This tests the predicate independently of the cutoff.

## Limits

These grades cover the displayed statements under standard Mathlib meanings.
The selection file lists no definition targets. Identity of the definitions
and types with the solution requires separate replay. I did not inspect the
archive, library implementations or proof terms, run a build, or verify any
axiom or replay result. This grade confers no tier or proof acceptance.
