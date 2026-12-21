---
name: extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs
title: Upper and lower bounds for locally Ramsey graphs
desc: |
  Balogh, Bucić, Luo and Methuku claim that the least size of a set
  forcing a clique and an independent set of logarithmic order in some
  graph grows faster than every fixed power of the logarithm.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Upper and lower bounds for locally Ramsey graphs

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/alon_sudakov|alon_sudakov]]: With natural logarithms the December formalization claims that the
local Ramsey property fails even at the hundredth power.

[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/erdos|erdos]]: The December formalization claims that all sufficiently large graphs
fail the local Ramsey property at the cube of the base-two logarithm.

[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|theorem_1_december]]: The authors claim bounds on the natural logarithm of the local Ramsey
threshold differing by a factor of order $\ln\ln\ln n$.

[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november|theorem_1_november]]: The authors claim a lower bound of exponent $7/2$ up to an iterated
logarithm factor and an upper bound with coefficient $9/2$ in the
base-two logarithm of the threshold.

***

**Source.** József Balogh, Matija Bucić, Haoran Luo and Abhishek Methuku,
Lean formalizations of Theorem 1 of two drafts. The
[November repository](https://github.com/methuku-git-hub/locally-ramsey-lean/tree/c0e129b37ab3fc891b2fb7b7dda9583b2b2530b9)
names the 23 November manuscript *Improved bounds for locally Ramsey
graphs*. The
[December repository](https://github.com/methuku-git-hub/locally-ramsey-lean/tree/8b73c26e8647dc9347a6f5165e4deb59e7c8128d)
names the 13 December draft *Upper and lower bounds for locally Ramsey
graphs*. The statements here come from Lean. The manuscripts were not
read.

**License.** Apache-2.0 in the repository's `LICENSE`, read 2026-12-20.
No file of this source is held.

**Results.** Write $m(n)$ for the least $m$ for which some $n$-vertex
graph contains both a clique and an independent set of order
$\lceil\log_2 n\rceil$ inside every $m$-vertex subset.

- [[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november|Theorem 1, November]]
  claims a lower bound that exceeds the cube of the logarithm and an
  upper bound by a binary tree construction.
- [[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|Theorem 1, December]]
  strengthens the lower bound. The two estimates for $\ln m(n)$ differ
  by a factor of order $\ln\ln\ln n$.
- [[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/erdos|LocallyRamsey.erdos]]
  is the December corollary for the cubic case with base-two logarithms.
- [[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/alon_sudakov|LocallyRamsey.alon_sudakov]]
  treats the natural-logarithm convention at power $100$.

**Read status.** Claims checked against the two versions of `Challenge.lean`,
`Solution.lean` and the December `Consequences.lean`, with the README
proof outlines and Palomar records, on 2026-12-20. No build or replay here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0805/_index|Problem 805]]. These
  estimates would exclude the cubic case while leaving the precise
  threshold open.
