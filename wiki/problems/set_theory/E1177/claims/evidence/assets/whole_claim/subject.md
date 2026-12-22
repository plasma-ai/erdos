# Mathematical subject for Problem 1177

Frozen 2026-12-22 03:25:30 UTC.

## Problem

`wiki/problems/set_theory/E1177/_index.md`

Lines 26–37, 43–45.

**Statement.** Let $G$ be a finite $3$-uniform hypergraph, and let $F_G(\kappa)$
denote the collection of $3$-uniform hypergraphs with chromatic number $\kappa$
not containing $G$.

If $F_G(\aleph_1)$ is not empty then there exists $X\in F_G(\aleph_1)$ of
cardinality at most $2^{2^{\aleph_0}}$.

If both $F_G(\aleph_1)$ and $F_H(\aleph_1)$ are non-empty then
$F_G(\aleph_1)\cap F_H(\aleph_1)$ is non-empty.

If $\kappa,\lambda$ are uncountable cardinals and $F_G(\kappa)$ is non-empty
then $F_G(\lambda)$ is non-empty.

**Source.** [erdosproblems.com/1177](https://www.erdosproblems.com/1177),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1177,
https://www.erdosproblems.com/1177.

## Claim

`wiki/problems/set_theory/E1177/claims/2026_06_23_li.md`

Lines 35–56 through “jointly.” and 80–83.

**Claim.** For a finite $3$-uniform hypergraph $G$ let $F_G(\kappa)$ be the
class of $3$-uniform hypergraphs of chromatic number $\kappa$ not containing
$G$. The claim answers the three assertions of
[[problems/set_theory/E1177/_index|Problem 1177]] in turn: the first holds (a
nonempty $F_G(\aleph_1)$ has a member of size at most $2^{2^{\aleph_0}}$), the
second fails (there are $G$ and $H$ with $F_G(\aleph_1)$ and $F_H(\aleph_1)$
nonempty but disjoint), and the third holds (if $F_G(\kappa)$ is nonempty for
one uncountable $\kappa$ then $F_G(\lambda)$ is nonempty for every uncountable
$\lambda$). Both positive answers come from a dichotomy: a finite triple system
$G$ lies in every triple system of uncountable chromatic number exactly when it
belongs to an explicitly generated class (the private-vertex expansions of
finite bipartite graphs, closed under finite disjoint unions and one-point
amalgamations), and otherwise $F_G(\kappa)$ is nonempty for every uncountable
$\kappa$ (the manuscript's spectrum dichotomy, Corollary 7.1, which states no
size bound). At $\aleph_1$ a case analysis (Corollary 7.2) gives a witness of
size at most $2^{2^{\aleph_0}}$: either the manuscript's linear triple system
$L_{\aleph_1}$ of chromatic number exactly $\aleph_1$, or a lift of size at most
$2^{\aleph_0}$. The bound $2^{2^\mu}$ at $\kappa=\mu^+$ is proved for the linear
calibration $L_\kappa$ (Theorem 1.2), not for every witness. The counterexample
to the second assertion is the pair of two triples sharing a pair and the loose
$7$-cycle, which the manuscript shows to be separately avoidable but not
jointly.

**Depends on.**
[[problems/set_theory/E0593/claims/2026_06_23_li|Li's classification of the obligatory finite triple systems]],
the same manuscript's answer to Problem 593, whose dichotomy supplies the two
positive answers here.

## Li’s result statements and proof pointers

`library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1.md`

Lines 18–50.

**Setting** (pp. 1, 3--4). Hypergraphs are simple set systems, graphs are
simple, and embeddings are injective and non-induced. The chromatic number
$\chi(H)$ is the weak chromatic number: the least number of colours in a
vertex colouring with no monochromatic edge. A finite triple system is
*obligatory* when it occurs in every triple system of uncountable chromatic
number.

- For a finite graph $J$, the private-vertex expansion $J^+$ keeps the
  vertices of $J$ and replaces each edge $xy$ by the triple
  $\{x,y,p_{xy}\}$, with a new vertex $p_{xy}$ for each edge, used by no
  other triple.
- A one-point amalgamation of finite hypergraphs $F_0,F_1$ takes disjoint
  copies and identifies one chosen vertex of $F_0$ with one chosen vertex
  of $F_1$.
- $\mathfrak B$ is the smallest class of finite triple systems that
  contains $J^+$ for every finite bipartite graph $J$, contains every finite
  edgeless system, and is closed under finite disjoint unions and one-point
  amalgamations.
- A hypergraph is *linear* when two distinct edges share at most one
  vertex. Its Levi graph $I(H)$ is the bipartite incidence graph between
  point-nodes $V(H)$ and hyperedge-nodes $E(H)$. A Berge cycle of length $m$
  is a cycle of length $2m$ in $I(H)$, that is, distinct points
  $v_0,\ldots,v_{m-1}$ and distinct edges $e_0,\ldots,e_{m-1}$ with
  $v_i,v_{i+1}\in e_i$, indices modulo $m$.

**Theorem 1.1** (p. 1; restated and proved as Theorem 5.7, p. 13). For
every finite triple system $F$ the following are equivalent:

- (i) $F$ occurs in every triple system of uncountable chromatic number;
- (ii) $F\in\mathfrak B$;
- (iii) once its isolated vertices are removed, $F$ is linear, every
  hyperedge-node of its Levi graph is incident with a bridge, and every
  Berge cycle of $F$ has even length.

`library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2.md`

Lines 16–26, 31–50.

Chromatic number is the weak chromatic number (no monochromatic edge), and
a triple system is linear when two distinct edges share at most one vertex
(pp. 3--4). The argument is in ZFC.

**Theorem 1.2** (p. 2, restated). There is a linear triple system of
weak chromatic number exactly $\kappa$ for each uncountable cardinal
$\kappa$. When $\kappa=\mu^+$ one can achieve this on at most
$2^{2^\mu}$ vertices.

In the body the successor case is Theorem 6.14 (p. 19), for $\kappa=\mu^+$
with $\mu$ infinite, and the general case is Corollary 6.16 (p. 19).

## Proof pointer

Section 6 (pp. 14--20). Put $\rho=2^\mu$, $R=\rho^+$ and $\Lambda=2^\rho$.
The input is the Erdős--Galvin--Hajnal property $P$ for the generalized
Specker graph $GS_2(\rho)$ (Theorem 6.3, p. 15): one edge labelling by
$\rho$ labels such that every colouring with fewer than
$\delta(\rho)=\min\{\delta:\rho^\delta>\rho\}$ colours has one colour class
containing an edge of every label; here $\kappa\le\delta(\rho)$, and
monotonicity (Lemma 6.2, p. 15) gives the property for fewer than $\kappa$
colours. A transfinite recursion over $R$ levels of size $\Lambda$
(Lemma 6.9, p. 17) installs many
disjoint labelled copies of this graph for every admissible reservoir of
earlier vertices and adds triples joining each labelled edge to an apex in
the reservoir set of its label. Lemma 6.10 (p. 17) proves linearity,
Lemma 6.11 (p. 18) gives a colouring with $\kappa$ colours, and
Lemmas 6.12 and 6.13 (pp. 18--19) show that a colouring with fewer than
$\kappa$ colours leaves a monochromatic triple. The vertex count is
$R\cdot\Lambda=2^{2^\mu}$. For a limit $\kappa$, Corollary 6.16 takes the
disjoint union of the systems $L_{\kappa_i}$ over uncountable successor
cardinals $\kappa_i$ cofinal in $\kappa$ (Lemma 6.7, p. 16).

`library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3.md`

Lines 17–34, 39–52.

**Setting** (pp. 2--3). A system is *exact-$\lambda$-chromatic* when its weak
chromatic number is $\lambda$; containment is injective and non-induced, and
$\mathfrak B$ is the class of
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]].
For a finite triple system $F$ the class-valued exact spectrum is

$$
\operatorname{Spec}(F)=\{\lambda\in\mathrm{Card}:\lambda>\aleph_0\text{ and there is an exact-}\lambda\text{-chromatic }F\text{-free triple system}\}.
$$

**Corollary 1.3** (p. 2; restated and proved as Corollary 7.1, p. 20). For
every finite triple system $F$, $\operatorname{Spec}(F)=\varnothing$ when
$F\in\mathfrak B$, and $\operatorname{Spec}(F)=\{\lambda\in\mathrm{Card}:\lambda>\aleph_0\}$
when $F\notin\mathfrak B$.

So a finite triple system is either contained in every uncountably
chromatic triple system or avoided by triple systems of every uncountable
chromatic number.

## Proof pointer

Proof of Corollary 7.1 (p. 20). Isolated vertices are removed by Lemma 2.1.
If $F\in\mathfrak B$, $F$ is obligatory by Theorem 1.1. If
$F\notin\mathfrak B$, fix an uncountable $\lambda$ and follow the three cases
of Corollary 5.8: a nonlinear $F$ is omitted by the exact-$\lambda$ linear
system of
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]];
an $F$ with no bridge selector is omitted by the lift
$\operatorname{Lift}(K_\lambda,\lambda)$; an $F$ with an odd Berge cycle of
length $m$ is omitted by $\operatorname{Lift}(A,\lambda)$ for an
exact-$\lambda$ graph $A$ with no odd cycle of length at most $m$. The lifts
have chromatic number exactly $\lambda$ by Theorem 3.2 (p. 5), and omission
is the bridge-trace theorem (Theorem 4.6, p. 8, with Remark 4.7, p. 9).

