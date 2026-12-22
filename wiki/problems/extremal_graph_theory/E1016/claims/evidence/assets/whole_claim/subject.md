# Problem 1016

Frozen 2026-12-22 UTC at 03:45:55.
The subject is the written proof of Theorem 1.1, both bounds for every
integer $n\ge3$, the asymptotic estimate and its consequences for the
questions below. There are no native L-claim premises or computational
inputs. The review contract is in `verification.md`.

## wiki/problems/extremal_graph_theory/E1016/_index.md

**Statement.** Let $h(n)$ be minimal such that there is a graph on $n$ vertices
with $n+h(n)$ edges which contains a cycle on $k$ vertices, for all $3\leq k\leq
n$. Estimate $h(n)$. In particular, is it true that

$$
h(n) \geq \log_2n+\log_*n-O(1),
$$

where $\log_*n$ is the iterated logarithmic function?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (page last
edited 27 December 2025). A graph on $n$ vertices with a cycle of
every length from $3$ to $n$ is pancyclic; writing $m(n)$ for the least
number of edges of a pancyclic graph on $n$ vertices, as Griffin does,
$h(n)=m(n)-n$, and since a pancyclic graph is a Hamiltonian cycle with
chords, $h(n)$ is the least number of chords. Erdős's 1971 item 10 defines
$h(n)$ as erdosproblems.com does, and Bondy's $p(n)$ ([Bo71], p. 84)
is Griffin's $m(n)$.
Three iterated-logarithm functions occur in the sources and differ
by $O(1)$: erdosproblems.com's $\log_*n$; Erdős's $L(n)$, the smallest $k$ for
which $1<\log_kn\le e$ with $\log_k$ the $k$-fold natural iterated logarithm;
and Bondy's $H(n)$, kept by Griffin, the smallest integer such that $\log_2$
applied $H(n)$ times to $n$ gives a value below $2$. The statement
has two parts: the order of $h(n)$, and the yes-or-no question whether the
lower bound can be raised from $\log_2n+O(1)$ to $\log_2n+\log_*n-O(1)$; the
erdosproblems.com commentary quotes Erdős's weaker unproved statement
$h(n)-\log_2n\to\infty$.

## wiki/problems/extremal_graph_theory/E1016/claims/2026_09_24_knt.md

**The claim.** Theorem 1.1 of the write-up (*The minimum number of edges in a
pancyclic graph*, 9 pages, dated September 2026): there is an absolute
constant $A$ such that for every $n\ge3$

$$
\log_2n+\log_*n-A\ \le\ h(n)\ \le\ \lfloor\log_2n\rfloor+\log_*n+1,
$$

where $n+h(n)$ is the least number of edges of a pancyclic simple graph on
$n$ vertices and $\log_*x$ is the least $j\ge0$ such that $j$ applications of
$\log_2$ take $x$ to a value at most one; in particular
$h(n)=\log_2n+\log_*n+O(1)$. The lower bound is the problem's displayed
question, answered yes, and with it the weaker statement
$h(n)-\log_2n\to\infty$ that Erdős could not prove; the upper bound is Bondy's
claimed bound with an explicit constant, proved by the write-up's own chord
construction (Proposition 5.1), so the claim also settles the order of $h(n)$
and leaves no part of the problem open.

## Written proof

