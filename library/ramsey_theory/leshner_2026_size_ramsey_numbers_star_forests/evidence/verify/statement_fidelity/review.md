---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 561 target"
desc: |
  The reviewer's report of 2026-12-04 on whether the Lean target of the
  Problem 561 formalization says what the claim page, the problem page and
  the card's result page say: verdict refutation-failed, the target found
  faithful on every point, and the problem found answered in full against
  the modified Statement.
created: 2026-12-04T04:56:36Z
updated: 2026-12-04T04:56:36Z
---

# Statement-fidelity review of the Problem 561 target

***

## Subject and independence

**Reviewer.** A fresh-context reviewer commissioned for this one assignment;
model Claude Opus 5.5. I took no part in writing the claim, the problem page,
the library card or the Lean development, and I had not seen the context in
which they were written. I worked in an isolated context that held only my
operating instructions and the assignment. I do not grade this report; a
distinct grader does.

**Date of examination.** 2026-12-04 (UTC), from shortly after the freeze time
below. All reading, all compiles and the writing of this report took place on
that day.

**Frozen subject.** The two files below, as frozen at 2026-12-04T04:19:53Z:

- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/mathematical_subject.md`:
  the problem's Statement, modified Statement, Notes and Formulation, the
  claim's Claim paragraph, and the theorem as the library card's result page
  states it;
- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/Challenge.lean`:
  the target `Erdos561.erdos_561`, its local notation `F(s, n)`, and its
  imports.

**External source.** The public repository `rleshner/erdos-561` at commit
`e295aeb88d59b15a0eeb2036712ea7d074a001fc`, on Lean and Mathlib `v4.33.1`,
read as the extracted, built copy the rebuild supplied. Paths below are
relative to that tree, to its package folder `.lake/packages/`, or to Lean's
source root.

**Claim scope and convention.** The claim is the Claim paragraph of the claim
page, read against the problem's modified Statement. The claim page records the
claim as full and has no Covers paragraph. The conventions are those the Lean
files fix in their definitions; the assignment adds none.

**Allowed material.** The assignment; the two frozen files; in the external
tree, `Challenge.lean`, `Solution.lean`, `Erdos561.lean`,
`.lake/packages/formal_conjectures/FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean`
and
`.lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/561.lean`;
the pinned Mathlib and Lean core sources for the names the target reaches; and,
at the corpus commit of 2026-12-04T04:19:53Z, `docs/verification.md` in full,
`docs/anatomy.md` sections "Tiers" and "Problems and claims", and
`docs/lean_authoring.md` sections "Statement fidelity and data discipline" and
"Statement fidelity and validation".

**Material actually read.**

- The assignment and the two frozen files, in full.
- External tree: `Challenge.lean`, `Solution.lean`, `Erdos561.lean`, and the two
  Formal Conjectures files named above, each in full. `Erdos561.lean` shows the
  proof of `erdos_561` and of two auxiliary lemmas; I saw that text and did not
  audit it.
- Mathlib, relative to `.lake/packages/mathlib/`:
  - `Mathlib/Combinatorics/SimpleGraph/Basic.lean`: `SimpleGraph.fromRel`,
    `SimpleGraph.fromRel_adj`, the `LE (SimpleGraph V)` instance and
    `le_iff_adj`, the `SDiff` instance `SimpleGraph.sdiff` and `sdiff_adj`,
    `SimpleGraph.edgeSet`;
  - `Mathlib/Combinatorics/SimpleGraph/Copy.lean`: `SimpleGraph.Copy`,
    `SimpleGraph.IsContained`;
  - `Mathlib/Combinatorics/SimpleGraph/Maps.lean`: `SimpleGraph.Hom`;
  - `Mathlib/Order/RelIso/Basic.lean`: `RelHom`;
  - `Mathlib/Order/Lattice/Nat.lean`: the `InfSet ℕ` instance, `Nat.sInf_def`,
    `Nat.sInf_eq_zero`, `Nat.sInf_empty`, `Nat.sInf_mem`, `Nat.sInf_le`;
  - `Mathlib/Data/Set/Card.lean`: `Set.ncard`;
  - `Mathlib/Data/Finset/Lattice/Fold.lean`: `Finset.sup`,
    `Finset.sup_empty`;
  - `Mathlib/Order/Monotone/Defs.lean`: `Antitone`;
  - `Mathlib/Order/Interval/Finset/Defs.lean`: `Finset.mem_Icc`.
- Lean core, relative to its source root: `Init/Prelude.lean`, the
  `LE (Fin n)` instance; `Lean/Elab/GuardMsgs.lean`, the options of
  `#guard_msgs`, to write my own check.
