---
name: problems/set_theory/E0597/claims/evidence/verify/whole_claim/report
title: Problem 597 — adversarial review of the written proof
desc: |
  Review of 22 December 2026. The verdict is refutation-failed for the
  uncountable counterexample, both finite implications and both relative
  independence conclusions.
created: 2026-12-22T04:45:36Z
updated: 2026-12-22T04:45:36Z
---

# Problem 597 — adversarial review of the written proof

***

## Subject and independence

Independent mathematical reviewer, GPT-6. Frozen 2026-12-22 04:36:31 UTC.
Examined 2026-12-22 UTC, including the source readings at 04:38–04:39 UTC.
The charge was to refute the whole mathematical claim, including the ZFC
counterexample, both finite implications and both independence conclusions.

- I read the Statement of `wiki/problems/set_theory/E0597/_index.md` and the Claim of
  `wiki/problems/set_theory/E0597/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md` as extracted in
  `subject.md`. The convention is simple undirected graphs with injective
  edge-preserving copies. Host order constrains the red set alone.
- I read `paper.tex` in full, the supplied November 12, 2026 text of
  *Erdős problem 597 and finite-target independence*, external source path
  `paper/erdos597.tex`. My subject is §§1–7, in particular Theorems 1.1
  and 1.2 and Corollary 1.3. Line references below are to this extraction.
- I read the supplied `verification.md` and both complete extracts,
  `chen-garti-weinert.pdf` (printed pp. 5, 25) and `neeman.pdf` (printed
  pp. 16, 26, 29). Source limits are specified below. These five files
  were the full allowed and actual subject and review material. I used the
  supplied frozen text throughout. I observed no change and made none to it.
  I did not compare these reading copies to live originals.
- I had a fresh, isolated assignment, no part in authoring or developing
  the argument and no prior use of it in this context. I received no
  private rationale, earlier verdict, standing text, sibling analysis,
  outside search result or subsequent mathematical guidance. There was no
  excluded exposure. All independent reasoning is here. There is no
  mathematical code, computation record or rerun requirement.

## Restatement

Let $\Omega$ be $\omega_1$ rows of length $\omega_1$ in row-first order,
so $\Omega=\omega_1^2$ in ordinal arithmetic. Put $B=\omega_1\cdot\omega$.
Write $R(H)$ for the assertion that **every** two-coloring of unordered
pairs from $\Omega$ has either an all-red subset of inherited order type
exactly $B$ or an injection of $V(H)$ into $\Omega$ sending all edges to
blue pairs. Extra blue edges and arbitrary vertex order are allowed.

1. ZFC proves there is a connected bipartite $H_\infty$ of size $\aleph_1$
   and diameter at most three with no $K_4$ and no $K_{\omega,\omega}$
   such that $\neg R(H_\infty)$. This negates the assertion for all graphs
   of size at most $\aleph_1$ satisfying the two exclusions.
2. One finite $K_4$-free $H_0$ can be fixed in ZFC such that the continuum
   hypothesis (CH) implies $\neg R(H_0)$. Martin's axiom at $\aleph_1$
   implies $R(H)$ for every finite graph $H$, including graphs with $K_4$.
3. Assuming consistency of ZFC, neither of the statements
   $A=\forall H\,[(H\text{ finite and }K_4\text{-free})\Rightarrow R(H)]$
   and $A_0=R(H_0)$, nor either negation, is provable in ZFC. Finite graphs
   automatically omit $K_{\omega,\omega}$. This says nothing about
   independence for every individual finite target.

## Weakest steps and independent derivations

### 1. Row tails and minimum degree (§§2–3, lines 127–233)

I tried to build a red set of type $B$ by using only small slices after
finitely many large ones. Even an unbounded tail of such rows gives each
point only countably many predecessors in that tail. Its index is countable
and each earlier slice and its own initial slice are countable. A point
at position $\omega_1$ would contradict this, so the tail has type at most
$\omega_1$, also when there is no large row. Before each of $k$ large
rows the intervening small slices form a countable block of type $\delta$,
and $\delta+\omega_1=\omega_1$. Thus the full bound is
$\omega_1(k+1)<B$. Each uncountable slice has type $\omega_1$ and is
unbounded. In particular, a set of type $B$ has infinitely many such rows.

