# Mathematical subject for Problem 706

Frozen 2026-12-22 00:32 UTC.

Registry PALOMAR-2026-12-09-000020-v1, member `erdos-706/Challenge.lean`.
Targets `Erdos706.erdos_706`.

# wiki/problems/graph_coloring/E0706/_index.md

**Statement.** Let $L(r)$ be such that if $G$ is a graph formed by taking a
finite set of points $P$ in $\mathbb{R}^2$ and some set $A\subset (0,\infty)$ of
size $r$, where the vertex set is $P$ and there is an edge between two points if
and only if their distance is a member of $A$, then $\chi(G)\leq L(r)$.

Estimate $L(r)$. In particular, is it true that $L(r)\leq r^{O(1)}$?

# wiki/problems/graph_coloring/E0706/claims/2026_11_04_galan.md

**Claim.** The answer to the question of
[[problems/graph_coloring/E0706/_index|Problem 706]] is no. For every
$r\ge1$ there are positive integers $a_1<\cdots<a_r$ and a finite set $P$ of
points of the plane such that the graph on $P$ joining two points at one of
the distances $a_1,\ldots,a_r$ has chromatic number greater than
$4.0485^r$, and

$$
4.0485^r<L(r)\le7^r .
$$

The publication is the manuscript *Measurable density bounds hold for all
colourings of the plane*, titled in its version 8 *Measurable density bounds
hold for all colourings of the plane with algebraic forbidden distances*,
whose author line reads "Sergi Galán", in the
public GitHub repository chromatic-number-of-the-plane of the account
decalion89. Its first version there, "Draft, version 3, 10 October 2026"
(the first link), writes $L_2(r)$ for Erdős's largest chromatic number of the
plane with $r$ forbidden distances, says that "The question is Problem #706
on Bloom's list", and gives $4.0485^r<L_2(r)\le7^r$, "so $L_2(r)$ grows
exponentially, contrary to Erdős's expectation". Its "Draft, version 8, 11
October 2026" (the second link) states the bound as its Corollary 7,
"Erdős Problem #706" (`cor:706` in its source), for $L_2(r)$ "defined
through the whole plane
and through finite point sets", "in particular $L_2(r)$ is not bounded by
any polynomial in $r$". The manuscript states this without a condition. It
says that, like all its lower bounds, the corollary rests on Theorem 2.3 of
OpenAI's manuscript *The Euclidean plane is not five-colorable*, a rigidity
theorem for rotation-invariant measures on the characters of the algebraic
plane, "which OpenAI formalized in Lean". For this problem it cites Erdős,
Bloom's list, Croft, Falconer and Guy, Bukh, Naslund and Davies, and none
of the other claims recorded here.

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_706.md

**Statement.** For every natural $C$ and arbitrarily large integers $r$
there are a finite set of points in the Euclidean plane and $r$ distinct
positive reals such that joining exactly the distinct pairs at those
distances gives a graph of chromatic number greater than $r^C$.