`library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4.md`

Lines 17–39, 44–61.

**Setting** (p. 3). For a finite triple system $G$ and a cardinal $\kappa$,
$F_G(\kappa)$ is the class of triple systems $H$ with $\chi(H)=\kappa$ (weak
chromatic number) and $G\not\hookrightarrow H$, containment injective and
non-induced.

**Corollary 1.4** (p. 2; restated and proved as Corollary 7.2,
pp. 20--21). The three assertions in the current formulation of
Problem 1177 have truth values yes, no and yes. Explicitly, for finite
triple systems:

- (1) if $F_G(\aleph_1)\neq\varnothing$, then it contains a system of
  cardinality at most $2^{2^{\aleph_0}}$;
- (2) there are finite $G,H$ with $F_G(\aleph_1)$ and $F_H(\aleph_1)$ both
  nonempty and $F_G(\aleph_1)\cap F_H(\aleph_1)=\varnothing$;
- (3) if $F_G(\kappa)\neq\varnothing$ for one uncountable $\kappa$, then
  $F_G(\lambda)\neq\varnothing$ for every uncountable $\lambda$.

For (2) one may take $G$ to be two triples sharing a pair and $H$ the loose
7-cycle $C_7^{(3)}$, the private-vertex expansion of the graph cycle $C_7$.

