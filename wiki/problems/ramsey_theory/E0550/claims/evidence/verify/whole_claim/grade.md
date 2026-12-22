---
name: problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/grade
title: "Grade of the written review for Problem 550"
desc: |
  PASS on 22 December 2026 for the adverse findings on v1 alone. The
  reviewer's separate argument was outside the original subject.
created: 2026-12-22T05:15:50Z
updated: 2026-12-22T05:15:50Z
---

# Grade of the written review for Problem 550

***

Graded 2026-12-22 04:48:41 UTC by an independent grader (GPT-6).

**PASS** for the review in `report.md` beside this grade. I uphold its
verdict **proof defective; statement unresolved** for Li's frozen argument
alone. The auxiliary lemma is **refuted-as-stated**. I separately checked
the reviewer's replacement argument and find it sufficient for Theorem 1.1
under the stated external inputs. That argument is additional mathematics
in the report. It does not validate Li's general lemma or turn the frozen
proof into a successful verification.

## Scope and independence

I graded in a fresh context, distinct from both the author and the
independent reviewer (GPT-6). I took no part in constructing the proof or
the report. I read only the allowed packet, namely `subject.md`,
`verification.md`, `report.md` and the five supplied PDF extracts. The
reviewer records an isolated non-author examination of the unchanged
subject and discloses the same source limits. The assignment contains
the mathematical excerpts and source instructions without advocacy or
prior rulings. I found no excluded exposure or missing consumed local
claim. I rely on the supplied freeze and edition identifications.

The freeze of 2026-12-22 04:36:30 UTC covers the Statement and Formulation
of `wiki/problems/ramsey_theory/E0550/_index.md`, the Claim in
`wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md` and Li,
arXiv:2606.23659v1, Theorem 1.1, §§1–9 (`li.pdf`, `references.pdf`).
The report preserves the fixed positive ordered parts, $k\ge2$, one
eventual threshold for all trees, ordinary copies and color symmetry.
It covers the checklist, rederives the three weakest steps, supplies a
finite mathematical witness and gives source interfaces, reading depths,
limits and separate verdicts. No code, computational evidence, batch
dependency or repeated cycle is involved.

## Independent checks

**The defect.** In Hladký–Piguet, arXiv:0805.4834v5
(`hladky-piguet.pdf`, pp. 5, 12–13, 18–20), the degree is the edge
count after deletions divided by the source cluster size. With full
heads, empty auxiliary matching and cluster set, all $X$ shrubs in
the first subfamily and the third portion empty, Lemma 5.13(i)–(iv)
give exactly the applicable conditions of Li Lemma 3.1. Clauses
(v)–(vii) are inactive. There is no sufficient cut capacity requirement.

For the report's path, the two end singletons attach to opposite cut
classes. All $20000s$ interior vertices alternate, with the root a cut.
The cut bound in Definition 5.2 is $12(20000s+1)$ per class at
$\tau=1$, and the end totals agree. All distinct pairs have constant
density zero or one. The $9999$ matched pairs give each head
$9999s/2>4000s+1$ normalized degree to its own significant balanced
half, with $1/s\le1/40000=\xi^2d/400$. Yet every connected component
has at most $20000s$ vertices, two short. Thus the path cannot embed
anywhere in the host. The complement has a clique of size $20000s$.
The example cannot challenge the forbidden-complement application
directly. The unsupported inference is at Li p. 8, used again via
Corollary 3.3 on p. 16.

**The restricted replacement.** I checked the following points in
particular to test whether the same failure could recur.

- The 1985 corollary in `efrs.pdf` (p. 316, conventions p. 311) applies to the
  fixed isolate-free $H=K_{a,b}$ and all large trees. Thus
  $N=q(r-1)+a=qn+o(n)$ uniformly. Theorem 5.11 with one preclass
  gives $s=\Theta(N)$ for fixed parameters. The deletion cost
  $(4\varepsilon+1/m_0+\eta)N$ leaves the stated mean degree.
  An independent set of $p\ge\eta\ell$ clusters would have more
  than $(1-1/q)p^2/2$ regular pairs. Its regular clique yields a
  forbidden red copy by the edge union bound. Hence the high-degree
  fraction of at least $20\eta$ supplies adjacent heads, and maximal
  matching loses less than $2\eta N$ at either head. Balanced random
  slices have variance $O(N)$ in the normalized degrees and rounding
  costs $O(N/s)$. This gives both needed margins, including the
  deterministic one-family cases.
