---
name: set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_4_3
title: "Theorem 4.3: no pattern non-jump below 2 r!/r^r for r >= 4"
desc: |
  Shaw's lower bound for every non-jump proved by the finite-pattern
  Frankl-Rödl method: at least 6(5 sqrt 5 - 2)/121 for 3-graphs and at
  least 2r!/r^r for r at least 4.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

**Theorem 4.3** (p. 13). Suppose an $r$-pattern $P$ meets the conditions of
the paper's Theorem 3.1 and so proves, by the Frankl--Rödl method, that
$\alpha$ is a non-jump for $r$-graphs. Then

1. for $r=3$, $\alpha\ge\frac6{121}(5\sqrt5-2)=0.4552\ldots$;
2. for $r\ge4$, $\alpha\ge2\cdot r!/r^r$.

The two bounds are attained by the paper's Theorems 1.3 and 1.2, so they are
the smallest non-jumps this form of the method can prove.

**Source.** B. R. Shaw, *Minimal hypergraph non-jumps*, arXiv:2506.09620v1
(the copy read), Theorem 4.3 on p. 13; published in European J. Combin. 137
(2026), 104400. The card is
[[set_systems/shaw_2026_minimal_hypergraph_non_jumps/_index|Shaw 2026]].

**Read status.** Claims checked: the statement was read clause by clause in
the arXiv v1 text; the proof was read for structure only.

## Proof pointer

The method needs a vertex $v$ with $\lambda(\mathrm{FR}_v(P))=\lambda(P)$;
the proof shows first that some edge of $P$ must contain $v$ at least twice,
and then bounds $\lambda(P)$ below by weighting the vertices of that edge
(p. 13).

## Dependencies

Theorem 3.1 of the paper, at statement level.

## Bears on

- [[../wiki/problems/set_systems/E1075/_index|Problem 1075]]: the problem's
  endpoint $r!/r^r$ lies below this barrier for every $r\ge3$, so a non-jump
  there cannot come from a single finite pattern by this method; the paper
  (p. 14) says that settling the case $2/9$ will need new techniques.
