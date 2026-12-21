---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_176
title: "Erdős 176: progression discrepancy with a fixed proportional threshold"
desc: |
  OpenAI Codex claims that for every fixed $0<\varepsilon<1$
  the least length forcing discrepancy $\varepsilon k$ on a $k$-term
  progression grows faster than any exponential in $k$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Statement.** Fix $0<\varepsilon<1$. The theorem claims there is a
$c_\varepsilon>0$ such that for every sufficiently large integer $k$ there
is a signing $X:\mathbb Z\to\{-1,1\}$ satisfying

$$
\left|\sum_{i=0}^{k-1} X(a+id)\right|<\varepsilon k
\quad\text{for all }a\in\mathbb Z,\quad
1\le d\le\exp\left(c_\varepsilon k^{3/2}/\sqrt{\log k}\right),
$$

where $d$ is an integer and the logarithm is natural.

**Source.**
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Cinna Davis's collection]],
[the proportional discrepancy question](https://itsdavis.com/solved-conjectures/results/erdos-176-proportional/),
12 December 2026, which credits OpenAI Codex with writing the proof.
The version read is
[PAIRED-SCALES.md](https://github.com/1337isnot1337/solved-conjectures/blob/01c5f04e82915f67819b70af9a4b714a5119623b/results/erdos-176-proportional/PAIRED-SCALES.md),
opening theorem (1). The repository's `LICENSE` at that revision gives
the MIT license (read 2026-12-20).

**Proof.** Sections 1--4 label integers using fractional parts of scaled
coordinates and squared norms. The argument bounds the number of possible
sequences of labels and rules out three occurrences of a label on an
allowed progression. Assigning independent signs to labels then gives a
tail bound small enough for a union bound over the sequences.

**Read status.** Claims checked. The theorem, the initial construction,
the end of the repeated-label argument and the signing step were read
on 2026-12-20. The proof was not verified.

**Bears on.** Restricting the signing to the initial interval of the
displayed length rounded down would disprove the exponential bound in
[[../wiki/problems/discrepancy/E0176/_index|Problem 176]] at every fixed
interior proportion.
