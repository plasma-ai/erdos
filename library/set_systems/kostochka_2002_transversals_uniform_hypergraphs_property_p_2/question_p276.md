---
name: set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/question_p276
title: "Question (p. 276, from [1]): is h(r,p,t) ≥ (1 − o(1))f(r,p,t) + r as r tends to infinity with p and t fixed?"
desc: |
  The first problem of Erdős, Fon-Der-Flaass, Kostochka and Tuza as Kostochka
  quotes it: whether the largest complete r-uniform hypergraph with property
  (p,t) is asymptotically extremal; at (p,t) = (7,2) a yes would give
  f(k,7) = (3/4 + o(1))k, the first question of Problem 644.
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T06:53:35Z
---

***

**Source.** P. 276 of Alexandr V. Kostochka, *Transversals in uniform
hypergraphs with property $(p,2)$*, Combinatorica 22 (2002), 275--285, DOI
10.1007/s004930200013, quoting "the first problem in [1]", the 1992 paper of
Erdős, Fon-Der-Flaass, Kostochka and Tuza, which the library does not hold;
the edition read is named on the
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/_index|source card]].

## Statement

Notation (pp. 275--276): $f(r,p,t)$ is the largest transversal number of an
$r$-uniform family in which every $p$ members have a transversal of at most
$t$ points, and "$h(r,p,t)$ is the maximum $n$ such that the complete
$r$-uniform hypergraph $K_n^r$ possesses property $(p,2)$" (p. 276; the
definition names $t=2$ while the symbol carries $t$). The complete
hypergraph $K_n^r$ has transversal number $n-r+1$.

**Question** (p. 276, quoted). "Prove or disprove that
$h(r,p,t)\geq(1-o(1))f(r,p,t)+r$ when $r$ tends to infinity while $p$ and $t$
are fixed."

**Context.** The paper says that for $p=3,4,5,6$ the worst families with
property $(p,2)$ are complete hypergraphs, so that
$f(r,p,2)=h(r,p,2)-r+1$, and that this exact equality fails at $p=7$: by [3],
$f(4k,7,2)\ge3k+1$ for $k\ge10$ while the worst complete $4k$-uniform family
with property $(7,2)$ has transversal number $3k$. "In spite of the examples
for $f(r,7,2)$, Erdős thought that probably for large $r$ and fixed $p$ and
$t$, complete $r$-uniform hypergraphs are ‘close’ to the ‘worst’ ones", and
the paper's aim is "to supply evidence in favor of Erdős’ insight for $t=2$"
(p. 276), which Theorem 1 does for large $p$: the complete hypergraphs give
more than $r/\sqrt p$ (Theorem A(i)), and Theorem 1 gives at most
$\frac{3\sqrt3}{4}r/(\sqrt p-o(\sqrt p))$. The paper does not answer the
question for any fixed $p$ and $t$.

## Status

Open as far as this paper shows; it records no answer.

## Read depth

Claims checked: the question, the definition of $h(r,p,t)$ and the context
were read clause by clause on the page image of p. 276. Nothing here is
independently reviewed.

## Bears on

- [[../wiki/problems/set_systems/E0644/_index|Problem 644]]: with the
  problem's $f(k,r)$ equal to the paper's $f(k,r,2)$, a yes at $(p,t)=(7,2)$
  answers the first question yes. The worst complete $4q$-uniform family with
  property $(7,2)$ has transversal number $3q$ (p. 276), so
  $h(4q,7,2)=7q-1$, and the inequality gives
  $f(4q,7)\le(1+o(1))(3q-1)$; with the lower bound $f(4q,7)\ge3q+1$ of
  [[set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/theorem_1|Fon-Der-Flaass, Kostochka and Woodall's Theorem 1]]
  and the monotonicity of $f(k,7)$ in $k$ that the problem page records, it
  gives $f(k,7)=(3/4+o(1))k$. For other $p$, a yes at $t=2$ would make
  $f(k,p)$ asymptotic to the transversal number of the largest complete
  $k$-uniform family with property $(p,2)$, which reduces the second question
  to complete families.
