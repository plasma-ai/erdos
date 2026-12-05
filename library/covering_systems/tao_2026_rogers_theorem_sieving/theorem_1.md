---
name: covering_systems/tao_2026_rogers_theorem_sieving/theorem_1
title: "Theorem 1: Rogers' theorem, zero classes leave the most survivors"
desc: |
  For fixed moduli, the density of the integers lying in none of the classes
  a_i mod q_i is largest when every a_i is zero.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Let $q_1,\ldots,q_k$ be positive integers and
$Q=\operatorname{lcm}(q_1,\ldots,q_k)$. For every choice of residues
$a_1,\ldots,a_k$,

$$
\#\{n\in\mathbb Z/Q\mathbb Z:\ n\not\equiv a_i\ (\mathrm{mod}\ q_i)\ \text{for all } i\}
\le
\#\{n\in\mathbb Z/Q\mathbb Z:\ n\not\equiv 0\ (\mathrm{mod}\ q_i)\ \text{for all } i\}.
$$

Equivalently (Theorem 3 of the post), in a finite cyclic group $G$ the union
of cosets $a_1+H_1,\ldots,a_k+H_k$ of subgroups has at least as many elements
as the union $H_1\cup\cdots\cup H_k$.

Since translating every class by the same integer changes no density, the
survivors are densest whenever all the $a_i$ are equal, and the covered
density is then smallest. For equal residues the covered set is a translate of
the integers divisible by some $q_i$, whose density inclusion-exclusion gives
as $\sum_i 1/q_i-\sum_{i<j}1/[q_i,q_j]+\cdots$, with $[\cdots]$ the least
common multiple.

**Source.** Terence Tao, "Rogers' theorem on sieving," What's new, 19 January
2026, Theorem 1 and Theorem 3 (the statements), Theorems 5 and 6 (the proof).
The theorem is C. A. Rogers', first printed in H. Halberstam and K. F. Roth,
*Sequences*, Vol. I (Clarendon Press, Oxford, 1966), pp. 242--244, as the post
and Filaseta, Ford, Konyagin, Pomerance and Yu (J. Amer. Math. Soc. 20 (2007),
p. 5 of arXiv:math/0507374v3) report; that book was not read for this page.

**Read status.** Claims checked: the statements of Theorems 1 and 3 were read
in the post on 2026-12-05. The proof outline was read as the post gives it;
the product step is described there as routine and was not written out here.
Nothing on this page is independently reviewed by this project.

## Proof outline

Work in $G=\mathbb Z/Q\mathbb Z$ and pass to complements, so that the claim is
that sliding cosets onto their subgroups can only shrink their union. Split
$G$ into its cyclic parts of prime-power order. In a cyclic group of
prime-power order the subgroups form a chain, so the union of the $H_j$ is the
largest $H_j$, and the coset of that subgroup alone is already as large. If
the inequality holds in two groups of coprime orders, every subgroup of their
product is a product of subgroups and every coset a product of cosets; applying
the inequality on each slice through one factor, then on each slice through the
other, and summing gives it for the product.

## Bears on

- [[../wiki/problems/covering_systems/E0278/_index|Problem 278]]: the second
  question, whether equal residues give the minimum covered density, is
  answered yes.
- [[../wiki/problems/covering_systems/E0281/_index|Problem 281]]: the step
  that reduces the problem to Davenport and Erdős's theorem.