- The rule pages named under allowed material, in the sections named there. To
  find those sections I printed the heading lines of `docs/anatomy.md` and
  `docs/lean_authoring.md`; I read no other section.

**Whether the frozen subject stayed unchanged.** I read the two frozen files at
their paths in the corpus working tree on the examination date. The external
copy's `Challenge.lean` is byte-identical to the frozen `Challenge.lean`
(compared with `cmp`). The assignment allows no git command that would compare
the working tree with the freeze, so I made no such comparison.

**Exposure.** No search, web access or communication took place. Three facts
are disclosed for the grader's ruling; none carried text about the subject
beyond file names.

1. When I opened the assignment, the working environment placed the corpus's
   root agent-instruction file (`CLAUDE.md`) in my context, together with
   organization-wide agent guidance from outside the corpus. The corpus file
   holds general repository rules (layout, tooling, conventions, notes on the
   private copy). It names no problem, claim, card or development of this
   subject.
2. To check that the rebuild's temporary folder existed, I listed the entry
   names of the rebuild's working folder, which lies outside the corpus. The
   names include a grader's scratch folder, a fresh copy and an archive of it,
   a replay file, an axiom-printing file, an upstream folder and a tools
   folder. I opened none of them.
3. To check where to write, I listed the file names in the card's
   `evidence/verify/` folder: `_index.md` and `replay_receipt.md`. I opened
   neither.

**Independent code.**
`library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/util/FidelityChecks.lean`.
It imports `Challenge` and Mathlib only, reads the target's type and never its
proof (which `Challenge.lean` leaves as `sorry`), and proves the facts cited
below as items (A) to (H). Its `#print axioms` lines show that no check depends
on `sorryAx`. To rerun it, place a copy in a folder outside the external tree
and run, from the corpus root, in the rebuild's sandbox:

```sh
nice -n 19 sandbox-exec \
  -f library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/util/build.sb \
  -D WORK=<rebuild work folder> env TMPDIR=<rebuild work folder>/tmp \
  lake +v4.33.1 -d <extracted external tree> env \
  lean --root=<folder holding the copy> <folder holding the copy>/FidelityChecks.lean
```

On 2026-12-04 it exited with status 0, with no error or warning, and printed
exactly this (the `#guard_expr` and `#guard_msgs` checks print nothing when
they pass):

```text
Erdos561.erdos_561 : ∀ (s t : ℕ),
  1 ≤ s →
    1 ≤ t →
      ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
        Antitone n →
          Antitone m →
            (∀ (i : Fin s), 1 ≤ n i) →
              (∀ (j : Fin t), 1 ≤ m j) →
                (SimpleGraph.fromRel fun u v => u.fst = v.fst ∧ (↑u.snd = 0 ∨ ↑v.snd = 0)).sizeRamsey
                    (SimpleGraph.fromRel fun u v => u.fst = v.fst ∧ (↑u.snd = 0 ∨ ↑v.snd = 0)) =
                  ∑ k ∈ Finset.Icc 2 (s + t), {p | ↑p.1 + 1 + (↑p.2 + 1) = k}.sup fun p => n p.1 + m p.2 - 1
'Review561.target_type' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.sizeRamsey_eq_sInf' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.centre_adj' depends on axioms: [propext, Quot.sound]
'Review561.leaf_adj' depends on axioms: [propext, Quot.sound]
'Review561.antitone_iff' depends on axioms: [propext]
'Review561.filter_nonempty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.rhs_eq_one_indexed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.rhs_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.sizeRamsey_eq_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.rhs_K2_K2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.rhs_forest_K2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.rhs_2_2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review561.rhsZeroIndexed_forest_K2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The checks, each with an input that would make it fail:

- (A) `target_type`: the target's type equals, by `rfl`, the proposition
  written with my definitions `starF` (the notation `F(s, n)` as a definition)
  and `rhs` (the right-hand side). It fails if the notation or the formula
  differs from those definitions in any way that is not definitional.
- (B) The `#guard_expr` block in `namespace Erdos561`, under
  `open SimpleGraph Finset` and `open scoped Classical`: the statement text of
  the development's `Erdos561.lean`, elaborated afresh in that context, is
  alpha-equivalent to the challenge's type. The two `#guard_msgs` blocks after
  it show that the same guard fails when the filter's condition is written
  with indices from 0, and when the filter's decidability instance is the
  classical one.
- (C) `starF_adj`, `centre_adj`, `leaf_adj`: the adjacency of `F(s, n)`. They
  fail for any other graph on that vertex type, for instance one that also
  joins two leaves.
