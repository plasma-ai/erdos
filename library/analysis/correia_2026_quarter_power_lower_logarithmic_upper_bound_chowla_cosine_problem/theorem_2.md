---
name: analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/theorem_2
title: Theorem 2
desc: |
  Claims an upper bound of $\sqrt n/(\log_2 n)^{2^{-35}}$ on the infimum
  of the depths of all $n$-term cosine sums for all sufficiently large $n$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** For every integer $n\ge 2^{2^{6144\cdot 2^{30}}}$,
[[analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/_index|Correia, p. 2, Theorem 2]]
claims

$$
\lambda(n)=
\inf_{\substack{S\subset\mathbb Z_{>0}\\ |S|=n}}
\left(-\min_{t\in\mathbb R}\sum_{s\in S}\cos(st)\right)
\le \frac{\sqrt n}{(\log_2 n)^{2^{-35}}}.
$$

Here the logarithm is to base two. Thus for every $c>0$ the infimum is
strictly below $c\sqrt n$ for all sufficiently large $n$, contradicting
the modified Statement of
[[../wiki/problems/analysis/E0510/_index|Problem 510]].

**Proof pointer.** Sections 5–8 quantify the
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1|prime-square construction]]
by limiting the number of auxiliary circle coordinates and bounding the
excluded primes. Equation (5.1) gives blocks at a range of sizes. The
proof on pp. 7–8 dilates successive blocks to keep the frequencies
distinct and uses positive Sidon differences and extra frequencies for
the final remainder.

**Read status.** Claims checked on pp. 1–2, including Remark 1.1. The block
estimate and the last steps of the construction were read. No proof or
computation was checked.
