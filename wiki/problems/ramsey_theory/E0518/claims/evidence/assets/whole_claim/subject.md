# Written Subject for Problem 518

Frozen 2026-12-22T03:38:26Z. The line numbers refer to that reading.

## Problem and Formulation

`wiki/problems/ramsey_theory/E0518/_index.md`, lines 26–28

**Statement.** Is it true that, in any two-colouring of the edges of $K_n$,
there exist $\sqrt{n}$ monochromatic paths, all of the same colour, which cover
all vertices?

The Formulation (lines 30–43) permits shared vertices and paths consisting
of one vertex. The path count is at most $\lfloor\sqrt n\rfloor$.
There is no separate modified Statement on this page. The original question
is Problem 2 on p. 10 of Erdős and Gyárfás (1995),
with Corollary 2 on that page. The subject is the bound in the Statement.

## Claim

`wiki/problems/ramsey_theory/E0518/claims/2026_07_24_chen_chen.md`,
lines 32–39 and 42–50, mathematical excerpts

**Claim.** For every positive integer $n$, the vertex set of every red--blue
edge-colored complete graph on $n$ vertices can be covered by at most
$\sqrt n$ monochromatic paths, all of the same color; this is
[[../library/ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/theorem_1_5|Theorem 1.5]]
of Chen and Chen (p. 2 of arXiv:2607.21915v1), the statement of
[[problems/ramsey_theory/E0518/_index|Problem 518]] with no restriction on
$n$. The preprint argues by a minimal counterexample (Section 3, pp. 3--13),
an argument that runs over every $n$ and does not use the large-$n$ theorem;

Section 2 (pp. 2--3) states without proof the three lemmas
it takes from
[[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/_index|Pokrovskiy, Versteegen and Williams]]
(the preprint's Lemmas 2.3--2.5, which are Lemmas 2.2, 2.4 and 3.3 of that
paper: two lemmas on paths in bipartite graphs, and a bound on the size of a
blue path cover of $K_n$ built on a given blue path), the cut-coloring lemma
of Erdős and Gyárfás (Lemma 2.1) and the monochromatic path on
$\lfloor2n/3\rfloor+1$ vertices of Gerencsér and Gyárfás (Lemma 2.2);
Section 3 applies the three borrowed lemmas six times.

## Source Statements

The Chen and Chen source card in
`library/ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/`
supplied `_index.md` lines 62–72 and `theorem_1_5.md` lines 17–23,
43–49 and 53–59. The first passage from the result page ended with the
conventions. Theorem 1.5 gives the bound above. The color may depend
on the coloring. Each path has distinct vertices, separate paths may
intersect, and a single vertex can count for either color. The proof
combines the five inputs of §2 with Lemmas 3.1–3.5 about a smallest
counterexample. Theorem 1.4 supplies no premise.

## Written Proof

