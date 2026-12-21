---
name: number_theory/liu_2026_number_theory_notes/erdos_324
title: Liu's Theorem 1 on Sidon polynomials
desc: |
  Liu claims that each fixed $d\ge9$ admits one threshold for the step
  that works for all positive multiples of $d$ and all unit classes.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

**Theorem 1.** Peilin Liu,
[*Sidon polynomials and four-term relations in residue classes*](https://github.com/peilinliu66-dev/number-theory-notes/blob/7e08ca563cb5517b44c1d5cb47b8271d484c16f1/JSP-000270.md),
§1, version 1, printed 13 December 2026, linked on 12 December UTC in
[submission 5770](https://github.com/TheJustinSunPrize/awards/pull/5770).
The [[number_theory/liu_2026_number_theory_notes/_index|collection]] and
the note show no license for this manuscript as read on 2026-12-20.

Fix an integer $d\ge9$. Liu claims that for every sufficiently large
integer $M$, every integer $u$ coprime to $M$ and every integer $r\ge1$,
the polynomial $f(X)=(MX+u)^{dr}$ satisfies

$$
f(a)+f(b)=f(c)+f(e)\quad\Longrightarrow\quad
\{a,b\}=\{c,e\}\text{ as multisets}
$$

for all $a,b,c,e\in\mathbb Z$, allowing repeated inputs.

## Proof pointer

Section 2 uses Theorem C(i) of OpenAI's unrefereed *Vojta's conjecture
and strong Bombieri–Lang* with empty boundary. A Wronskian argument
excludes curves of genus at most one through nondegenerate points on the
four-term diagonal surface. Section 3 uses finitely many projective ratios
and roots of unity to exclude a relation in one unit class. After canceling
equal terms, the coefficients needed for pairs lie in $\{\pm1,\pm2\}$.

**Read status.** Claims checked against the whole note on 2026-12-20.
The argument and the cited finiteness result have not been verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] needs only
  $d=9$, $r=u=1$ and the pairs $0\le a<b$.
