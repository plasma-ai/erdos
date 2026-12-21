---
name: integer_sequences/flanagan_2026_proposed_proof_erdos_708/eventual_exact
title: Flanagan's proposed eventual value of g
desc: |
  States that for all sufficiently large n the least sufficient budget is
  2n + 1 − w, where w is least with w(w+1) at least 6n.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Write $g(n)$ for the least sufficient budget of the modified Statement of
[[../wiki/problems/integer_sequences/E0708/_index|Problem 708]], and
$w(n)=\min\{v\in\mathbb N:v(v+1)\ge6n\}$. Flanagan claims that for all
sufficiently large $n$,

$$
g(n)=2n+1-w(n).
$$

No explicit threshold is given.

**Source.**
[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/_index|Flanagan]],
*An eventual exact value for the Erdős–Surányi interval product problem*,
13 December 2026, p. 1, theorem. See
[the project](https://github.com/mfflanag1/erdos-708/tree/b89ca0eb87e87c4386e7d0cec8fff8c5a0e04f53/eventual),
`Eventual708.pdf`, `proof/EventualFinal.lean`, `Eventual708.eventual_exact`,
and `proof/EventualCheck.lean`, `check_eventual_exact_least`.

**Proof pointer.** Section 1 gives the lower construction. For the upper
bound Flanagan counts positions blocked after removing a copy of the
smallest prime. This is meant to force each allocated input to have
exactly two prime factors, so that a graph inequality applies. The README
identifies Paliy's definition of $g$ and comparison estimates and Tripodo's
[SharpBlocks](https://github.com/jjtripodo-lgtm/erdos-708-sharp-blocks/tree/9bd6d42bc80577ccd3edebdc87960b2f7c2cfb58/SharpBlocks)
as inputs to the Lean proof.

**Read status.** Claims checked against the print and final Lean statements.
The imported proofs and the compatibility patch were not checked.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], a claim about
  the eventual exact value beyond the requested bounds.
