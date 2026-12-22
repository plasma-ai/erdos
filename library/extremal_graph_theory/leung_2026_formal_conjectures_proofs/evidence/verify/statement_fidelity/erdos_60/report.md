---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_60/report
title: "Problem 60 statement fidelity"
desc: Independent statement review for Problem 60. The negative answer does not specify the powers-of-four family.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 60 statement fidelity

***

## Subject and independence

Independent statement reviewer (GPT-6), fresh isolated context, with no
role in constructing the subject or grading the review. Frozen 2026-12-21
UTC, examined 2026-12-21 at 22:07 UTC. The question is whether the type of
`Erdos60.erdos_60` in PALOMAR-2026-12-09-000059-v1 exactly denies the
uniform lower bound for ordinary four-cycle subgraphs of simple graphs.

The allowed and actual reading consisted of the assignment with the
following extracts, the unchanged challenge copy and the contract in
`docs/verification.md`. Resolve each filename against its indicated directory.

- Under `library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`,
  the Statement in `erdos_60.md` and the challenge declaration in
  `evidence/assets/erdos_60_formalization.tar.gz member erdos-60/Challenge.lean`.
- Under `wiki/problems/extremal_graph_theory/E0060/`, the Statement in
  `_index.md` and the Claim in
  `claims/2026_11_13_howe_huffman_kohlmeyer_kruer.md`.

I used the frozen text throughout. I saw the embedded comments and locators
but gave them no evidentiary weight. No excluded communications, searches,
prior assessments, standing or author rationale entered the review. The
derivations and witnesses below are the full independent check. No
mathematical computation or code was used.

## Restatement

Write $t(n)$ for the greatest number of edges of a simple graph of order
$n$ with no ordinary four-cycle. Let $s(G)$ count distinct subgraphs that
are four-cycles. The type says unconditionally that for every positive real
$c$ and every natural threshold $N$ there exist a natural $n\ge N$ and a
simple graph $G$ on $n$ vertices satisfying
$$
|E(G)|>t(n),\qquad s(G)<c\sqrt n.
$$
The order and graph may depend on both choices. This is a full negative
answer to the problem under the usual uniform meaning of $\gg$.

## Weakest steps and clause checks

### 1. The objects and threshold

A simple graph gives a symmetric loopless relation. A bijection onto
`Fin n` transports it in either direction, preserving unordered adjacent
pairs and inducing inverse maps on subgraphs by transporting vertices and
edges together. Thus `edgeFinset.card` counts each edge once. The adjacency
decision instance exists classically for every graph and can only decide
each pair according to that relation. Its universal binder imposes no
restriction or further hypothesis.

I read `cycleGraph 4` as the graph with successive residues modulo four
adjacent, including the wraparound pair. For `extremalNumber` the relevant
forbidden occurrence is an injective adjacency-preserving map into the
host. Its four distinct images and four cyclic edges give a subgraph.
Conversely, an isomorphism onto such a subgraph followed by inclusion gives
that map. Extra host edges survive neither as requirements nor exclusions.
There are finitely many edge subsets of the $\binom n2$ pairs and the empty
graph avoids the cycle. Thus the supremum of attainable avoiding edge
counts is attained and equals $t(n)$. The strict comparison excludes an
extremizer itself. For $n<4$ every graph avoids the cycle, so none qualifies.

### 2. Strongest attack on the copy count

I tried to make the type count only induced cycles, or collapse multiple
cycles on a fixed vertex set. In $K_4$ those readings give zero or one.
A `G.Subgraph` selects vertices and its own adjacency within the host.
`H'.coe` uses this adjacency on the selected vertices. An isomorphism to
the cycle forces exactly four vertices, ruling out even isolated extras,
and exactly the cyclic edges. Conversely each ordinary cycle selects those
data uniquely, even with chords in the host. There are only finitely many
choices of vertex and edge subsets, so `ncard` cannot vanish by its
infinite-set convention. The predicate `Nonempty` tests existence once per
subgraph, without counting the isomorphisms.

In $K_4$ deleting any perfect matching gives one such subgraph and its
complement recovers that matching. The partner of a specified vertex has
three choices, giving three cycles. Counting embeddings would give 24,
since there are four choices of start and two directions per cycle. This
constant factor would preserve the asymptotic question but spoil the exact
count. The type gives three. At the threshold, $K_4$ minus one edge still
has a cycle, while a triangle with an isolated vertex has none. In fact
$t(4)=4$ since a triangle with a pendant edge also avoids the cycle.
Thus even the five-edge host qualifies, with one ordinary cycle despite
its chord.

