---
name: problems/extremal_graph_theory/E0610/claims/evidence/verify/whole_claim/report
title: "Problem 610 — Review of the written solution"
desc: |
  Review of both bounds in the note on Problem 610. The proof of the
  external coloring theorem was outside the reading.
created: 2026-12-22T04:31:37Z
updated: 2026-12-22T04:31:37Z
---

# Problem 610 — Review of the written solution

***

## Subject and independence

I reviewed the whole claim as an independent adversarial mathematical reviewer
(GPT-6). I had a fresh context, no role in developing the argument or applying
it elsewhere, and no prior exposure to the work under review in this context.
The freeze was 2026-12-22 04:22:45 UTC. I examined the supplied text on
2026-12-22 at 04:24 UTC. The subject comprises the following materials.

- `Statement` of `wiki/problems/extremal_graph_theory/E0610/_index.md` and
  `Claim` of
  `wiki/problems/extremal_graph_theory/E0610/claims/2026_04_21_przemek_chojecki.md`,
  as extracted in `subject.md`.
- `note.pdf`, *A note on the clique-transversal number*, 21 April 2026,
  pp. 1–4, identified in the extraction as
  https://www.ulam.ai/research/erdos610.pdf. I checked the written proof of
  Theorem 1, both bounds for the maximum over all graphs of a given order,
  both answers for individual graphs, and the scope of Remark 8. Only
  inclusion-maximal cliques of size at least two count.
- `joret.pdf`, printed pp. 2–3, and `kim.pdf`, typescript pp. 1–2, for the
  external premises specified below.

The allowed and actual input set was `subject.md`, `verification.md` and
the three supplied PDF copies above. I read the full note and both complete
excerpts. I used the frozen extraction throughout, with no observed changes to
it. I relied on its path, date and edition identifications. I did not compare
it to a checkout or retrieve other versions. The PDF names refer to the
supplied copies. The extraction gives no repository paths for those copies.
There was no excluded communication or search exposure. I consulted no author
notes, private reasoning, other reviews, standing or status text, outside
material, or formalization. All independent arguments and example graphs are
here in `report.md`. No code or mathematical computation requires a rerun.

## Restatement

Use finite simple undirected graphs and positive integer orders. Write
$F(n)=\sqrt{n\log n}$ with natural logarithms. Any fixed logarithm base
greater than one just rescales the constants. Let $\tau(G)$ be the least
size of a vertex set intersecting every inclusion-maximal clique with at
least two vertices. A singleton is a maximal clique precisely when its
vertex is isolated, so the problem's exclusion is exactly this convention.

There exist absolute $c,C>0$ and an integer $N\ge2$ such that for every
integer $n\ge N$,

1. **every** graph $G$ of order $n$ satisfies $\tau(G)\le n-cF(n)$, and
2. **some** graph $G$ of order $n$ satisfies $\tau(G)\ge n-CF(n)$.

Thus $cF(n)\le n-T(n)\le CF(n)$, where $T(n)$ is the largest $\tau(G)$ at
that order. Both questions ask for uniform upper bounds on $\tau(G)$.
One asks for some diverging function $\omega(n)$ multiplying $\sqrt n$,
the other for some absolute positive coefficient of $F(n)$. I also test
these two inequalities for every positive order below. The two-sided
estimate itself is eventual.

## Premises and reading depth

Tracing each direction and the consequences reveals no native claim used as
a premise, hence no local dependency standing, pending result or batch order
to resolve. The graph definitions and finite extrema require no conjecture.
There is no further conditional hypothesis. The two literature inputs are
used as published mathematical results at statement depth.

- **Joret, Micek, Reed and Smid, *Tight bounds on the clique chromatic
  number*, arXiv:2006.11353v1 as identified in the extraction. Claims
  checked.** Page 2 defines $\chi_c$ using vertex colourings that forbid
  monochromatic inclusion-maximal cliques of size at least two. Page 3,
  Corollary 2, gives $\chi_c(G)=O(\sqrt{n/\log n})$ for an $n$-vertex graph.
  This supplies absolute $A>0$ and $N_0$ for all graphs of every order
  $n\ge N_0$, precisely Theorem 3 in the note. No triangle-free, connectivity
  or minimum-degree hypothesis appears. The degree threshold in the source's
  Theorem 1 does not occur in its Corollary 2.
