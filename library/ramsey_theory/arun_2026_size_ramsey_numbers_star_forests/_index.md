---
name: ramsey_theory/arun_2026_size_ramsey_numbers_star_forests
title: Size Ramsey numbers of star forests
desc: |
  Rohan Arun claims the diagonal formula for several classes of pairs of
  star forests, including two forests with four stars each.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Size Ramsey numbers of star forests

[[ramsey_theory/_index|..]]

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_1|theorem_1]]: Arun claims the size Ramsey formula in the following case.
Every leaf count in both lists is even.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_11|theorem_11]]: Arun claims the size Ramsey formula in the following case.
Both lists have length four.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_2|theorem_2]]: Arun claims the size Ramsey formula in the following case.
All $n_i$ are odd, all $m_j$ even, and either
$n_s\ge3$ or $s\le(m_t-1)t+1$.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_5|theorem_5]]: Arun claims the size Ramsey formula in the following case.
All $n_i$ are odd, all $m_j$ even and $t\le3$.
This is the last conclusion of Theorem 5.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_6|theorem_6]]: Arun claims the size Ramsey formula in the following case.
The smallest star sizes satisfy $n_s+m_t\ge2(s+t)$.
No parity restriction is imposed.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_7|theorem_7]]: Arun claims the size Ramsey formula in the following case.
All $n_i$ are odd and $m_1=\cdots=m_t=m$ with
$m\ge2$ even.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_8|theorem_8]]: Arun claims the size Ramsey formula in the following case.
Each of $n_i,m_j$ belongs to $\{1,2\}$.
The multiplicities of the two sizes are arbitrary on each side.

[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_9|theorem_9]]: Arun claims the size Ramsey formula in the following case.
Both lists have length three.

***

Rohan Arun, *Size Ramsey Numbers of Star Forests: All-Even, All-{1,2},
All $s=t\le4$, and Universal Lovász Deficiency Bounds (Erdős Problem #561)*,
[release v3.0.0](https://github.com/rohanarun/erdos-561-star-forests/releases/tag/v3.0.0),
4 December 2026. The
[release metadata](https://github.com/rohanarun/erdos-561-star-forests/blob/v3.0.0/.zenodo.json)
gives CC BY 4.0 for the
[preprint](https://github.com/rohanarun/erdos-561-star-forests/blob/v3.0.0/paper.pdf)
(read 2026-12-20). No file is held.

**Digest.** For the red and blue targets $F_1,F_2$, let $n_1\ge\cdots\ge n_s$
and $m_1\ge\cdots\ge m_t$ be their positive star sizes, measured in edges,
with $s,t\ge1$. The formula of
[[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]] equates the
least number of edges forcing a red $F_1$ or blue $F_2$ to

$$
L=\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

Arun claims this equality for the following cases. The proof uses deletion
of matchings or of maximum-degree vertices and bounds on obstructions to
splitting the remaining degrees between the two colors.

- [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_1|Theorem 1]]
  treats two even lists.
- [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_2|Theorem 2]]
  and
  [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_5|Theorem 5]]
  give conditions for an odd list against an even list.
- [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_6|Theorem 6]]
  gives a consequence for large minimum star sizes.
- [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_7|Theorem 7]]
  treats an odd list against a constant even list.
- [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_8|Theorem 8]]
  treats stars with one or two edges.
- [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_9|Theorem 9]]
  and
  [[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_11|Theorem 11]]
  cover three stars on each side and four on each side.

**Read status.** Claims checked. The statements used here were read against
pp. 1–4. The proofs were sampled for their methods. Neither the programs nor
the auxiliary Lean results reported in the README were checked.