- Postorder cuts charge disjoint subtrees. Branching cuts leave at most
  one lower cut per component. Moving the neighbors of $Y$ endpoints
  into the cut set on connecting paths leaves every two-cut shrub
  attached to $X$ at both ends. The count is $O(n/\tau)=o(s)$ for
  $\tau=\lfloor\sqrt{s}\rfloor$, and $1\le\tau<n-1$ as required
  in Lemma 5.3. Each future cut has one incoming adjacency. At its
  selection, the exclusions cost at most
  $(\varepsilon/\beta+\varepsilon)s+o(s)<(\eta-\varepsilon)s$.
- For a matched pair with free counts $c_C,c_D$, let $h$ be their
  minimum and $p$ the sum of the two head densities. The initial
  sum of $ph$ differs from the slice degree by at most $\varepsilon N$
  by regularity. Discarding small or failed pairs and withholding the
  buffer costs at most $4\beta N$ per selection. This is a temporary
  restriction. Only actual placements reduce the next sum. For small
  batches with both sides usable, $2h=c_C+c_D-|c_C-c_D|$ and orienting
  toward the freer side bounds the increase of the absolute imbalance
  over a whole stretch by $\tau$. With one usable side $p\le1$.
  Thus even arbitrarily many small batches cost their total order plus
  at most $\tau$ per pair per stretch.
- In a large batch the two fractional side loads for order $L$ are each
  at most $L/p$ because each density is at most one. Preserving two
  linear totals leaves at most two orientations to round, costing at
  most $2\tau$ extra vertices per side and $4\tau$ extra in $ph$.
  There are boundedly many pairs and large batches, so all prefix
  errors are $o(N)$. The positive linear slack covers the loss of less
  than $\tau$ per pair when assigning whole shrubs.
- Root reservations fit since $\eta\beta>5\varepsilon$ and the
  unreserved counts stay above $\beta s/2$. A small batch uses less
  than $\eta\beta s/8$ vertices. In either case typicality leaves
  more than $2\varepsilon s$ candidates before the next two tests,
  even allowing $\tau$ losses within a shrub for a nonroot. The terminal
  of a two-cut shrub is on the root side by parity, so it can supply
  the next head adjacency. Direct cut edges use the opposite head.
  Disjoint portions prevent the other head's placements from consuming
  these counts. This establishes the needed embedding for the constructed
  partition.

**Remainder and scope.** Füredi, arXiv:1501.03129v1 (`furedi.pdf`,
p. 2, (1)–(2)), gives sparsity for $p=1$ and stability for $p=q$.
The $O(N)$ change of leading term is harmless. Both degree cleanings
lose $o(n)$ vertices into the exceptional set. The centroid allocation
respects the root capacities because a heavy bin leaves a vacant slot
elsewhere, and transferring one component gives receiving load below
$(1/2+\kappa)n$. The resulting minimum degree suffices after prescribing
all roots. The two red extensions use a fresh part for each remaining
class, with only boundedly many $o(n)$ exclusions. This proves the
uniform profile and blocker hypotheses with rank at most $a+b$.

In §5 the product bound gives summable minima before any shadow
assumption. Hence the signed counts are absolutely summable in mean.
The profile inequality gives a nonpositive expectation for the sum,
so with positive probability the number missing two or more coordinates
is bounded by the number present in all, at most $a-1$. For
unbounded orders, sorted minima force the minima on escaping labels to
vanish. Only violations of the transferred coloring require shadows.
Their escaping positions have the offending home, so the other
coordinate's deficit sums to $o(1)$ by bounded rank. An empty shadow
would have probability one in that coordinate. Fixed positions beyond
the copied prefix stabilize individually. Bounded orders instead use
fixed hypergraphs. This supplies the finite coloring, and the surviving
$q$ sets have capacity $q(r-1)$ against at least $q(r-1)+1$ vertices.

The $k=2$ case, clique case and excess $q(r-n)$ check directly. The
canonical lower coloring needs $n\ge a$, sufficient here. The source
results used externally were checked at statement and application depth.
This grade covers neither their underlying proofs nor any unsupplied
edition, formalization or historical attribution.