Hangdi Chen and Yaojun Chen, *On monochromatic path covers conjecture of
Erdős–Gyárfás*, [arXiv:2607.21915v1](https://arxiv.org/abs/2607.21915v1),
24 July 2026.
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
The [original print](https://arxiv.org/pdf/2607.21915v1) governs.
Theorem 1.5 and the conventions are on p. 2. Section 2 is on pp. 2–3
and §3 on pp. 3–13. The frozen text included the
[original TeX](https://arxiv.org/src/2607.21915v1),
`On_monochromatic_path_covers_conjecture_of_Erdos-Gyarfa.tex`,
lines 27–35, 93–98, 113–118, 144–777, 813–816, 824–827 and 853–857.
Only comment lines were omitted within these passages. The final three
passages correspond to [3], [5] and [10] in the print.

In a smallest counterexample let $c=\lfloor\sqrt n\rfloor$, $r=n-c^2$
and take a longest monochromatic path. By Lemma 3.1 no opposite-color
path can meet it in more than $r$ vertices. Lemmas 3.2–3.5 (pp. 4–7)
bound the number of vertices outside the path and give cliques and
alternating paths in the other color.
Case 1 ($c\ge4$, pp. 7–12) comprises Claims 1–3, the two degree
ranges and the analysis of triples. Case 2 ($c\le3$, pp. 12–13)
excludes the remaining orders.

## External Premises

These are the sources supplied for the five statements of §2.
No native L-claim premises or external computational inputs are identified.

### Lemma 2.1

P. Erdős and A. Gyárfás, *Vertex covering with monochromatic paths*,
Math. Pannon. 6 (1995), no. 1, 7–10. The
[journal](https://mathematica-pannonica.ttk.pte.hu/) scan has the
cut coloring definition, Lemma and start of its proof on p. 8
and continuation and Corollary 1 on p. 9.
Printed pp. 8–10 are PDF pp. 2–4. The source card is
`library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/_index.md`.

In the first branch of the Lemma on p. 8, exchange colors and let $A$
be the vertices of a longest monochromatic path, now blue. No longest
monochromatic path closes in its own color. For a disjoint set $B$ of
size $u<\lceil |A|/2\rceil$, the conclusion calls for a red path through
$B$ and $u+2$ vertices of $A$. The application has $u\ge1$. On p. 10,
Corollary 2 uses singletons for uncovered vertices. Problem 2 asks for
the improvement from $2\sqrt n$ paths to $\sqrt n$.

### Lemma 2.2

L. Gerencsér and A. Gyárfás, *On Ramsey-type problems*,
Ann. Univ. Sci. Budapest. Eötvös Sect. Math. 10 (1967), 167–170.
The [volume scan](http://annalesm.elte.hu/annales10-1967/Annales_1967_T-X.pdf)
gives graph and path conventions on p. 167,
the definition of $g$ on p. 167 and
Theorem 1, equation (1), on p. 168.
These are PDF pp. 1–2 of the article extract. The source card is
`library/ramsey_theory/gerencser_1967_ramsey_type_problems/_index.md`.

The accompanying `theorem_1.md`, lines 17–33, describes the least
order forcing a path of $k$ edges in a graph or one of $l$ edges
in its complement. For $k\ge l\ge1$ it is
$g(k,l)=k+\lfloor(l+1)/2\rfloor$. For $n\ge2$ take
$k=l=\lfloor2n/3\rfloor$ to obtain a path of at least
$\lfloor2n/3\rfloor+1$ vertices in one color. The 1967 proof was
outside the extracts.

### Lemmas 2.3–2.5

A. Pokrovskiy, L. Versteegen and E. Williams, *A proof of a conjecture
of Erdős and Gyárfás on monochromatic path covers*,
[arXiv:2409.03623v2](https://arxiv.org/abs/2409.03623v2), 7 October 2025.
[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).
Reference [10] in Chen and Chen names the
[journal article](https://doi.org/10.1016/j.jctb.2025.10.007).
The review used arXiv v2. The source card is
`library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/_index.md`.

Conventions on p. 2, Lemma 2.2 on pp. 2–3, Lemma 2.4 on pp. 3–4, notation
on p. 4, and Lemma 3.3 on p. 6. The passages include the three proofs.
The supplied text came from
[the authors' TeX](https://arxiv.org/src/2409.03623v2),
`exact.tex`, lines 54, 56, 113–115, 127–136, 151–173, 177 and 255–270.

- Lemma 2.2 gives a path on $2|Y|$ vertices in a bipartite graph
  with parts $X,Y$ if $Y\ne\varnothing$ as in both applications and
  each $y\in Y$ has degree at least $(|X|+|Y|)/2$.
- Lemma 2.4 uses the sets $X_0,Y_0$ of vertices adjacent to the
  entire opposite part and their complements $X_1,Y_1$ within
  each part. Assume $|X|>|Y|$, $Y_0\ne\varnothing$ and either
  $X_1=Y_1=\varnothing$ or $|X_0|/|Y_1|>2|X_1|/|Y_0|$. The claimed
  cover uses at most $\lceil |X|/(|Y|+1)\rceil$ paths.
- In Lemma 3.3 take a blue path $P$ and let $Y$ consist of the
  vertices outside $P$. Let $Y_0$ be those with no blue neighbor on
  $P$. The proof constructs a blue cover of size at most
  $1+|Y_0|+\lceil |Y\setminus Y_0|/2\rceil$. This bounds the minimum
  over both choices of color in the displayed statement.