### 3. Uniformity and the stronger sequence

Inside the negation, the positive real precedes eventuality at infinity,
which gives one threshold for all larger natural orders and all graphs.
Integer orders agree on this tail. The count casts exactly to the reals,
and the square root is real. Negating the implication requires a qualifying
graph and strict failure of the weak lower bound. This gives the restatement.
Conversely its witness at any proposed constant and threshold contradicts
the inner assertion. Even an all-orders bound would follow from an eventual
one by shrinking the constant on the finite positive prefix, since every
qualifying graph has at least one copy and order zero is vacuous.

The type yields increasing orders with exactly $t(n)+1$ edges and
$s(G)=o(\sqrt n)$. At step $j\ge1$ take $c=1/j$ and require positive order
above all earlier orders. Delete excess edges down to $t(n)+1$, preserving
vertices. Every surviving cycle was already present. The resulting ratios
lie between zero and $1/j$. Conversely such a sequence defeats any fixed
positive constant arbitrarily far out.

In the supplied Claim, increasing powers of four tend to infinity and
$\sqrt{q_j^2+q_j+2}/q_j=\sqrt{1+1/q_j+2/q_j^2}\to1$. Hence its little-oh
bound implies the one just derived and contradicts every proposed uniform
bound. The reverse transfer lacks the prescribed orders. For instance,
orders $4^k$ for $k\ge1$ avoid all the requested orders with $q\ge4$ by
reduction modulo four. As a test of the quantifiers, a hypothetical minimum
copy count of one there and $\lceil\sqrt n\rceil$ elsewhere for $n\ge4$
would satisfy the denial while failing the restricted sequence condition.
This is a logical test of the asymptotic inference, not a graph construction.
Padding with isolated vertices preserves copies but can lose the strict
edge inequality as the extremal number increases. No transfer to those
orders is supplied. The result Statement matches exactly. The additional
arithmetic restriction in the Claim remains outside this finding.

## Checklist verdicts

- Quantifiers and scope pass. Every tail has a witness for each constant.
  No almost-all upgrade occurs. No density argument drops exceptions.
- Induction presupposing termination is inapplicable. Each finite sequence
  step uses the next threshold directly.
- Probabilistic and averaging heuristics and correlated samples are absent.
- Circularity passes for the comparison. Neither the construction claim nor
  the truth of the proposed denial is assumed to identify its meaning.
- Finite overreach passes. The small hosts test distinctions only.
- Relaxed or averaged convergence is absent. The limit uses actual witnesses.
- Model-class transport passes by the reversible labeling and subgraph maps.
  No axiom extension is proposed.
- Infinite-family uniformity passes by binder order, independent of examples.
- Extremal units pass by attainment in unordered edges and comparison of
  actual copy counts divided by the positive real square root on the tail.
- Consequences pass for the problem and the stated forward implication.
  Equivalence to the restricted sequence would overstate coverage.
- Carried hypotheses pass. Finite realizability of the maximum and the
  existence of enough edges for deletion are justified above.
- Composition passes for the statement comparison only. The proof boundary
  remains explicit below.
- Computation, certified brackets, capped routines, failing harness inputs,
  reproduction commands and cached gates are inapplicable. No numerical
  evidence, program, replay or rerun claim supports this review.
- Source fidelity passes for the supplied extracts. Verifier quotations
  are excluded and left to the grader. Verdict words are written in full.

## Premises and limits

No native claims, ledger rows, batch dependencies or external mathematical
theorems are used. The challenge type is the sole formal interface examined.
I assume the standard Mathlib meanings expanded above. The import sources,
version files and elaborated definitions were outside the extraction, so
I did not independently inspect the pinned implementation. In particular
the ordinary containment reading of the extremal number matters. Induced
avoidance would admit complete graphs and make the edge condition impossible.

The challenge has a placeholder proof. The external `erdos-60/Solution.lean`
was identified only by locator and remains unread. No proof, toolchain,
comparator, kernel replay or manuscript was assessed. No native declaration
manifest applies. The grader must resolve any reliance on unverified source
bindings and proof evidence separately.

## Verdict and grading

**refutation-failed** for statement fidelity. The registered type alone
expresses the full negative answer to Problem 60. It does not specify the
powers-of-four family. This review confers no proof acceptance or tier and
is submitted for grading by a distinct independent grader.
