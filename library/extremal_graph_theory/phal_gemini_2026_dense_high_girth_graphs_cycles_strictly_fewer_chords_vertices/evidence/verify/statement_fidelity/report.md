---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/statement_fidelity/report
title: "Problem 642 — Statement fidelity of the edge bound and limit"
desc: |
  Review for Problem 642. The two targets settle the edge bound question and
  the limit. The separate construction in Theorem 1.2 lies outside this check.
created: 2026-12-22T03:07:41Z
updated: 2026-12-22T03:07:41Z
---

# Problem 642 — Statement fidelity of the edge bound and limit

***

## Subject and independence

An independent mathematical statement reviewer (GPT-6) examined the text on
2026-12-22 UTC, frozen at 02:58:24 UTC that day. The review asks whether the
two selected declarations use the specified maximum over simple graphs and
express both the negative answer and the claimed divergence.

The allowed and actual read set for this problem was the supplied
`verification.md`, `subject.md` and `Challenge.lean`. The latter is the
[external statement file](https://github.com/shubhamphal/erdos-642/blob/c5de51e822b34a7128a7620ee8d7655c32449dd3/Challenge.lean)
identified in the extraction. The relevant lines are 12–18, 117–118 and
125–126. The following passages were supplied as excerpts.

- `wiki/problems/extremal_graph_theory/E0642/_index.md`, lines 26–28 and
  55–59.
- `wiki/problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini.md`,
  lines 35–38, 45–46 and 48–49.
- `library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1.md`,
  lines 18–23, and `theorem_1_2.md` in that directory, lines 18–23.

I worked in a fresh context with no role in authorship or construction and
no previous reliance on the results. I read the unchanged frozen material
without outside searches, author discussion or prior assessments. All checks
below are mathematical readings of the statements, independent of any proof
or computation.

## Restatement and verdicts

For each natural $n$, let $f(n)$ be the largest edge count of a simple graph
on $n$ vertices for which every simple cycle of length $\ell$ has strictly
fewer than $\ell$ graph edges joining nonconsecutive cycle vertices.

- **`Erdos642.not_erdos_642` — refutation-failed.** For every nonnegative
  real $C$ and every natural cutoff $N$, some $n\ge N$ has $f(n)>Cn$.
  This is a full negative answer to the proposed linear bound, with no extra
  hypothesis.
- **`Erdos642.tendsto_maxEdges_div_atTop` — refutation-failed.** For every
  real $B$ there is a natural cutoff beyond which **every** positive integer
  $n$ satisfies $f(n)/n\ge B$. This gives the full limit in Theorem 1.1 and
  suffices for the negative answer. Neither target states the separate
  bipartite construction of Theorem 1.2.

## Weakest points and attempted refutations

**Chord count.** The strongest attack was to test equality at the forbidden
boundary. Take a Hamiltonian cycle of $K_5$. Five of its ten edges are
cycle edges. Its five diagonals are chords, so the test must fail. Removing
one diagonal leaves this cycle with four chords and the test must succeed.
Counting all potential diagonals would still reject it. Counting oriented
edges twice would even reject a four-cycle in $K_4$, with two chords.

In `CyclesHaveMoreVerticesThanChords` the usual `IsChord` condition requires
an edge of the ambient graph with both ends on the walk and absent from its
edges. On a simple cycle the closing edge belongs to the walk. Each pair of
consecutive vertices is accounted for by exactly one cycle edge, since the
graph is simple. Thus the remaining edges on the support are precisely the
diagonals present. The set on `Sym2` counts each unordered edge once.
The strict comparison with `c.length` gives exactly the two sides of the
five-cycle test. The repeated starting vertex adds no vertex to the support,
so the edge length equals the number of distinct cycle vertices. The
`IsCycle` guard excludes a retraced edge and more general nonsimple closed
walks. Rechoosing a basepoint cannot change the count.

**Maximum.** Each graph on $n$ vertices can be relabeled on `Fin n` without
changing either count. Filtering the finite set of all such graphs examines
every cycle, including ones with chords. The edgeless graph qualifies
vacuously at every $n$, including zero. Therefore the supremum in
`maxEdges` is attained and cannot be the default for an empty family.
Both sets counted by `ncard` are finite because the vertex type is finite.
The value is the edge count of the whole graph, bounded by $\binom n2$.
There is no degree, bipartition, connectedness or girth restriction.

**Divergence versus failure of a bound.** To test a possible quantifier
swap, consider a comparison sequence equal to $\binom a2$ for
$a\le n<a^2$, where $a$ runs through $2,4,16,256,\ldots$ by repeated
squaring, and zero below two. It is nondecreasing and respects the simple
edge ceiling. Its ratio at $n=a$ is $(a-1)/2$, but at $n=a^2-1$ it is
$a/(2(a+1))<1/2$. This separates the two logical forms even under those
size constraints. It is only a test sequence. The limit declaration uses
`atTop` in both the natural domain and the real codomain, so it requires
the entire tail to exceed any fixed level. This excludes behavior of that
kind. Taking $B=C+1$ and $n\ge1$ contradicts an eventual bound $Cn$, and
therefore also a bound valid for every $n$.

## Checklist for both statements

- **Quantifiers and scope — match.** Every simple cycle at every basepoint is
  tested. Failure of an eventual bound permits arbitrarily late violations.
  The limit requires every sufficiently large index, with no exceptional set.
- **Model and conventions — match under the imported definitions below.**
  Both declarations use the same `maxEdges`. Real norms in the big-O
  comparison reduce to the nonnegative counts themselves. Division is real.
- **Uniformity — match.** Big-O would permit one constant and a cutoff.
  The limit allows its cutoff to depend on the requested level. Neither
  condition allows choosing a different maximum definition with $n$.
- **Extrema and boundary cases — match.** The maximum is nonempty and finite.
  At $n=0$ its value is zero. The value of real division at zero is immaterial
  to the tail. At orders one and two all simple graphs are acyclic.
- **Consequences and composition — match.** The limit entails both negative
  bound statements. The negation alone does not explicitly assert convergence.
  No construction theorem is needed to read either conclusion.
- **Circularity and hypotheses — clear at statement level.** The definitions
  use only graphs, walks, counts and a finite maximum. Both claims are
  unconditional.
- **Finite or statistical overreach — absent.** The examples distinguish
  interpretations. No average, sample or finite enumeration supplies a limit.
- **Computation and reproduction — inapplicable.** There is no numerical
  certificate, executable test or replay result relied on here.
- **Source and verdict fidelity — limited to the listed excerpts.** The
  comparison covers the question and both conclusions of Theorem 1.1.

## Premises and limits

I assumed the standard imported meanings of simple graphs, `IsCycle`,
`IsChord`, unordered edges, finite cardinality, supremum, big-O and filter
limits. In particular, the ambient-edge requirement in `IsChord` is essential.
Its imported implementation is outside the supplied files. I inspected the
local definitions directly. No local or external theorem was assumed true.
I did not inspect proofs, build inputs, elaborated terms or other imports,
run a replay, verify provenance or assess unselected declarations.
