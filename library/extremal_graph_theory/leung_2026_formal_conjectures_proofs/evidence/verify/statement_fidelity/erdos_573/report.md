---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_573/report
title: "Problem 573 statement fidelity"
desc: Independent statement review for Problem 573. The target gives the full negative answer if proved.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 573 statement fidelity

***

## Subject

An independent GPT-6 reviewer in a fresh, isolated context examined the
2026-12-21 UTC freeze on 2026-12-21 at 22:07 UTC. I had no role in authoring
the result or its proof. I tried to refute the match for registry entry
`PALOMAR-2026-12-08-000010-v1`, declaration `Erdos573.erdos_573`, including
`Erdos573.cycleExtremalNumber`. The question is whether the type gives a
complete negative answer for ordinary simple graphs and ordinary subgraphs,
and how much of the separate construction claim it expresses.

The frozen sources are identified below by directory and relative file.

- Under `library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`,
  the result Statement in `erdos_573.md`.
- Under `wiki/problems/extremal_graph_theory/E0573/`, the Statement and
  Formulation in `_index.md` and the Claim in
  `claims/2026_11_13_howe_huffman_kohlmeyer_kruer.md`.
- The supplied copy of `evidence/assets/erdos_60_formalization.tar.gz member erdos-573/Challenge.lean`
  corresponds to external source `erdos-573/Challenge.lean`. The proof
  locator is `erdos-573/Solution.lean` in that source tree.

All independent arguments and test cases are below. No computation or
independent code was needed.

## Independence

I read only the assigned extracts, the supplied `docs/verification.md`
contract and the unchanged challenge module. I relied on the freeze as
supplied. I ignored source comments and references as evidence. I received
no excluded material or substantive guidance and made no outside searches.
The solution, imported library bodies, toolchain, manifest, replay and
standing records were outside the supplied material. I did not inspect them.
No input needed for the comparison of statements was missing under the
standard library conventions specified below.

## Restatement

For each natural number $n$, consider every subset of the unordered pairs
of distinct members of an $n$-element set. Discard a subset if, for either
$k=3$ or $k=4$, some list of $k$ distinct members has all successive pairs
and the closing pair in the subset. Let $M(n)$ be the greatest remaining
size. Put $b(n)=(n/2)^{3/2}$ over the reals.

The declaration has no hypotheses. It says that there exists a real
$\epsilon>0$ such that for every natural threshold $N$ there exists an
integer $n\ge\max(1,N)$ with
$$
\left|M(n)/b(n)-1\right|\ge\epsilon.
$$
It specifies neither the sign of the deviation nor the orders witnessing it.

## Weakest steps

1. **Copies and labels.** A simple graph on `Fin n` is a symmetric,
   irreflexive adjacency relation. Every graph of order $n$ admits such
   labels by a bijection. Transport along the bijection or its inverse
   preserves edges and distinctness. For the two selected lengths,
   `cycleGraph k` joins cyclic neighbors modulo $k$, giving three edges on
   three vertices or the rim of a square on four. In `(cycleGraph k).Free G`
   the forbidden map goes from the cycle into $G$. A copy is injective and
   preserves edges. Reading the images in residue order gives the list in
   the restatement. Conversely each list gives that map, regardless of
   additional edges. Universal quantification over the set $\{3,4\}$
   requires both exclusions. These clauses exactly implement the problem's
   two forbidden subgraphs.

2. **Maximum.** The universe enumerates every such labeled graph, including
   disconnected graphs and isolates. The filter retains the empty edge set
   at every order, even zero, since both source cycles have edges. There
   are only $2^{\binom n2}$ candidates. The edge finset counts each
   unordered adjacent pair once, so its cardinality is at most $\binom n2$.
   The natural finite supremum of these nonempty data is attained. Thus it
   equals the result's $m(n)$ and the problem's extremal number in both
   directions. For $n=0,1,2$ the values are $0,0,1$. In particular a single
   edge counts once and cannot host a square by traversing it repeatedly.

3. **Limit and negation.** The cast precedes division, and the exponent
   also uses real division. Thus for $n\ge1$, $b(n)=n^{3/2}/(2\sqrt2)>0$.
   Asymptotic equivalence at natural `atTop` says $M-b=o(b)$, viewing $M$
   in the reals. For each positive $c$, eventually $|M-b|\le c|b|$.
   Divide on this tail and take $c=\epsilon/2$ to get ratio convergence
   to one. Conversely multiply the ratio error bound with tolerance $c$
   by $b$ to recover the little-o estimate. Zero has no effect. Negating
   convergence gives exactly the fixed tolerance above, even if bad
   indices have density zero. This is precisely the result Statement and
   the negation of the proposition asked about in the problem Statement.

