---
name: ramsey_theory/he_2026_erdos_lean/erdos_996
title: HongJin HE's formalization of Ho's counterexample to Problem 996
desc: |
  For each exponent HE's Lean file claims a lacunary counterexample to
  almost-everywhere convergence with the required Fourier tail decay.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** HongJin HE, [[ramsey_theory/he_2026_erdos_lean/_index|erdos-lean]],
[`ErdosLean/Erdos996`](https://github.com/hongjin-he/erdos-lean/tree/7b4acaa3e4f4e47595f771564528d6fe78e1cbf2/ErdosLean/Erdos996),
18 September 2026, `Main.lean`, lines 53–63, `counterexample` and
`Erdos996.erdos_996`. The README credits Claude with assistance. The
repository's `LICENSE` gives Apache-2.0 (read 2026-12-20).

**Statement.** Write $S_m f$ for the symmetric Fourier sum through
frequency $m$ on $\mathbb T=\mathbb R/\mathbb Z$ with normalized Haar
measure. For every $C>0$ there are an $f\in L^2(\mathbb T;\mathbb C)$
and a sequence of natural numbers $n_j$ with $n_{j+1}>c n_j$ eventually
for some $c>1$ such that

$$
\|f-S_mf\|_2=O((\log\log\log m)^{-C}),
$$

but $N^{-1}\sum_{j<N}f(n_j x)$ fails to converge to $\int f$ on a set
of positive measure.

**Proof pointer.** The file adapts
[[analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/_index|Ho's dyadic spike construction]],
Corollary 1.4. In `Parts/Assembly.lean`, `exists_pointwise_counterexample`
(line 40) supplies a mean-zero function, $n_0\ge1$, $n_{j+1}\ge2n_j$ and a
positive lower bound on the modulus of infinitely many averages on a set
of positive measure. HE uses fixed spike heights and a union bound over
stages. The example may depend on $C$.

**Read status.** Claims checked on 2026-12-20 against `Statement.lean`,
`Main.lean` and the statement and opening steps of the assembly theorem.
The supporting estimates were not verified. No rebuild or replay was made.

## Bears on

- [[../wiki/problems/analysis/E0996/_index|Problem 996]] asks for a single
  exponent, so an example for each proposed exponent suffices.
