---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/erdos_561
title: "erdos_561: the size Ramsey number of two star forests"
desc: |
  For star forests F_1, F_2 of s, t >= 1 stars with n_1 >= ... >= n_s >= 1 and
  m_1 >= ... >= m_t >= 1 leaves, the size Ramsey number of (F_1, F_2) is the
  sum over 2 <= k <= s + t of max{n_i + m_j - 1 : i + j = k}; stated in Lean,
  its proof rebuilt and replayed in the kernel here on 2026-12-04.
created: 2026-12-04T02:48:29Z
updated: 2026-12-04T04:57:48Z
---

***

**Source.** `theorem erdos_561` in `Erdos561.lean` of the development on the
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/_index|source card]],
at line 104; its statement runs to line 118 and its proof to line 139.

**Read status.** Claims checked, for the statement: it was read clause by
clause on 2026-12-04 against Formal Conjectures' statement of the problem and
its definition of `sizeRamsey`. The proof was not read; it was rebuilt,
checked by Comparator and replayed in the kernel here on 2026-12-04
([[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/replay_receipt|replay receipt]]).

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

**What it rests on.** Mathlib at the commit of its tag `v4.33.1`, for
`SimpleGraph.fromRel`, `SimpleGraph.IsContained`, `Antitone` and the finite
sums, maxima and intervals; and Formal Conjectures' `SimpleGraph.sizeRamsey`
above, which `Erdos561/Core/Defs.lean` imports at line 3. The development
defines none of these names itself. The statement is Formal Conjectures'
`Erdos561.erdos_561` at the same commit, with that file's local notation
`F(s, n)` written out; the
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/_index|evidence folder]]
holds that statement as the challenge against which Comparator is to check
the theorem.

**Proof pointer.** By the README's map, `erdos_561_upper_bound`
(`Erdos561/Core/UpperBound.lean`, line 299) gives the upper bound, and
`shiftFam_k0_edge_lower_bound_of_step3` (`Erdos561/Gap3/Core/ShiftFamK0.lean`,
line 96), with the dispatcher `shiftFam_step3_k0` (`Erdos561.lean`, line 20),
gives the lower bound through the branches under `Erdos561/Gap2/` and
`Erdos561/Gap3/`. None of it was read here.

## Standing

Accepted as formalized. On 2026-12-04 the proof was rebuilt at its own
toolchain, Comparator accepted it against the challenge, its dependency
closure was replayed in the kernel from an empty environment, and its axioms
are `propext`, `Classical.choice` and `Quot.sound`
([[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/replay_receipt|replay receipt]]).
A graded statement review found the challenge's statement faithful to the
statement above
([[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/grade|grade]]).
The proof was not read, and the acceptance confers no tier.

## Bears on

- [[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]]: the formula of
  the modified Statement, for every pair of star forests, stars with one edge
  included; the claim on the problem is accepted on the replay and the
  statement review.