The paper notes (p. 2) that the 1999 booklet phrased the first two
assertions for uncountably chromatic systems, and that the exact version
proved here implies those versions.

## Proof pointer

Proof of Corollary 7.2 (pp. 20--21). (1): a nonempty $F_G(\aleph_1)$ makes
$G$ non-obligatory, so $G\notin\mathfrak B$ by
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]].
If $G$ is nonlinear, the system $L_{\aleph_1}$ of
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]]
has at most $2^{2^{\aleph_0}}$ vertices; in the two linear cases the
witness is a lift over a graph on $\aleph_1$ vertices, with at most
$2^{\aleph_0}$ vertices. (2): with $T_0$ two triples sharing a pair, a
triple system is $T_0$-free iff it is linear, so $L_{\aleph_1}$ lies in
$F_{T_0}(\aleph_1)$; $C_7^{(3)}$ is omitted by $\operatorname{Lift}(A,\aleph_1)$
for an exact-$\aleph_1$ graph $A$ with no $C_7$; and Hajnal and Komjáth's
theorem that $C_n^{(3)}$ is linearly obligatory for $n\notin\{2,3,5\}$
(quoted by the paper, not proved there) puts $C_7^{(3)}$ in every
uncountably chromatic linear triple system, so the two classes are
disjoint. (3) is
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|Corollary 1.3]].

