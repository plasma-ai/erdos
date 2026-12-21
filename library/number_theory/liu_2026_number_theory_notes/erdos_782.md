---
name: number_theory/liu_2026_number_theory_notes/erdos_782
title: Liu's Theorem 1 on configurations in the squares
desc: |
  Liu states explicit bounds in terms of a uniform genus-two point
  bound for quasi-progressions and Hilbert cubes of integer squares.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

**Theorem 1.** Peilin Liu,
[*Quasi-progressions and Hilbert cubes in a finite union of rational square classes*](https://github.com/peilinliu66-dev/number-theory-notes/blob/550a62e60cbfd12c7ab0c0f00f410b7700b7febb/JSP-000642.md),
§1, version 1, printed 13 December 2026, linked on 12 December UTC in
[submission 5768](https://github.com/TheJustinSunPrize/awards/pull/5768).
The [[number_theory/liu_2026_number_theory_notes/_index|collection]] and
the note show no license for this manuscript as read on 2026-12-20.

Liu claims there is a uniform integer bound $B$ on the number of rational
points of a smooth projective geometrically integral curve of genus two
over $\mathbb Q$. With $M=1+\lfloor(B-6)/2\rfloor$ he states the following.

1. If $x_1,\ldots,x_k$ are integer squares and successive gaps lie in
   $[d,d+C]$ for integers $d\ge1$ and $C\ge0$, then $k\le4+M(C+1)^4$.
2. Let $H$ consist of an integer $a$ plus all subset sums of $h$ nonzero
   integers. If $H$ consists of squares, then $h\le3+M$ and $|H|\le16M$.
   If all subset sums are distinct, then $h\le3+\lfloor\log_2 M\rfloor$.

## Proof pointer

Section 2 invokes OpenAI's unrefereed *Vojta's conjecture and strong
Bombieri–Lang*, Theorem C(i) with empty boundary, then Caporaso, Harris
and Mazur's Theorem 1.1 for $B$. Five distinct fixed shifts $s_i$ starting
at zero lead to $Y^2=\prod_i(X+s_i)$. Six rational branch points and two
points for each positive start leave at most $M$ starts including zero.
Section 3 counts strings of four gaps. For cubes it makes the generators
positive by translating the base, then uses the first four generators to
form the shifts and the rest to supply distinct starts.

**Read status.** Claims checked against the whole note on 2026-12-20.
The argument and its inputs have not been verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0782/_index|#782]] asks for
  unbounded length and unbounded cube size, both denied by the estimates.
