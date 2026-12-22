---
name: integer_sequences/tripodo_2026_two_sites_per_input/theorem_1
title: "Theorem 1. Tripodo's simultaneous prime-power bound"
desc: |
  States that two positions per input suffice to match the number of
  multiples of each prime power in the input set.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

For a finite set $C$ of integers let $d_{r,j}(C)$ count its elements
divisible by $r^j$. Let $W\ge0$ be an integer, $A\subseteq\{2,\ldots,W\}$
and $I$ any interval of $W$ consecutive integers. Tripodo claims that one
set $B\subseteq I$ satisfies

$$
|B|\le2|A|,\qquad d_{r,j}(B)\ge d_{r,j}(A)
\quad\text{for every prime }r\text{ and every integer }j\ge1.
$$

**Source.**
[[integer_sequences/tripodo_2026_two_sites_per_input/_index|Tripodo]],
[manuscript](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted/blob/4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa/paper/Erdos-708-unrestricted.pdf),
Theorem 1, p. 1.

**Proof pointer.** Section 2 uses two matchings, one for each color in a
partition of the primes. Lemma 2, stated on p. 2, supplies the sieve
comparison used to choose distinct positions for inputs with at least
three prime divisors.

**Read status.** Claims checked on p. 1. The outline and start of the
allocation argument were read without checking the proof. The
[[integer_sequences/tripodo_2026_two_sites_per_input/cover|two registered theorems]]
require product divisibility alone. They impose no separate bounds
on the counts $d_{r,j}(B)$.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]]. Summing over
  $j$ gives the divisibility needed for each prime when $0\notin B$.
  If $0\in B$ the selected product is zero.
