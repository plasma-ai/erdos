---
name: number_theory/liu_2026_number_theory_notes/erdos_885_theorem_1
title: Theorem 1 of JSP-000736
desc: |
  Liu claims an absolute bound on the number of common factor differences
  of three distinct positive integers.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu, *The threshold for common factor differences*,
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/fdc57710bf96fc8580b889d2f22027fa7c308edb/JSP-000736.md),
Theorem 1 and Sections 1–2, dated 13 December 2026, posted 12 December UTC
([[number_theory/liu_2026_number_theory_notes/_index|collection]]).
No license appears in the note or its repository record read 2026-12-20.

**Statement.** Let $D(N)$ consist of the absolute differences of positive
integer factors with product $N$. Liu claims that some absolute $M$ satisfies

$$
\lvert D(N_1)\cap D(N_2)\cap D(N_3)\rvert\le M
$$

for every triple of distinct positive integers $N_1,N_2,N_3$.

**Proof pointer.** For each common difference $d$, every $d^2+4N_i$ is a
square. The note uses the genus-two curve $Y^2=\prod_{i=1}^3(T^2+4N_i)$.
Its uniform bound $B$ on rational points comes from applying Caporaso,
Harris and Mazur to the non-density conclusion Liu draws from Theorem C(i)
of OpenAI's unrefereed *Vojta's conjecture and strong Bombieri–Lang*.
The sign choices for $T,Y$ and two points at infinity give
$M=\lfloor B/4\rfloor$, allowing $d=0$.

**Read status.** Claims checked. The note was read on 2026-12-20. The
proof and its inputs were not verified.

**Bears on.** The bound gives the
[[number_theory/liu_2026_number_theory_notes/erdos_885_corollary_2|negative answer]]
claimed for [[../wiki/problems/divisors/E0885/_index|Problem 885]].
