---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/report
title: "Problem 736 — whole-statement fidelity"
desc: |
  Review for Problem 736. The review finds a full negative answer in each
  arbitrary universe. The stronger target gives a graph of chromatic number
  aleph one. Any graph whose finite subgraphs occur in it has chromatic number
  at most the continuum. This excludes the successor of the continuum. The
  reading uses ordinary subgraphs and makes no claim about retaining a chosen
  witness when moving to a larger universe.
created: 2026-12-22T03:59:19Z
updated: 2026-12-22T03:59:19Z
---

# Problem 736 — whole-statement fidelity

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the subject on
2026-12-22 at 03:46–03:48 UTC. It was frozen at 03:43:02 UTC that day.
The charge was to find a reading
on which either Lean target misses the stated result or leaves part of the
problem unanswered. This was a fresh, isolated review with no role in the
construction of the statements or proofs. The only review material allowed
and read was the frozen subject sheet, the guide from `docs/verification.md`,
and the two comparison files identified below. I read the supplied text
unchanged. I received no author advocacy, prior verdicts or other excluded
material and made no outside search. The reasoning is entirely mathematical
and appears below.

The subject sheet supplies these repository locators.

- `wiki/problems/graph_coloring/E0736/_index.md`, lines 26–28, asks the question.
- `wiki/problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`,
  lines 39–43, states the counterexample and the successor-cardinal consequence.
- Under `library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/`,
  `theorem_1_1.md`, lines 17–21, specifies the graph and embedding convention.
  `evidence/assets/comparator/Challenge.lean`, lines 18–60, is the reviewed
  Lean module. `evidence/assets/comparator/comparator.json`, lines 2–8,
  selects `Erdos736.erdos_736` and `Erdos736.full_solution` from module
  `Erdos736` against module `Challenge`. The sheet locates the corresponding
  declarations at lines 1899–1902 and 1884–1886 of the external
  `Erdos736.lean`, respectively. Those source lines were outside this reading.

## Restatement

Use simple undirected graphs. Write $A(H,G)$ when every finite graph that
occurs in $H$ also occurs in $G$, up to an injection preserving edges.
Allow extra edges between image vertices. Let $\chi$ be the least cardinal
of a palette admitting a proper vertex coloring.

- **`erdos_736` (49–53).** At arbitrary universe $u$, the following universal
  assertion is false. For every vertex type $V$ and graph $G$ on it, if
  $\chi(G)=\aleph_1$, then for every cardinal $m$ there exist a vertex type
  $W$ and graph $H$ on it with $\chi(H)=m$ and $A(H,G)$. Here $V,W$, the
  finite test types and the representatives of $m$ are in universe $u$.
  Classically, there is some eligible $G$ and some $m$ for which no such $H$
  exists. The negation covers the entire universal statement. It does not
  assert failure for every eligible $G$.
- **`full_solution` (55–58).** At arbitrary $u$, there exist $V$ and one
  graph $G$ on $V$ with $\chi(G)=\aleph_1$ such that for every $W$ and every
  graph $H$ on $W$ in that universe, $A(H,G)$ implies
  $\chi(H)\le 2^{\aleph_0}$. There is no upper bound on the size of $W$
  within that range, no prior colorability requirement on $H$, and no
  dependence of $G$ on $H$.

## Weakest steps

### 1. Which finite graphs are tested?

`ContainsCopy` (46–47) takes the host first. Its function has domain the
whole vertex type of the second graph. Injectivity includes isolated vertices,
and the one-way implication on adjacency allows an image nonedge to become
an edge. Thus in line 52 the premise puts $F$ in $H$ and the conclusion puts
that same $F$ in $G$, possibly by a different injection. The binder
`[Fintype U]` supplies a finite enumeration. Every finite type admits one,
and the predicate does not depend on which one. Relabeling by a finite ordinal
also suffices to test any finite isomorphism type.

`FiniteAgeIncluded H G` (38–41) appears to test only induced restrictions.
The two implications settle whether this changes the conclusion.

- Assume line 52's transfer for all finite $F$. Given any finite vertex set
  $s$ of $H$, take the graph on its subtype whose edges are precisely the
  $H$-edges of its elements. This finite graph embeds in $H$ by inclusion.
  Its copy in $G$ is exactly the map required at lines 40–41.
- Conversely let $e$ copy a finite $F$ into $H$. Its entire image is a
  finite vertex set $s$. Apply lines 40–41 to $s$ and compose the resulting
  map with $e$ corestricted to $s$. Both maps are injective. Each $F$-edge
  is an $H$-edge on $s$ and hence a $G$-edge. Extra $H$-edges on $s$ cause
  no problem, even if $F$ omits them.

For example a three-vertex path passes both tests against a triangle, where
an induced embedding would fail. Two isolated vertices cannot map to one
vertex, where a plain graph homomorphism would succeed. The empty test has
the empty injection. No compatibility between copies for different finite
sets is imposed. Thus both tests express ordinary finite subgraph inclusion,
with neither an induced-copy condition nor a single global embedding.

### 2. Does the infimum count colors correctly?

