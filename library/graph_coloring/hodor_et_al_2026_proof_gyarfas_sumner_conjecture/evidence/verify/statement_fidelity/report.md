---
name: graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/report
title: "Problem 738 — fidelity of the finite tree coloring bound"
desc: |
  Review for Problem 738. The target covers finite trees and finite host
  graphs. The review also considers coloring compactness for infinite hosts.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 738 — fidelity of the finite tree coloring bound

***

**Verdict — refutation-failed** for the result page and the claim, including
its consequence for finite trees. The declaration states the finite graph
bound. Coloring compactness supplies the passage to infinite hosts. The
unrestricted reading that includes infinite trees is false.

## Subject and independence

The independent mathematical statement reviewer (GPT-6) examined the extraction
on 2026-12-22 at 00:51 UTC. It was frozen on 2026-12-22 at 00:48 UTC. The
external subject is registry PALOMAR-2026-12-16-000053-v1, archive member
`Challenge.lean` of `RaphaelSteiner21/gyarfas-sumner` at
`403d60e417e1c7c0c7c25b18bb2e7962ab4c2104`, declaration `GS.gyarfas_sumner`.
The sections reproduced in `subject.md` are

- `library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner.md`, Statement
- `wiki/problems/graph_coloring/E0738/claims/2026_12_16_hodor_illingworth_micek_steiner.md`, Claim
- `wiki/problems/graph_coloring/E0738/_index.md`, Statement.

The reviewer worked in a fresh context and had no role in constructing the
subject. The permitted and actual reading was the unchanged `subject.md`,
`Challenge.lean` and `verification.md` for each of Problems 662, 738 and 1111.
The comparisons are mathematically disjoint. The challenge contains an author
comment about provenance and plans for exposition. It supplies no step in this
comparison. No private argument, solution, prior assessment, replay result,
outside search or other mathematical communication entered the review.

## Restatement

For every finite vertex set $W$, every simple graph $T$ on $W$ that is a
tree, and every natural $k>0$, there is a natural $c$ that works for all finite
vertex sets $V$ and all simple graphs $G$ on $V$. If the largest clique in
$G$ has at most $k$ vertices and no induced subgraph of $G$ is isomorphic to
$T$, then $G$ admits a proper vertex coloring with at most $c$ colors. The
bound can depend on $T$ and $k$. No restriction on the order of $G$ or its
coloring algorithm appears. This is exactly the result page.

## Weakest steps

1. **The graphs and parameters.** The finite types in the two binders are
   independent. Every finite graph may be relabeled on a finite initial
   segment of the naturals, so the universe of the type variables loses
   no finite graph. `IsTree` gives connectedness and acyclicity, including
   the one-vertex tree. The usual connectedness condition excludes an
   empty tree. If allowed separately, the empty tree embeds in every
   graph, leaving no host in the forbidden class. For a one-vertex tree
   only an empty host avoids it. On a finite host the possible clique
   sizes are bounded by its order and include zero, so `cliqueNum` is
   their actual maximum. The hypothesis allows equality at $k$.
   `Colorable c` permits unused colors. A zero bound colors only an empty
   host. Increasing any bound to $\max(c,1)$ preserves the conclusion.

2. **Induced copies.** The graph embedding type in the negated
   `Nonempty` requires an injection $e$ with
   $T(x,y)\iff G(e(x),e(y))$ for adjacency. On its image this is an
   isomorphism to the induced graph. Conversely an induced copy followed
   by inclusion gives such an embedding. An ordinary subgraph embedding
   would weaken the conclusion by excluding hosts that should be tested.
   For instance a triangle contains a three-vertex path as a subgraph,
   but its endpoints are adjacent in the triangle. The triangle must
   remain among the hosts tested for that path and $k=3$, as it does.

