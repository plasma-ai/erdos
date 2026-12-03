---
name: problems/integer_sequences/E0856/claims/2026_10_19_bucic_he_lee
title: Bucić, He and Lee's power saving from the sunflower bound
desc: |
  Bucić, He and Lee's preprint of 19 October 2026 derives from its bound for
  sunflower-free families that $f_k(N)\ll_k(\log N)^{1-1/(16k^3)}$ for every
  fixed $k\ge3$, through Luo, Yang and Zhu's double count. The claim is
  pending.
authors:
- Matija Bucić
- Fankang He
- Hyunwoo Lee
status: claimed
claim: proved
scope: partial
published: 2026-10-19
submitted: null
links:
- url: https://arxiv.org/abs/2610.26686v1
  kind: preprint
  date: 2026-10-19
created: 2026-11-25T06:53:34Z
updated: 2026-11-25T09:29:52Z
---

***

**Claim.** In the paragraph on harmonic least-common-multiple patterns of
Section 5.1, Matija Bucić, Fankang He and Hyunwoo Lee, *Proof of the
Erdős-Szemerédi sunflower conjecture* (arXiv:2610.26686, version 1 of 19
October 2026), state that for every fixed $k\ge3$

$$
f_k(N)\ll_k(\log N)^{1-\delta_k},\qquad\delta_k=\frac1{16k^3},
$$

where $f_k(N)$, written $h_k(N)$ in the paper, is the largest
$\sum_{a\in A}1/a$ over $A\subseteq\{1,\ldots,N\}$ with no $k$ distinct
members whose pairwise least common multiples are all equal, the function of
[[problems/integer_sequences/E0856/_index|Problem 856]], which the paper cites
by its number. The derivation is three lines. Luo, Yang and Zhu's double count
over squarefree multipliers bounds
$\bigl(\sum_{q\le N,\ q\text{ squarefree}}1/q\bigr)\sum_{a\in A}1/a$ by
$\sum_{u\le N^2}F_k(\omega(u))/u$, where $F_k(r)$ is the largest family of
subsets of an $r$-element set with no $k$-sunflower and $\omega(u)$ counts the
distinct prime factors of $u$. The paper's Theorem 1, recorded on
[[problems/set_systems/E0857/claims/2026_10_19_bucic_he_lee|its claim page for Problem 857]],
states $F_k(r)\le3(2-\delta_k)^r$, so that sum is $\ll_k(\log N)^{2-\delta_k}$,
and the first factor is of order $\log N$. The paper says that this gives a
fixed power saving for every $k\ge4$, and that for $k=3$ Naslund and Sawin's
bound already gives the exponent $3/2^{2/3}-1$ through Tang and Zhang.

**Covers.** The upper bound $f_k(N)\ll_k(\log N)^{1-1/(16k^3)}$ for every
$k\ge3$. For $k\ge4$ it improves Erdős's $\log N/\log\log N$, recorded on
[[problems/integer_sequences/E0856/claims/1970_01_01_erdos|his claim page]],
by a power of $\log N$, and it implies that $f_k(N)$ is not
$(\log N)^{1-o(1)}$. For $k=3$ it is weaker than the exponent $0.8899\ldots$
of Tang and Zhang's Corollary 1.7. Not covered: the order of $f_k(N)$, whose
exponent stays undetermined for every $k$.

**Depends on.** Theorem 1 of the paper, recorded on
[[problems/set_systems/E0857/claims/2026_10_19_bucic_he_lee|its claim page for Problem 857]],
a pending claim, and the double count of Yanping Luo, Ruiyi Yang and Keheng
Zhu, *The exponent of harmonic LCM avoidance* (arXiv:2609.07268, 7 September
2026), whose formula matches the manuscript that the account RayYoung posted
with Keheng Zhu and Yanping Luo, recorded on
[[problems/integer_sequences/E0856/claims/2026_07_18_rayyoung_zhu_luo|its claim page]].

Tang and Zhang's upper bound
[[../library/integer_sequences/tang_2025_harmonic_lcm_patterns_sunflower_free_capacity/theorem_1_5|Theorem 1.5]],
with the paper's Theorem 1 as input, gives the bound up to a factor
$(\log N)^{o(1)}$.

**Standing.** Claimed. The derivation is a paragraph of the paper's concluding
remarks, on an arXiv record only, and it rests on two pending claims; no
outside review is known. The Lean formalization registered with the Palomar
registry (Lean `v4.35.0-rc2`) covers Theorems 1 and 2 of the paper and leaves
its Section 5 outside its scope.
