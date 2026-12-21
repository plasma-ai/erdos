---
name: distance_problems/an_2026_lean_proof_negative_answer_erdos_212/erdos_212_neg
title: "JSP196.erdos_212_neg"
desc: |
  An Xiru's Lean theorem denies the existence of a dense subset of the
  complex plane with all pairwise distances rational.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** An Xiru,
[[distance_problems/an_2026_lean_proof_negative_answer_erdos_212/_index|JSP-000196]],
[`JSP196/Main.lean`](https://github.com/dawncx0825/jsp-000196-erdos-212-lean/blob/fb16a5ccc159faad1444191414e7dc13c8e8871a/JSP196/Main.lean),
`JSP196.erdos_212_neg`, 13 December 2026.

## Statement

An states that no dense $S\subseteq\mathbb C$ has $|z-w|\in\mathbb Q$ for all
distinct $z,w\in S$. This is the negation of `Erdos212.erdos_212` in
Formal Conjectures, with no additional hypothesis.

## Proof pointer

`erdos_212_neg_of_interfaceI` consumes `interfaceI`, which the file
derives from `interfaceI_of_bombieriLang`. The submission describes the
intermediate step for monic separable sextics $f,g$ over a finitely
generated subfield $K$ of $\mathbb C$. The $K$-points of
$u^2=f(z)g(w)$ must project into the zero set of a nonzero polynomial in
$z,w$. Six fixed points give the sextics in Liu's construction. An
attributes the arithmetic step to OpenAI's `strong_bombieri_lang`.

**Read status.** Claims checked against `Main.lean` and the Formal
Conjectures statement on 2026-12-20. The proof pointer follows the main
file and An's account. No proof was verified or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]]
  identifies the Euclidean plane with $\mathbb C$ in this formalization.
