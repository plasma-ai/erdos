# Mathematical subject

Frozen 2026-12-04T04:19:53Z.

## wiki/problems/ramsey_theory/E0561/_index.md

**Statement.** Let $\hat{R}(G)$ denote the size Ramsey number, the minimal
number of edges $m$ such that there is a graph $H$ with $m$ edges such that in
any $2$-colouring of the edges of $H$ there is a monochromatic copy of $G$.

Let $F_1$ and $F_2$ be the union of stars. More precisely, let $F_1=\cup_{i\leq
s} K_{1,n_i}$ and $F_2=\cup_{j\leq t} K_{1,m_j}$ with $n_1\geq \cdots \geq
n_s\geq 1$ and $m_1\geq \cdots \geq m_t\geq 1$. Prove that

$$
\hat{R}(F_1,F_2) = \sum_{2\leq k\leq s+t}l_k
$$

where

$$
l_k=\max\{n_i+m_j-1 : i+j=k\}.
$$

**Statement (modified).** Let $\hat{R}(G_1,G_2)$ denote the size Ramsey
number, the minimal number of edges $m$ such that there is a graph $H$ with $m$
edges such that in any red/blue colouring of the edges of $H$ there is a red
copy of $G_1$ or a blue copy of $G_2$.

Let $F_1$ and $F_2$ be the union of stars. More precisely, let $F_1=\cup_{i\leq
s} K_{1,n_i}$ and $F_2=\cup_{j\leq t} K_{1,m_j}$ with $n_1\geq \cdots \geq
n_s\geq 1$ and $m_1\geq \cdots \geq m_t\geq 1$. Prove that

$$
\hat{R}(F_1,F_2) = \sum_{2\leq k\leq s+t}l_k
$$

where

$$
l_k=\max\{n_i+m_j-1 : i+j=k\}.
$$

**Notes.** The erdosproblems.com wording defines only the one-graph size Ramsey
number $\hat R(G)$, with a monochromatic copy of $G$, and then asks about
$\hat R(F_1,F_2)$, which it leaves undefined. The source fixes the two-graph
form: [BEFRS78] p. 187 writes $F\to(G,H)$ when every red-blue coloring of the
edges of $F$ has a red $G$ or a blue $H$, and defines the size Ramsey number
$\hat r(G,H)$ as the least number of edges of such an $F$; its conjecture
(p. 194) is stated for $\hat r(F_1,F_2)$ in this sense. The change replaces the
definition sentence by the two-graph definition, with $\hat R(G)$ the case
$G_1=G_2=G$; nothing else changes. The results the page records, in [BEFRS78],
[GySc02], [DJKR25] and [FLN26] and in the proof claims, are stated for this
two-graph number. No result about the erdosproblems.com wording is recorded.

**Formulation.** The erdosproblems.com wording as accessed 2026-09-17 (page last
edited 1 February 2026). $F_1$ is the vertex-disjoint union of the stars
$K_{1,n_i}$ with $n_i$ edges each, and similarly $F_2$. The statement
is the conjecture of [BEFRS78] p. 194 up to notation. The upper bound
$\hat R(F_1,F_2)\le\sum_{k=2}^{s+t}l_k$ is immediate, since
$\bigcup_{k=2}^{s+t}K_{1,l_k}\to(F_1,F_2)$ ([DJKR25] p. 3), so the content is
the lower bound. Stars with a single edge ($n_s=1$ or $m_t=1$) are allowed.

## wiki/problems/ramsey_theory/E0561/claims/2026_12_03_leshner.md

**Claim.** Robert Leshner claims the full two-graph formula in
[[problems/ramsey_theory/E0561/_index|Problem 561]]. Take $s,t\ge1$ and two
lists of leaf counts $n_1\ge\cdots\ge n_s\ge1$ and $m_1\ge\cdots\ge m_t\ge1$.
For the corresponding vertex-disjoint unions of stars $F_1$ and $F_2$, the
minimum number of edges in a graph whose every red-blue edge coloring contains
a red copy of $F_1$ or a blue copy of $F_2$ is