- (D) `antitone_iff`: `Antitone n` says `i ≤ j → n j ≤ n i` on the values of
  the indices. It would fail if the order on `Fin s` were not the order of
  values.
- (E) `filter_nonempty`, `sup_eq_lOne`, `rhs_eq_one_indexed`, `sub_exact`: for
  each `k` in the range the filtered set is nonempty, and the target's
  right-hand side equals the claim's sum written with indices from 1, for any
  sequences `N`, `M` on `ℕ` with `N (i + 1) = n i` and `M (j + 1) = m j`.
- (F) `rhs_pos`: under the target's hypotheses the right-hand side is at
  least 1.
- (G) `sizeRamsey_eq_sInf`, `sizeRamsey_eq_iff`: `sizeRamsey` is the infimum of
  the stated set, and for `e ≥ 1`, `sizeRamsey G H = e` holds exactly when some
  host graph with `e` edges arrows `(G, H)` and every arrowing host graph has
  at least `e` edges.
- (H) `rhs_K2_K2`, `rhs_forest_K2`, `rhs_2_2`, `rhsZeroIndexed_forest_K2`:
  kernel `decide` evaluations of the right-hand side: 1 for two single edges;
  5 for $F_1=K_{1,2}\cup K_{1,2}\cup K_{1,1}$ against one edge, which is the
  edge count of $F_1$, as the size Ramsey number of $(F_1,K_2)$ must be; and 10
  for $n=(3,1)$, $m=(2,2)$, matching $l_2=4$, $l_3=\max(4,2)=4$, $l_4=2$ by
  hand. The same sum with the condition read on indices from 0 gives 1, not 5,
  so this leg can fail. These are illustrations; every general fact rests on
  (A) to (G).

## Restatement

### The definitions, unfolded

- **`F(s, n)`.** The local notation of `Challenge.lean` stands for
  `SimpleGraph.fromRel r` on the vertex type `Σ i : Fin s, Fin (n i + 1)`, the
  pairs $(i,a)$ with $0\le i<s$ and $0\le a\le n(i)$, where
  $r(u,v)$ is "$u$ and $v$ have the same first coordinate and one of them has
  second coordinate 0". `SimpleGraph.fromRel r` has
  $\mathrm{Adj}(a,b)\iff a\ne b\wedge(r(a,b)\vee r(b,a))$
  (`Mathlib/Combinatorics/SimpleGraph/Basic.lean`). Since $r$ is symmetric,
  two vertices are adjacent exactly when they are distinct, have the same first
  coordinate, and one of them has second coordinate 0 (check C).
- **`SimpleGraph.sizeRamsey G H`**, for graphs on finite types, is the
  infimum in $\mathbb N$ of the set of $e$ for which some $N$ and some graph
  $F$ on `Fin N` satisfy: $F$ has $e$ edges (`F.edgeSet.ncard`, the number of
  unordered edges), and for every graph $R$ on `Fin N` with $R\le F$, either
  `G.IsContained R` or `H.IsContained (F \ R)`.
  - $R\le F$ means every edge of $R$ is an edge of $F$ (same vertex set).
  - $F\setminus R$ has the edges of $F$ that are not edges of $R$.
  - `G.IsContained R` is `Nonempty (Copy G R)`; a `Copy` is a graph
    homomorphism (a `RelHom` of the adjacency relations) whose vertex map is
    injective. So it says that $R$ has a subgraph, not necessarily induced,
    isomorphic to $G$.
  - The infimum on $\mathbb N$ is the least element of a nonempty set and is 0
    on the empty set (`Nat.sInf_def`, `Nat.sInf_empty`).
  - The `Fintype` arguments are not used in the body.
- **`Finset.sup s f`** on $\mathbb N$ folds $\max$ starting from
  $\bot=0$: it is $\max_{x\in s}f(x)$ when $s$ is nonempty and 0 when $s$ is
  empty (`Finset.sup`, `Finset.sup_empty`).
