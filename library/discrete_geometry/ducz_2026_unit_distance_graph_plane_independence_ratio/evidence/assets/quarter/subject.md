# Problem 1070, the quarter question

Frozen 2026-12-22 03:43:54 UTC. The written subject consists of Theorem 1 and
Lemma 1 of Dúcz and Varga, the application to the particular question
including its stated large-order and limsup consequences, and the finite
certificate calculation in quarter.py. The question on the general
estimate, the separate optimal-face calculation, the other corollaries and
any formal proof are outside the subject. No native L-claim premise is cited.

## wiki/problems/discrete_geometry/E1070/_index.md

**Statement.** Let $f(n)$ be maximal such that, given any $n$ points in
$\mathbb{R}^2$, there exist $f(n)$ points such that no two are distance $1$
apart. Estimate $f(n)$. In particular, is it true that $f(n)\geq n/4$?

**Formulation.** The second question is the part `quarter`. The first asks for an estimate of $f(n)$ with no target rather than a
definite question, so it is open-ended.

## wiki/problems/discrete_geometry/E1070/claims/2026_06_26_ducz_varga.md

**Claim excerpt.** Their Theorem 1 states that there is
a finite unit-distance graph $G$ in the plane, a finite set of points with an
edge between every two at Euclidean distance one, with $\alpha(G)/|V(G)|<1/4$.
Taking its $n=|V(G)|$ vertices as the point set, any $n/4$ or more of them
contain two at distance one, so $f(n)<n/4$ for that $n$ and the particular
question, whether $f(n)\ge n/4$ for every $n$, has answer no; disjoint copies of
$G$ placed far apart extend this to every large $n$, as the Covers paragraph
states. The authors work in the geometric fractional chromatic number framework
of Matolcsi, Ruzsa, Varga and Zsámboki [MRVZ23]: adding two points to that
paper's 27-vertex graph gives a 29-vertex unit-distance graph whose geometric
fractional chromatic number exceeds $4$ (their Lemma 1,
$\chi_{gf}(G_{29})>4.0007$, certified by a rational dual solution of a linear
program with $16\,860$ variables and $498\,168$ constraints; the paper says that
the certificate is not claimed to be optimal and that the exact value of
$\chi_{gf}(G_{29})$ is not determined), and the two blow-up theorems of [MRVZ23]
give finite unit-distance graphs with independence ratio arbitrarily close to
$1/\chi_{gf}(G_{29})$, among them the graph of Theorem 1, which is shown to
exist and not written down, its size being astronomical.

**Covers.** A negative answer to the particular question. If the claim
holds, then $f(n)<n/4$ for all large $n$: disjoint copies of the graph $G$ of
Theorem 1, placed far apart, give $f(n)\le rn+O(1)$ with
$r=\alpha(G)/|V(G)|<1/4$, and since the blow-ups of [MRVZ23] applied to
$G_{29}$ give finite unit-distance graphs with independence ratio arbitrarily
close to $1/\chi_{gf}(G_{29})$,
$\limsup_{n\to\infty}f(n)/n\le1/\chi_{gf}(G_{29})<1/4.0007$. The estimate
of $f(n)$ asked for first is not covered.

## library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/theorem_1.md

## Statement

Setting (p. 4). A unit-distance graph is a finite point set in the plane with
edges joining the pairs at Euclidean distance $1$; $\alpha(G)$ is the
independence number, and $\alpha(G)/\lvert V(G)\rvert$ the independence ratio.

**Theorem 1** (p. 1). There exists a unit-distance graph $G$ in the plane
such that

$$
\frac{\alpha(G)}{|V(G)|}<\frac{1}{4}.
$$

The restatement on p. 6 says explicitly that $G$ is finite. The paper proves
existence only; it says (p. 1) that the construction can in principle be made
explicit, but the resulting graph is astronomically large.

## Proof pointer

Add two points $p,q$ to the 27-vertex configuration $G_{27}$ of Matolcsi,
Ruzsa, Varga and Zsámboki (arXiv:2311.10069) to form the 29-vertex graph
$G_{29}$ (p. 5). [[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|Lemma 1]] (p. 6) gives
$\chi_{gf}(G_{29})>4.0007$. The paper then follows the arguments of the
proofs of Theorems 1 and 2 of that earlier paper to obtain finite
"blow-ups" of $G_{29}$, unit-distance graphs with independence ratio arbitrarily
close to $1/\chi_{gf}(G_{29})$, hence below $1/4$ (p. 6). Those blow-up steps
are cited, not rewritten, in this paper.

## Dependencies

[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|Lemma 1]], and the proofs of Theorems 1 and 2 of Matolcsi,
Ruzsa, Varga and Zsámboki, *The fractional chromatic number of the plane is at
least 4*, arXiv:2311.10069 (2023).

## Bears on

- [[../wiki/problems/discrete_geometry/E1070/_index|Problem 1070]]: if $G$
  has $N$ vertices, its vertex set is an $N$-point planar set in which every
  set with no two points at distance $1$ has fewer than $N/4$ points, so
  $f(N)<N/4$. This answers the particular question whether $f(n)\ge n/4$ for
  all $n$ in the negative, as the paper states (p. 1).

