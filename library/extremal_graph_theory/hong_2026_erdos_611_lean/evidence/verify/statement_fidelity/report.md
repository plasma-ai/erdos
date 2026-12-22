---
name: extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/statement_fidelity/report
title: "Problem 611 — Maximal cliques and transversal thresholds"
desc: |
  Review for Problem 611. The growth statement uses a fixed parameter strictly
  between zero and one.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 611 — Maximal cliques and transversal thresholds

***

## Subject and independence

I reviewed the statements independently in a fresh, isolated context
(model GPT-6). I had no role in their construction. The subject was
frozen on 2026-12-22 at 02:23 UTC and examined on 2026-12-22 at 02:24 UTC.
The formal source is `PALOMAR-2026-12-19-000234-v1`, archive member
`src/JSP496/Challenge.lean`. I checked all four registered declarations
and the definitions they use against the supplied sections of

- `library/extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets.md`
  (Statement),
- `wiki/problems/extremal_graph_theory/E0611/_index.md` (Statement and
  Formulation), and
- `wiki/problems/extremal_graph_theory/E0611/claims/2026_12_11_davis.md`
  (Claim).

The allowed and actual read set consisted of `subject.md`, `Challenge.lean`
and `verification.md` for Problems 611, 670 and 708. Only the mathematics
supplied for 611 enters this comparison. The supplied texts remained
unchanged. I saw no earlier judgments, proofs, private arguments or
outside search results. I checked the statement implications below
mathematically, without numerical computation.

## Restatement

Let $G$ be a simple graph on $n$ vertices. Let $q(G)$ be the least
cardinality among all inclusion-maximal cliques, and $T(G)$ the minimum
number of vertices meeting all inclusion-maximal cliques of size at least
two. Write $K_c(n)$ for the least natural $k$ such that for every such
graph, $q(G)\ge k$ implies $T(G)<(1-c)n$.

- `JSP496.R01_neg` says that some real $c>0$ and $\varepsilon>0$ admit,
  beyond every natural cutoff, some $n$ and some graph of that order with
  $q(G)\ge cn$ and $T(G)>\varepsilon n$.
- `JSP496.R01_strong` says that for every real $0<c<1$ there is a real
  $\delta>0$ such that **every** sufficiently large $n$ has a graph
  satisfying $q(G)\ge cn$ and $T(G)\ge\delta n$.
- `JSP496.R02_theta` says that for each real $0<c<1$ there are positive
  constants $a,b$ and a cutoff, all allowed to depend on $c$, such that
  $an\le K_c(n)\le bn$ for every $n$ at least that cutoff.
- `JSP496.erdos_611_all_targets` asserts the conjunction of the preceding
  three propositions. It imposes no shared witness or common cutoff.

## Weakest steps

1. **The finite graph definitions.** Relabeling any $n$-vertex graph by
   `Fin n` preserves adjacency, intersections and cardinalities. In
   `cliqueSizes` the order on finite sets is inclusion. Maximality tests
   every clique extension and there is no size restriction. A largest
   clique exists among the finitely many subsets since the empty set is
   a clique. Hence the set of maximal sizes is nonempty and
   `AllMaximalCliquesAtLeast` is exactly $q(G)$ at least the given real
   threshold, with no rounding down. `IsBigMaximalClique` adds the
   cutoff two. `IsCliqueTransversal` allows the meeting vertex to vary
   with the clique. The entire vertex set always works, so the natural
   infimum in `cliqueTransversalNumber` is the attained minimum. It is
   zero if there are no big cliques.
2. **The two negation strengths.** In `OriginalPartI`, both positive real
   parameters precede the eventual quantifier and the graph quantifier
   follows it. Negating gives arbitrarily large orders with a strict
   violation of the weak upper bound. The strong statement gives such
   violations, for example by taking $c=1/2$ and then
   $\varepsilon=\delta/2$ at positive orders. Neither this step nor the
   conjunction turns the bare negation into an all-large-order statement.
3. **The threshold and the strict examples.** Because $q(G)\le n$,
   $k=n+1$ suffices vacuously. Thus `cliqueThreshold` takes an attained
   natural minimum. Its real cast and `PartIIAnswer` are nonnegative.
   The two eventual norm bounds in `PartIITarget` give the displayed
   two-sided bounds by taking a reciprocal for the lower one. Positive
   constants can be used since $n$ is eventually positive. Conversely
   those two-sided bounds give the two norm estimates.

   Failure at an insufficient integer threshold gives only
   $T(G)\ge(1-c)n$. To get the **strict** examples in the Claim, use the
   target at $c'=c/2$. For all sufficiently large $n$, let
   $K_{c'}(n)\ge an$ with $a>0$, and test $k=K_{c'}(n)-1$. Once
   $an\ge2$, minimality yields a graph with
   $q(G)\ge k\ge an/2$ and $T(G)\ge(1-c/2)n>(1-c)n$.
   This gives $\epsilon_c=a/2$. Conversely, such examples rule out every
   threshold at most $\epsilon_c n$, and $n+1$ supplies the upper bound.
   There is no implication that the same graph witnesses the two parts.

