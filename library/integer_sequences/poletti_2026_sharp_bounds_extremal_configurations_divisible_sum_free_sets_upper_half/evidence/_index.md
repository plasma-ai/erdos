---
name: integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/evidence
title: A search of small maxima for upper-half sets with property P_r
desc: |
  Enumerates, for 3 and 4 summands, every upper-half set of small maximum
  with property P_r and at least the stated largest size, and checks where
  the bound and the extremal sets of Theorem 2 already hold.
created: 2026-12-05T00:03:29Z
updated: 2026-12-05T00:03:29Z
---

# A search of small maxima for upper-half sets with property P_r

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|..]]

***

The [entry point](main.py) looks at how the statement of
[Theorem 2](../theorem_2.md) behaves at maxima far below its threshold
$T=128r^2(r+1)$, which is $4608$ for $r=3$ and $10240$ for $r=4$. The theorem
claims nothing there, and the search proves no case of it. It needs no input
file.

A set has property $\mathcal P_r$ when no member divides a sum of exactly $r$
strictly larger members, repetitions allowed. For a maximum $M$ write
$Q=\lceil M/(r+1)\rceil$ and $f=M-Q$. For $r=3$ and every $M$ from $1$ to
$72$, and for $r=4$ and every $M$ from $1$ to $80$, the program enumerates
every set in $(M/2,M]$ with maximum $M$, property $\mathcal P_r$ and at least
$Q$ members, deciding the candidates from $M-1$ downward and keeping a
candidate only when no sum of $r$ members already chosen is a multiple of it.
It checks three things for each $r$:

- a set with more than $Q$ members exists exactly at $M=3,7,8,11$ for $r=3$
  and at $M=4,5,10$ for $r=4$;
- for every $M$ from $32$ to $72$ ($r=3$) and from $41$ to $80$ ($r=4$) the
  sets with $Q$ members are exactly the interval $[f+1,M]$ and, when
  $M\equiv r\pmod{r+1}$, the set $[f,M]\setminus\{M-1\}$, the two families
  the theorem names;
- at $M=31$ ($r=3$) and $M=40$ ($r=4$) they are not.

The controls are the paper's two examples ($\{5,6,9\}$ has $\mathcal P_3$ and
not $\mathcal P_2$; $\{5,7,8\}$ has $\mathcal P_3$) and a comparison of the
search with a direct test of every subset for each $M\le18$. The search is
exhaustive in the ranges stated and says nothing about a larger maximum or a
larger $r$.

All arithmetic uses Python integers. Dependencies are the standard library and
the root `tools` package in the repository environment. Run from the
repository root with its supported Python version and root environment:

```bash
uv sync --group test --group lint --group type
uv run --no-sync python library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/evidence/main.py
uv run --no-sync python -O library/integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/evidence/main.py
```

The full search takes about a minute. With `--quick` it stops at $M=56$
($r=3$) and $M=60$ ($r=4$) and takes a few seconds; the three checks are then
made on those shorter ranges. A failed check exits nonzero, also under `-O`.
