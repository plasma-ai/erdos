# Problem 1035

Frozen 2026-12-22 04:22:45 UTC.
The subject includes the entire written proof and its application
to the question. The contract is `docs/verification.md`. No native
L-claims are consumed. Formalizations are outside scope.
External theorems were supplied at statement depth.

## wiki/problems/extremal_graph_theory/E1035/_index.md

**Statement.** Is there a constant $c>0$ such that every graph on $2^n$ vertices
with minimum degree $>(1-c)2^n$ contains the $n$-dimensional hypercube $Q_n$?

## wiki/problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer claim
that for $c=1/(2\cdot10^{250})$ and every integer $r\ge0$, every simple
graph on $2^r$ vertices with $\delta(G)>(1-c)2^r$ contains $Q_r$ as a
spanning subgraph. This answers
[[problems/extremal_graph_theory/E1035/_index|Problem 1035]] affirmatively.

## Written proof and premises

`Spanning_Hypercubes.tex.txt` is the text by Howe, Huffman, Kohlmeyer and Kruer,
Spanning hypercubes in graphs of high minimum degree, 12 December 2026,
https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.tex
with acknowledgments omitted. It includes Theorem 2, the reduction to
Theorem 1, the small dimensions and all parameter estimates. The copy
need not be induced.

The matching criterion is from `hall.pdf`, P. Hall, On Representatives
of Subsets, pp. 26–27, definitions and Theorem 1. Markov's inequality
bounds the probability that a nonnegative variable is at least t by
its expectation divided by t for positive t. A finite union has
probability at most the sum of its event probabilities.
