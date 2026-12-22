---
name: ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/theorem_1_5
title: Theorem 1.5 on same-color path covers of complete graphs
desc: |
  In every red-blue edge-coloring of $K_n$ with $n\ge1$, at most
  $\lfloor\sqrt n\rfloor$ monochromatic paths of one color cover the
  vertices. The paths may intersect.
created: 2026-09-18T11:30:00Z
updated: 2026-12-22T03:52:00Z
---

***

**Source.** Hangdi Chen and Yaojun Chen, *On monochromatic path covers
conjecture of Erdős–Gyárfás*, the
[[ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/_index|arXiv preprint]]
2607.21915v1 of 24 July 2026. Theorem 1.5 and the conventions are on
p. 2. The five auxiliary results are on pp. 2–3 and the proof is on
pp. 3–13.

## Statement

For each integer $n\ge1$ and every coloring of the edges of $K_n$
red or blue, there is a color such that at most
$\lfloor\sqrt n\rfloor$ paths of this color together contain all
vertices. Each path is simple. Different paths may share vertices,
and a path of length zero counts in either color.

## Proof sketch

In a smallest counterexample write $c=\lfloor\sqrt n\rfloor$ and
$n=c^2+r$, with $0\le r\le2c$. If two paths of opposite colors share
at least $r+1$ vertices, remove their intersection. At most $c^2-1$
vertices remain, so at most $c-1$ paths of one color cover them by
minimality. Add the original path of that color to cover the deleted
vertices. If none remain, either path spans. Thus any two paths of
opposite colors meet in at most $r$ vertices (Lemma 3.1).

Choose a longest monochromatic path $Q$, preferring one whose endpoints
are joined in its own color. Name this color blue. Write $X=V(Q)$,
$Y=V(K_n)\setminus X$ and $w=|Y|$. Then $w\ge c$, since $Q$ and
singletons cover the graph. Lemma 2.2 gives $|X|>2w$. If $Q$ closes,
all cross edges are red by maximality. Partition $X$ into groups of
size $w+1$ with a possibly smaller last group. Since $|X|\le c(w+1)$
there are at most $c$ groups. Alternate each with vertices of $Y$,
reusing them between paths. A full group covers all of $Y$. Otherwise
Lemma 2.1 supplies a red path meeting $X$ in $w+2$ vertices, so
$c\le w\le r-2$.

Let $Y_0$ consist of the vertices of $Y$ with no blue neighbor on $Q$,
let $Y_1=Y\setminus Y_0$ and put $a_i=|Y_i|$. Pairing the vertices
of $Y_1$ via $Q$ gives a blue cover of size at most

$$
1+a_0+\lceil a_1/2\rceil.
$$

The bound must exceed $c$. Thus $w+a_0\ge2c-1$, so $a_0\ge1$.
If $a_1=0$ the red groups above suffice. For each $y\in Y_1$, the
predecessors of its blue neighbors on $Q$, together with the last
vertex of $Q$, form a red clique. A blue edge among them would let
one reverse a segment of $Q$ and insert $y$ (Lemmas 3.2–3.3).

Lemmas 3.4–3.5 extend a red clique by alternating vertices from $Y$
and $X$, or cover a remaining subset of $X$ with red paths. For
$c\ge4$ these constructions first force the blue bound to be exactly
$c+1$ (Claim 1, pp. 7–8). If no vertex of $Y$ has more than $r/2$
blue neighbors in $X$, red extensions give either a cover or an
intersection of size $r+1$. Otherwise the order of the blue neighbors
along $Q$ matters. A triple of outside vertices linked by two disjoint
intervals of $Q$ takes one blue path. One such triple for odd $a_1$,
or two disjoint triples for even $a_1$, save the required path.
Claims 2–3 constrain the remaining possibilities by finding enough
red edges for a clique extension (pp. 9–12). For $c\le3$, the bounds
on $w$ leave only $(c,w,r)=(2,2,4),(3,3,5),(3,3,6),(3,4,6)$.
Case 2 (pp. 12–13) handles these directly.

## Dependencies

The page numbers below locate the applications in Chen and Chen.

- **Lemma 2.1, p. 4.** The Lemma of Erdős and Gyárfás (1995, pp. 8–9)
  uses the strict threshold $|B|<\lceil |X|/2\rceil$. With colors
  exchanged and $B=Y$, the path in the other color covers $Y$ and
  $w+2$ vertices of $X$. Chen and Chen's unrestricted statement fails
  on $K_1$ with $B=\varnothing$. Here $w\ge1$ and $|X|\ge2w+1$.
  The review derives this case using alternating paths with their
  ends in opposite parts, including equality $|X|=2w+1$.
- **Lemma 2.2, pp. 4 and 12.** In
  [[ramsey_theory/gerencser_1967_ramsey_type_problems/theorem_1|Gerencsér and Gyárfás, Theorem 1]]
  (1967, p. 168, (1)), length counts edges. For $n\ge2$ put
  $k=l=\lfloor2n/3\rfloor$ to obtain a path on at least
  $\lfloor2n/3\rfloor+1$ vertices. The review checked the statement
  and proved the diagonal bound directly. A singleton handles $n=1$.
- **Lemma 2.3, pp. 7 and 13.** In the red bipartite graph on $X,Y$,
  each $y\in Y$ has degree at least $(|X|+|Y|)/2$ in these cases.
  Since $Y$ is nonempty, an edge starts a path. Consecutive vertices
  in any ordering of $Y$ have at least $|Y|$ common neighbors in $X$.
  Extending through unused ones gives a path on $2|Y|$ vertices.
- **Lemma 2.4, pp. 12–13.** In the only application, $c=w=3$,
  $|X|=11$ or $12$, $|Y_0|=2$ and $Y_1=\{z\}$. The proof of the
  cited bipartite cover lemma counts a path of length $2s$ as having
  $2s$ vertices (arXiv v2, p. 4). The review bypasses this count.
  Of at least seven red neighbors of $z$ in $X$, take three disjoint
  pairs. Split $X$ into groups of sizes $4,4,3$ or $4,4,4$, one pair
  per group. Place $z$ between the pair and use the vertices of $Y_0$
  to join the other vertices of the group. Each group of four covers
  all of $Y$.
- **Lemma 2.5, pp. 5, 7 and 9.** The cited inequality bounds the
  minimum over both colors. Its proof constructs the blue cover used
  here. For each pair in $Y_1$, join their blue neighbors by a subpath
  of $Q$, possibly a single vertex. Add $Q$ and singletons for $Y_0$
  and any unpaired vertex.

The last three inputs are Lemmas 2.2, 2.4 and 3.3 of
[[ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/_index|Pokrovskiy, Versteegen and Williams]]
(arXiv:2409.03623v2, pp. 2–3, 3–4 and 6). Chen and Chen cite the
journal article as [10]. The review did not compare the two editions.

**Read status.** Proof verified for Theorem 1.5. The
[[../wiki/problems/ramsey_theory/E0518/claims/evidence/verify/whole_claim/report|independent report]]
and
[[../wiki/problems/ramsey_theory/E0518/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC cover the full written argument and the above
uses of the five auxiliary facts. They give no verdict on the complete
proofs of the cited papers.

**Bears on.** [[../wiki/problems/ramsey_theory/E0518/_index|Problem 518]]
is answered for every $n\ge1$. The earlier
[[ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/theorem_1_3|large-order theorem]]
for $n>20^{40}$ plays no role in this deduction.
