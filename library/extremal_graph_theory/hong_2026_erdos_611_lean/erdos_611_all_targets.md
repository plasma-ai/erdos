---
name: extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets
title: JSP496.erdos_611_all_targets
desc: |
  For each fixed $0<c<1$ the Lean theorem gives linear counterexamples to
  the sublinear bound and a linear threshold for saving a fraction $c$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[extremal_graph_theory/hong_2026_erdos_611_lean/_index|Erdős Problem 611 in Lean]],
registered revision of 17 December 2026. Under `src/JSP496/`,
`Challenge.lean` states the four targets, `Targets.lean` defines the
propositions used in the proofs and `R03_Closure.lean` proves them.

**Statement.** Let $q$ be the minimum size of an inclusion-maximal clique
and $T$ the fewest vertices meeting all maximal cliques of size at least
two. The graphs below are simple graphs on $\mathrm{Fin}\,n$. The theorem
asserts all three of the following.

- It is false that for every $c,\epsilon>0$, for all sufficiently large
  $n$, every graph with $q\ge cn$ satisfies $T\le\epsilon n$.
- For every $0<c<1$ there exists $\delta>0$ such that for each sufficiently
  large $n$ some graph satisfies $q\ge cn$ and $T\ge\delta n$.
- For each fixed $0<c<1$, the infimum of natural numbers $k$ for which
  $q\ge k$ implies $T<(1-c)n$ for every such graph is $\Theta_c(n)$.

**Proof pointer.** `R03_Closure.lean` uses `O04_linear_all_c` both in
the complement argument for `R01_strong` and in the threshold construction
for `R02_theta`. The first conclusion follows from the second. The
definitions of `cliqueSizes` and `IsBigMaximalClique` distinguish the
cliques used for $q$ and $T$. In the counterexamples $q\ge2$ for large $n$.

**Strict lower examples.** Write $K_c(n)$ for the threshold in the last
clause. It is an attained minimum since $n+1$ always suffices. Failure
at $K_c(n)-1$ gives only $T\ge(1-c)n$. Instead take $a>0$ with
$K_{c/2}(n)\ge an$ for all large $n$. Failure at $K_{c/2}(n)-1$ gives
a graph with $q\ge an-1\ge an/2$ and $T\ge(1-c/2)n>(1-c)n$ once
$an\ge2$. This is a consequence of the order estimate for $0<c<1$.

**Read status.** Proof verified for `JSP496.R01_neg`, `JSP496.R01_strong`,
`JSP496.R02_theta` and `JSP496.erdos_611_all_targets`. The
[[extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers all four proofs. The
[[extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day checks the conclusions and the transfer to the clique
convention of Erdős, Gallai and Tuza for $0<c<1$.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]].
  The first answer is negative. The second gives the order for each
  fixed $0<c<1$, leaving the sharp constant open.