## Strongest attack

The size test and the transversal test use different families of cliques.
A triangle plus an isolated vertex has $q=1$, whereas the smallest
maximal clique in the paper's size-at-least-two convention has size
three. At threshold two this graph passes only the latter test. Thus the
hypotheses do differ graph by graph. The fact that the threshold is large
does not by itself remove isolated vertices under the paper's convention.

For $n>0$ consider the possible counterexamples under the paper's
convention. An edgeless graph has $T=0$, so it cannot violate either
sublinearity at positive error or the strict upper bound for $0<c<1$.
For a graph with an edge, delete all $r$ isolated vertices. This leaves
every big maximal clique and the transversal minimum unchanged. Choose a
remaining vertex $v$ and replace it by a clique of $r+1$ vertices, each
joined outside the block exactly to the former neighbors of $v$.

Any maximal clique meeting the block contains the entire block, since
any omitted member could be added. Collapsing the block to $v$ gives
exactly the former maximal cliques containing $v$. Maximal cliques
avoiding the block are unchanged, since extendibility by a block member
is exactly former extendibility by $v$. No singleton maximal clique
remains and no old big clique shrinks. A transversal transfers forward
by replacing $v$, if selected, by one block member. It transfers backward
by replacing all selected block members, if any, by $v$. Neither transfer
increases its size. The new graph therefore has the same $n$ and $T$
and satisfies the all-clique size test at the original threshold.

This carries any offending graph to one tested by the formal definitions.
The reverse transfer is immediate because the all-clique size test implies
the big-clique test. Consequently the two conventions give identical
forcing thresholds for $n>0$ and $0<c<1$ and equivalent sublinearity
questions. The isolated-vertex attack fails at the level of conclusions.

## Checklist

The following checks cover all three components and their conjunction.

- **Quantifiers and scope.** Matched for the result and Claim. The
  negation gives cofinal violations, the strong target gives an entire
  tail of orders and the growth target is eventual. The conjunction
  retains each scope. Boundary cases are separated below.
- **Circularity.** No self-assumption or termination argument in the
  comparison. The graph transfer works for any graph with an edge,
  independently of the target asymptotics.
- **Model and convention changes.** The isolated-vertex example refutes
  pointwise identity of the tests. The two-way transfer above establishes
  the needed entailment without assuming pointwise identity.
- **Finite and statistical overreach.** None. The four-vertex graph tests
  the definitions. The general transfer and quantifier deductions use no
  finite extrapolation, density exception or average.
- **Uniformity.** The constants and cutoffs for the strong and growth
  statements may depend on $c$. The cutoff in the proposed sublinearity
  statement may also depend on $\varepsilon$. None depends on the graph.
- **Extremal conclusions.** Both natural infima are attained for the
  formal definitions. The real growth comparison measures the threshold
  itself. No sharp linear coefficient is asserted.
- **Consequences and composition.** Each target matches its own clause.
  The strong counterexamples disprove Part I and changing $c$ to $c/2$
  in Part II justifies the Claim's strict examples. All three conjuncts
  are present.
- **Computation.** Inapplicable. No numerical certificate, search limit,
  testing harness or enclosure enters this review.
- **Reproduction.** Inapplicable. No executable coverage or cached result
  supports these deductions.
- **Source and verdict fidelity.** Checked the supplied result, problem
  and Claim separately. The paper's convention comes from the supplied
  Formulation alone. No prior ruling or assertion of source copying is
  used.

## Premises

I use the ordinary meanings of simple graphs, finite-set inclusion,
pairwise adjacency, natural infima, eventual quantification and the two
norm bounds defining asymptotic equivalence up to constants. The
finite-set arguments and clique transfer supply the needed bridges.
No local claim, external theorem, pending standing or batch order is
needed. The three components are statements being compared, with no
proof assumed to verify another. Reading depth was statement only. I
did not inspect proofs, imported modules, build metadata or the underlying
paper.

## Verdict and limits

**refutation-failed** for each of `JSP496.R01_neg`,
`JSP496.R01_strong`, `JSP496.R02_theta` and
`JSP496.erdos_611_all_targets` on statement fidelity. The conjunction
suffices for the full supplied Claim, a negative answer to the first
question and the order of growth in the second for $0<c<1$. It leaves
the sharp constant open.

The second question literally says $c>0$. The growth target excludes
$c\ge1$. At those parameters and $n>0$ the strict upper bound is
nonpositive. Under the paper's convention the edgeless graph passes
every size test and defeats every threshold. Under the all-clique test
the complete graph defeats every $k\le n$, and $n+1$ works vacuously.
For the first question, $c=1$ allows only the complete graph among
graphs with edges, and $c>1$ allows none, so these cases add no
sublinearity obstruction. At $n=0$ the formal empty graph has $q=T=0$
and threshold one, while the paper's big-clique test is vacuous at every
threshold and $0<0$ fails. None of these boundary differences affects
the claimed asymptotic range.
