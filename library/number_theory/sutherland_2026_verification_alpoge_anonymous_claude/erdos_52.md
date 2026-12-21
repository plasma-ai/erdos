---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_52
title: "ErdosSzemeredi.Statement over number fields"
desc: |
  Claims a uniform bound for many-fold sums and products in number fields
  of bounded degree. The two-fold bound over the rationals gives the
  integer sum-product estimate.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Alpöge–Anonymous–Claude, statement 19 of the
[7 December 2026 announcement](https://alpo.ge/statements_only.tar.gz),
in Andrew V. Sutherland's
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|readable edition of 16 December 2026]],
[statement file](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/ErdosSzemeredi.lean).
The file has no byline. Sutherland credits Levent Alpöge with the original
source in the notice. The edition's license and notice give Apache-2.0
(read 2026-12-20).

Let $T_0(x)=x$, $T_{k+1}(x)=2^{T_k(x)}$. For $d,n\ge0$ integers let $F$
be a number field of degree at most $d$ over $\mathbb Q$, and put
$\delta=1/(n+1)$. The statement joins two assertions.

**ThreeSets.** Suppose $A,B,C\subset F$ are finite and nonempty,
$0\notin A\cup C$, and the integer $N$ is at least each cardinality
and at least $T_9(10^9(n+1)^2+d)$. Then

$$
|A+B|>|A||B|N^{-\delta}\quad\text{or}\quad
|AC|>|A||C|N^{-\delta}.
$$

**ManyTerms.** Write $hA$ and $A^{(h)}$ for the sets of sums and products
of $h$ entries of $A$, allowing repetitions. For every integer $h\ge2$
and every finite nonempty $A\subset F$,

$$
|A|^{h-\delta}\le T_9(10^9 h^4(n+1)^2+d+1)
\max(|hA|,|A^{(h)}|).
$$

## Proof pointer

Project 03's
[proof file](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/03-effective-mordell-skolem-ridout/src/Statements/ErdosSzemerediProved.lean)
identifies the definitions by reflexivity and combines the two results
from the sum-product estimates in the effective Vojta inequality
development as `ErdosSzemerediProof.theoremProved`. The announced file
alone contains a proof placeholder.

For $h=2$, $d=1$ and $F=\mathbb Q$, embedding an integer set preserves
all three cardinalities. Choosing $n$ with $\delta<\epsilon$ gives
the exponent $2-\epsilon$ for nonempty sets.
[Sanjay Keerthan's Lean derivation](https://github.com/8crsk/alpoge-fc-bridges/blob/v1.0/EndToEnd/Erdos52EndToEnd.lean)
of 17 December 2026 also treats the empty set for $0<\epsilon<1$.

**Read status.** Claims checked on 2026-12-20 against the published
definitions and proof target. The final combination and Keerthan's
specialization were read. The underlying proofs were not audited or
replayed. [Sutherland's checks](https://math.mit.edu/~drew/alpoge-anon-claude/)
of 16 December report a pass for statement 19.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0052/_index|Problem 52]] by taking
  two terms over $\mathbb Q$ and restricting to integers.