- **`Antitone n`** is $\forall a\,b,\ a\le b\to n(b)\le n(a)$, and $\le$ on
  `Fin s` compares values (Lean core's `LE (Fin n)`; check D).
- **`Finset.Icc 2 (s + t)`** is $\{k\in\mathbb N: 2\le k\le s+t\}$
  (`Finset.mem_Icc`).
- **`a - 1`** on $\mathbb N$ is truncated subtraction.

### The target in ordinary words

For all natural numbers $s,t\ge1$ and all functions
$n:\{0,\dots,s-1\}\to\mathbb N$ and $m:\{0,\dots,t-1\}\to\mathbb N$ that are
weakly decreasing and take only values at least 1: let $F_1$ be the graph on
the pairs $(i,a)$, $0\le i<s$, $0\le a\le n(i)$, in which two distinct pairs
are adjacent when they share the first coordinate and one of them has second
coordinate 0, and let $F_2$ be built in the same way from $t$ and $m$. Let
$S$ be the set of numbers $e$ such that some graph $F$ on $\{0,\dots,N-1\}$,
for some $N$, has exactly $e$ edges and, for every subgraph $R$ of $F$ on the
same vertices, either $R$ contains a copy of $F_1$ or the graph of the
remaining edges of $F$ contains a copy of $F_2$. Then the least element of $S$
(0 if $S$ is empty) equals
$$
\sum_{k=2}^{s+t}\ \max\{\,n(i)+m(j)\mathbin{\dot-}1:\
0\le i<s,\ 0\le j<t,\ (i+1)+(j+1)=k\,\},
$$
where the maximum of an empty set is 0 and $\dot-$ is truncated subtraction.

### The claim in my words

For all $s,t\ge1$ and all integers $n_1\ge\dots\ge n_s\ge1$ and
$m_1\ge\dots\ge m_t\ge1$, let $F_1$ be the vertex-disjoint union of the stars
$K_{1,n_1},\dots,K_{1,n_s}$ and $F_2$ that of $K_{1,m_1},\dots,K_{1,m_t}$.
Among all finite graphs in which every red-blue colouring of the edges has a
red copy of $F_1$ or a blue copy of $F_2$, the least number of edges exists and
equals $\sum_{k=2}^{s+t}\max\{n_i+m_j-1:1\le i\le s,\ 1\le j\le t,\ i+j=k\}$.
Stars with one edge ($n_i=1$ or $m_j=1$) are included.

## Findings on the claim

### The seven questions of section 2

1. **The star forests.** Faithful. The vertex type is the disjoint union over
   $i<s$ of $\{0,\dots,n(i)\}$. By check C the vertex $(i,0)$ is adjacent
   exactly to the $n(i)$ vertices $(i,b)$ with $b\ne0$, and a vertex $(i,a)$
   with $a\ne0$ is adjacent exactly to $(i,0)$. So component $i$ is the star
   $K_{1,n(i)}$ with centre $(i,0)$, two leaves are never adjacent, and no edge
   joins different components: the graph is the vertex-disjoint union of the
   stars. When $n(i)=1$ component $i$ is the single edge
   $\{(i,0),(i,1)\}=K_{1,1}$. The value $n(i)=0$, an isolated vertex, is
   excluded by the hypothesis $1\le n(i)$.
2. **The indexing.** Faithful. Lean's index $i_0\in\{0,\dots,s-1\}$ is the
   claim's $i=i_0+1\in\{1,\dots,s\}$, and likewise for $j$, so
   `(p.1.val + 1) + (p.2.val + 1) = k` is $i+j=k$ with $1\le i\le s$,
   $1\le j\le t$. `Finset.Icc 2 (s + t)` is the closed range
   $2\le k\le s+t$. Check E proves the summand equal to the claim's $l_k$ read
   with indices from 1, for every $k$. Check H shows that the reading with
   indices from 0 would give a different value.
3. **The maximum.** Faithful. `Finset.sup` on $\mathbb N$ is the maximum of a
   nonempty set and 0 on an empty one. For $2\le k\le s+t$ the set is never
   empty (check E): take $(i,j)=(1,k-1)$ when $k\le t$ and $(k-t,t)$
   otherwise. So the default 0 never enters.
4. **The subtraction.** Faithful. `n p.1 + m p.2 - 1` parses as
   $(n(i)+m(j))-1$. Under the hypotheses $n(i)+m(j)\ge2$, so the truncated
   difference is the true one (`sub_exact`).
5. **The order hypotheses.** Faithful. `Antitone n` is
   $n_1\ge n_2\ge\dots\ge n_s$ after the index shift (check D), and likewise
   for $m$. Given the order, `∀ i, 1 ≤ n i` is equivalent to $n_s\ge1$ and
   `∀ j, 1 ≤ m j` to $m_t\ge1$; they admit stars with one edge and exclude
   empty stars. `1 ≤ s` and `1 ≤ t` are
   $s,t\ge1$. The hypotheses are jointly satisfiable (for example $s=t=1$,
   $n=m=(1)$), so the target is not empty of content.
6. **The size Ramsey number.** Faithful, and the equation cannot hold through
   a default value.
   - *Host graphs.* The definition ranges over graphs on `Fin N` for every
     $N\ge0$. Every finite graph is isomorphic to one of these, and the edge
     count, the colourings and the copies transfer along the isomorphism, so
     the minimum over these hosts is the minimum over all finite graphs.
     Infinite hosts are not considered, as in the claim's "graph"; they would
     change nothing, since a host with finitely many edges can drop its
     isolated vertices and $F_1,F_2$ have none.
   - *Colourings.* A red-blue colouring of the edges of $F$ is the same thing
     as its red subgraph $R\le F$ on the same vertices; the blue edges form
     $F\setminus R$. Every $R\le F$ arises from exactly one colouring.
   - *Copies.* `IsContained` is the existence of an injective homomorphism:
     a subgraph, not necessarily induced, isomorphic to the graph.
   - *Two graphs, one per colour.* $F_1$ is sought in the red graph $R$ and
     $F_2$ in the blue graph $F\setminus R$, as the claim says.
   - *Default value.* If no host had the property the value would be 0. By
     check F the right-hand side is at least 1, and by check G an equation
     `sizeRamsey G H = e` with $e\ge1$ holds exactly when $e$ is attained by a
     host and is a lower bound for all hosts. So the target, if true, says
     that the true minimum exists and equals the right-hand side, and a
     default value can only make it false. The set is in fact nonempty: take
     $s+t-1$ disjoint stars with $n_1+m_1-1$ leaves each. In any colouring
     each star has at least $n_1$ red edges or at least $m_1$ blue edges, so
     at least $s$ stars have $n_1$ red edges or at least $t$ have $m_1$ blue
     edges, and that gives a red $F_1$ or a blue $F_2$.
7. **The statement as a whole.** Faithful. With items 1 to 6, the target says:
   for all $s,t\ge1$ and all weakly decreasing leaf counts at least 1, the
   least number of edges of a finite graph every red-blue colouring of which
   has a red copy of $F_1$ or a blue copy of $F_2$ exists and equals
   $\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1)$. The parameter range is exactly
   the claim's: no case the claim covers is missing, and none is added.

