# Written mathematical subject for Problem 816

Frozen 2026-12-22T03:43:20Z.

## Problem and conventions

Source `wiki/problems/extremal_graph_theory/E0816/_index.md`, lines 25–31

**Statement.** Let $G$ be a graph with $2n+1$ vertices and $n^2+n+1$ edges. Must
$G$ contain two vertices of the same degree which are joined by a path of length
$3$?

**Statement (modified).** Let $G$ be a graph with $2n+1$ vertices and
$n^2+n+1$ edges, where $n\geq 2$. Must $G$ contain two vertices of the same
degree which are joined by a path of length $3$?

Source `wiki/problems/extremal_graph_theory/E0816/_index.md`, lines 62–73 (ends within the last line)

**Formulation.** The erdosproblems.com wording (the page carries no last-edited
date). For $n\ge2$ the question is the extremal problem of Erdős and Hajnal
([Er91], as [ChMa25] and erdosproblems.com attribute it): $K_{n,n+1}$ has
$n^2+n$ edges and no two equal-degree vertices joined by a path of length $3$,
and the question is whether one more edge forces such a pair. [ChMa25] name the
extremal function $p_3(m)$, the largest number of edges of an $m$-vertex graph
with no two equal-degree vertices joined by a path of length $3$; the "at least"
form of the question asks whether $p_3(2n+1)=n^2+n$. The property "two
equal-degree vertices joined by a path of length $3$" is not monotone in the
edge set (adding edges changes degrees), so the statement for at least $n^2+n+1$
edges, a weaker hypothesis, is stronger than the statement for exactly $n^2+n+1$
edges ([ChMa25], p. 2)

Take finite undirected simple graphs, positive integral $n$, and a path
of three edges on four distinct vertices. The path need not be induced.
The problem under consideration is the modified Statement.

## Claim and result

Source `wiki/problems/extremal_graph_theory/E0816/claims/2025_05_01_liu_zeng.md`, lines 31–37 (ends within the last line)

**Claim.** For every $n\ge2$, among the graphs with $2n+1$ vertices and at least
$n^2+n$ edges, $K_{n,n+1}$ is the only one in which no two vertices of equal
degree are the ends of a path with three edges; so for every $n\ge2$ every graph
with $2n+1$ vertices and at least $n^2+n+1$ edges contains such a pair, which is
the whole modified Statement of
[[problems/extremal_graph_theory/E0816/_index|Problem 816]] in the stronger "at
least" form.

Source `library/extremal_graph_theory/liu_2025_complement_erdos_hajnal_problem_paths_equal_degree/theorem_1_3.md`, lines 17–26

Theorem 1.3 gives the classification in the Claim above, up to
isomorphism. Since the exceptional graph has exactly $n^2+n$ edges, the
classification forces a path for every larger edge count. The result page
also locates this consequence in the concluding remarks on p. 10.

## Primary proof and premise extracts

Zhen Liu and Qinghou Zeng, *A complement of the Erdős–Hajnal problem on
paths with equal-degree endpoints*,
[arXiv:2505.00523v2](https://arxiv.org/pdf/2505.00523v2), 4 August 2025.
The supplied `proof.pdf` gives Problem 1.1 and Theorem 1.3 on p. 1,
the notation on p. 2 and the full odd-order proof in §2, pp. 2–6
through the paragraph immediately before §3.

The transcription extracts for this edition were as follows.

- Line 23. Theorem 1.3 as above.
- Lines 43–51, ending in the last line. Assume $n\ge2$, order $2n+1$,
  at least $n^2+n$ edges and no such path. Choose $u,v$ of largest
  repeated degree $\beta$. Let $\mathbf1_{uv}$ indicate adjacency and
  $B=N(u)\cap N(v)$ have size $x$. Outside $\{u,v\}$ let $A_u,A_v$
  be the respective sets adjacent to just one of $u,v$ and $D$ the set
  adjacent to neither.
- Lines 167–169. Lemma 2.3 asserts $\beta\ge\Delta-1$ or $\Delta\le n+1$
  for $n\ge5$, with $\Delta$ the maximum degree. The authors attribute
  this to the proof of Chen and Ma's Lemma 5.
- Lines 189–191. Lemma 2.5 attributes the neighborhood rule below to
  Chen and Ma's Lemma 4. The statement here is phrased for any graph.

## Chen and Ma

Kaizhe Chen and Jie Ma, *A problem of Erdős and Hajnal on paths with
equal-degree endpoints*,
[arXiv:2503.19569v1](https://arxiv.org/pdf/2503.19569v1), 25 March 2025.
The supplied `chen-ma.pdf` gives Theorem 2, notation and the §2 setup
on p. 2. Page 3 defines $\beta$ and gives Lemma 4 and its proof.
Lemma 5 and its proof run from p. 3 through the end of p. 7.

Source `wiki/problems/extremal_graph_theory/E0816/claims/2025_03_25_chen_ma.md`, lines 39–41 (ends within the last line)

**Claim.** For $n\ge600$, among the graphs with $2n+1$ vertices and at least
$n^2+n$ edges, the complete bipartite graph $K_{n,n+1}$ is the only one in which
no two vertices of equal degree are the ends of a path with three edges.

Source `library/extremal_graph_theory/chen_2025_problem_erdos_hajnal_paths_equal_degree/theorem_2.md`, lines 16–19

Theorem 2 gives the classification in the preceding Claim for
$n\ge600$. It supplies context for the proof.

The transcription extracts for this edition were as follows.

- Line 39, in part. The §2 setup assumes $n\ge600$, order $2n+1$, at
  least $n^2+n$ edges and no such path.
- Lines 45–49. The largest repeated degree $\beta$ satisfies
  $2\le\beta\le\Delta$ by (1). Its definition reads $\beta>0$ in the
  extract and $\beta\ge0$ in print.
- Line 61. Lemma 4 gives the neighborhood rule. If $u\in N(v)$ has
  at least two neighbors in $N(v)$, then no other vertex in $N(v)$
  has the same degree as $u$.
- Line 67. Lemma 5 gives $\beta\ge\Delta-1$ or $\Delta\le n+1$.

Both complete prints were supplied and govern over transcriptions.
The even-order theorem, the remaining proofs and formalizations are
outside the subject.