## Scope of the written argument

The subject is Li’s answer to all three assertions of Problem 1177, including
the stated bounds, witnesses, spectrum and consequences. The argument uses
the following external premises.

- Petkov’s intrinsic criterion and isolated reduction for Problem 593 stand
  for Li’s proof of Theorem 5.7 (i) if and only if (iii). The equivalence
  with (ii) is part of the written argument. The argument uses Li’s
  Proposition 5.4 and Corollary 5.8.
- Li’s Theorem 2.3 uses Erdős and Hajnal, Theorem 7.4, also stated by
  Erdős, Galvin and Hajnal as Theorem C.
- Li’s Theorem 6.3 uses Erdős, Galvin and Hajnal, Definitions 6.2 and 8.2
  and Corollary 9.7.
- Li’s Corollary 7.2 (2) uses Hajnal and Komjáth’s cycle theorem as stated
  in Reiher’s survey, §3.7.

The foundational setting is ZFC, with ordinary graph facts and cardinal
arithmetic, including the theorems of Cantor and König. No native L-claim or
computational result is a premise. The formal statements below specify the
scope of one external premise.

## Problem 593 premise

`wiki/problems/set_theory/E0593/claims/2026_07_15_petkov.md`

Lines 41–44.

**Claim.** A finite $3$-uniform hypergraph occurs in every $3$-uniform
hypergraph of chromatic number $>\aleph_0$ exactly when, after its isolated
vertices are deleted, it is linear, every edge-node of its Levi graph meets a
bridge, and every Berge cycle has even length.

`library/set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic.md`

Lines 13–39.