### The rows of the table

- **The Claim paragraph, against `Erdos561.erdos_561`.** The target states it
  faithfully: same objects (vertex-disjoint unions of stars with the given leaf
  counts), same quantifiers and hypotheses ($s,t\ge1$, weakly decreasing,
  every leaf count at least 1), same number (the two-graph size Ramsey number,
  red $F_1$ or blue $F_2$), same constants and formula. The sentence "The
  ranges include stars with one edge" is true of the target (item 1). The
  sentence "Robert Leshner claims the full two-graph formula" is true of the
  target as to its content; who claims it is not under review. The two
  sentences on the upper and lower bound describe the route of the proof, not
  the statement; proof text is outside this review, and I give no finding on
  them.
- **The theorem as the library card's result page states it, against the same
  target.** Faithful. Its description of `F(s, n)`, of $\hat R(G,H)$, of
  copies and of the empty infimum agrees with items 1 and 6. Its theorem
  agrees with the target. Its remarks that `Finset.sup` is 0 on an empty set
  but every $k$ in range has a pair, and that $n(i)+m(j)\ge2$ makes the
  subtraction exact, are true (items 3 and 4). Its quotation of
  `erdos_561` is byte-identical to lines 104 to 118 of `Erdos561.lean`, its
  quotation of `sizeRamsey` is byte-identical to lines 43 to 48 of
  `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean` in
  the tree's Formal Conjectures package, and the declaration does stand in
  `namespace Erdos561` under `open SimpleGraph Finset` and
  `open scoped Classical` (lines 9 to 13). The phrase "for every subgraph $R$
  of $F$" means a subgraph on the same vertex set, which is harmless: a
  subgraph on fewer vertices gives the same red and blue edge sets as one on
  all of them. I could not check the Formal Conjectures commit the page names,
  since the package manifest is outside my read set (see Verdict and
  grading).
- **The problem page's modified Statement, against the same target.**
  Faithful, by item 7: the modified Statement's $\hat R(G_1,G_2)$ is the
  two-graph number of item 6, and its $F_1,F_2$, ranges and $l_k$ are those of
  items 1 to 5.

### Scope, in place of the Covers paragraph

The target answers the question as the problem page poses it **in full**.

- *What the Statement asks.* It defines only the one-graph size Ramsey number
  $\hat R(G)$, the least edge count of a graph every 2-colouring of which has
  a monochromatic copy of $G$, and then asks to prove
  $\hat R(F_1,F_2)=\sum_{2\le k\le s+t}l_k$, a two-argument number it never
  defines.