KNT, *The minimum number of edges in a pancyclic graph*, September 2026.
[JWKNT/erdos1016, paper/erdos1016.tex](https://github.com/JWKNT/erdos1016/blob/e4e9a4380e1de717835d40ffddd45a146eb1ee43/paper/erdos1016.tex)
and the [nine-page print](https://github.com/JWKNT/erdos1016/blob/e4e9a4380e1de717835d40ffddd45a146eb1ee43/paper/erdos1016.pdf)
at that public revision. The two extracts of wiki pages above use
lines 26–52 on the problem page and lines 80–96 on the claim page
through the first sentence about scope.

The review covered TeX lines 40–66, 69–72, 107–118, 125–137, 159–394,
437–442 and 471–474. The first two ranges define notation. The last
two give the references to Bass and to Kotani and Sunada. The remaining
ranges contain both theorem statements, the conventions and the proof.
Here are the mathematical contents by section and original line number.

- Theorems 1.1 and 1.2 (p. 2, lines 107–118 and 125–137). Theorem 1.1
  is the inequality in The claim above. Theorem 1.2 concerns a connected
  simple graph $G$ of sufficiently large rank $r$. Let $W$ be a nonempty
  union of cycles with at most $\sqrt r$ edges and at most
  $(\log_2 r)/100$ components. If $\xi$ is uniform on the binary cycle
  space then the chance that $\xi\setminus E(W)$ is acyclic is at most
  $1/2+20/\log^{(3)}r$, with three successive binary logarithms.
- Sections 1.3 and 2 (pp. 3–4, lines 159–202). The rank is
  $|E|-|V|+\operatorname{comp}$. Auxiliary graphs allow loops and
  parallel edges. For two disjoint connected induced regions, count
  as links the direct edges and the components left by deleting the
  regions that touch both. The joint probability of avoiding both
  cuts is $2^{\ell-1}$ times the product of the marginal probabilities
  for $\ell$ links. Lemma 2.1 bounds the number of disjoint partners
  with at least three links by the cut size. Corollary 2.2 bounds
  forest probability on $k$ disjoint connected cyclic regions with
  cuts at most $d$ by $1/2+(d+1)2^d/(2k)$.
- Sections 3.1–3.2 (pp. 4–5, lines 204–242). Put $x=\log_2 r$,
  $y=\log_2 x$, $D=\lfloor x/10\rfloor$ and
  $L=\lfloor x\sqrt y\rfloor$. Mark the lifted witness while splitting
  vertices and reducing degrees. A large packing of short cycles
  contradicts a counterexample by Corollary 2.2. Otherwise deleting
  the marks and a maximal packing leaves a simple graph $J$ of girth
  greater than $D$, order $v=(2+o(1))r$ and degree deficit
  $d_J=\sum_{u\in J}(3-\deg_Ju)=O(\sqrt r\log r)$.
- Section 3.3 (p. 5, lines 244–271). Lines 245–254 compare the
  directed-edge nonbacktracking matrix $B$ with
  $M(t)=t^2I-tA_0+\Delta-I$ for adjacency $A_0$ and degree matrix
  $\Delta$ of $J$. A real eigenvalue in $[2-d_J/v,2]$ and the bound
  $\sqrt2$ on the moduli of nonreal eigenvalues give a lower bound
  on even traces. The rest of §3.3 converts the trace sum into
  $\sum_C2^{-|C|}\ge(1/8+o(1))\ln y$ over simple cycles of length
  at most $L$. Girth controls the weight of repeated walks.
- Sections 3.4–3.6 (p. 6, lines 273–313). Weight the indicators that
  these cycles are components of the even set so their means equal
  $2^{-|C|}$. Links through packed cycles leave cyclic components.
  A tree linking two cycles avoids the packing and lies in $J$.
  The cut and girth bounds make the exceptional terms negligible.
  For the sum $Z$ of the weighted indicators and $\mu=\mathbb E Z$,
  $\mathbb E Z^2\le2\mu^2+(1+o(1))\mu$ gives Theorem 1.2.
- Section 4 (p. 7, lines 316–365). Let $\Phi(R)$ be the supremum of
  $(L-2)2^{-r}$ for simple graphs of rank $r\ge R$ realizing lengths
  $3$ through $L$. Add cycles of the first missing length to a union
  until its rank reaches at least $2R$. Theorem 1.2 on the remaining
  edges yields Theorem 4.1 for large integer $R$,

$$
\Phi(2^{256R})\le(1/2+20/\log^{(2)}R)\Phi(R)+2^{2-R}.
$$

Iteration gives $\Phi(r)=O(2^{-\log_* r})$. A pancyclic graph with
$n+h$ edges has rank $h+1$, giving the lower bound of Corollary 4.2.

- Section 5 (p. 8, lines 368–394). Proposition 5.1 treats $3\le n\le6$
  directly. For $n\ge7$ take $k$ maximal with $2^k+k+1\le n$. Shortcuts
  on segments of lengths $2^i+1$ for $0\le i<k$ and one closing chord
  give lengths $[k+1,2^k+k]$ and $[n-2^k+1,n]$. At most one further
  chord fills the gap between them. Then $\log_*k-1$ chords closing
  shorter prefixes reach length three. This gives the upper bound
  with the floor and additive one in Theorem 1.1.

## Sources for the spectral comparison

The readers saw four images from the following editions on 22 December
2026 UTC. The proof compares the matrices at line 245. The reader's
direct derivation appears in the second section under Weakest steps
in the report.

- KNT [8], M. Kotani and T. Sunada, *Zeta Functions of Finite Graphs*,
  J. Math. Sci. Univ. Tokyo 7 (2000), 7–25,
  [pp. 7–8](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms070102.pdf).
  The setting on p. 7 assumes connectedness and minimum degree at
  least two. Loops and parallel edges are allowed. In Theorem 1.1
  on p. 8 the zeta function has determinant factor
  $\det(I-uA+u^2(D-I))^{-1}$ and prefactor $(1-u^2)^{\chi(X)}$.
  KNT [2] is the [Bass reference](https://doi.org/10.1142/S0129167X92000357)
  of 1992, supplied as a bibliography entry only.
- S. Coste and Y. Zhu, *Eigenvalues of the non-backtracking operator
  detached from the bulk*,
  [arXiv:1907.05603v3](https://arxiv.org/pdf/1907.05603v3), pp. 1, 3.
  Equation (1.1) on p. 1 permits a step from $(i,j)$ to $(j,k)$
  when $k\ne i$ for simple adjacency. For a finite graph with
  adjacency $A$ and diagonal degree matrix $D$, (1.2) on p. 3 gives
  $\det(B-tI)=(t^2-1)^{|E|-|V|}\det(t^2I-tA+D-I)$ for $t^2\ne1$.

No construction or bound of Bondy or Griffin is supplied as a premise.