**Source.**
[[set_theory/petkov_2026_classification_obligatory_triple_systems/_index|Petkov's registered version]],
`Solution.lean`. The two theorems in `Erdos593.TripleSystem` are
`isolatedReduction_inc` in `Erdos593/TripleSystem/Isolated.lean` and
`isObligatory_iff_isolatedReduction_intrinsic` in
`Erdos593/TripleSystem/ObligatoryClassification.lean`.

**Statement.** Let $F$ have finite point and edge types in one universe,
each edge a distinct three-element set. For every host $H$ of this kind
with the finiteness restrictions dropped, point equality decidable and both
types in that universe, consider proper point colorings, those constant on
no edge. Petkov proves that $F$ embeds in every such $H$ whose least color
cardinal exceeds $\aleph_0$ if and only if the following hold after deletion
of isolated points in $F$.

- Any two distinct edges share at most one point.
- Every edge has a bridge to a point in the incidence graph.
- Every simple cycle of that graph has length divisible by four.

An embedding injects points and takes each edge onto a host edge.
Additional host edges on the image are allowed. A simple incidence
cycle of length $2m$ corresponds to a Berge cycle of length $m$.

**Incidence lemma.** For any triple system, even with infinite point and
edge types in different universes, the reduction keeps all edge indices
and precisely the points that belong to an edge. A retained point is
incident with an edge exactly when the original point was.

Samuil Petkov, *Obligatory Triple Systems: An Alternative Proof and Lean
Verification*, PALOMAR-2026-11-16-000018 version 1. The statement file is
`library/set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/assets/comparator/Challenge.lean`.
It uses the definition of isolated reduction from
`Erdos593/TripleSystem/Isolated.lean`, lines 45–69, in the registered
source. The two theorem types appear at lines 141–143 and 172–175 of the
statement file.

- Comparison statement (1–179).

## Written proof

Eric Li, *A Resolution of Erdős Problems 593 and 1177: Obligatory Triple
Systems and Exact Spectra*, [arXiv:2606.24882v1](https://arxiv.org/abs/2606.24882v1),
23 June 2026. Library card
`library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/_index.md`.
The numbers in parentheses refer to lines of
`Erdos_593_resolution_v10_public.tex` in the
[version 1 source](https://arxiv.org/src/2606.24882v1).

- Notation (133–143).

- Definition of the class and Theorem 1.1, p. 1 (191–207).

- Theorem 1.2 and Corollaries 1.3–1.4, p. 2 (215–272).

- Section 2.1, p. 3 (362–389).

- Section 2.3 and Lemma 2.1, pp. 4–5 (420–492).

- Section 2.5 and Theorem 2.3, p. 5 (509–528).

- Section 3, Definition 3.1 and Theorem 3.2, pp. 5–6 (531–607).

- Section 4, Definition 4.1 and Lemma 4.2, pp. 6–7 (610–698).

- Lemmas 4.3 and 4.4, pp. 7–8 (699–779).

- Lemma 4.5, p. 8 (781–830).

- Theorem 4.6 and Remark 4.7, pp. 8–9 (832–924).

- Section 5 through Lemma 5.2, pp. 9–10 (927–1027).

- Proposition 5.4, pp. 11–12 (1119–1168).

- Theorem 5.7 through the reference to Proposition 5.4, p. 13 (1241–1263).

- Corollary 5.8, p. 13 (1296–1317).

- Part II, Section 6 through Theorem 6.3, pp. 14–15 (1390–1457).

- Section 6.2, Lemmas 6.4–6.7, pp. 15–16 (1458–1552).

- Section 6.3 through Lemma 6.8, pp. 16–17 (1553–1651).

- Lemmas 6.9–6.11, pp. 17–18 (1652–1747).

- Lemmas 6.12–6.13, pp. 18–19 (1748–1861).

- Theorem 6.14 through Corollary 6.16, pp. 19–20 (1862–1920).

- Section 7 and Corollary 7.1, p. 20 (1921–1968).

- Corollary 7.2, all three parts, pp. 20–21 (1970–2058).

- Appendices A.2 and A.3, p. 22 (2101–2149).

- Appendix A.5, p. 22 (2161–2171).

## Graphs omitting short odd cycles

P. Erdős and A. Hajnal, *On chromatic number of graphs and set-systems*,
Acta Math. Acad. Sci. Hungar. 17 (1966), 61–99,
[DOI 10.1007/BF02020444](https://doi.org/10.1007/BF02020444).
[Rényi scan](https://users.renyi.hu/~p_erdos/1966-07.pdf).
The line numbers after the result page refer to the transcription of
this edition.

`library/set_theory/erdos_1966_chromatic_number_graphs_set_systems/theorem_7_4.md`

Lines 22–32.

**Theorem 7.4** (p. 76). Let $\beta\ge\omega$. There is a graph
$\mathcal G$ with $\alpha(\mathcal G)=\operatorname{Chr}(\mathcal G)=\beta$
that contains no circuit of length $2i+1$ for $1\le i\le j$.

Here $j$ is a fixed integer (p. 64: $i,j$ denote finite ordinals), so the
graph has no odd circuit of length $3,5,\dots,2j+1$. The paper presents the
theorem as a slight improvement of the authors' earlier result (their [6],
Michigan Math. J. 11 (1964)) giving, for every $\beta\ge\omega$ and every
$j$, graphs of chromatic number at least $\beta$ with no circuit of length
$2i+1$ for $1\le i\le j$; the improvement is that the graph has exactly
$\beta$ vertices (pp. 62 and 76).

- Ordinal notation, p. 64 (87).

- Graphs, p. 65 (142).

- Definitions 2.1 and 2.2, p. 66 (148–150).

- Definition 2.6, p. 66 (162).

- Definition 2.8, p. 66 (172).

- Definition 2.13(ii), p. 67 (198–202).

- Theorem 7.4 and its preceding paragraph, p. 76 (640–642).

## Graphs and simultaneous colorings

P. Erdős, F. Galvin and A. Hajnal, *On set-systems having large chromatic
number and not containing prescribed subsystems*, Infinite and Finite Sets,
vol. I, Colloq. Math. Soc. János Bolyai 10 (1975), 425–513.
[Rényi scan](https://users.renyi.hu/~p_erdos/1975-24.pdf).
Library card
`library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/_index.md`.
Line numbers refer to the transcription of this edition.

- Theorem C, p. 428 (82).

- Set systems, coloring and graphs, pp. 430–431 (130–140).

- Circuits and containment, pp. 431–432 (165–167).

- Definition 6.2 with its direct definition, p. 448 (495–504).

- Definition 8.2, p. 456 (690–700).

- Lemma 8.3 and its immediate corollary, p. 456 (706–712).

- Corollary 9.7, p. 461 (844).

## Linearly obligatory cycles

Christian Reiher, *Graphs of large girth*,
[arXiv:2403.13571v1](https://arxiv.org/abs/2403.13571v1), 20 March 2024,
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Library card
`library/graph_coloring/reiher_2024_graphs_large_girth/_index.md`.
The excerpts refer to lines of `main.tex` in the
[version 1 source](https://arxiv.org/src/2403.13571v1).
Reference [57] is A. Hajnal and P. Komjáth, *Obligatory subsystems of
triple systems*, Acta Math. Hungar. 119 (2008), 1–13,
[DOI 10.1007/s10474-007-6231-2](https://doi.org/10.1007/s10474-007-6231-2).
The premise here is the statement in the survey.

- Coloring, cycles and linearity, p. 29 (2533–2544).

- Infinite graphs, §3.6, p. 39 (3164).

- Obligatory hypergraphs, §3.7, p. 41 (3355–3357).

- Obligatoriness and cycle definition, p. 42 (3373–3377).

- Linearly obligatory cycles, p. 43 (3577–3580).

## Booklet formulation

*Some of Paul’s favorite problems*, Budapest, July 1999. Item 7.94 on
printed p. 14, left leaf of PDF p. 9 in the
[Zagreb scan](https://web.math.pmf.unizg.hr/~vjekovac/EP/Some_of_Pauls_favorite_problems.pdf).
Library card
`library/number_theory/various_1999_some_pauls_favorite_problems/_index.md`.
The line numbers refer to the transcription of this scan.

- Item 7.94 (a)–(c) (443–453).

## External statements used in the deduction

These restatements accompany the source locators above. The original
readings used the excerpts from those editions.

- Theorem C of Erdős, Galvin and Hajnal restates the odd-cycle
  theorem for infinite $\kappa$ and positive integers $i$. The graph
  has order and chromatic number $\kappa$ and omits all ordinary
  $C_{2j+1}$ with $1\le j\le i$. Li takes $i=s+1$ for length $2s+1$.
- For infinite $\rho$, let $\delta$ be the least cardinal with
  $\rho^\delta>\rho$. Corollary 9.7 gives, for each integer $n\ge1$,
  a fixed labeling of the edges of $GS_n(\rho)$ by $\rho$. In every
  vertex coloring with fewer than $\delta$ colors, one color class
  contains an edge of each label. At $n=2$ the increasing seven-tuples
  form a vertex set of size $\rho$. When $\rho=2^\mu$ with $\mu$
  infinite, $\mu^+\le\delta$.
- Reiher states that for $n\ge2$ outside $\{2,3,5\}$ every linear
  triple system of uncountable weak chromatic number contains all
  triples $\{x_i,x_{i+1},y_i\}$ on $2n$ distinct points, with indices
  modulo $n$. The use at $n=7$ requires all fourteen points.
- In the booklet, (a) and (b) concern arbitrary uncountable chromatic
  numbers. Part (c) specifies both uncountable cardinals. The same
  bound applies in (a) by first using (c). In (b) no uncountably
  chromatic system omits both patterns.