- **Kim, *The Ramsey Number R(3,t) has Order of Magnitude $t^2/\log t$*,
  supplied typescript. Claims checked.** Page 1 sets $n,t$ positive
  integers, uses natural logs, and defines $R(3,t)$ as the least order at
  which every triangle-free graph has an independent set of size $t$.
  The equivalent edge-colouring definition takes red edges as edges of the
  graph and blue edges as nonedges. Theorem 1.1 gives a triangle-free graph
  of order $n$ with $\alpha\le9F(n)$ for every sufficiently large $n$.
  Page 2 immediately after Corollary 1.2 states
  $R(3,t)\ge(1-o(1))t^2/(162\log t)$ as $t\to\infty$. The note uses this
  last bound with a smaller fixed constant. Theorem 1.1 also gives its
  Theorem 6 directly, independently of that conversion.

I checked the statements and the short deductions below. I did not verify the
proofs of the source's maximum-degree theorem or Kim's construction. I did
not check journal editions against the excerpts. The attribution of the
earlier bound and the conjecture to Erdős, Gallai and Tuza, and the historical
claim about standard usage, are outside these supplied sources. None enters
the proof. The earlier numerical estimate itself follows from the new upper
bound since $c\sqrt{\log n}$ eventually exceeds $\sqrt2$.

### Checks on the source interfaces

I tested whether small residual degree could invalidate the uniform
interpretation of Corollary 2. In the argument on p. 3, remove successive
closed neighbourhoods centred at vertices of current degree at least $F(n)$.
These blocks are disjoint, so their number is at most $n/F(n)$. The remaining
induced graph has maximum degree $d<F(n)$ if nonempty. With $\varepsilon=1$
in that page's Theorem 1, for $d$ above a fixed threshold at least $3$ its
colour count is at most $2d/\log d\le2F(n)/\log F(n)=O(n/F(n))$ by
monotonicity. Below the threshold, greedy proper colouring uses at most
$d+1=O(1)$ colours. An empty remainder needs no colours. This small-degree
case is implicit in the excerpt. Use a fresh common colour on the centres,
which form an independent set, and a separate new colour on each removed
open neighbourhood. The neighbourhood in step $i$ must be that of $v_i$
(the excerpt drops the subscript on $v$ once). A clique in that colour
extends by $v_i$. Any globally maximal clique lying wholly in the remainder
is maximal there. These observations justify the corollary's reduction
conditional on its Theorem 1, including disconnected graphs.

I also checked Kim's Ramsey consequence in the forward direction. Put
$m=\lfloor t^2/(162\log t)\rfloor$. For large $t$, $m$ reaches the range
of Theorem 1.1 and $\log m<2\log t$, giving $81m\log m<t^2$. Its example
therefore has $\alpha<t$. The Ramsey property persists to larger orders by
induced restriction, so $R(3,t)>m$, sufficient even before weakening the
constant. Finiteness follows directly by induction from $R(3,1)=1$.
In a triangle-free graph on $t+R(3,t-1)$ vertices, a vertex with at least
$t$ neighbours has an independent neighbourhood of size at least $t$.
Otherwise the vertex has at least $R(3,t-1)$ other nonneighbours and can
join an independent $(t-1)$-set there. This uses only smaller positive $t$.

## Weakest steps and independent derivations

### 1. Ramsey inversion and exact order — Theorem 6

The point to challenge on p. 3 is the use of $\asymp n$ to choose a
constant giving a *strict* bound above $n$. Comparability alone, with
untracked dependence on $B$, would not prove this. The displayed formula
does give the needed dependence. Take $a=1/324$ from the source's eventual
bound and fix $B=20$ **before** choosing $n$. For
$t=\lceil BF(n)\rceil$, eventually $t$ reaches the Ramsey bound's threshold
and $t\le n$ since $F(n)/n\to0$. Consequently

