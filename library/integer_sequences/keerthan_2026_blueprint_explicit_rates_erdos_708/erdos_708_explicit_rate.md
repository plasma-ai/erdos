---
name: integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_explicit_rate
title: Keerthan's first explicit rate
desc: |
  States an error bounded by 419n divided by the iterated logarithm once
  the latter is at least 419.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $g(n)$ be the least upper bound on the number of selections in the
modified Statement of
[[../wiki/problems/integer_sequences/E0708/_index|Problem 708]].
Write $\lg^*n$ for the number of iterations of the natural logarithm needed
to reach a value at most one. The paper states

$$
g(n)\le 2n+\frac{419n}{\lg^*n}\qquad(\lg^*n\ge419).
$$

**Source.**
[[integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/_index|Keerthan]],
[version 3](https://doi.org/10.5281/zenodo.25070011), Section 1, item 2,
p. 1.

**Proof pointer.** Section 3 bounds the threshold in begcdn's argument by
a tower of exponentials and converts the tower height used in
`erdos_708_explicit_rate` to the iterated logarithm in the display.

**Read status.** Claims checked in the print. The underlying Lean files
were not read.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], the first
  question with an explicit error.