For two of these rows $a<r$, we can choose $s>r$ in the later slice
and then $b>s$ in the earlier one. Hence $a<r<s<b$ puts a blue pair
in the set for the full nesting graph $G_*$. For **any** nonempty
subset of the host, take a vertex $(a,b)$ of least occupied row.
The other nesting orientation would require an earlier row and there
are no ties on edges. All neighbors within that subset are in $b\times b$,
countable even for limit $b<\omega_1$. This also covers $a\ge b$,
when the vertex has no neighbors. Only one such low-degree vertex is needed.

The tree of finite sequences has $\aleph_1$ vertices by finite cardinal
products and countable union, with $\aleph_1$ children at each vertex.
It is connected by truncation and a longest vertex on a finite cycle
would need two distinct parents. Under any copy, the induced graph
on the image would have at least $\aleph_1$ neighbors at each vertex
just from the children, even allowing extra edges. This contradicts
the preceding bound. The two added hubs are opposite in the parity
partition. They preserve cardinality and bipartiteness, excluding $K_4$.
Old vertices on one side use the opposite hub, and old vertices on
opposite sides can use both hubs in three edges. Each hub reaches every
vertex in at most two edges. Deleting the hubs from a purported infinite
biclique would leave two infinite classes and in particular a four-cycle
on old vertices. The old vertices retain exactly the tree edges. A copy of the enlarged
graph still restricts to a tree copy. Together the blue graph and its red
complement therefore defeat both alternatives for one admissible target,
with no continuum assumption.

### 2. Global pattern coverage and the local obstruction (§§4–5, lines 235–419)

I tried to exhaust a pattern with infinitely many earlier choices, or
force the recursion to use a neighborhood defined at the same stage.
CH gives at most $\aleph_1$ countable subsets of the vertex set since
$(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0}$. Patterns exist, for example
all pairs of naturals with $r<s$. Repetition in an enumeration is harmless.
At $(a,b)$ the eligible indices are a subset of $b$. Crucially one lists
them in length at most $\omega$, **without** requiring ordinal order.
Even if their inherited type is $\omega+1$, every choice now has a
finite past. Empty lists and $a\ge b$ cause no obligation.

For each old selected row $t$, the source row $a<t$ and every selected
row below $t$ are in the domain of $e_t$. Taking the largest of their
finitely many ranks gives a bound $M$. The rule excludes only the
finite set $\{r<t:e_t(r)\le M\}$ and imposes no condition above $t$.
Remove these finite sets and the used rows. Infinitely many pattern
rows were available. In a remaining row $r$, the earlier choices $(u,v)$
with $u<r$ all have $v<b$. Their already completed neighborhoods each
forbid at most one point there, by induction on $b$. The slice is infinite.
This proves existence at each step, including at limit stages of $b$,
and one point per row persists at the union of the steps. Choice suffices
to fix the lists and injections. No future edge can reverse orientation,
as all selections increase rows and decrease second coordinates.

For arbitrary $S$ of type $B$, take its first large row $a$, then countably
infinitely many later large rows and **countably** infinitely many points
above the diagonal in each. The resulting pattern has an index $\nu$.
Its coordinates and $\nu$ are jointly bounded in $\omega_1$, so a single
$b\in S_a$ above them witnesses eligibility. Meeting that pattern gives
an edge in $S$. The enumeration need never list all possible sets $S$.