3. **Uniformity and compactness.** Suppose a triangle-free graph $H$ of
   infinite chromatic number omits some fixed finite tree $T$ as an induced
   subgraph. Every finite induced graph of $H$ omits $T$ since induced
   inclusions compose. Each has clique number at most two. Applying the
   target with $k=2$ gives the **same** finite palette of size
   $m=\max(c,1)$ for every finite induced graph. This avoids applying a
   finite clique maximum or the finite-host theorem directly to $H$.

   For completeness, order by extension the partial assignments of colors
   to vertices of $H$ for which every finite vertex set admits a proper
   coloring agreeing with the assignment on that set. The empty assignment
   qualifies. A chain union qualifies because the assigned part of each
   finite test set already occurs in one chain member. By Zorn's lemma
   take a maximal assignment. If a vertex $v$ were unassigned, for each
   color $i$ there would be a finite set witnessing failure on prescribing
   $i$ at $v$. Color the union of these finitely many sets and $\{v\}$ in
   agreement with the old assignment. The color used at $v$ contradicts
   its own witness. Thus the assignment is total and it is proper by
   testing the two ends of each edge. This contradicts infinite chromatic
   number. Repeating for each fixed finite $T$ gives precisely the claim's
   consequence. This compactness argument is separate from the Lean type.

## Strongest attack — quantifying over all trees

The problem's Statement says “every tree” without a finiteness qualifier.
Even a countably infinite tree can fail. Here is a counterexample to that
broader reading, independent of the target.

Start from a single edge. Given a finite triangle-free graph of chromatic
number $r$, retain all its vertices and edges. Add independent copies $v'$
of the vertices, each adjacent to the original neighbors of $v$, and a new
vertex adjacent just to all the copies. A triangle through the new vertex
would require adjacent copies. One through a single copy and two originals
would give an original triangle. All other possibilities are excluded by
the old graph or independence of the copies. An $r$-coloring would give
the new vertex a color absent from the copies. Recolor each original of
that color by the color of its copy. Those originals are independent and
each copy sees all the original neighbors, so this gives an impossible
$(r-1)$-coloring of the old graph. Conversely one new color suffices by
giving every copy the color of its original.

The disjoint union of the finite graphs obtained by iteration is triangle-free
and has no finite coloring. Each vertex has finite degree, so even an ordinary
copy of the countably infinite star is impossible. Thus allowing infinite
trees really changes the answer. This attack leaves the finite-tree wording
of both the result and claim intact.

## Checklist

- **Quantifiers and scope — pass for finite trees.** The formal hosts and
  trees are finite. Infinite hosts enter only through the argument above.
- **Circularity — pass.** The extension argument starts with finite colorings
  and assumes no coloring of the whole graph.
- **Model and convention changes — pass.** Embeddings reflect nonedges.
  The triangle test distinguishes the weaker interpretation.
- **Finite and statistical overreach — pass.** The compactness step uses all
  finite induced subgraphs and a fixed finite palette.
- **Uniformity — pass.** The existential bound precedes the host binders.
  A separate bound for each host would invalidate the argument.
- **Extremal conclusions — pass.** The clique maximum exists for finite
  graphs. No least color bound or sharpness is claimed.
- **Consequences and composition — pass with the finite-tree qualification.**
  The broader reading fails by the disjoint union above.
- **Computation — inapplicable.** The construction and comparison are
  deductive.
- **Reproduction — inapplicable.** No executable result is relied upon.
- **Source and verdict fidelity — pass within scope.** The finite qualifier
  occurs in the claim and result. The problem text leaves it implicit at best.
  No prior verdict was used.

## Premises and verdict limits

The comparison assumes standard simple graph and Lean meanings and ordinary
classical set theory with choice, used as Zorn's lemma above. The finite
coloring bound is the proposition under review and is assumed only in deriving
its consequence. The compactness implication and the obstruction for infinite
trees are derived here. No other claim, literature result or dependency
standing is needed. There is no batch dependency. The challenge's proof
position contains `sorry`. This report makes no finding on the underlying
proof, build or replay and assigns no grade or tier.
