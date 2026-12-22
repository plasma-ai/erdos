---
name: extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs
desc: |
  Das and Fox's argument for the Murty–Simon conjecture compares edges
  outside a maximal matching with missing edges and treats equality by
  reducing to Mantel's theorem.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

# extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1|theorem_1_1]]: Every diameter-$2$-critical graph on $n\ge3$ vertices has at most
$\lfloor n^2/4\rfloor$ edges, with equality only for the balanced
complete bipartite graph.

***

Sanjana Das and Jacob Fox, *A proof of the Murty–Simon conjecture on
diameter-$2$-critical graphs*,
[arXiv:2610.39032v1](https://arxiv.org/abs/2610.39032v1),
submitted 28 October 2026. Page 1 dates the manuscript 28 September 2026.

**Digest.** The authors state the sharp edge bound with its unique equality
case in
[[extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1|Theorem 1.1]].
For each nonadjacent pair with exactly one common neighbor, they record
the two edges of the resulting path. An incidence count compares the
edges outside an arbitrary maximal matching to all nonadjacent pairs.
Equality constrains the components of the incidence graph.

**License.** The [arXiv record](https://arxiv.org/abs/2610.39032), read on
2026-12-20, links to CC BY 4.0. No file of this source is held.

**Read status.** Claims checked for Theorem 1.1 and Lemmas 1.2 and 1.3
on p. 2 against the PDF. The argument on p. 3 and parts of Sections 2
and 3 were read for structure. The written proof has not been verified
here.

**Bears on.** Traverso Gianini's
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon|Lean formalization]]
proves the sharp bound and its equality case. The bound settles
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]]
for every $n$.