## library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1.md

## Statement

Setting (p. 4). A fractional coloring of a graph $G$ is a nonnegative weight
$\gamma$ on its independent sets giving every vertex total weight at least
$1$; write $\overline\gamma(S)$ for the total weight of the independent sets
containing $S\subseteq V(G)$. The coloring is geometric when
$\overline\gamma(S)=\overline\gamma(S')$ for all $S,S'\subseteq V(G)$ that are
isometric as subsets of the plane, and $\chi_{gf}(G)$ is the least total weight
of a geometric fractional coloring. Always $\chi_f(G)\le\chi_{gf}(G)$.

Setting (p. 5). With $\omega_1=1/2+i\sqrt3/2$ and
$\omega_3=5/6+i\sqrt{11}/6$, the configuration $G_{27}$ lies in the Moser
lattice $\{a+b\omega_1+c\omega_3+d\omega_1\omega_3:a,b,c,d\in\mathbb Z\}$, and
$G_{29}$ is the unit-distance graph on $V(G_{27})\cup\{p,q\}$, where

$$
p=3+\tfrac{17}{8}\omega_1-\tfrac78\omega_3+2\omega_1\omega_3
+\sqrt5\left(-\tfrac14+\tfrac18\omega_1-\tfrac18\omega_3+\tfrac14\omega_1\omega_3\right),
$$

$$
q=\tfrac{11}{4}+\tfrac{13}{8}\omega_1-\tfrac18\omega_3+2\omega_1\omega_3
+\tfrac{\eta}{8}\left(-\omega_1+\omega_3+\omega_1\omega_3\right),
\qquad
\eta=i\sqrt{\tfrac{415+79\sqrt{33}}{8}}.
$$

Both $p$ and $q$ have degree $1$, each adjacent only to the vertex $v_3$ (p. 6).

**Lemma 1** (p. 6). $\chi_{gf}(G_{29})>4.0007$.

## Proof pointer

A computer certificate: a rational feasible solution of the dual of the
linear program defining $\chi_{gf}(G_{29})$, given in the authors'
supplementary material and verified as in the earlier paper of Matolcsi,
Ruzsa, Varga and Zsámboki (p. 6). The paper does not claim the certificate is
optimal and does not determine $\chi_{gf}(G_{29})$; that dual program has
16860 variables and 498168 constraints, and its exact solution was beyond the
authors' computational resources (p. 6).

## Written sources

The sources below identify the readings by edition and passage. This
record retains the native excerpts above and the numerical inputs. It
gives source locators and mathematical restatements for the paper
passages supplied for review.

### Dúcz and Varga

Ákos Dúcz and Dániel Varga, *A unit-distance graph in the plane with
independence ratio below 1/4*, [arXiv:2606.28157v1](https://arxiv.org/abs/2606.28157v1),
26 June 2026. The reading included p. 1 through Theorem 1 and its
existence qualification, the definitions of §3, the proof in §4 through
the restatement on p. 6, and references [1], [6], [7], [9] and [17].
The figures were omitted.

The definitions, coordinates and inequalities are given above. In §4
the authors identify congruences between $\{p,v_{11}\}$, $\{v_6,v_{13}\}$,
$\{v_{21},v_{26}\}$ and $\{v_8,v_{18}\}$, and between $\{q,v_{24}\}$
and $\{v_6,v_3\}$. The argument uses a feasible dual vector and the
constructions in [17] to reach ratios arbitrarily close to the reciprocal
of the geometric fractional chromatic number of the augmented graph.
The numerical inputs to the check are specified below.

### Matolcsi, Ruzsa, Varga and Zsámboki [17]

Máté Matolcsi, Imre Z. Ruzsa, Dániel Varga and Pál Zsámboki,
*The fractional chromatic number of the plane is at least 4*,
[arXiv:2311.10069v4](https://arxiv.org/abs/2311.10069v4).
The reading used [main.tex](https://arxiv.org/src/2311.10069v4),
lines 82–87, 162–164, 183–218, 226–229, 233–318, 326–346, 363–477,
497–527 and 560–562. It included equation (1), the definitions and
aggregate identities of §2, both proofs in §3 (pp. 5–7), Definitions
1 and 2 (§4, p. 8) and the row convention for the linear program.

Over finite nonempty planar unit-distance graphs, the two theorems
identify $\sup\chi_{gf}$ with $\sup\chi_f$ and $\sup\chi_f$ with the
reciprocal of $\inf_G\alpha(G)/|G|$. The first proof averages restrictions
over a finite set of isometries with small relative boundary. The second
counts translations of an independent set in an integer cube in a basis
of the rational span. In the paper's regular convention each vertex has
coverage one. Each comparison row subtracts the indicator of containing
the right support from that of containing the left. Equation (1) gives
$\chi_f(\mathbb R^2)\le1/\delta_{\rm Croft}<4.36$.

Here are the integer coordinates of the 27 points in Definition 2,
in their original column order. The four rows are the coefficients
on $1,\omega_1,\omega_3,\omega_1\omega_3$. These numerical entries
were transcribed from the table for the independent calculation.

$$
\begin{pmatrix}
1&0&2&2&1&2&1&1&1&0&3&3&1&2&2&1&0&0&0&3&2&3&1&2&1&2&3\\
4&4&3&3&3&3&4&2&3&4&3&2&3&3&2&3&2&3&2&0&1&1&1&1&2&2&1\\
2&3&0&1&2&2&2&3&3&3&0&1&1&1&2&2&3&3&4&1&1&1&2&2&2&2&0\\
0&0&1&1&1&1&1&1&1&1&2&2&2&2&2&2&2&2&2&3&3&3&3&3&3&3&4
\end{pmatrix}
$$

## External statements

Alejandra Garrido, *An introduction to amenable groups*,
[Michaelmas Term 2013 lecture notes](https://www.math.uni-duesseldorf.de/~garrido/amenable.pdf),
read 2026-12-22. Corollary 2.4 on p. 7 states that virtually solvable
groups are amenable. Definition 3.1 on p. 8 and Theorem 3.6 on p. 9 give
the following equivalence for discrete $G$. Amenability is equivalent
to the property that for every finite $A\subseteq G$ and every
$\varepsilon>0$ there is a finite nonempty $F\subseteq G$ satisfying
$|aF\triangle F|/|F|\le\varepsilon$ for each $a\in A$. In the countable
discrete setting Definition 3.3 and Lemma 3.4 on pp. 8–9 give the
sequence version with $|gF_n\triangle F_n|/|F_n|\to0$ for each $g\in G$.

Ákos Dúcz, *A note on geometric colorings of the Moser lattice*,
[arXiv:2606.12325v1](https://arxiv.org/abs/2606.12325v1), 10 June 2026.
Lemma 2.1, p. 2, characterizes geometric integral colorings by the
condition that equality of two colors depends only on the distance of
the points. Theorem 3.1, p. 3, gives a geometric four-coloring of the
Moser lattice. Its color at $(a,b,c,d)$ in the Moser basis is
$1+((a+b+d)\bmod 2)+2((a+c+d)\bmod 2)$.

G. Ambrus, A. Csiszárik, M. Matolcsi, D. Varga and P. Zsámboki,
*The density of planar sets avoiding unit distances*,
[arXiv:2207.14179v3](https://arxiv.org/abs/2207.14179v3),
Definition 1 and Lemma 2, p. 7. For a finite graph, the minimum
total of nonnegative independent-set weights covering every vertex
to extent at least one is unchanged by requiring coverage exactly one.

## Offline numerical inputs

Beatrix Benkő's formalization in Dániel Varga's
[pinned distribution](https://github.com/danielvarga/udg-independence-ratio/tree/9a8ae2a9d5faad3e7474353a88585554f7ca1f9d/formalization/UnitDistanceGraphs)
contains the numerical data of Ákos Dúcz and Dániel Varga and the
configuration of Matolcsi, Ruzsa, Varga and Zsámboki.
The following unmodified files have .txt added to their names. Read
their data declarations as text only. Their accompanying license is
data/LICENSE. The formal proof and other source declarations are
outside the subject. Nothing in data/ is to be executed or imported.

- data/G29Vertices.lean.txt, the ordered vector vtx. Positions
  $0,1,2,\ldots,28$ are $p,q,v_1,\ldots,v_{27}$. Its baseVert entries
  use the convention $r+s\sqrt{33}+i(u\sqrt3+v\sqrt{11})$ for arguments
  $(r,s,u,v)$, from G29.lean, baseVert, in the same edition. The two
  new vertices for the calculation are specified by the formulas of §4.
- data/CertificateData.lean.txt, declarations congLStr, congRStr,
  amatStr, bmatStr, yStr, certNum and certDen. The first two lists give
  subset masks, bit $j$ denoting position $j$. The two positional lists
  align the left and right vertices in successive 12-entry blocks,
  padding by repetitions. yStr gives the signed numerators in row order,
  with common denominator certDen. The objective is certNum/certDen.

## Executable subject

quarter.py is local calculation code supplied for examination. It uses
only the two text inputs above. For an independent subset $I$ it computes
the integer
$$
D-N[0\in I]+\sum_j y_j\bigl([L_j\subseteq I]-[R_j\subseteq I]\bigr),
$$
where $N,D$ are certNum and certDen and $y_j$ is a signed integer
from yStr. The command uses only Python 3.11 or later and its standard
library. The last two invocations are separate negative controls,
changing a mask or increasing the objective in memory. They are intended
to exit nonzero. All inputs resolve relative to the program.

~~~sh
nice -n 19 python3 -I quarter.py
nice -n 19 python3 -I -O quarter.py --fail-mask
nice -n 19 python3 -I -O quarter.py --fail-objective
~~~

The file docs/verification.md is the full verification contract.