In $\Gamma(x)$ an adjacent pair in increasing rows must have been
chosen in reverse order, for the later row belongs to the outgoing
neighborhood of the earlier one and would otherwise have been forbidden.
Thus a triangle in rows $a<r<t$ gives $e_t(a)<e_t(r)$ when the middle
vertex is chosen by the first. Let $F$ have order $x<y<p<q<z<w$ and
all cross-edges between the parts $\{x,p\},\{y,z\},\{q,w\}$. In a copy
with these rows strictly increasing,
$y,q,z,w$ are all neighbors above $x$. The edges $yq,qz,zw$
put them in selection order $w,z,q,y$. At the choice of $y$, row $z$
is already selected below row $w$, giving
$e_{r_w}(r_z)<e_{r_w}(r_y)$. But $ypw$ and $pzw$ are triangles, giving
$e_{r_w}(r_y)<e_{r_w}(r_p)<e_{r_w}(r_z)$. All three comparisons use
the **same** injection. No adjacency is assumed for $xp,yz,qw$.
The auxiliary $K_4$ assertion also holds. In rows $a<b<c<d$ of a
clique, the last three are selected by the first in order $d,c,b$,
forcing $e_d(c)<e_d(b)$, while the last triangle forces the reverse.

### 3. Deletion, support and simultaneous order coverage (§6, lines 421–521)

With $n$ points and $p=n^{-19/4}$, each candidate bad pair is encoded
by two common points and two lists of four more points. Each bad triple
with distinct witnesses can be encoded by three witnesses and three
lists of four further points. Reuse of a point across lists is permitted,
even for a common intersection of all three edges. Every bad configuration
has at least one encoding. Restrict to encodings of **distinct** edges,
so the respective occurrence probabilities are $p^2,p^3$ by independent
inclusion. No independence between different configurations is needed.
This bounds the expected losses by $n^{10}p^2=n^{1/2}$ and
$n^{15}p^3=n^{3/4}$ against $\binom n6 p\sim n^{5/4}/720$.
Some outcome reaches at least the expectation of the difference. Marking
one edge in each original offense loses at most the sum of the bad counts.
Deletion cannot create a forbidden intersection in the remaining edges.

Fix this surviving family. A pair of graph vertices lies in at most one
supporting six-set. Even if the pair is a nonedge of the labeling there,
no other support can fill it. In a triangle, two equal supports already
contain all three vertices and hence support the third edge. Three distinct
supports would intersect at the three distinct triangle vertices, just
the deleted configuration. Two triangles of a $K_4$ sharing an edge then
put all four vertices in one support. The remaining pair must use that
same support too. Four vertices in three parts require a same-part pair,
so no labeling produces a $K_4$.

I tested whether overlapping six-sets correlate their successes. For a
**fixed** order, the increasing labeling on one six-set is one of $720$
bijections. Even at a shared vertex different supports may use different
labels. The events depend on separate random coordinates, so the failure
probability for $m$ supports is $(719/720)^m$. The events for different
orders can be dependent. Addition of their probabilities still bounds
the probability of any failure by $n!(719/720)^m$. Since
$n^{5/4}/(n\log n)$ tends to infinity, some single labeling works for
all orders. The next section gives a finite bound without asymptotics.

Finally an unordered injection of this graph into $G$ would pull back
row order, refined arbitrarily within ties. The resulting ordered copy
of $F$ has nondecreasing rows. Although pairs in the same part might
initially look eligible for ties, the consecutive pairs $xy,yp,pq,qz,zw$
are all cross-part edges. Each inequality is therefore strict. The
ordered obstruction applies to this copy even with extra edges.
Together with pattern coverage this gives $\neg R(H_0)$ under CH.

## Strongest attack — does the same finite graph work in both theories?

A statement that some internally finite obstruction exists in each CH
model would not by itself identify a single standard finite target. I
checked the quantifier order independently by instantiating the proof.
Take the ordinary integer $n=2^{144}$, so $p=2^{-684}$ is rational.
Since $\binom n6\ge (n/2)^6/720$, the survivor bound can be taken as

$$
m\ge n^{5/4}\left(\frac1{46080}-2^{-108}-2^{-72}\right)
  \ge \frac{n^{5/4}}{92160}>720\cdot145\,n .
$$