At lines 43–44, `#C = κ` counts the entire palette and
`Nonempty (G.Coloring C)` asks for existence of a proper coloring. Giving
each vertex its own color works by looplessness. Thus the set has a member
$|V|$ and is bounded below by zero. Cardinals are well ordered under choice,
so the infimum is a member and is the minimum, even for infinite graphs.
Unused colors cannot inflate this minimum. Even with a palette in a larger
universe, quotienting $V$ by equality of colors gives a palette in the
original universe in bijection with the colors used. Adjacent vertices lie
in distinct classes. Hence larger palettes cannot reduce the minimum. A graph on
no vertices has minimum zero and a nonempty edgeless graph has minimum one.
In particular the equalities at lines 50–51 and 56 specify exact cardinals.
Neither vertex set has an imposed upper size bound of $\aleph_1$.

### 3. Does the advertised cardinal actually refute the question?

Take the $G$ asserted at lines 55–57 and set
$m=(2^{\aleph_0})^+$. This is the **cardinal successor**, strictly larger
than the continuum. Adding one by cardinal addition would fail. The successor
is available at the same universe level since the power set of a set of size
$2^{\aleph_0}$ already has strictly larger cardinality and lies at that level.
If the universal assertion under the negation held, it would give $H$ with
$\chi(H)=m$ and the line 52 transfer. Step 1 gives the premise of line 57.
The resulting $m\le 2^{\aleph_0}$ is impossible. This checks the consequence
in the claim separately. The negative answer alone would not supply this
specific bound or witness cardinal. No continuum hypothesis is used.

## Strongest attack — could the witness change with the universe?

Lines 34, 38–39 allow two universe levels for the auxiliary predicate, but
both theorem headers use only $u$. One might object that a fixed $G$ works
only because a violating $H$ is too large, and that raising $u$ merely changes
$G$. Within the usual universe-relative reading of set mathematics, the
quantifiers match exactly. In particular no fixed finite, countable, or
continuum-sized cutoff is imposed on $H$. Instantiating the statement at a
larger level **alone** would not establish a cross-universe assertion for a
previously chosen witness.

There is also a way to test the changing-witness objection in an ambient
set interpretation allowing a common universe for any specified set of data.
Code all finite graphs on finite ordinals by natural numbers. The possible
collections of codes occurring in eligible graphs form a set of subsets of
$\mathbb N$. If every such collection failed the bound in the ambient
interpretation, for each realized collection choose one violating $H$.
This needs only set many choices, by first taking witnesses of least possible
rank for each collection and then choosing from those sets. Put this family
in one common universe, with the usual full subsets and function spaces.
The witness $G$ there realizes one of the collections. The corresponding
$H$ is already there, and its finite-copy condition depends on $G$ only
through that collection. Finite copies and colorings by at most the continuum
are absolute here since the relevant functions between the given sets are
available. This contradicts line 57. Thus in that interpretation the proposed
escape by varying $G$ cannot defeat the existential conclusion. This
argument does not assume ZFC proves the existence of arbitrarily large
Grothendieck universes.

## Checklist

These findings concern both statement translations, including their relation
to the consequence in the claim.

| Item | Finding |
| --- | --- |
| Quantifiers and scope | The outer negation and the existential witness have the scopes restated above. All finite tests and all cardinals at the stated level are included, with no exceptional set or eventual qualification. |
| Circularity | No definition assumes a counterexample. The implication between targets is conditional on the stronger statement. No induction is used here. |
| Model and convention changes | The two directions in step 1 justify the change of test family. The universe qualification is addressed above. No averaged or relaxed graph stands in for the given graph. |
| Finite and statistical overreach | No sampling, statistical inference or inference from finitely many examples. The equivalence works for arbitrary finite tests. |
| Uniformity | The same continuum bound and the same witness apply to all qualifying graphs at each level. No limit or sum is involved. |
| Extremal conclusions | Step 2 checks attainment in cardinal units. The upper bound asserts no sharpness. |
| Consequences and composition | Step 3 checks the successor choice, exact equality and transfer premise together. |
| Computation | Inapplicable. No numerical estimate, certificate, cutoff or test harness supports the reading. |
| Reproduction | Inapplicable. No rerun, cached result or build is relied on. |
| Source and verdict fidelity | The three frozen mathematical excerpts were compared directly to both selected headers. No prior verdict or proof claim is being certified. |

## Premises and limits

I use classical set mathematics with choice and the standard meanings of
the Mathlib vocabulary imported at lines 18–32. In particular
`SimpleGraph` is symmetric and loopless, `Coloring` separates adjacent
vertices, `ℵ₁` is the first uncountable cardinal and `𝔠` is the continuum.
I read all three local definitions. The imported implementations were not
part of the extraction. Neither target is assumed true for the fidelity
judgment. No local ledger claim or outside literature theorem is consumed
as a proof premise.

The challenge uses placeholders at lines 53 and 58. The configuration's empty
`definition_names` list and permitted axioms (lines 8–13) supply no evidence
that solution definitions agree or that proofs passed replay. I did not
inspect the solution, toolchain or proof dependencies, build anything, or
check axioms. The ZFC wording describes the intended classical mathematical
setting. Neither header is a formal assertion of derivability from the ZFC
axioms, and importing ZFC modules does not establish that metatheoretic claim.

## Fidelity verdict

**Full negative answer under the ordinary universe-polymorphic reading.**
`Erdos736.erdos_736` negates exactly the proposed universal assertion.
`Erdos736.full_solution` states the stronger counterexample of the result
page and implies the specified failure at the successor of the continuum.
I found no mismatch in the two translations. This finding concerns statement
fidelity only.
