---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/report
title: "Problem 883 statement fidelity"
desc: |
  Review of statement fidelity for Problem 883.
created: 2026-12-22T04:25:26Z
updated: 2026-12-22T04:25:26Z
---

# Problem 883 statement fidelity

***

## Subject and independence

I reviewed both complete theorem statements as an independent mathematical
reviewer (GPT-6) in a fresh context. I had no role in writing the challenge,
the formalization or the result pages. The subject was frozen at
2026-12-22T03:54:18Z and examined at 2026-12-22T04:00Z. I was restricted to
the supplied frozen files. I read the unchanged mathematical extracts,
the challenge and its selection file, and the
supplied `docs/verification.md` (especially “A separate Lean formalization”,
items 5 and 7). I received no author reasoning or earlier verdicts and used
no outside search, checkout, proof files or builds. All checks are mathematical
and appear below.

The problem directory is `wiki/problems/extremal_graph_theory/E0883/`.
I compared `_index.md` lines 30–69 (Statement and modified Statement) and
83–85 (Formulation) with the two claim extracts and result pages identified
below. The source card directory is
`library/extremal_graph_theory/hamilton_2026_erdos883_lean/`.
Paths to its results and assets below are relative to that directory.

`evidence/assets/comparator/comparator.json` lines 2–8 select both declarations
from module `Challenge` against `Erdos883.Main`. I read
`evidence/assets/comparator/Challenge.lean` in full. The supplied source
locators in `evidence/assets/erdos_883_formalization.tar.gz` are
`Erdos883/Main.lean` lines 45–50 and 54–59 respectively. The supplied project
metadata identifies `lean-toolchain` (Lean 4.33.1), `lakefile.toml` and
`lake-manifest.json`. I did not inspect that archive or those files.

## Common hypotheses and graph

In `Challenge.lean` lines 39–41 and 47–49 the same restrictions apply.
Every subset of the finite interval $[1,n]$ of integers corresponds to a
`Finset ℕ` contained in `Finset.Icc 1 n`, and conversely. Both endpoints
are included, equality of sets is allowed and cardinality counts each vertex
once. Write

$$
T(n)=\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor.
$$

Each division is natural division. Since $\lfloor n/6\rfloor\le
\lfloor n/3\rfloor$, subtraction cannot truncate a negative difference.
Both implications require $T(n)<|A|$. Equality matters. The multiples of
2 or 3 in the interval number exactly $T(n)$ by inclusion-exclusion.
Their graph splits into two independent sets, the evens and the remaining
multiples of 3. It has no triangle, which both conclusions require for
$n\ge6$ and $\ell\ge1$ when applicable.

Lines 34–36, 43 and 51 give the graph on precisely $A$. The simple graph
formed from `Nat.Coprime` excludes the diagonal, even at 1. Symmetrizing
coprimality preserves it since $\gcd(x,y)=\gcd(y,x)$. Inducing on the set
coerced from $A$ restricts both endpoints and keeps exactly those edges
between distinct members with gcd one.

## Part i — odd cycles

**Restatement.** `Erdos883.erdos_883.parts.i` (lines 38–43) says that for
every natural $n$, every $A\subseteq[1,n]$ of size above $T(n)$ and every
odd integer $3\le L\le\lfloor n/3\rfloor+1$, there exists a simple cycle
of length $L$ in this graph.

**Boundary and witness checks.** At $n=0$ the interval is empty and the
strict size test fails. This reconciles the natural domain with $n\ge1$ in
`claims/2026_10_12_jentges.md` lines 34–38. Writing $n=3q+r$ with
$0\le r<3$ gives $L\le n/3+1$ exactly when $L\le q+1$ for integral $L$.
No length is required through $n=5$. At $n=6$ the triangle is already
required. There is no eventual qualifier on $n$.

Lines 22–28 expand membership to oddness and a closed walk based at some
vertex with `IsCycle` and exactly $L$ edges. The cycle condition excludes
repeated vertices except the closing return. Conversely, traversing a simple
$L$-cycle once gives such a walk. The extra oddness test repeats the
hypothesis. All simple cycles of a given length are isomorphic as cycle
graphs, so a witness for each length suffices.

