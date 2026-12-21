---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean
desc: |
  Juan Pablo Traverso Gianini's Lean 4 formalization of Das and Fox's
  Murty–Simon argument states the bound for all finite graphs of diameter
  two in which each edge deletion raises the diameter.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon|murty_simon]]: The Lean statement bounds the edge count by $\lfloor n^2/4\rfloor$
for a diameter-$2$-critical graph on a finite type of size $n$.

***

Juan Pablo Traverso Gianini, *The Murty–Simon conjecture in Lean 4*,
[jtraverso/murty-simon-conjecture](https://github.com/jtraverso/murty-simon-conjecture/tree/adadd2fbd0ba9e9c71faadd105f357f7b12a814f),
the version registered on 1 November 2026 in
[Palomar](https://data.palomar-registry.org/entries/PALOMAR-2026-11-01-000011-v1.json).
The README credits Claude Opus 5.5 in Claude Code under the author's
direction and says the paper's authors were not involved.

**Digest.** The Lean theorem
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon|murty_simon]]
formalizes the inequality in
[[extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1|Das and Fox's Theorem 1.1]].
The development uses the extended diameter, counts edges using a maximal
matching and expresses the division by four in the natural numbers.

**License.** The header of `Solution.lean` and the registry's record for
`LICENSE` specify Apache 2.0, read on 2026-12-20. No file of this source
is held.

**Read status.** Claims checked for the bound in `Solution.lean`.
Parts of `MurtySimon/Main.lean` were read for structure. No build or
kernel replay was made here.

**Bears on.** The formalization covers all orders in
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]].
