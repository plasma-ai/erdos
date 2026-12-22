# Problem 550

The Statement, Formulation and excerpt of the Claim were frozen on
22 December 2026 at 04:36:30 UTC. No native L-claim is consumed.

## wiki/problems/ramsey_theory/E0550/_index.md

**Statement.** Let $m_1\leq\cdots\leq m_k$ and $n$ be sufficiently large. If $T$
is a tree on $n$ vertices and $G$ is the complete multipartite graph with vertex
class sizes $m_1,\ldots,m_k$ then prove that

$$
R(T,G)\leq (\chi(G)-1)(R(T,K_{m_1,m_2})-1)+m_1.
$$

**Formulation.** The erdosproblems.com wording of 2026-09-17 (the page shows no
last-edited date). $\chi(G)=k$ for the complete
$k$-partite graph, so the right side is $(k-1)(R(T,K_{m_1,m_2})-1)+m_1$. The
erdosproblems.com sentence leaves open whether "sufficiently large" qualifies
$n$ alone; the paper that claims the result and the formal-conjectures statement
both fix $k$ and $m_1\le\dots\le m_k$ first and take $n\ge n_0(m_1,\dots,m_k)$,
and this page reads the question that way. For $m_1=\dots=m_k=1$ the graph $G$
is $K_k$, $R(T,K_{1,1})=n$ and the right side is $(k-1)(n-1)+1$, Chvátal's exact
value. Burr's canonical coloring gives the matching lower bound
$R(T,G)\ge(k-1)(n-1)+m_1$ for every $T$ (Li, p. 1, equation (1)), so the
inequality asks that the excess of $R(T,G)$ over $(k-1)(n-1)+m_1$ be at most
$(k-1)(R(T,K_{m_1,m_2})-n)$, which is $k-1$ times the two-class excess
$R(T,K_{m_1,m_2})-(n-1+m_1)$ plus $(k-1)(m_1-1)$.

## wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md

**Claim.** Theorem 1.1 (p. 2) of E. Li, *A resolution of Erdős Problem 550
on tree versus complete multipartite Ramsey numbers*, arXiv:2606.23659v1
(22 June 2026, the date this page is named by), states: "Fix an integer
$k\ge2$ and integers $1\le m_1\le\dots\le m_k$. There exists
$n_0=n_0(m_1,\dots,m_k)$ such that, for every $n\ge n_0$ and every
$n$-vertex tree $T$,

$$
R(T,K_{m_1,\dots,m_k})\ \le\ (k-1)\bigl(R(T,K_{m_1,m_2})-1\bigr)+m_1.
$$
"

## Sources for the written proof

- Eric Li, [arXiv:2606.23659v1](https://arxiv.org/abs/2606.23659v1),
  22 June 2026, Theorem 1.1, §§1–9 (`li.pdf`, pp. 1–20) and
  bibliography (`references.pdf`, p. 20). The subject is the full
  fixed-part inequality with a threshold uniform in the tree.
- [Erdős, Faudree, Rousseau and Schelp](https://combinatorica.hu/~p_erdos/1985-15.pdf),
  Combinatorica 5 (1985), `efrs.pdf`, pp. 311 and 316. The corollary
  after Theorem 2 gives the uniform asymptotic for a fixed graph
  without isolates against large trees. The application in Li's
  Proposition 2.1 uses the complete bipartite graph.
- [Füredi v1](https://arxiv.org/abs/1501.03129v1), `furedi.pdf`, p. 2,
  (1) for a single forbidden complete bipartite graph and (2) for
  stability, as alternatives for the bounds used on Li p. 3.
- [Hladký and Piguet v5](https://arxiv.org/abs/0805.4834v5),
  `hladky-piguet.pdf`, pp. 5, 12–13 and 18–20. The relevant passages
  are the degree convention, Definition 5.2, Lemma 5.3, Theorem 5.11
  and Lemma 5.13 in the authors' preprint. The first review examined
  Li's application of Lemma 5.13. The combined proof uses Theorem 5.11
  on regularity and constructs the partition and embedding explicitly.