$$
R(3,t)\ \ge\ a\frac{t^2}{\log t}
\ \ge\ a\frac{400n\log n}{\log n}
\ =\ \frac{400}{324}n\ >\ n .
$$

Minimality of $R(3,t)$ gives a triangle-free graph $H$ of order $R(3,t)-1$
with $\alpha(H)<t$. This order is at least $n$ by integrality. Restrict to
any $n$ vertices and retain **all** their edges. A triangle would have
existed in $H$, and so would any independent $t$-set. Hence
$\alpha(G)\le t-1<BF(n)$. Even the note's additive unit can be discarded.
The proof uses no density assumption about the values taken by $R(3,t)$.

### 2. Colour classes, isolates and the extremal upper bound — Lemma 2 and Corollary 4

Let $\mathcal M$ consist of the counted maximal cliques of $G$. A vertex set
$S$ hits $\mathcal M$ exactly when its complement contains no member of
$\mathcal M$. Thus $n-\tau(G)$ is the largest size of a subset containing
no such member. The family is defined in the **original** graph. A colour
class may itself contain edges.

For $n\ge1$, distinct colours always work and a colouring needs at least
one colour. Thus $1\le q=\chi_c(G)\le n$. If all $q$ classes had at most
$\lceil n/q\rceil-1$ vertices their total would be less than $n$. Each is
admissible for the complement maximum, giving

$$
n-\tau(G)\ge\lceil n/q\rceil\ge n/q
\ge A^{-1}F(n)
$$

where only the last step requires sufficiently large $n$ and uses the
reciprocal of Theorem 3. One may use any $0<c\le1/A$ there.
For an edgeless graph of positive order, $q=1$, $\mathcal M$ is empty
and $\tau=0$. If one allowed order zero and zero colours, Lemma 2's
quotient would be undefined. Its valid domain is positive order, which
covers all its uses. The logarithmic questions also require $n>0$.

### 3. The triangle-free witness and both consequences — Lemma 5 through Theorem 1

In a triangle-free graph a clique of size at least two must be an edge.
Conversely **each** edge is maximal, since an extending vertex would make
a triangle. This converse is implicit in Lemma 5. The admissible complements
above are therefore precisely independent sets. All isolates may be
included, and $n-\tau(G)=\alpha(G)$, including the edgeless case.

There are $2^{\binom n2}$ labelled graphs, and the edgeless one is
triangle-free. All the finite maxima and minima exist, since the full vertex
set hits every required clique and the empty set is independent. Taking the
minimum deficit over graphs and then testing the Theorem 6 witness gives

$$
A^{-1}F(n)\le \min_{|V(G)|=n}\bigl(n-\tau(G)\bigr)
=n-T(n)\le \alpha(G_{\rm witness})\le20F(n)
$$

for all $n$ beyond the larger threshold. This proves Corollary 7 and
Theorem 1 in the claimed units. A uniform saving of larger asymptotic
order would fail on these witnesses.

For the stronger displayed question, the lower bound on the minimum deficit
applies to each graph. To cover even the all-positive-orders reading,
take the common threshold $N\ge2$ and
$c_*=\min\{1/(2A),1/F(N)\}$. For $1\le n<N$, omitting any one vertex still
leaves a transversal, so $n-\tau(G)\ge1\ge c_*F(n)$ by monotonicity.
This finite-order adjustment is implicit in the answer, beyond the note's
explicit eventual inequality. The weaker question follows with the single
function $\omega(n)=c_*\sqrt{\log n}$, whose product with $\sqrt n$ is
exactly the saving and whose limit is infinity. At $n=1$ the saving is zero
and $\tau=0$. The two-sided estimate cannot hold there with its lower
bound, since $T(1)=0$ and $1-CF(1)=1$.

