---
name: integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge
title: Erdos145Registry.moments_converge
desc: |
  The registered Lean statement asserts a finite limit for every
  normalized power sum of gaps between consecutive squarefree integers.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $s(n)$ enumerate squarefree integers starting with $s(0)=1$. For
every real $\alpha\ge0$, the theorem asserts that there exists a real
$\beta$ such that, for real $x\to\infty$,

$$
\frac1x\sum_{s(n)\le\lfloor x\rfloor}
(s(n+1)-s(n))^\alpha\longrightarrow\beta.
$$

The index set in Lean is the preimage of the natural numbers between zero
and $\lfloor x\rfloor$ under `Nat.nth Squarefree` for $x\ge0$. The
statement has no abc hypothesis.

**Source.** The `dumbjack` repository, 13 December 2026,
[`Solution.lean`](https://github.com/dumbjack/erdos-145-lean/blob/65ad828feba8a608a4b52246bbf9522f1d7b827f/Solution.lean),
`Erdos145Registry.moments_converge`. The
[[integer_sequences/dumbjack_2026_erdos_145_lean/_index|card]] records the
maintainer's attribution and the version registered at Palomar.

**Read status.** Claims checked on 2026-12-20 in the theorem and its
abc bridge. No proof was verified or replayed here.

## Proof pointer

The proof invokes `JSP146.AgentB.Analysis.erdos145_unconditional` in
`Analysis/OpenAIABCBridge.lean`. In the same file `abcConjecture_of_OpenAI`
uses `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` from
[OpenAI's unrefereed development](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean#L46-L48).
The imported statement gives $c<K_\epsilon\operatorname{rad}(abc)^{1+\epsilon}$
for pairwise coprime positive integers $a+b=c$ and every $\epsilon>0$.
The bridge enlarges the constant to at least one and passes from a strict bound
to a weak one. This supplies the premise of `erdos145_exact_statement_of_ABC`,
the development's formulation of Granville's implication.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] asks
  for this convergence, with the same left-endpoint convention.
