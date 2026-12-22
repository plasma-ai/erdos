---
name: extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2
title: Theorem 2, two permutations for a dense relation
desc: |
  Two permutations embed every pair of binary words at Hamming
  distance at most one in a relation with sufficiently few missing
  entries per row and column.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/_index|Howe, Huffman, Kohlmeyer and Kruer]],
12 December 2026, Theorem 2, p. 2, with proof in §§3–10, pp. 2–11.

**Statement.** For an integer $n\ge10^{130}$ put $W=\{0,1\}^n$
and $m=2^n$. Suppose each row and each column of
$R\subseteq W\times W$ lacks at most $10^{-250}m$ entries.
There are permutations $f,g$ of $W$ such that

$$
(f(x),g(y))\in R\qquad\text{whenever }\partial(x,y)\le1,
$$

where $\partial$ is Hamming distance. The constraint includes $x=y$.
Neither symmetry nor inclusion of the diagonal is assumed for $R$.

**Read depth.** Proof verified, including all parameter estimates,
in the [[../wiki/problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC. The source reading for
[[set_systems/hall_1935_representatives_subsets/theorem_1|Hall's Theorem 1]]
covered the definitions and statement on pp. 26–27. The reviewer
also proved the needed finite case by induction.

## Proof sketch

For each $y$ let $A_y$ be the closed ball of radius one about $y$.
Given $f$, the set $H_y$ of possible values of $g(y)$ consists of the
columns adjacent to every label in $f(A_y)$. Hall's criterion requires
the union for every $k$ rows to contain at least $k$ columns, counting
rows separately even if their sets agree.

**Tests fixed before choosing the permutation.** Write
$\mu(S)=|S|/m$, $d=\exp(-10^{-6}n)$, $q=d^{10}$ and
$Q=\lceil1/q\rceil$. A possible support is the common neighborhood
of any $n+1$ labels. Form all complements $U$ of unions of $Q$
possible supports, allowing repetition. Lemma 3 gives three
sufficient conditions.

1. Every $H_y$ has mass at least $d$.
2. Each column belongs to a fraction at least $d$ of the sets $H_y$.
3. For each test $U$ with $d\le\alpha=1-\mu(U)\le1-d$,
   at most a fraction $\alpha$ of rows have $\mu(H_y\cap U)<q$.

Indeed, a deficient set of rows $S$ misses a column, so condition 2
gives $\mu(S)\le1-d$. Greedily adjoin supports from $S$ gaining
at least $q$ each time. Condition 1 permits a first step. There are
fewer than $Q$ steps since the whole union has mass less than one.
Pad by repetitions. The complement $U$ of this union is a test with
$d\le\alpha<\mu(S)\le1-d$. Every row of $S$ has remaining gain
strictly below $q$, contradicting condition 3.

**Choosing the first permutation.** Sections 4–7 build sets of
sampled columns that nearby rows share. For each row a chosen level
determines the samples that must lie in its support. Requiring
each position to see all the samples for its incident rows gives
a list of allowed labels. Nearby levels differ by at most one
when the two balls meet, and the fraction of rows at high levels
decays rapidly.

Section 8 assigns the exceptional positions first in order of
increasing list size. At least half of each list remains available
when needed. In the remaining bipartite graph both sides have size
$m'$ and every vertex has degree at least $m'/2$. Hall's condition
holds for small sets by the degree bound and for sets larger than
$m'/2$ because they see every vertex on the other side. Thus
every such partial assignment admits a completion. The authors
choose a uniform completion conditional on the exceptional choices.

**Simultaneous estimates.** Switching two labels gives (11),
a conditional probability bound for ordinary positions. It leads
to (14), a comparison for disjoint balls with independent uniform
labels. Lemma 4 uses bounds on joint moments for nonconflicting
rows, so it applies even though the permutation values are dependent.

The order of sampling in §9 matters. Positive levels determine
the heights. Their nonnegative contributions can be bounded on
larger sets fixed before sampling. After the heights are fixed, fresh
level-zero draws give the estimates on precisely the rows of height
zero. The authors impose the level-zero list and small-support bounds
again after resampling.

Section 10 applies (14) to small supports and the tests. It uses
(11) directly to bound the chance of missing a given column on
disjoint balls. The probabilities of failure for the rows, tests
and columns are each below $1/100$. Some $f$ therefore meets all
three conditions. Hall's theorem now supplies the representatives
$g(y)$, which exhaust the $m$ columns.

**Bears on.** With $n=r-1$ this gives
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1]]
in dimensions $r\ge10^{130}+1$ for
[[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]].