$$
\hat R(F_1,F_2)=\sum_{k=2}^{s+t}\max_{\substack{1\le i\le s,\;1\le j\le t\\i+j=k}}(n_i+m_j-1).
$$

The ranges include stars with one edge. The upper bound uses one host star
for each diagonal $i+j=k$. For the lower bound the proof uses induction on
families of shifted star forests, with a bound on the host graph's matching
number.
[Proof map](https://github.com/rleshner/erdos-561/tree/e295aeb88d59b15a0eeb2036712ea7d074a001fc#proof-map)

## library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/erdos_561.md

## Statement

For a natural number $s$ and $n:\{0,\ldots,s-1\}\to\mathbb N$, let $F(s,n)$
be the graph on the pairs $(i,a)$ with $0\le i<s$ and $0\le a\le n(i)$ in
which two distinct vertices are adjacent when they have the same first
coordinate and one of them has second coordinate $0$: the vertex-disjoint
union of the stars $K_{1,n(i)}$, centred at the vertices $(i,0)$. For graphs
$G$ and $H$ on finite vertex sets, $\hat R(G,H)$ is the least $e$ such that,
for some $N$, some graph $F$ on $\{0,\ldots,N-1\}$ has $e$ edges and, for
every subgraph $R$ of $F$, contains $G$ as a subgraph of $R$ or $H$ as a
subgraph of $F\setminus R$: every red-blue colouring of the edges of $F$ has a
red copy of $G$ or a blue copy of $H$. A copy is a subgraph, not necessarily
induced, and Lean's infimum of an empty set of natural numbers is $0$.

**Theorem.** For all $s,t\ge1$ and all weakly decreasing
$n:\{0,\ldots,s-1\}\to\mathbb N$ and $m:\{0,\ldots,t-1\}\to\mathbb N$ with
every value at least $1$,

$$
\hat R\big(F(s,n),F(t,m)\big)
=\sum_{k=2}^{s+t}\max\{n(i)+m(j)-1:(i+1)+(j+1)=k\}.
$$

With indices from $1$ this is the formula of Problem 561's modified Statement,
$\hat R(F_1,F_2)=\sum_{2\le k\le s+t}l_k$ with
$l_k=\max\{n_i+m_j-1:i+j=k\}$. Lean takes each maximum as a `Finset.sup`,
which is $0$ on an empty set, but every $k$ with $2\le k\le s+t$ has a pair
$(i,j)$ in range; and $n(i)+m(j)\ge2$, so the truncated subtraction of natural
numbers is exact.

The declaration, quoted from `Erdos561.lean` (MIT License) without its proof,
reads:

```lean
theorem erdos_561 :
    ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t →
    ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
      Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
      sizeRamsey
        (fromRel (fun (u v : Σ i : Fin s, Fin (n i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0)))
        (fromRel (fun (u v : Σ i : Fin t, Fin (m i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0))) =
        ∑ k ∈ Finset.Icc 2 (s + t),
          ((Finset.univ : Finset (Fin s × Fin t)).filter
            (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup
              (fun p ↦ n p.1 + m p.2 - 1) := by
```

It stands in the namespace `Erdos561`, under `open SimpleGraph Finset` and
`open scoped Classical`. `sizeRamsey` is Formal Conjectures' definition,
quoted from
`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean` at
commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` (Apache License 2.0):

```lean
noncomputable def sizeRamsey {α β : Type*} [Fintype α] [Fintype β]
    (G : SimpleGraph α) (H : SimpleGraph β) : ℕ :=
  sInf { m | ∃ (n : ℕ) (F : SimpleGraph (Fin n)),
    F.edgeSet.ncard = m ∧
    ∀ (R : SimpleGraph (Fin n)), R ≤ F →
      G.IsContained R ∨ H.IsContained (F \ R) }
```