- *How the modified Statement differs.* It replaces the definition sentence by
  the two-graph number $\hat R(G_1,G_2)$, red $G_1$ or blue $G_2$, and changes
  nothing else.
- *What the Notes and the Formulation say.* The Notes say the
  erdosproblems.com wording leaves $\hat R(F_1,F_2)$ undefined, that the
  source [BEFRS78] fixes the two-graph form and states its conjecture for it,
  that $\hat R(G)$ is the case $G_1=G_2=G$, and that every result the page
  records is about the two-graph number. The Formulation says the unions are
  vertex-disjoint, the statement is the conjecture of [BEFRS78] up to
  notation, the upper bound is immediate so the content is the lower bound,
  and stars with one edge are allowed.
- *What the target gives.* The modified Statement, in full, for every
  parameter it allows. The Statement as worded is defined only when
  $F_1=F_2$; there "a red $G$ or a blue $G$" is "a monochromatic $G$", so
  $\hat R(G)=\hat R(G,G)$, and the target with $t=s$ and $m=n$ gives that
  case. Nothing that the Statement's own words define is left out. The claim
  page's record of the claim as full is accurate.

### Sentences of the claim

I propose no change to any sentence of the claim or of the result page.

### Further observations, no defect

- `Challenge.lean` differs from the Formal Conjectures file
  `FormalConjectures/ErdosProblems/561.lean` in the tree only in its header
  comment, its imports and the two left-out attributes, as its header says
  (compared with `diff`). Its theorem docstring repeats the erdosproblems.com
  wording, with the one-graph definition; its formal statement uses the
  two-graph `sizeRamsey`, which is the modified Statement's reading. The
  docstring is not part of the target.
- `Solution.lean` declares nothing and imports `Erdos561`; its remark that
  `Erdos561.lean` declares the theorem at line 104 is true.
- `Erdos561.lean` writes the target with the notation `F(s, n)` expanded by
  hand; check B shows that its text, in its own namespace and opens, elaborates
  to the challenge's type.

## Checklist

### Erdos audit checklist

- **Quantifiers and scope.** Pass. Both claim and target quantify over all
  $s,t\ge1$ and all admissible leaf counts; there is no "almost all", no
  eventual statement and no limit. Boundary cases are inside: $s=1$ or $t=1$,
  leaf counts equal to 1, and the end values $k=2$ and $k=s+t$, whose only
  pairs are $(1,1)$ and $(s,t)$.
- **Circularity.** Pass for the statement: the hypotheses are only parameter
  ranges, none equivalent to the conclusion. Proof circularity is the kernel
  record's question and is not reviewed here.
- **Model and convention changes.** Pass. Each substitution of a Lean object
  for a mathematical one has its transfer shown: functions on `Fin s` for
  lists (items 2, 5), graphs on `Fin N` for finite graphs and $R\le F$ for
  colourings (item 6), `Copy` for copies (item 6), `sInf` for the minimum
  (check G), `Finset.sup` for the maximum (check E), truncated subtraction
  (item 4).
- **Finite and statistical overreach.** Pass. The `decide` evaluations of
  check H are cited only as illustrations; every general fact is proved for all
  parameters.
- **Uniformity.** Not applicable: the claim is an exact equation for each
  parameter choice, with no constant, error term or exchange of limits.
- **Extremal conclusions.** Pass. The size Ramsey number is checked as an
  infimum in its own units, edges: check G with check F shows the infimum
  attained and minimal, and item 6 shows the set nonempty. The maximum is over
  a nonempty finite set (check E).
