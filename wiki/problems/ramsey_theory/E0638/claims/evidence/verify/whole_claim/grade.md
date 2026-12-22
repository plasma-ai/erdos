---
name: problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/grade
title: "Problem 638 — grade of the written proof review"
desc: |
  The 22 December 2026 grade gave PASS for the refutation-failed verdict on
  both parts of Main Theorem 1 and the ordinary application to Problem 638.
  It requires no correction to the proof.
created: 2026-12-22T03:32:00Z
updated: 2026-12-22T03:32:00Z
---

# Problem 638 — grade of the written proof review

***

**PASS** for [report.md](report.md). I accept its **refutation-failed**
verdict for both parts of Main Theorem 1 and the ordinary application to
Problem 638. The report meets the whole-statement written proof contract
and the independence requirement.

## Subject and independence

I examined the report on 2026-12-22 at 03:29 UTC as the independent grader
(GPT-6). I had a fresh context, distinct from the author, preparer and
independent mathematical reviewer (GPT-6). I took no part in the claim,
proof, extraction or report and had no prior reliance on the result.
I read only the report, the supplied verification rules, the subject
frozen at 2026-12-22T03:23:53Z, the text and rendered pages of the supplied
proof (pp. 1–11, §§1–9 and references), and the three Girão–Hancock crops
listed in the subject. I saw no excluded material. I used no checkout,
outside search or other assessment.

The report identifies the two problem statements and formulation, claim
and scope, and four library extracts by path and section. These match
the supplied subject and the corresponding statements in the 26 April
2026 revision of *A counterexample to a hereditary triangle Ramsey
compactness problem* (post 5918, 20:08). The reviewer's account establishes
a separate fresh refutation assignment, identifies the allowed and actual
reading, and reports an unchanged subject and no exposure. The packet
contains no standing or prior verdict on the subject. The attacks follow
from the supplied mathematics. I find no indication of contamination.

## Grounds for the grade

1. **Scope and conventions.** The restatement fixes each class before
   quantifying over finite palettes, infinite cardinals and candidate
   graphs of arbitrary order. A coloring is any function into the palette.
   Only the subgraph relation for closure and age changes in the induced
   version. In both cases the forbidden configuration is an ordinary
   monochromatic triangle. The report correctly includes isolated vertices.
   It also checks why indexing graphs by order would change the problem.
   The highest differing bit gives bipartite color classes at finite order,
   and at infinite order the edges inject into a palette of that order.
2. **Sparse input and transfer.** Girão and Hancock, *Two Ramsey problems
   in blowups of graphs* (2024), pp. 1–3, Theorem 1.7, gives both required
   properties in one graph. Every bipartite induced subset of a triangle
   leaves a nonempty clique on deletion. The copy hypergraph includes
   every triangle edge set. For each cycle length at least two, the
   distinct witnesses in consecutive intersections are exactly the
   alternating vertices after shifting indices. Two edges would need
   two distinct common vertices. No condition on chords is imposed.
   Thus the strict girth bound applies in the units of Theorem 2.
   If finiteness is left implicit, finite-palette compactness forces a
   finite unsatisfiable collection of triangle constraints. Its union
   still arrows, and restriction cannot create a Berge cycle. The
   report's optional simplification of parallel edges works for ordinary
   copies by lifting a coloring along the projection. Simple graphs
   suffice throughout.
3. **Coloring and compactness.** Definition 3 makes proper weak coloring
   of the hypergraph equivalent to avoiding monochromatic triangles.
   Injective colors give an upper bound, and palette inclusion yields
   the strict inequality of Lemma 4, even for the empty palette.
   Proposition 5 follows with the same parameters. The Stacks Project,
   Theorem 5.14.4 (08ZU), as supplied, applies to any product of the
   finite discrete palettes in Lemma 12. A finite family of closed
   constraints has a common point by extending a coloring of the finite
   union with one default color. This checks the compactness step without
   assuming the sparse theorem or countable order. The report correctly
   distinguishes this general input from the specialized Ramsey input.
4. **Cores and avoidance.** In Lemmas 7–8 every incidence cycle gives
   a Berge cycle of half its length. In each remaining tree the reviewer's
   parity coloring separates the parent of every edge-node from its
   children. Each such node has a child, and an isolated vertex poses
   no constraint. Hence every finite two-color obstruction has a cycle.
   Proposition 9 only needs a finite choice of one cycle per forbidden
   core and an integer above their lengths, at least three. The empty
   list needs no maximum. Every ordinary embedding preserves all chosen
   incidences and distinctness. In fact, on the image edge set the
   triangle hypergraph is induced, since a triangle using just those
   edges pulls back to a triangle. The report observes this stronger
   fact. The wording on p. 6 about inducedness is unnecessary, and any
   suggestion that this restriction can fail to be induced is inaccurate.
   The proof uses only inclusion, so there is no gap in avoidance.
5. **Construction and strongest attack.** At stage $n$ there are finitely
   many actual subgraphs of the $n-2$ earlier finite blocks. Avoiding
   representatives excludes every isomorphic copy. The recursion starts
   with an empty list and ensures uniqueness of a host index for any
   realized core type. Each union of subgraph types has the stated closure
   by composition, and $W_2$ handles one color as well. The attempted
   refutation by incompatible embeddings tests the crucial uniformity.
   Even with extra edges over a core $M$, every finite $G[Y]$ containing
   its vertices carries an ordinary copy into the host under either age
   condition. The host index is therefore fixed independently of $Y$.
   Adding isolated vertices cannot evade its order bound. This proves
   finiteness without gluing embeddings. The separate reduction from the
   induced age to the ordinary age also works by taking $G[V(A)]$ for
   each finite ordinary $A$.
6. **Remaining case and consequences.** A finite uncolorable subhypergraph
   of $T(G)$ persists in the graph on its edge endpoints. Minimizing
   vertices plus edges among arrowing ordinary subgraphs gives a core,
   regardless of the age convention. Thus absence of a core gives a
   two-coloring by Lemma 12. With a core, finitely many distinct edge
   colors suffice. This per-graph bound embeds into every infinite
   palette and proves both exclusions in Propositions 14 and 18. The
   ordinary example refutes the modified and literal statements. The
   report's additional literal example omits the singleton, so no
   nonempty graph qualifies, and the empty coloring defeats the arrow
   on the empty graph. The induced assertion concerns a separate variant.

## Warrant and limits

All ten checklist findings are supported. The report supplies three
independent derivations, a concrete attempted refutation, the required
source interfaces and an explicit verdict. Computation and reproduction
are inapplicable. No native claim, pending promotion or batch premise
enters the argument. I find no unresolved essential deduction.

This grade supports independent acceptance of the written source proof
for the frozen claim and application above in classical set theory with
choice. Both external premises were checked at statement and application
depth only. It establishes no independent proof of those premises,
priority or posting history, formal verification, native claim tier,
or coverage of a different edition. Durable filing and checkout
availability were outside this examination.
