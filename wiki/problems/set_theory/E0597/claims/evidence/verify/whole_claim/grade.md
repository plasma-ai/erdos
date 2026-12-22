---
name: problems/set_theory/E0597/claims/evidence/verify/whole_claim/grade
title: Problem 597 — grade of the whole written proof review
desc: |
  Grade of 22 December 2026. All five verdicts receive PASS with the
  partition theorem and relative consistency inputs as specified.
created: 2026-12-22T04:45:36Z
updated: 2026-12-22T04:45:36Z
---

# Problem 597 — grade of the whole written proof review

***

**PASS.** I accept the independent reviewer's **refutation-failed**
verdict on the frozen claim, with the external theorem boundaries below.

## Record and independence

Graded 2026-12-22 04:43:00 UTC. The independent grader (GPT-6) had a fresh
assignment, distinct from the authors and the independent mathematical
reviewer (GPT-6). I participated in neither the proof nor the report.
I read only the packet. I graded `report.md` against `verification.md`,
including its Erdős-specific report contract and ten checklist items.

The subject frozen 2026-12-22 04:36:31 UTC is the Statement of
`wiki/problems/set_theory/E0597/_index.md` and the Claim of
`wiki/problems/set_theory/E0597/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md`
as extracted in `subject.md`, together with `paper.tex` (the November 12,
2026 text of `paper/erdos597.tex`, §§1–7), `chen-garti-weinert.pdf` and
`neeman.pdf`. Packet filenames are relative to this grade.

The report identifies its whole-claim refutation charge, freeze, date of
examination, input paths, conventions, and allowed and actual reading.
It records isolation from authorship and prior use, unchanged inputs and
no excluded exposure. The supplied subject contains the mathematics and
premise pointers without a prior assessment. I find no contrary evidence
in the report or packet. Independence passes on that record. I did not
audit material outside it.

## Scope of the grade

Write $R(H)$ for $\omega_1^2\to(\omega_1\cdot\omega,H)^2$. The red
alternative has the stated inherited ordinal type. Blue copies are
injective and preserve edges only, with no ordering constraint.

| Proposition | Grade | Accepted verdict |
| --- | --- | --- |
| ZFC gives a connected bipartite counterexample of size $\aleph_1$, diameter at most three, omitting $K_4$ and $K_{\omega,\omega}$ | PASS | refutation-failed |
| A fixed finite $K_4$-free $H_0$ satisfies $\mathrm{CH}\Rightarrow\neg R(H_0)$ | PASS | refutation-failed |
| $\mathrm{MA}_{\aleph_1}$ implies $R(H)$ for every finite graph | PASS | refutation-failed |
| Relative to consistency of ZFC, $R(H)$ for all finite $K_4$-free $H$ is independent of ZFC | PASS | refutation-failed |
| Under the same assumption, $R(H_0)$ is independent of ZFC | PASS | refutation-failed |

The restatement keeps all five scopes separate. The report gives
reasoned verdicts on quantification, circularity, changes of model and
conventions, probabilistic inference, uniformity, extremal bounds,
composition and source fidelity. It explains why computation and
reproduction checks are inapplicable. Its three weakest-step analyses
and its strongest attempted refutation supply independent mathematical
checks. The proof and consequences consume no native claim, pending
promotion, executable evidence or batch dependency.

## Independent checks of the argument

**Rows and the uncountable graph.** In §§2–3, before each uncountable
slice the intervening countable slices contribute a countable ordinal,
absorbed by adding $\omega_1$ on the right. Even with unboundedly many
small rows in the final segment, each point there has countably many
predecessors there. Thus $k$ large rows give type at most
$\omega_1(k+1)$, including $k=0$. Two large rows $a<r$ give $a<r<s<b$
by successive unbounded choices. In any nonempty image, a vertex
$(a,b)$ in its least row has all image neighbors in $b\times b$, a
countable set. The $\aleph_1$ distinct children of every finite sequence
preclude an edge-preserving copy of the entire sequence tree. It has
size $\aleph_1$ and is acyclic by uniqueness of the parent at maximum
cycle depth.
The two opposite hubs preserve bipartiteness and size and give paths of
length at most three. Removing them from a $K_{\omega,\omega}$ would
still leave a four-cycle in the tree. The enlargement retains the
omitted tree, so the same coloring works.

