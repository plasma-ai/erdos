---
name: diophantine_problems/kearney_2026_open_math_agents/erdos_936
title: "Erdős 936 in Lean, erdos_936.variants"
desc: |
  Steven Kearney claims eventual failure of powerfulness for both
  neighbors of powers of two and factorials from the finite obstruction
  in OpenAI's Lean development of abc.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Steven Kearney,
[*Erdős 936 in Lean*, version 1.0.0](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos936-v1.0.0),
12 December 2026, in
[[diophantine_problems/kearney_2026_open_math_agents/_index|open-math-agents]].
The version read in Lean is Kearney's port to Lean 4.35.0-rc2,
[Solution.lean](https://github.com/steven-khimba/palomar936/blob/54135e8a65b7e07f5342c5704538535021c88e47/Solution.lean#L155-L174),
registered as
[PALOMAR-2026-12-19-000261, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000261&version=1).
The port's `LICENSE` gives Apache-2.0. Its `NOTICE` records that license
for the OpenAI code and lists changes for the port. Both were read on
2026-12-20. No file of the port is held.

In `Erdos936.erdos_936.variants`, `two_pow_add_one` and `two_pow_sub_one`
state that $2^n+1$ and $2^n-1$, respectively, fail to be powerful for all
sufficiently large natural numbers $n$. The theorems `factorial_add_one`
and `factorial_sub_one` say the same of $n!+1$ and $n!-1$. The definitions
at lines 28–35 require $p^2\mid m$ for each prime $p\mid m$ for $m$ to be
powerful. These are all four assertions of
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

The declaration `finiteList` uses `OAI.NumberTheory.ABC.Rational.forbidden`
with `finite_obstruction` from OpenAI's unrefereed abc development.
The lemmas `exceptional_bound` and `cutoff` specialize to defect $1/4$.
For large $c=b+1$, they give $c^3<\operatorname{rad}(bc)^4$.
If one term $y$ is powerful, $\operatorname{rad}(y)^2\le c$. The other
term $x$ must then satisfy $x<\operatorname{rad}(x)^4$, which eventually
fails for both $2^n$ and $n!$ since $\operatorname{rad}(n!)\le4^n$.

**Read status.** Claims checked. The release description and the port's
definitions, conclusion and steps above were read on 2026-12-20. The
original Lean 4.34.1 archive was not examined. No proof was replayed here.
