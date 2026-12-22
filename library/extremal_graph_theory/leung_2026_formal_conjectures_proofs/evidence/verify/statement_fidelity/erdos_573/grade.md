---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_573/grade
title: "Problem 573 statement fidelity grade"
desc: Pass for the Problem 573 statement review. The target gives the full negative answer if proved.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 573 statement fidelity grade

***

**PASS** for independence and the report contract. I uphold
**refutation-failed** for statement fidelity. The registered theorem, if
proved, answers Problem 573 in full and in the negative. No correction is
required.

## Record and independence

I graded the report on 2026-12-21 at 22:09 UTC as a fresh, isolated GPT-6
grader distinct from the author and reviewer. Under
`library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`,
I graded `evidence/verify/statement_fidelity/erdos_573/report.md` against
the Statement of `erdos_573.md`. The 2026-12-21 UTC freeze also covers

- `evidence/assets/erdos_60_formalization.tar.gz member erdos-573/Challenge.lean`, the supplied
  copy of external module `erdos-573/Challenge.lean`, specifically
  `Erdos573.cycleExtremalNumber` and `Erdos573.erdos_573`.
- Under `wiki/problems/extremal_graph_theory/E0573/`, the Statement and
  Formulation of `_index.md` and the Claim of
  `claims/2026_11_13_howe_huffman_kohlmeyer_kruer.md`.

I read only the frozen assignment and extracts, the supplied verification
contract, challenge and report. The GPT-6 reviewer records a separate fresh
context, no authorship, the same restricted subject and no outside guidance.
The assignment charges refutation and supplies the necessary statements
without standing or earlier verdicts. The unchanged module includes comments
describing the intended interpretation and answer. I find this exposure
immaterial. The extracts already give that interpretation and answer. The
reviewer disclaims reliance on comments, independently tests alternatives
and derives the match from the declarations. Nothing in the attacks or
conclusion requires those comments or indicates a weakened charge.

## Contract and mathematical checks

The report identifies the subject, reading limits and assumptions, restates
the quantifiers, addresses all ten checklist items, rederives three critical
steps and preserves concrete attempts to refute them. No computation,
reproduction leg, ledger dependency or batch ordering is needed. I found no
missing premise for the statement comparison.

- A bijection with `Fin n` transports unordered edges and injective cycle
  copies both ways. The forbidden copies require adjacency along the cycle
  without imposing nonadjacency elsewhere. The diagonal example correctly
  tests the square clause separately, since the diagonal also creates a
  triangle. A repeated traversal of one edge fails injectivity. The filter
  thus imposes exactly both exclusions.
- At every order the empty graph survives. The finite supremum is an
  attained maximum of unordered edge counts, including at order zero.
  This gives precisely the extremal function in both Statements.
- With real division and real exponent, $b(n)=(n/2)^{3/2}$ is positive
  for $n$ at least one. Dividing the little-o estimate by $b$ and reversing
  that operation proves equivalence with convergence of the ratio to one.
  Its negation demands one positive error threshold reached at arbitrarily
  large orders. No density or sign condition enters.

## Stronger claims and limits

For $q=659^h$ with positive integral $h$, the stated orders
$n_q=q(1307\cdot659^{h-1}-1)$ tend to infinity. If the claimed graphs
exist with the stated normalized limit, maximality gives a limsup at least
$1.0000452143\ldots>1$. The converse needs care. Given the separate
bipartite asymptotic, the liminf is at least one, so nonconvergence to one
forces a limsup above one. The type alone specifies no direction. The
report's abstract sequences correctly test the limit implications alone.
Even a limsup above one need not locate excess at the prescribed orders.
The theorem supplies neither the construction nor its numerical limit,
and determines no exact liminf.

I relied on the supplied freeze and the stated standard Mathlib meanings.
I did not inspect imported bodies, the solution or any literature proof.
The challenge uses a placeholder. This grade certifies no build, replay,
proof identity, axiom check, manuscript, tier or standing.
