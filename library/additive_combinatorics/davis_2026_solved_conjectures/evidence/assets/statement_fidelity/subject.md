# Mathematical subject for Problem 1032

Frozen 2026-12-22T05:06:15Z. The guide is docs/verification.md
as read at that time.

Source 1337isnot1337/solved-conjectures at
4ecd83cc043b250f9fadf2b9595f438f31a23926.
The project root is lean, with toolchain leanprover/lean4:v4.35.0.
The independent comparison statement is Challenge.lean. It imports
Mathlib modules directly and contains a proof placeholder.
The candidate card is library/additive_combinatorics/davis_2026_solved_conjectures/.
The proposed comparison files are evidence/assets/comparator/Challenge.lean
and evidence/assets/comparator/comparator.json relative to the card.

Selected declaration Erdos1032.degree_bound in
lean/Conjectures/Erdos1032UpperFinal.lean, lines 12–14.
The project definition Erdos917.Critical is in
lean/Conjectures/Erdos917Edges.lean, lines 14–15.

Source wiki/problems/graph_coloring/E1032/_index.md lines 25–29

**Statement.** We say that a graph is $4$-chromatic critical if it has chromatic
number $4$, and removing any edge decreases the chromatic number to $3$.

Is there, for arbitrarily large $n$, a $4$-chromatic critical graph on $n$
vertices with minimum degree $\gg n$?

## Proposed result statement

library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound.md

For every positive integer $n$, let $G$ be a simple graph on $n$
vertices of chromatic number four such that deleting any edge leaves
a graph of chromatic number three. If $d$ is any nonnegative integer
with every vertex of degree at least $d$, then

$$
d\log n\le112n.
$$

Here the logarithm is natural.

## Proposed mathematical consequence

For each real $\varepsilon>0$, for all sufficiently large integers
$n$, every such $G$ has minimum degree strictly less than
$\varepsilon n$. Thus the answer to Problem 1032 is no.

The consequence is separate from the declaration in the comparison file.