## Strongest attack

I tried to distinguish the filter from the ordinary subgraph condition.
A square with one diagonal contains a square but no induced square, so it
tests the square clause alone. It fails the triangle clause too. In fact
every chord of a square creates a triangle, and triangles are automatically
induced. Even an induced reading would leave this joint filter unchanged.
Allowing noninjective maps would genuinely change it, since alternating
between the ends of an edge maps the square to that edge. A copy forbids
this identification. Reversing the map would even exclude the edgeless
one-vertex graph, which embeds into a triangle. The argument order in
`Free` excludes that reversal. No mismatch survives.

## Consequences and limits of the comparison

For positive integral $h$, $q=659^h$ makes
$n_q=q(1307\cdot659^{h-1}-1)$ integral and at least $1306q$, hence
unbounded with $n_q\to\infty$. If the claimed admissible graphs have
normalized counts tending to the stated $L=1.0000452143\ldots$, their
counts are bounded above by $M(n_q)$. Thus for every $t<L$ the extremal
ratio exceeds $t$ at arbitrarily large orders. Its upper limit is at least
$L>1$, which implies the target. This lower bound on a subsequence alone
does not determine the lower limit.

Conversely, failure of ratio convergence alone allows even a constant
ratio $1/2$. If one separately assumes the Formulation's bipartite
asymptotic, then $M\ge z$ by triangle exclusion in bipartite graphs and
$z/b\to1$. This excludes persistent downward deviations of any fixed
size, so the target then implies upper limit greater than one. Under the
same assumption $M/z\to1$ is equivalent to $M/b\to1$ by multiplication
or division by $z/b$, eventually positive. An upper bound
$M\le b+o(n^{3/2})$ also suffices by squeezing, and convergence gives
that bound by scaling back.

Even with the lower estimate, the abstract ratio equal to one at every
$n_q$ and two elsewhere has upper limit two and gives no gain at the
prescribed orders. There are infinitely many other orders since each
$n_q$ is divisible by 659. These sequence tests isolate logical information
in the limit clauses. They are not proposed graph extrema. The target
supplies no construction, specific excess, family of orders or lower limit
value. It cannot certify the full Claim or the accompanying manuscript.

## Checklist verdicts

- **Quantifiers and scope.** Pass. No almost-all upgrade or discarded
  exceptional set. The tail and its negation include every threshold.
- **Circularity.** Pass. The translation uses definitions in both directions.
  No induction, termination assumption or assumed answer enters it.
- **Model and convention changes.** Pass. Relabeling and copies give both
  transfers. No relaxation, averaged system or axiom extension is used.
- **Finite and statistical overreach.** Pass. Small graphs test conventions
  only. No finite extrapolation, sampling, probability or averaging.
- **Uniformity.** Pass. The tolerance is independent of the threshold.
  Positivity holds on one explicit tail. No finite evidence for uniformity.
- **Extremal conclusions.** Pass. Existence, boundedness, attainment and
  edge units hold at each order. The ratio comparison uses the same
  denominator at each witnessing order.
- **Consequences and composition.** Pass for the negative answer. The
  extra hypotheses for stronger conclusions are explicit above. No
  unverified construction or bipartite estimate enters the answer.
- **Computation.** Inapplicable. No numeric enclosure, iteration cap,
  periodic sampling, executable test or harness leg.
- **Reproduction.** Inapplicable. No rerun claim, cached result or
  computational gate supports this semantic verdict.
- **Source and verdict fidelity.** Pass for the supplied statements alone.
  There was no verifier quotation to check. Standing and verifier reports
  are reserved for separate grading. Verdict words appear in full.

## Premises

No native claim, ledger row or batch ordering is needed. I use the standard
meanings of the imported Mathlib interfaces in `SimpleGraph.Copy`,
`SimpleGraph.Finite`, `SimpleGraph.CycleGraph`, `AsymptoticEquivalent` and
`Pow.Real` as expanded above. I read their uses in the challenge only.
The bipartite estimate and graph family are conditional inputs solely to
the comparison of consequences. I read their supplied statements only.
I did not verify the decimal, any literature proof or attribution.

## Verdict and grading

**refutation-failed** for statement fidelity. The registered type alone
gives a full negative answer to Problem 573 if proved. The challenge
contains a placeholder proof. Proof identity, replay, axioms and acceptance
remain separate checks. This review awards no tier and leaves grading to
a distinct independent grader.
