---
name: additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1
title: "Theorem 1.1 on infinitely many threshold decreases"
desc: |
  The authors claim that for infinitely many positive degrees the completeness
  threshold for distinct powers decreases strictly at the next degree.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/_index|Hexagon 2611.00764v1]],
Theorem 1.1, p. 1, proof on p. 14.

**Statement.** Let $T_k$ be the least nonnegative integer such that every
integer at least $T_k$ is a sum of a finite subset of
$\{n^k:n=1,2,\ldots\}$, allowing the empty sum. The authors claim that
$T_k>T_{k+1}$ for infinitely many positive integers $k$.

**Proof.** Put $L(x)=\log x/\log\log x$ for $x>e$. Proposition 1.2
(pp. 1, 2–13) gives degrees $k$ in every sufficiently large dyadic interval
$[2^m,2^{m+1}]$ with $\log T_k\le(1+o(1))k\exp(2L(k)/5)$. Lemma 1.3
(p. 2) uses the unconditional bound in
[[integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/theorem_1_1|Fan and Pollack's shifted-prime theorem]]
to get $\log T_j\ge j\exp(9L(j)/20)$ for arbitrarily large $j$. Choose a
dyadic interval starting in $[j,2j)$ to find such a $k$ with $j\le k<4j$.
Since $L(k)=L(j)+o(1)$ and $9/20>2/5$, these bounds force $T_j>T_k$
for large $j$, hence a strict decrease at some step between them.

**Lean proof.** In `Erdos345/Statement.lean`, `IntendedStatement` asks for
infinitely many $k>0$ with least inclusive thresholds $a,b$ for degrees
$k,k+1$ satisfying $b<a$. In `Erdos345/Conclusion.lean`, `Erdos345.erdos_345`
uses `shifted_prime_abundance_proved`, derived from Bombieri–Vinogradov.
The repository's `PAPER_AND_FORMALIZATION.md` explains the differences in
the upper bound and the weaker prime estimate sufficient for this argument.

**Read status.** Claims checked. Read the paper's definitions and estimates on
pp. 1–2 and the comparison on p. 14, the two Lean files and the authors'
comparison of the proofs. No verification or replay here.

## Bears on

- [[../wiki/problems/additive_bases/E0345/_index|Problem 345]] asks for exactly
  these strict decreases.
