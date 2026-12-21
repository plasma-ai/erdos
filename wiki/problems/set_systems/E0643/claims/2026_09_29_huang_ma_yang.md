---
name: problems/set_systems/E0643/claims/2026_09_29_huang_ma_yang
title: Huang, Ma and Yang's proof of Füredi's conjecture for t at least 4
desc: |
  Huang, Ma and Yang's 2026 preprint claims a proof of Füredi's conjecture: for
  fixed $t\ge4$ and large $n$ the extremal number is
  $\binom{n-1}{t-1}+\lfloor(n-1)/t\rfloor$. This gives the asymptotic for every
  $t\ge4$.
authors:
- Hao Huang
- Jie Ma
- Tianchi Yang
status: claimed
claim: proved
scope: partial
settles:
- higher_uniformity
published: 2026-09-29
submitted: null
links:
- url: https://arxiv.org/abs/2609.37744v1
  kind: preprint
  date: 2026-09-29
- url: https://www.erdosproblems.com/forum/thread/643
  kind: discussion
  date: 2026-10-03
- url: https://github.com/lefttosolve2/open-math-agents/pull/37257
  kind: formalization
  date: 2026-11-28
- url: https://github.com/aliuyar1234/lean4-landmark-formalizations/tree/main/10-erdos-643-hypergraph-turan
  kind: formalization
- url: https://doi.org/10.5281/zenodo.24765133
  kind: record
  date: 2026-12-03
- url: https://github.com/miraleung/formal-conjectures-proofs/tree/e9d5fe02a609187db84fd7e2d27c0199b09d4fd0/erdos-643-parts-i
  kind: formalization
  date: 2026-12-03
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000039&version=1
  kind: record
  date: 2026-12-03
created: 2026-10-07T19:24:39Z
updated: 2026-10-28T18:59:22Z
---

***

**Claim.** Theorem 1.2 of Hao Huang, Jie Ma and Tianchi Yang, *Extremal
hypergraphs without generalized 4-cycles* (arXiv:2609.37744v1), states: for
every fixed $r\ge4$ and all sufficiently large $n$,
$f_r(n)=\binom{n-1}{r-1}+\lfloor(n-1)/r\rfloor$, where $f_r(n)$ is the largest
number of edges of an $n$-vertex $r$-uniform hypergraph with no generalized
4-cycle, four distinct edges $A,B,C,D$ with $A\cup B=C\cup D$ and
$A\cap B=C\cap D=\emptyset$. The theorem also determines the extremal
hypergraphs: each is isomorphic to the paper's construction (C1), the full
star at one vertex together with a maximum matching of $r$-sets among the
other $n-1$ vertices, or, when $r$ divides $n$, to (C2), the same hypergraph
with one matching edge shifted by one vertex. The paper calls the statement
the Erdős–Füredi conjecture (its Conjecture 1.1), after Füredi's 1984
conjecture that Füredi's lower bound is sharp for $r\ge4$, which
erdosproblems.com records. The $f(n;t)$ of
[[problems/set_systems/E0643/_index|Problem 643]] is the least edge count that
forces such four edges, so $f(n;t)=f_t(n)+1$, and for fixed $t\ge3$ the identity
$\binom{n-1}{t-1}=\frac{n-t+1}{n}\binom{n}{t-1}$ with
$\lfloor(n-1)/t\rfloor=O(n)$ gives $f(n;t)=(1+o(1))\binom{n}{t-1}$ for every
fixed $t\ge4$, the problem's question answered yes for those $t$, with the exact
value for large $n$. The case $t=3$ is not covered: the paper's Section 7 says
that several steps of the argument need $r\ge4$ and leaves the 3-uniform case of
Conjecture 1.1 open.

**Submission note.** Mira Leung (account miraleung) registered a separate
formalization of the asymptotic in Palomar on 3 December 2026. Entry
PALOMAR-2026-12-03-000039, version 1, gives this abstract

> Formal Lean 4 proof of Erdős Problem 643 Part i (`Erdos643.erdos_643.parts.i`
> in google-deepmind/formal-conjectures). Determines the exact asymptotic
> forcing threshold f(n; t) for t-uniform hypergraphs on n vertices forcing two
> distinct disjoint pairs of edges with the same union (A ∪ B = C ∪ D, A ∩ B = C
> ∩ D = ∅): f(n; 1) ~ n, f(n; 2) ~ (1/2) n^(3/2) via projective-plane polarity
> graphs and short-interval prime gaps (Newman's Tauberian theorem), f(n; 3) ~
> choose(n, 2) via a TriGraph discharging argument, and f(n; t) ~ choose(n, t-1)
> for all t >= 4 via local star potentials, Baranyai partitioning, and a
> bipartite deletion lemma.

**Covers.** The question for every fixed $t\ge4$, the part
`higher_uniformity`, with the exact value of $f(n;t)$ for all sufficiently
large $n$ and the extremal hypergraphs. The case $t=3$, the part
`three_uniform`, where the conjectured bound is $f(n;3)\le\binom n2+1$ for large
$n$, is not covered;
[[problems/set_systems/E0643/claims/2026_10_25_zhang|Zhang's preprint]] claims
it.

**Formalization.** The
[[../library/set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/exact_t_ge_four|Lean proof archived by Ali Uyar]]
targets the exact maximum for $t\ge4$. It omits the classification and
stability statements. Uyar's note reports a Left to Solve check and
a merge on 28 November 2026. Its Zenodo record credits AI assistance,
and the Lean header credits `justusklocke-cloud` and `peyton-thalman`
with components. Separately,
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_643|Mira Leung's formalization]]
adapts the argument for the asymptotic alone in this range. Leung reports
self-assessment. Neither development was built here.

**Dating.** The arXiv submission dates to 29 September 2026. A comment
in the erdosproblems.com thread linked it on 3 October. The public
submission of [[problems/set_systems/E0643/claims/2026_09_29_liu|Liu]]
on 29 September also claims the exact count.

**Standing.** The authors state that AI tools were used only for
proofreading and not in generating the mathematical ideas. The preprint is not
refereed, the erdosproblems.com label was OPEN and its commentary does not
credit the result, and nothing was built here, so the claim stays `claimed`.

**Depends on.** Nothing in this wiki; the claim rests on the cited preprint.
