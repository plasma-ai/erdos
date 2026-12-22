# Problem 1075

Frozen on 22 December 2026 at 03:59:31 UTC.
The contract was `docs/verification.md`. The original problem and claim
extracts follow. Line numbers here match the frozen subject through line 52.

## Problem and formulation

wiki/problems/set_systems/E1075/_index.md, Statement and Formulation

**Statement.** Let $r\geq 3$. There exists $c_r>r^{-r}$ such that, for any
$\epsilon>0$, if $n$ is sufficiently large, the following holds.

Any $r$-uniform hypergraph on $n$ vertices with at least $(1+\epsilon)(n/r)^r$
many edges contains a subgraph on $m$ vertices with at least $c_rm^r$ edges,
where $m=m(n)\to \infty$ as $n\to \infty$.

**Formulation.** The Statement asserts its conclusion for every $r\ge3$, each
$r$ with its own constant $c_r$, and the formal-conjectures statement below
quantifies over all $r\ge3$ in the same way. A counterexample at one value of
$r$ therefore refutes the Statement, while the question at each other $r$
remains a question of its own.

There is no separate modified Statement. The historical sources are
given below. The question under review uses the quantifiers and
inequalities in the Statement above.

## Claim

wiki/problems/set_systems/E1075/claims/2026_09_05_gu.md, Claim for v7

**Claim.** The statement fails for every $r\ge5$. The surviving manuscript's
Theorem 1 states that for every $\gamma>5^{-5}$ there are $\epsilon>0$ and
arbitrarily large $5$-uniform hypergraphs $H$ with
$e(H)\ge(1+\epsilon)(v(H)/5)^5$ and $e(H[S])<\gamma|S|^5$ for every nonempty
$S\subseteq V(H)$, so no constant $c_5>5^{-5}$ can force a dense subgraph;
adjoining common vertices to every edge lifts the counterexample to every larger
uniformity. Since [[problems/set_systems/E1075/_index|Problem 1075]] asks for
such a constant at every $r\ge3$, a counterexample at one $r$ refutes it. The
base construction is a sequence of explicit $5$-uniform hypergraphs $G_n$ on
$2n+7$ vertices whose unnormalized Lagrangians satisfy
$5^{-5}(1+1/(4(3n)^3))\le\lambda(G_n)\le5^{-5}+1/(4!\,n)$, obtained by coupling
two cubic forms around a cycle; blow-ups of the $G_n$ give the counterexample.

Erdős's theorem ([Er64f] on the problem page) that $c_r=r^{-r}$ itself works
stands beside the claim.

The subject is the five-uniform construction and its extension to
all integers $r\ge5$. No assertion resolving the separate cases
$r=3,4$ is included. The source's normalized density and endpoint
consequences are included. Its comments on possible variations of
the template are distinct from the theorem and corollary.

## Written proof

