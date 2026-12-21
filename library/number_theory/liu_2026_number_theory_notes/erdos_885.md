---
name: number_theory/liu_2026_number_theory_notes/erdos_885
title: Erdos885.erdos_885 in JSP736.lean
desc: |
  Liu's Lean development claims a negative answer by bounding the smaller
  side of a rectangle of square sums.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu with OpenAI Codex,
[JSP736.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/b737e3820186c7736f4c946ef852803f8b8f3557/JSP736.lean),
13 December 2026, `Erdos885.erdos_885`
([[number_theory/liu_2026_number_theory_notes/_index|collection]]).
The repository's `LICENSE` gives Apache-2.0, read 2026-12-20.

**Statement.** The theorem negates the assertion that for every $k\ge1$
there is a set of $k$ positive integers whose factor difference sets have
at least $k$ elements in common. The factors in the definition are natural
numbers and have positive product.

**Proof pointer.** The proof uses `Erdos885.uniform`. For some $K\ge2$,
a finite set of at least $K$ natural numbers has fewer than $K$ common
differences. Take the two sets of values $4N$ and $d^2$. Every sum is a
square, since $N=ab$ and $d=|a-b|$ give $4N+d^2=(a+b)^2$. In
`SquareGrid.lean`, `integer_bound` excludes such a rectangle with both
sides of size at least $K$ by passing to rationals. The argument uses a
polynomial obstruction and a grid bound. `SquareGrid/Height.lean` applies
OpenAI's unrefereed `uniformFormsBound`, imported via `SquareGrid/Local.lean`.

**Read status.** Claims checked. Read `JSP736.lean`, `SquareGrid.lean` and
the height argument's use of the input on 2026-12-20. No build or proof
verification.

**Bears on.** This is a second argument for the negative answer to
[[../wiki/problems/divisors/E0885/_index|Problem 885]]. It does not state
the
[[number_theory/liu_2026_number_theory_notes/erdos_885_theorem_1|bound for triples]].
