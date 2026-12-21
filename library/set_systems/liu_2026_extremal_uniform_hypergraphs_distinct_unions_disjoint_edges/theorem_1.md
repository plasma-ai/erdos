---
name: set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges/theorem_1
title: Theorem 1 on repeated unions of disjoint edges
desc: |
  Liu claims at most $\binom n2$ triples in an avoiding family, and an
  eventual maximum of $\binom{n-1}{r-1}+\lfloor(n-1)/r\rfloor$ for
  each fixed $r\ge4$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges/_index|Liu]],
Theorem 1 (p. 1). Write $g_r(n)$ for the maximum size of a family of
$r$-subsets of an $n$-set with no four distinct members $A,B,C,D$
satisfying $A\cap B=C\cap D=\emptyset$ and $A\cup B=C\cup D$.

**Statement.** Liu claims $g_3(n)\le\binom n2$ for every $n$. For each
fixed $r\ge4$, the claimed value for all sufficiently large $n$ is

$$
g_r(n)=\binom{n-1}{r-1}+\left\lfloor\frac{n-1}{r}\right\rfloor.
$$

The paper gives two forms for the maximizing family (Sections III.C.5
and IV.2.3). One consists of all edges through a point $v$ and a maximum
matching outside $v$. The other is possible when $r\mid n$. Omit one
star edge $\{v\}\cup P$ and take outside edges $\{x\}\cup P$ and
$\{x\}\cup Q$ for disjoint $(r-1)$-sets $P,Q$ avoiding $v,x$, with
$x\ne v$. Partition the remaining vertices into edges. For every fixed
$r\ge3$ the theorem states that the least forcing size satisfies

$$
F_r(n)=g_r(n)+1\sim\binom n{r-1}\quad(n\to\infty).
$$

**Proof pointer.** Part II bounds the triple count by counting pairs.
For triples the full star alone gives the matching leading term. Parts
III and IV treat $r=4$ and $r\ge5$ separately. In the equality analysis,
if $q$ star edges are missing, $(r-1)q$ cannot exceed the remainder of
$n-1$ modulo $r$, leaving only $q=0,1$.

**Formalization.** The September `JSP523/Basic.lean` requires all six
inequalities between the four edges. `JSP523/ExtremalScope.lean`,
`forcing_threshold_exact`, identifies the least forcing size.
`JSP523/MainTheorem.lean` supplies the eventual exact formula to
`coefficient_one_forcing_density_of_eventual_exact`, giving
`coefficient_one_forcing_density` without that hypothesis. The November
`Solution.lean` states `JSP523Palomar.rank_three_upper`, `coefficient_one`
and `exact_rank_at_least_four`. These three targets cover the numerical
claims. They do not state the classification.

**Read status.** Claims checked on pp. 1, 30 and 34 and against the Lean
statements of the bounds and asymptotic. Selected steps and the theorem
index were read for the proof structure. No proof audit or replay here.

## Bears on

- [[../wiki/problems/set_systems/E0643/_index|Problem 643]].
  The asymptotic covers both parts of
  the question for $t\ge3$.
