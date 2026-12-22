---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon
title: MurtySimonConjecture.murty_simon
desc: |
  A diameter-$2$-critical graph on $n$ vertices has at most
  $\lfloor n^2/4\rfloor$ edges, with equality only for the balanced
  complete bipartite graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.**
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/_index|Traverso Gianini]],
`Solution.lean`, `MurtySimonConjecture.murty_simon`, at the version
registered as PALOMAR-2026-11-01-000011 v1.

**Statement.** Let $G$ be a simple graph on a finite type $V$ with
decidable equality and decidable adjacency. The hypothesis
`IsDiameterTwoCritical G` says that $G$ has extended diameter two and
deleting any one edge gives extended diameter strictly greater than two.
The conclusion bounds the number of edges by $\lfloor |V|^2/4\rfloor$.
There is no restriction on $|V|$. Disconnection on deletion gives
infinite diameter, as required in
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]].

**Further statements.** In the same namespace `murty_simon_equality`
shows that if $G$ attains the bound then it is isomorphic to
$K_{\lceil n/2\rceil,\lfloor n/2\rfloor}$, where $n=|V|$. For every
$n\ge3$, `murty_simon_sharp` shows that this complete bipartite graph is
diameter-$2$-critical and attains the bound.

**Proof pointer.** The proof calls `MurtySimon.card_edgeFinset_le` in
`MurtySimon/Main.lean`. For every inclusion-maximal matching $M$ of $G$,
`lemma_1_2` bounds $|E(G)\setminus M|$ by the number of missing unordered
pairs of distinct vertices, $\binom n2-|E(G)|$. Since $2|M|\le n$,
$2|E(G)|\le\binom n2+|M|\le 2\lfloor n^2/4\rfloor$. At the bound the
counts agree for every maximal matching, so `lemma_1_3` rules out triangles.
The equality case follows from Mathlib's Turán theorem.

**Read status.** Claims checked in the declarations and definitions of
`Challenge.lean` and `Solution.lean`.

**Standing.** Accepted as formalized. On 2026-12-22 Plasma AI rebuilt the
registered development on Lean `v4.35.0-rc3`. Comparator accepted all five
targets and the
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/replay_receipt|kernel replay]]
checked their full dependency closures. The
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
covers the bound, uniqueness, attainment and both matching lemmas.

**Bears on.** The bound alone answers
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]].
