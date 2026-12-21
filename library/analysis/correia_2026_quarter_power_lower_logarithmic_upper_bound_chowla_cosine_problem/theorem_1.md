---
name: analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/theorem_1
title: Theorem 1
desc: |
  Claims a depth of at least $(2n)^{1/4}/2048$ for every cosine sum with
  $n$ distinct positive integer frequencies.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** For every $n\ge1$ and every $n$-element set $S$ of positive
integers,
[[analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/_index|Correia, p. 1, Theorem 1]]
claims

$$
-\min_{t\in\mathbb R}\sum_{s\in S}\cos(st)\ge\frac{(2n)^{1/4}}{2048}.
$$

This is a uniform lower bound for the depth in
[[../wiki/problems/analysis/E0510/_index|Problem 510]].

**Proof pointer.** Sections 2–4 use Shankar's reversible kernel and compare
rows in total variation by testing reflected samples at a fixed grid of
thresholds. Under the small-depth assumption (2.1), a row would be both
concentrated on a set of measure at most $1/4$ and close to all its
translates by connectedness of the circle. Averaging gives a contradiction.

**Read status.** Claims checked on p. 1. The kernel construction and closing
contradiction were read, without checking the estimates.