**Recursion and obstruction.** CH bounds the number of countable
patterns by $\aleph_1$. At second coordinate $b$, the eligible indices
are countable and can be listed with finite past at each step. Each old
rank bound excludes finitely many rows by injectivity into the naturals.
Each relevant earlier neighborhood has second coordinate below $b$ and
excludes at most one point in the chosen row. This proves feasibility
and the one-per-row invariant together. In lines 328–330 one may choose
countably infinitely many points in each selected later row. The report
explicitly
makes that choice. Their coordinates and the pattern index have a common
bound below $\omega_1$, so the first large row supplies an eligible
source. The argument covers every red candidate.

In increasing rows every edge points from the lower row in the selection
construction. The avoidance rule reverses the order of adjacent selected
neighbors. In the prescribed copy it forces $w,z,q,y$ in that selection
order at $x$. When $y$ is selected, the rank of $z$ is below that of
$y$ in $e_{r_w}$. The triangles $ypw,pzw$ place the rank of $p$
strictly between those of $y$ and $z$ in the opposite direction in the
same injection. The last three vertices of a proposed four-clique give
the same reversal against their triangle comparison. Neither contradiction
uses an absent edge.

**Finite transfer and fixed witness.** Two shared vertices leave four
slots per six-set. Three distinct pairwise intersection witnesses also
leave four slots per six-set. Repeated values across lists are allowed.
By linearity the expected numbers of bad pairs and triples of distinct
edges are at most $n^{10}p^2$ and $n^{15}p^3$, respectively. Deletion
hits every original offense and creates none.
A triangle split between three supports would supply the prohibited
three witnesses. Two edges in one support force the third there by
uniqueness of pair containment. Two triangles of a four-clique sharing
an edge would force all six edges inside a single tripartite copy.

For a fixed order the labeling trials on different supports are
independent even at shared vertices. A union bound over orders needs
no further independence. I checked the report's strongest attack.
For $n=2^{144}$, $p=2^{-684}$ and the two losses relative to $n^{5/4}$
are $2^{-108}$ and $2^{-72}$. Their sum is below $1/92160$, while
$\binom n6p\ge n^{5/4}/46080$. Since $2^{36}>92160\cdot720\cdot145$,
the retained size exceeds $720\cdot145n$. The bound
$(720/719)^{720}>2$ gives total failure probability below
$2^{144n-145n}$. Thus a first suitable graph in a fixed enumeration
of this standard finite domain is determined independently of CH.
This resolves the logical scope of line 520 despite the earlier
introduction of CH in §4. Ordering a proposed image by row with ties
broken gives strict row increases along $xy,yp,pq,qz,zw$, so the ordered
obstruction applies. No change of the statement or proof is required.

## External premises and independence

I checked the statements in both supplied extracts and their applications.
The original literature proofs are outside this grade.

- Chen, Garti and Weinert, arXiv 1801.00238v1, printed p. 5 explicitly
  gives $\mathrm{ZFC}+\mathrm{MA}_{\aleph_1}$ implying
  $B\to(B,n)^2$ for all natural $n$, with $B=\omega_1\cdot\omega$.
  I checked the products and exponent in print. Page 25 identifies
  [989Ba]. This supports the quantified premise of §7. The original
  chapter and its Theorem 3.5(a) locator remain unchecked. The first
  $\omega$ rows have type $B$. A blue clique on $n$ vertices contains
  every graph of that size, including isolates. The empty case is direct.
- Neeman, *Forcing*, Spring 2011, printed p. 16 after Lemma 2.29 states
  relative consistency of GCH, which implies CH at $\aleph_0$. Page 26
  defines $\mathrm{MA}(\kappa)$ for arbitrary countable-chain-condition
  posets and distinguishes the bounded version. Page 29 invokes Lemma
  4.15 for the unrestricted conclusion. Corollary 4.24 gives relative
  consistency of MA with continuum $\aleph_2$, explicitly using
  $\mathrm{MA}(\omega_1)$. For smaller families a descending sequence
  meeting each dense set generates a filter by upward closure, with a
  single initial condition sufficient for the empty family. This covers
  the exact “at most” convention of §7.

The deduction uses the stated consistency implications directly. It
requires neither a transitive model from bare consistency nor an inference
of MA from the continuum size. The CH extension refutes both sentences
using the same admissible finite witness. The MA extension proves both.
Consistency of each extension therefore excludes the opposite ZFC proofs
for each sentence individually. Completeness suffices for the paper's
model language. No independence claim for every individual finite graph
follows.

This grade concerns the frozen written proof and report. It
establishes no formal verification, live repository standing or separate
review of the external forcing or partition proofs.
