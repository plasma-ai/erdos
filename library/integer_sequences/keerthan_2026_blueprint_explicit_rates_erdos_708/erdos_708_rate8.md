---
name: integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_rate8
title: Keerthan's rate with eight iterated logarithms
desc: |
  Gives an explicit upper bound with error proportional to n divided by the
  square root of the eighth iterated natural logarithm.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $g(n)$ be the least sufficient budget of the modified Statement of
[[../wiki/problems/integer_sequences/E0708/_index|Problem 708]]. Superscripts
in parentheses denote iteration of the natural logarithm or exponential.
The paper states

$$
g(n)\le 2n+\frac{2^{19}n}{\sqrt{\log^{(8)}n}}
\qquad(n\ge \exp^{(8)}(2^{38})).
$$

**Source.**
[[integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/_index|Keerthan]],
[version 3](https://doi.org/10.5281/zenodo.25070011), Section 1, item 3,
pp. 1–2.

**Proof pointer.** Sections 3b and 3c refine the count of witnesses to rare
classes of integers in the sparse range of begcdn's proof. The resulting
threshold for an excess of $\delta n$ is $\exp^{(8)}(2^{38}\delta^{-2})$.
Section 3c identifies `Erdos708.ExplicitRate2.erdos_708_rate8`.

**Read status.** Claims checked against the print. No proof verification
or Lean replay was made here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], the asymptotic
  question. The error term does not give the uniform $2n$ bound.