Anonymous, *Counterexamples to Erdős Problem 1075*, Zenodo v7,
8 September 2026,
[DOI 10.5281/zenodo.22667633](https://doi.org/10.5281/zenodo.22667633),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The [archive](https://zenodo.org/records/22667633/files/erdos-1075-lean.zip)
contains `PROOF.tex` and `PROOF.pdf` in `erdos-1075/paper/`. The standalone
[PDF](https://zenodo.org/records/22667633/files/erdos-1075-counterexample.pdf)
is the same print.

The reviewers had the mathematical text of the TeX source with original
line numbers and unassigned passages blanked. The retained ranges were
14–19, 21, 29–42, 48–79, 104–603, 606–608 and 636–721. The cuts excluded
front matter, historical discussion, status, further questions and credits.
The print supplement covered pp. 3–7. The proof of the lift on p. 8 was
supplied in the TeX. These locators and mathematical restatements replace
the supplied text and pages.

- Theorem 1 and Proposition 2 (p. 2, lines 104–146) give the assertions
  in the Claim above. Equation (1.1) maximizes the sum of unordered
  edge products on the simplex of nonnegative weights summing to one.
- Section 2 (pp. 2–3, lines 148–218). Each index $i$ modulo $n$ gives a
  pair $A_i,B_i$. There are also $C,U,V,W$ and $D_1,D_2,D_3$. Write
  $A,B,D$ for the total weights of the corresponding indexed groups
  and use lower case for individual weights. Equations (2.1)–(2.4)
  specify the three edge families by the polynomial

$$
P=w(uP_1+vP_2)+uvd_1d_2d_3,
$$

$$
P_1=\sum_i a_i(b_i+c)(B-b_i+D),\qquad
P_2=\sum_i b_i(a_{i+1}+c)(A-a_{i+1}+D).
$$

Lemma 3 uses $w=1/5$, $u=v=1/10$, $a_i=b_i=1/(5n)$,
$c=(n-1)/(5n)$ and $d_j=1/(15n)$ in (2.5).

- Section 3 (pp. 3–6, lines 224–440). Lemma 4 bounds
  $\sum_{i<N}x_i(1-x_{i+1})^2$ below by $2/9$ for any nonnegative
  sequence $x_0,\ldots,x_N$ ending at zero with sum at least $1/2$.
  In Lemma 5 take indices $1,\ldots,L$, $a_{L+1}=0$ and
  $A+B+c+D=1$. The loss from $1/27$ in $sP_1+(1-s)P_2$ is at
  least $s(1-s)D^3/10$ for $0\le s\le1$. Lemma 6 uses this loss
  to prove $\lambda(T_L)=5^{-5}$ for every path length $L\ge1$,
  with the extra edge retained.
- Section 4 (pp. 6–8, lines 444–590). Delete $A_k$ of weight at
  most $1/n$. Equation (4.1) gives the path polynomial restricted to
  first weight zero. The derivative in (4.2) bounds removed mass
  by $1/(24n)$. For Theorem 1 choose $n$ before growing $M$. The
  respective class sizes of $W$, each of $U,V$, each of $A_i,B_i$,
  $C$ and each $D_j$ are $6nM,3nM,6M,6(n-1)M,2M$. The count (4.3)
  is $[(6n)^5+72n^2]M^5$ on $30nM$ vertices.
- Corollary 7 adjoins the same $r-5$ vertices to every template edge
  before the blow-up. The maximum scales by $5^5/r^r$ in (4.4).
  Multiply the old class sizes by five and use $30nM$ per new class.
  Given $\gamma>r^{-r}$ choose $n\ge2$ so
  $r^{-r}+5^5/(24nr^r)<\gamma$. Then $N=30nrM$ grows with $M$,
  $e(H)=(1+1/(108n^3))(N/r)^r$ and every positive size $m$ gives
  fewer than $\gamma m^r$ edges on each $m$-set.
- Lines 70–79, 115–119 and 606–608 give the jump conventions and
  endpoint in density $e(H)/\binom{v(H)}r$. The resulting smallest
  non-jump for $r\ge5$ is $r!/r^r$. The optional template remarks
  at lines 594–603 concern the order of gain and loss for small $D$.
  They are separate from the lift.

## Historical text and external results

Six excerpts identified by printed page were supplied as images.
The directories below are relative to the library.

* P. Erdős, *Extremal problems on graphs and hypergraphs*, Hypergraph
  Seminar, LNM 411 (1974), pp. 79–80, end of p. 79 and opening of p. 80,
  PDF pp. 5–6, in
  extremal_graph_theory/erdos_1974_extremal_problems_graphs_hypergraphs/.
  The edge counts on both sides are rounded down. The subgraph
  order must tend to infinity with the host order.
* P. Erdős, *Problems and results on graphs and hypergraphs:
  similarities and differences*, Mathematics of Ramsey Theory (1990),
  §2, p. 15, PDF p. 4, in
  `erdos_1990_problems_results_graphs_hypergraphs_similarities_differences`
  under `ramsey_theory/`. The definition takes the largest limiting
  density on growing subgraphs along infinitely many indices. The
  input inequality is strict. The passage first uses $r!/r^r$ and
  then prints $n!/r^r+c_r$. The comparison uses $r!$.
* P. Erdős, *On extremal problems of graphs and generalized graphs*,
  Israel J. Math. 2 (1964), pp. 183–185, PDF pp. 1–3, in
  extremal_graph_theory/erdos_1964_extremal_problems_graphs_generalized_graphs/.
  In the notation introduced on pp. 183–184, $K^{(r)}(\ell,\ldots,\ell)$
  is the complete $r$-partite $r$-graph with equal parts of size $\ell$.
  The upper estimate in Theorem 1, p. 185, (5), states that for
  $r\ge2$, $\ell>1$ and $n>n_0(r,\ell)$, the least number of edges
  forcing this subgraph satisfies
  $f(n;K^{(r)}(\ell,\ldots,\ell))\le n^{r-1/\ell^{r-1}}$.
  This supplies the historical extremal estimate for the baseline
  and below-threshold statements. Compare Erdős, *On some extremal
  problems on r-graphs*, Discrete Math. 1 (1971), pp. 2–3, (5) and
  the paragraph drawing its consequence on p. 3, in the
  [original article](https://www.renyi.hu/~p_erdos/1971-09.pdf).

The jump and Lagrangian conventions used here are stated in §1.
Peng (2009), proof of Theorem 1, p. 763, is credited as the origin
of the lifting construction. The calculation and blow-up are included
in the source's proof of Corollary 7. The mathematical input for the
main construction otherwise consists of elementary finite sums,
inequalities and maximization over real weights.