In Remark 8, $f(n)$ is the minimum of $\alpha$ over the triangle-free
subfamily. Thus $n-T(n)\le f(n)$, and the proposed universal inequality
would force equality. Both quantities have order $F(n)$ by the same witness
and universal bounds, which do not imply equality. The note's “worst-case”
deficit means the **minimum** deficit, at largest $\tau$. The maximum
deficit is $n$ on an edgeless graph. The note's abstract also calls the
clique colouring estimate sharp in order. On Kim's triangle-free witnesses,
every colour class is independent, so $\chi_c\ge n/\alpha\ge n/(9F(n))$,
which confirms that characterization.

## Strongest attack

I tried to make the Ramsey argument start one vertex short. If the lower
bound allowed $R(3,t)=n$, a witness on $R(3,t)-1$ vertices could not supply
the desired graph by restriction. Adding an isolate can increase $\alpha$
by one. For example $C_5$ has independence number two, and adjoining an
isolate gives an independent triple. Deleting edges can also create new
independent sets, as deleting one edge of $C_5$ gives a five-vertex path
with independence number three. The strict factor $400/324$ above excludes
the shortage, and induced restriction avoids both operations. This attack
fails on the submitted formulas even without using Kim's direct witness.

I also tested the maximal-clique convention on $K_3\sqcup K_2$.
Colouring two vertices of the triangle and the entire edge red and the
remaining vertex blue would pass a test confined to maximum cliques. The
complement of red would miss the edge. Both the quoted definition and the
note forbid that colouring. On $K_3$ alone a red pair is allowed, and
$\tau=1$ whereas $n-\alpha=2$, explaining why the cover identity needs
the triangle-free restriction. Counting isolated singletons would itself
refute the universal saving on edgeless graphs. The frozen exclusion rules
out that reading.

## Checklist

The following verdicts cover the problem checklist and the corresponding
general failure modes and named patterns.

- **Quantifiers and scope — clear.** No “almost all” upgrade. Both sources
  supply eventual bounds at every integer order required. The upper
  bound holds for every graph and the lower bound needs one per order.
  Isolates and small orders are handled above. No density argument or
  discarded exceptional set occurs.
- **Circularity — clear.** Neither source statement assumes a transversal
  estimate. The only auxiliary induction above decreases $t$ to one, so
  termination is independent of the conclusion. The note uses no induction.
- **Model and convention changes — clear.** No relaxed or averaged system
  substitutes for a graph. The colour-class implication, the edge
  equivalence and induced restriction establish the actual transfers.
  Classification of axiom-system extensions is inapplicable.
- **Finite and statistical overreach — clear.** The class-size inequality is
  deterministic. Finite examples test possible logical errors only. No
  probabilistic inference, correlated samples or extrapolation from finite
  checks underlies the result.
- **Uniformity — clear.** The fixed source constants are independent of
  graphs and orders. One fixed $B$ and one common threshold work, including
  the rounding step. There is no exchange of limits or sums.
- **Extremal conclusions — clear.** The finite, nonempty families realize
  their extrema. The two inequalities control $n-T(n)$ directly. They
  give order of magnitude only.
- **Consequences and composition — clear.** Every graph admits a clique
  colouring, and an exact-order witness exists at every required order.
  These are the needed realizability hypotheses. Both displayed answers
  follow separately as shown above. No conjectural equality, omitted
  inventory condition or unproved intermediate implication is required.
- **Computation — inapplicable.** There is no numerical routine, certified
  bracket, precision or iteration cap, periodic sample, executable test
  leg, failure exit or harness to audit.
- **Reproduction — inapplicable.** There are no rerun, coverage or cached
  gate claims, computational batch or prior-cycle comparisons. The
  mathematical checks above are independent derivations.
- **Source and verdict fidelity — clear within the stated reading limits.**
  The two premises match their supplied definitions, quantifiers and
  displays. No verifier quotation or earlier ruling appears in the subject.
  The verdict is spelled out below.

## Verdict and grading

**refutation-failed** for the whole frozen mathematical claim and the
written proof of both bounds and both answers. The abbreviated choice of the
Ramsey constant and the small orders admit the direct checks above. I found
no unsupported essential step under the stated external premises. This
finding covers the supplied written argument only. It does not certify
the external proofs, an exact extremal formula or a formalization.
Contract grading belongs to a separate independent grader.