- **Consequences and composition.** Pass. There is no Covers paragraph. The
  consequence sentences of the result page ("every $k$ … has a pair", "so the
  truncated subtraction … is exact") are checked separately (items 3, 4). The
  link from the development's theorem to the challenge's type is a premise
  taken from the mechanical record (see Premises), supported but not replaced
  by check B.
- **Computation.** Pass. My checks use exact natural-number arithmetic and
  kernel evaluation; any failing check is an error and makes Lean exit with a
  nonzero status; each leg's failing input is named above.
- **Reproduction.** Pass. The subject carries no rerun instruction of its own.
  My rerun command is given above with its output; the compile re-elaborates
  every check from source against the built tree.
- **Source and verdict fidelity.** Pass, with one limit. The result page's
  quotations match their sources byte for byte, and `Challenge.lean`'s header
  account of its changes is accurate. The Formal Conjectures commit named on
  the result page and in `Challenge.lean` could not be checked within my read
  set. The subject quotes no verifier.

### Shared canonical failure modes

- **"Almost all" upgraded to "all".** Not present: the claim and the target
  both say "all".
- **Induction that presupposes termination.** Not applicable: no induction
  appears in the statement, and the proof is not reviewed.
- **Probabilistic or averaging heuristics presented as proofs.** Not
  applicable: none appears.
- **Circular use of a statement equivalent to the claim.** Not present: see
  Circularity above.
- **Exceptional sets dropped from density arguments.** Not applicable: no
  density argument; the boundary cases are inside the target (see Quantifiers
  and scope).
- **Finite verification cited as more than base-case coverage.** Not present:
  see Finite and statistical overreach above.
- **Convergence of a relaxed or averaged system standing in for the actual
  objects.** Not applicable: no relaxed system; the Lean objects are shown to be
  the actual ones.

### Named patterns

- **Model-class transport instead of entailment.** Not applicable: no axiom
  system or certificate class is classified. The analogous risk here, a Lean
  object that only resembles the mathematical one, is met by proved
  equivalences (checks A, C to G), not by likeness of formulas.
- **Uniformity over an infinite family asserted from finitely many
  instances.** Not present: checks C to G are proved for all parameters; check
  H is illustration only.
- **Extremal claims are audited in the claim's own units.** Pass: see Extremal
  conclusions.
- **Consequence sentences are claim surfaces.** Pass: each consequence sentence
  was checked on its own (items 3 and 4; "The ranges include stars with one
  edge", item 1). The proof-route sentences are outside the remit.
- **Carry hypotheses actually used by a quantified argument.** Pass: the target
  carries every hypothesis of the claim, and none is unsatisfiable.
- **A composition inherits its unproved premises.** Pass with a named premise:
  the only composition is "the development proves a theorem of the type
  `Challenge.lean` writes", taken from the mechanical record as the assignment
  states.
- **Reproducibility notes are claims.** Pass: the subject has none of its own
  except `Challenge.lean`'s account of its changes, which I checked; my own
  rerun line is given with its output.
- **Verifier quotations are claims.** Not applicable to this reviewer: the
  subject quotes no verifier, and the grader makes this check.
- **Verdict words spelled in full.** Pass: the verdict below is written in
  full.
- **Certified-bracket functions fail loudly.** Not applicable: no numeric
  bracketing routine.
- **A harness leg with no failing input is decoration.** Pass: each check names
  the input on which it fails, and check B includes two guards that are shown
  to fail on wrong inputs.
- **A gate that reads caches instead of re-running is defective.** Pass with a
  note: my checks are re-elaborated from source at each compile. They read the
  compiled `Challenge` and Mathlib modules of the rebuilt tree. Check B
  compares the compiled challenge type with the same text elaborated afresh,
  so a compiled challenge out of step with its source would have failed it.

## Weakest steps

1. **The development's theorem has the challenge's type.** I may not import
   `Erdos561` or read its other modules, so I cannot compare the two
   constants myself. What I can derive: `Erdos561.lean` lines 104 to 118 are
   the challenge's statement with the notation written out, and check B shows
   that this text, elaborated under the development's namespace and opens,
   gives exactly the challenge's type. In particular, `open scoped Classical`
   does not change the filter's decidability instance, since the instance for
   equality on $\mathbb N$ outranks the low-priority classical one; the second
   negative guard shows that a classical instance would have been detected.
   What check B cannot see is a declaration of the development's own, such as
   an `Erdos561.sizeRamsey`, that would capture a name. Comparator checks
   constants by name and type, so such a capture would make the types differ;
   this case rests on the mechanical record, as the assignment provides.
2. **Hosts on `Fin N` and colourings as subgraphs.** If $F'$ is any finite
   graph on a set $V$ with $|V|=N$, a bijection $\varphi:V\to\{0,\dots,N-1\}$
   carries $F'$ to a graph $F$ on `Fin N` with the same number of edges. A
   subgraph $R\le F$ corresponds to $\varphi^{-1}(R)\le F'$ and
   $F\setminus R$ to $F'\setminus\varphi^{-1}(R)$, and a copy of $F_1$ in one
   composes with $\varphi^{\pm1}$ to a copy in the other. So $F$ arrows
   $(F_1,F_2)$ exactly when $F'$ does, and the two minima agree. Colourings and
   red subgraphs correspond one to one, since each edge of $F$ is in exactly
   one of $R$ and $F\setminus R$.
3. **No default value carries the equation.** Two defaults could enter: the
   empty infimum and the empty `Finset.sup`. The second never enters (check E).
   For the first, check F gives a right-hand side $e\ge1$, and check G shows
   that `sizeRamsey G H = e` with $e\ge1$ forces the defining set to be
   nonempty (an empty set gives 0), puts $e$ in it, and makes $e$ a lower bound
   for it. So a true target says exactly what the claim says about the
   minimum.

## Strongest attack

The strongest attack was that the target could be true, or could be about a
different number, for a reason the claim does not state: through Lean's
default values, through the shift from indices starting at 0, or through the
development's classical context changing a term. Each part failed.

- Defaults: the infimum is shown attained and minimal (checks F and G), and
  every maximum is over a nonempty set (check E).
- Indexing: the summands are proved equal to the claim's $l_k$ with indices
  from 1 for every $k$ (check E), and the evaluations of check H distinguish
  the correct reading from the reading with indices from 0 (5 against 1).
- Context: the development's statement text, elaborated under its own opens,
  is alpha-equivalent to the challenge's type, and the check is shown to fail
  on the two nearby wrong terms (check B).

I also tried the scope: that the target answers the modified Statement but not
the problem as posed. It failed, since the Statement's own definition gives
meaning only to the case $F_1=F_2$, which the target contains (Scope above). I
found no defect and no witness.

## Premises

- **Consumed corpus claims.** None. The subject names no native claim (no
  L-number), and the target rests on no corpus claim. No ledger reading was
  needed, and no batch order applies.
- **Explicit assumption.** That the supplied Lean files are the files of the
  external repository `rleshner/erdos-561` at commit
  `e295aeb88d59b15a0eeb2036712ea7d074a001fc`. A separate mechanical record
  compares them; it is not under review here.
- **Premise from the mechanical record.** That the development's theorem
  `Erdos561.erdos_561` has the type `Challenge.lean` writes, and that the
  compiled modules of the rebuilt tree are built from the sources I read. The
  assignment states the first as a fact of a record not under review; check B
  supports it as far as my read set allows (Weakest steps, item 1).
- **External interfaces and reading depth.**
  - Formal Conjectures, `SimpleGraph.sizeRamsey`
    (`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean`):
    definition read in full.
  - Mathlib: `SimpleGraph.fromRel`, `SimpleGraph.fromRel_adj`, the order on
    `SimpleGraph` and `le_iff_adj`, `SimpleGraph.sdiff` and `sdiff_adj`,
    `SimpleGraph.edgeSet`, `SimpleGraph.Hom`, `RelHom`, `SimpleGraph.Copy`,
    `SimpleGraph.IsContained`, the `InfSet ℕ` instance, `Nat.sInf_def`,
    `Nat.sInf_eq_zero`, `Nat.sInf_empty`, `Nat.sInf_mem`, `Nat.sInf_le`,
    `Set.ncard`, `Finset.sup`, `Finset.sup_empty`, `Antitone`,
    `Finset.mem_Icc`: definitions and statements read in the files listed
    under Subject and independence; proofs not read.
  - Lean core: the `LE (Fin n)` instance, read.
  - Lemmas my checks use without my reading their source (`Finset.le_sup`,
    `Finset.sup_le`, `Finset.single_le_sum`, `le_csInf`, `Sigma.mk.inj_iff`,
    `Fin.ext`, `Finset.sum_congr`, `Set.eq_empty_or_nonempty`): their use is
    checked by Lean in compiling the checks; no finding rests on reading them.

## Verdict and grading

**Verdict: refutation-failed.** The target `Erdos561.erdos_561`, read with the
definitions it unfolds to, states the Claim paragraph, the theorem as the
library card's result page states it, and the problem's modified Statement
faithfully, for exactly the pairs of star forests the claim covers. It answers
the problem as the problem page poses it in full. I propose no change to any
sentence.

**Limitations.**

- This review reads statements only. It does not assess whether the proof is
  correct, whether the formula is true, or the two sentences of the claim that
  describe the proof's route.
- That the development's theorem has the challenge's type rests on the
  mechanical record. My read set excludes the development's other modules, so
  check B could not rule out a name captured by a declaration of the
  development's own.
- I could not check the Formal Conjectures commit named on the result page and
  in `Challenge.lean`'s header, because the package manifest is outside my read
  set. The quoted text matches the file in the built tree.
- I could not check that the frozen files were unchanged between the freeze
  time and my reading, since the assignment allows no git command for it.
- The exposures disclosed under Subject and independence carried no text
  about the subject; their materiality is the grader's to rule on.
