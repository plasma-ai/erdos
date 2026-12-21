---
name: additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_3
title: "Theorem 3 on examples with restricted orders seven and sixteen"
desc: |
  Iqbal claims eventually periodic bases with ordinary and restricted
  orders respectively three and seven, and four and sixteen.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Rahim Iqbal,
[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/_index|Uniform Bounds on the Restricted Order of Asymptotic Additive Bases]],
`paper.tex`, Theorem 3 in Section 1, proof in Section 4.
`Erdos338/Main.lean`, lines 49–55, `lower_bound_f3` and `lower_bound_f4`,
with the sets in `Erdos338/Records.lean`.

**Statement.** For $d\ge2$ let $B_d=\{dq,dq+1:q=1,2,\ldots\}$. Iqbal
claims that $\{3,10\}\cup B_{12}$ has ordinary order $3$ and restricted
order $7$, and $\{3,10,28\}\cup B_{30}$ has ordinary order $4$ and
restricted order $16$. Each remains a basis after any finite deletion.

**Proof.** Compare the residue classes covered by allowing repeated uses
of the exceptional elements with those covered by subset sums of them.
The critical residues in the restricted calculation are $9$ modulo $12$
and $27$ modulo $30$.

**Read status.** Claims checked. Read the two examples and residue argument,
the Lean definitions and the final theorem declarations. No verification
or replay here.

## Bears on

- [[../wiki/problems/additive_bases/E0338/_index|Problem 338]] would require
  any uniform bound to satisfy $f(3)\ge7$ and $f(4)\ge16$.