Indeed $2^{-108}+2^{-72}<2^{-71}<1/92160$ and
$2^{36}>92160\cdot720\cdot145$. Also
$(720/719)^{720}\ge 1+720/719>2$. Thus the failure bound is strictly
less than $2^{144n}2^{-145n}<1$, even replacing $n!$ by $n^n$.
This is a finite counting argument over rational probabilities, independent
of the value of the continuum. Take, for example, the first adjacency
bit string on this $[n]$ in lexicographic order that is $K_4$-free and
has the required copy in every order. These are bounded tests on a fixed
standard finite domain that all models of ZFC agree on. No enumeration
of an actual bit string is required. Section 6 works with **any** such
graph. Thus even though §4 imposes CH earlier in the exposition, the
ordering lemma and choice of $H_0$ do not consume CH. This attack fails.

## Premises, source readings and composition (§7, lines 523–566)

No native claims or standing rows are consumed, including in the
consequences. There is no pending dependency or batch ordering.
Sections 2–6 use elementary ZFC, including choice, countability of
ordinals below $\omega_1$, countable unions of countable sets,
transfinite recursion, and finite probability. The ordering property
specialization is proved in §6. Historical comparisons and method
attributions in §1 supply no lemma. CH is used for enumerating patterns,
and Martin's axiom is a separate hypothesis for the positive result.
Consistency of ZFC is assumed only for the independence conclusions.

- **Partition theorem, claims checked in the supplied secondary source.**
  Chen, Garti and Weinert, *Cardinal characteristics of the continuum and
  partitions*, arXiv 1801.00238v1, printed p. 5, first paragraph citing
  [989Ba], states that ZFC plus $\mathrm{MA}_{\aleph_1}$ implies
  $\omega_1\omega\to(\omega_1\omega,n)^2$ for all natural numbers $n$.
  I checked the displayed typography of both ordinal products and
  the pair exponent. I use the full quantified statement on that page
  for the universal finite conclusion. Page 25 identifies [989Ba] as
  Baumgartner, *Remarks on partition ordinals* (1989), pp. 5–17.
  The original chapter, the paper's specific locator Theorem 3.5(a)
  and its proof were unavailable for direct checking. The implication
  itself is stated in the available text. No reconstruction of that
  external proof is claimed.
- **Positive application.** The first $\omega$ rows of $\Omega$ form an
  initial segment of type $B$. Restriction preserves any red copy of
  $B$ and any blue clique found there in the original coloring. For a
  finite graph on $n>0$ vertices, every bijection onto a blue $K_n$
  works, including for isolated vertices. A singleton needs no pair,
  and the empty graph always embeds. Thus the positive implication
  covers all finite targets, even those excluded in $A$.
- **Consistency of CH, claims checked.** Neeman, *Forcing*, Math 223S,
  Spring 2011, printed p. 16 after Lemma 2.29, explicitly uses
  $\operatorname{Con}(\mathrm{ZFC})\Rightarrow
  \operatorname{Con}(\mathrm{ZFC}+\mathrm{GCH})$. Specializing GCH to
  $\aleph_0$ yields CH. Lemma 2.29 itself concerns a different continuum
  value. The underlying consistency proof and the original 1940 work
  were not inspected.
- **Consistency and strength of Martin's axiom, claims checked.**
  In the same notes p. 26, §4.3, $\mathrm{MA}(\kappa)$ concerns every
  countable-chain-condition poset and families of $\kappa$ dense sets.
  The separately named bounded version restricts poset size.
  Corollary 4.24 on p. 29 states relative consistency of ZFC with
  $2^{\aleph_0}=\aleph_2$ and MA from consistency of ZFC. Its proof
  explicitly gives $\mathrm{MA}(\omega_1)$, and the preceding text
  invokes Lemma 4.15 to pass to unrestricted posets. No inference
  from the continuum size alone is needed. Even taking “$\kappa$ size”
  literally, for $\kappa=\aleph_1$ every smaller family is countable
  or finite. Starting at any condition of the nonempty poset, choose
  successively stronger conditions meeting those dense sets. Their
  upward closure is a filter, and for an empty family one starts and
  stops at the initial condition. This supplies the “at most” version
  of §7. I read the local proof passages, without verifying the
  underlying iteration or the original 1971 paper.
