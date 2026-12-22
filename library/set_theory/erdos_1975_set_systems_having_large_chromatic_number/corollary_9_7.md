---
name: set_theory/erdos_1975_set_systems_having_large_chromatic_number/corollary_9_7
title: "Corollary 9.7 (p. 461) on simultaneous edge labeling"
desc: |
  A fixed edge labeling of a generalized Specker graph makes one color
  class contain edges of every label in each coloring below a cardinal
  threshold.
created: 2026-12-22T03:39:11Z
updated: 2026-12-22T03:39:11Z
---

***

## Statement

Let $\lambda$ be an infinite cardinal and let $\delta$ be the least
cardinal with $\lambda^\delta>\lambda$. For each integer $n\ge1$ the
generalized Specker graph $GS_n(\lambda)$ has an edge labeling by
$\lambda$ with the following property. For every $\theta<\delta$ and
every vertex coloring into $\theta$, there is a single color $a$ such
that for every label $\xi<\lambda$ some edge labeled $\xi$ has both
endpoints colored $a$.

This is $P(GS_n(\lambda),\lambda,\delta)$ in Definition 6.2 (p. 448).
The labeling is fixed before the coloring. Definition 8.2 (p. 456)
takes as vertices the strictly increasing $(n^2+n+1)$-tuples from
$\lambda$. Two tuples are adjacent if, after possibly exchanging $x$
and $y$, they satisfy

$$
x_n<y_0<x_{n+1}<y_1<\cdots<x_{n^2+n}<y_{n^2}.
$$

## Proof pointer

On p. 461 the authors apply Lemma 9.2 to the edge classes supplied by
the coloring in their proof of Theorem 8.1. They omit the details.

**Read status.** Claims checked. The two definitions and Corollary 9.7
were checked against the printed pages. The proof was not verified.

**Source.** P. Erdős, F. Galvin and A. Hajnal, *On set-systems having
large chromatic number and not containing prescribed subsystems*,
Infinite and finite sets, Vol. I (1975), pp. 425–513, §9,
[[set_theory/erdos_1975_set_systems_having_large_chromatic_number/_index|edition on the source card]].

## Bears on

- [[../wiki/problems/set_theory/E1177/_index|Problem 1177]]. In
  [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Li's construction]]
  take $n=2$ and $\lambda=2^\mu$ with $\mu$ infinite. There are
  $\lambda$ increasing seven-tuples. Since $\lambda^\theta=\lambda$
  for $0<\theta\le\mu$, the threshold satisfies $\mu^+\le\delta$.
  Thus a coloring with fewer than $\mu^+$ colors gives one color
  seeing all labels, including the label assigned to that color.
