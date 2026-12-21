---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_611_threshold
title: The order of the clique threshold in Erdős Problem 611
desc: |
  Davis claims that forcing a clique transversal smaller than $(1-c)n$ takes
  a linear lower bound on maximal clique size for each fixed $0<c<1$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[THRESHOLD.md](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/erdos-611-clique-transversals/THRESHOLD.md),
opening Theorem. Announced in
[issue 830](https://github.com/1337isnot1337/solved-conjectures/issues/830#issuecomment-7639355451)
on 11 December 2026. The main branch and its MIT license were read on
2026-12-20.

**Theorem.** Fix $0<c<1$. Write $k_c(n)$ for the least integer $k$ such
that every $n$-vertex graph with all maximal cliques of size at least $k$
has a vertex set of size less than $(1-c)n$ meeting every maximal clique.
Davis claims $k_c(n)=\Theta_c(n)$. The examples for the lower bound have
all maximal cliques of size at least $\epsilon_c n$ for some $\epsilon_c>0$
and require strictly more than $(1-c)n$ vertices for all large $n$.

**Proof pointer.** The amplification lemma takes the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_611_linear_transversals|multipartite examples]]
at density $1/2$. It places copies on the edges of a fixed hypergraph,
permuting each fiber independently at each incidence. The aim is for every
set of density at least $c/2$ to contain a maximal independent set. The last
section adds independent twins to reach the desired order, then takes the
complement. The complete graph gives $k_c(n)\le n$ for large $n$.

**Read status.** Claims checked. The statement, amplification setup,
probability bound at assembly and final rounding step were read on
2026-12-20. The proof was not verified.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]]. The
  estimate would give the order in the second question, leaving the sharp
  constant open.