- **Logical consequence.** One must not infer a countable transitive
  model from bare consistency. The external inputs here are the stated
  relative consistency implications themselves. No such model is
  required in the deduction. In ZFC plus CH the same $H_0$ refutes
  $A_0$ and, because it is $K_4$-free, $A$. In ZFC plus
  $\mathrm{MA}_{\aleph_1}$ the positive implication yields both $A$
  and $A_0$. If ZFC proved either assertion it would contradict
  consistency of the former extension, and if it proved either negation
  it would contradict consistency of the latter. This syntactic
  argument needs no absoluteness of $\omega_1$ or of the colorings
  across models. Only the finite graph is fixed. The model wording in
  lines 560–563 also follows by first-order completeness, without any
  transitivity assertion.

## Checklist

These findings apply to the entire claim, including both finite statements.

1. **Quantifiers and scope — clear.** No almost-all upgrade or exceptional
   set omitted. The row bound includes zero large rows and unbounded
   tails. Both negative constructions defeat every candidate red set,
   and the positive proof starts with an arbitrary coloring. No density,
   limit inferior or limit superior claim occurs.
2. **Circularity and termination — clear.** The recursion uses strictly
   earlier second coordinates and finite earlier choices at each index.
   The obstruction and $H_0$ are obtained independently of the desired
   partition failure. No equivalent target is assumed.
3. **Model and convention changes — clear.** No relaxed system stands
   for the graph. Ordinal types, copies allowing extra edges, the
   ordered-to-unordered transfer and the initial-segment restriction
   were checked above. The two theory extensions actually entail
   opposite conclusions, with their consistency supplied separately.
4. **Finite and statistical overreach — clear.** No finite sample stands
   for the infinite statement. Expectations and union bounds are proved
   inequalities. Overlapping bad configurations need no independence,
   and correlated orders are never multiplied as independent events.
5. **Uniformity — clear.** The loss bounds are absolute and the same
   fixed $n$ works for every ordering. Pattern thresholds may depend on
   the set $S$. The positive theorem ranges over all natural $n$.
   No infinite exchange of sums or limits is needed.
6. **Extremal conclusions — clear.** The cardinality is exact and the
   diameter bound is in graph edges, including pairs involving a hub.
   The ordinal upper bound is in inherited order type. There is no
   sharpness, least size or optimization claim.
7. **Consequences, hypotheses and composition — clear on the stated
   premises.** All required rows, points, witnesses and supports exist
   in the stated ranges. The tree obstruction persists under adding
   hubs. The finite obstruction is admissible in $A$. The consistent
   extensions decide both $A$ and $A_0$ in opposite ways.
8. **Computation — inapplicable.** There is no numerical search,
   certified bracket, iteration cap, periodic sampling or executable
   test harness needing a failing input or exit-code check. The finite
   bounds above are algebraic inequalities.
9. **Reproduction — inapplicable.** There is no rerun instruction,
   computational coverage claim, gate, cache or executable evidence.
   The mathematical checks are reproduced in this report.
10. **Source and verdict fidelity — clear within the reading limits.**
    The extracted claim matches the theorems and corollary. The supplied
    literature statements support precisely the implications consumed.
    Primary-source proof and locator checks are limited as specified
    above. Verifier quotations are inapplicable, as no earlier ruling
    is in scope. Verdict words are written in full.

## Verdict and grading

- **ZFC counterexample — refutation-failed.** No external partition
  theorem or relative consistency premise is needed.
- **CH counterexample for one fixed finite target — refutation-failed.**
  The construction fixes an admissible standard finite graph independently
  of the continuum assumption.
- **Positive result for all finite targets — refutation-failed** with
  the partition theorem as the stated external premise.
- **Independence of the universal finite assertion — refutation-failed.**
- **Independence for the fixed finite graph — refutation-failed.**

Both independence verdicts assume consistency of ZFC and use the external
partition and relative consistency statements above. I found no outstanding
deductive gap under these premises. The literature proofs themselves,
the unprovided primary-source locator, and any formalization are outside
this verification. Grading is reserved for a distinct reviewer of this
report.
