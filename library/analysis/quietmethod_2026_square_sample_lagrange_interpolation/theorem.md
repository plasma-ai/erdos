---
name: analysis/quietmethod_2026_square_sample_lagrange_interpolation/theorem
title: "Theorem on everywhere unbounded Lebesgue functions"
desc: |
  The Lagrange interpolants converge at some point for each continuous
  function despite everywhere unbounded Lebesgue functions.
created: 2026-12-22T05:14:56Z
updated: 2026-12-22T05:14:56Z
---

# Theorem on everywhere unbounded Lebesgue functions

***

**Statement.** In [[analysis/quietmethod_2026_square_sample_lagrange_interpolation/_index|QuietMethod's manuscript]],
§1, p. 1, one can choose sets $X_n$ of $n$ distinct points of
$[-1,1]$, $n\ge1$, with the following properties. For each $x$ in
the interval the Lebesgue functions have infinite limsup at $x$.
For every real continuous $f$ there is an $x_f$ in the interval
where the Lagrange interpolants of degree at most $n-1$ converge
to $f(x_f)$.

**Proof pointer.** Sections 3–5 assign rows to sample pairs and
an exterior row to each stage. Points leaving the nested intervals
see high Lebesgue functions on later exterior rows. Points staying
in them see a high pair row at each stage. Sections 6–8 choose a
branch for $f$ using two of $k^2+1$ samples. The selected row has
error at most $3\|f\|_\infty/k+\omega_f(1/k)$. On the other rows
polynomial reproduction and a Lebesgue bound of two give at most
three times the best uniform approximation error.

**Read status.** Proof verified on pp. 1–8 for the interior interval
families in §5. The independent
[[../wiki/problems/analysis/E0671/claims/evidence/verify/whole_claim/_index|review and grade]]
include the simultaneous coefficient estimates and a derivation
of uniform approximation by Bernstein polynomials.

**Bears on.** [[../wiki/problems/analysis/E0671/_index|Problem 671]],
both questions with one array.
