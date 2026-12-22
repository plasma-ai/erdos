---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_996
title: Leung's disproof of the lacunary averages assertion
desc: |
  Mira Leung proves that no triple-logarithmic Fourier tail exponent
  guarantees almost-everywhere convergence to the integral along all
  lacunary sequences.
created: 2026-12-20T02:30:32Z
updated: 2026-12-21T22:27:08Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[`erdos-996`](https://github.com/miraleung/formal-conjectures-proofs/tree/e9d5fe02a609187db84fd7e2d27c0199b09d4fd0/erdos-996),
`Solution.lean`, `Erdos996.erdos_996`, and `Erdos996/Proof.lean`,
`erdos_996_proof` (line 3377). The version of 1 December 2026 is the one
[registered by Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000008&version=1)
on 9 December. The file headers and `formalization.yaml` specify
Apache-2.0 (read 2026-12-20).

**Statement.** On $\mathbb T=\mathbb R/\mathbb Z$ with Haar probability
measure let $S_m$ denote the symmetric Fourier sum over $|j|\le m$. The
file negates the following assertion. Some $C>0$ works for all
$f\in L^2(\mathbb T;\mathbb C)$ and all sequences of natural numbers
$n_j$ with $c n_j<n_{j+1}$ eventually for some $c>1$, in the sense that
$\|f-S_m f\|_2=O((\log\log\log m)^{-C})$ implies

$$
\frac1N\sum_{0\le j<N} f(n_j x)\longrightarrow\int_{\mathbb T} f
\quad\text{for almost every }x.
$$

**Proof pointer.** `counterexampleF` (line 3135) sums dyadic spike blocks
in $L^2$. The file claims mean zero and the tail bound for all $C>0$
(lines 3163 and 3211). The sequence `lacSeq` consists of powers of two
with successive ratio at least two (`isLacunary_lacSeq`, line 1061).
Independence on disjoint groups of binary digits gives infinitely many
successful stages almost everywhere (line 2812). A lower bound of $-1$
on the real part of the remaining blocks prevents cancellation. The
argument at line 3344 obtains real part at least $100$ for arbitrarily
late averages, excluding convergence to zero.

**Read status.** Proof verified for `Erdos996.erdos_996` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt|kernel replay]]
and an independently
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_996/grade|graded statement review]]
on 2026-12-21. The reading also covered `Challenge.lean`,
`Solution.lean` and `Erdos996/Defs.lean`, with the final argument and
selected steps of `Erdos996/Proof.lean`. The reviewed statement allows a
different pair for each exponent and requires failure on a set of
positive measure.

## Bears on

- [[../wiki/problems/analysis/E0996/_index|Problem 996]] asks for one
  absolute exponent. The theorem rules out each candidate. The claim
  that the same pair defeats every exponent almost everywhere is stronger.