**Strongest attack.** A closed trail of odd length can repeat a vertex
before returning to the start for the last time. Take $n=18$,
$A=[1,13]$, so $T(n)=12$. The seven edges of
$1,2,3,1,4,5,7,1$ are distinct coprime pairs, yet the early return to 1 violates
`IsCycle`. The genuine walk $1,2,3,4,5,6,7,1$ qualifies despite chords such
as $1$–$3$. The host is induced on $A$, while the cycle may omit host edges.
Witnesses may also overlap. Requiring disjoint cycles of lengths 3, 5 and 7
would consume 15 vertices here. The existential walk lies inside the
quantifier on length, with no such joint restriction.

**Finding.** This matches `erdos_883_parts_i.md` lines 18–22, the claim
above and the full original first question. It implies the modified first
question, whose eventual qualifier would leave small $n$ unchecked.

## Part ii — complete tripartite subgraph

**Restatement.** `Erdos883.erdos_883.parts.ii` (lines 46–51) says that
for every integer $\ell\ge1$ there exists $N(\ell)$ such that for all
natural $n\ge N(\ell)$ and all $A\subseteq[1,n]$ with $|A|>T(n)$, the graph
has three disjoint vertex sets of sizes $1,\ell,\ell$ with every pair from
different sets joined.

**Strongest attack.** Moving the threshold across either neighboring
quantifier would change the problem. For fixed finite $A$, eventually
$T(n)\ge\lfloor n/2\rfloor\ge|A|$, making a threshold chosen after $A$
vacuous. Conversely a single threshold for all $\ell$ is impossible. Choose
positive $n$ above it, $A=[1,n]$ and $\ell=n$. Then $T(n)\le5n/6<n$
but the copy would require $2n+1$ vertices. Line 47 places the eventual
quantifier after fixing positive $\ell$ and before choosing $A$. On the
naturals, eventual membership at `atTop` means holding on a whole tail.
This gives exactly the required dependence.

**Witness checks.** The three indices of `Fin 3` in line 50 select sizes
$1,\ell,\ell$. Vertices are tagged by part, so equal indices within the two
size-$\ell$ sets still give distinct vertices across parts. Adjacency in the
source means different tags. The three parts total $2\ell+1$ vertices.
`IsContained` from this source into the induced
host requires an injective edge-preserving map. Its images give the three
sets above. Conversely, labeling the vertices of each of those sets gives
the required injection. Extra edges within an image part may be omitted.
For $\ell=1$ the source is a triangle. For $\ell=2$ a triangle admits a
homomorphism collapsing each part but cannot admit this five-vertex copy.
The complete graph on $\{1,2,3,5,7\}$ does admit the copy although every
pair within either two-vertex image part is adjacent. These examples
distinguish ordinary containment from both weaker and stronger readings.

**Finding.** This matches `erdos_883_parts_ii.md` lines 18–21,
`claims/1999_05_01_sarkozy.md` lines 45–49 and the full second question
in both versions.

## Checklist, premises and limits

| Check | Part i | Part ii |
| --- | --- | --- |
| Quantifiers and scope | Every eligible order and length, including the endpoints | Every order on a tail, every eligible set |
| Circularity | Definitions use no cycle existence premise | Definitions use no copy existence premise |
| Model and conventions | Simple cycle, chords allowed | Injective subgraph copy, extra edges allowed |
| Finite or statistical overreach | Examples distinguish predicates only | Examples distinguish predicates only |
| Uniformity | No order exceptions or length-dependent cutoff | Cutoff may depend only on the part size |
| Extremal conclusions | Strict threshold and inclusive upper length, no sharpness assertion | Strict threshold and exact part sizes, no sharpness assertion |
| Consequences and composition | All orders imply the modified tail assertion | Both formulations agree directly |
| Computation | No computational evidence used | No computational evidence used |
| Reproduction | No run claimed or relied on | No run claimed or relied on |
| Source and verdict fidelity | Compared the supplied first question, claim and result | Compared the supplied second question, claim and result |

Neither comparison assumes the truth of a claimed result or depends on the
other part. I used the ordinary meanings of Lean and Mathlib operations
imported at line 16. Their implementation was outside the frozen reading
set. The selection file lists no separate definition targets. This review
checks the displayed definitions mathematically and leaves their identity
with the solution to the separate replay. The challenge has proof placeholders
at lines 44 and 52. I make no finding on proofs, elaboration, axioms or replay.

**Statement verdict.** Both targets are faithful. Together they cover the
entire original Statement of Problem 883 and imply the modified Statement.
