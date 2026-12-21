---
name: additive_bases/yu_2026_consecutive_summand_counts_family_single_geometric_sequences/theorem_1
title: Consecutive counts for a family of bases
desc: |
  Yu claims that after any finite deletion a single sequence at each
  specified base represents every sufficiently large integer with a block
  of consecutive summand counts of any prescribed length.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Yi Yu,
[[additive_bases/yu_2026_consecutive_summand_counts_family_single_geometric_sequences/_index|Zenodo 24802052]],
Theorem 1, p. 2. Section 4 gives the proof on pp. 2–4.

**Statement.** For integers $k>\ell\ge1$ and $p\ge2$, take real $q>1$ with
$q^k=q^\ell+1$ and put $\gamma=q^{1/p}$. For every $a>0$ and finite
$F\subset\mathbb Z$, Yu claims there is $K\ge1$ such that for every
integer $h\ge0$ and every integer $N\ge K(h+2)^Kq^{kh}$, some integer $m_0$
has the following property. For each integer $m_0\le m\le m_0+h$, $N$ is
a sum of exactly $m$ distinct elements of
$\{\lfloor a\gamma^j\rfloor:j\ge0\}\setminus F$.

**Proof.** Terms at indices $pn$ allow replacements using
$q^{n+k}=q^{n+\ell}+q^n$. Terms at indices $pn+1$ absorb most of the
target. A greedy correction repairs losses caused by the floor function.
The proof bounds upward jumps in the corrected number of terms and fills
the gaps by exchanging one term for two with the same sum.

**Read status.** Claims checked. Read Theorem 1, the proof setup on p. 2
and the final interval argument on p. 4. No proof verification here.

## Bears on

- [[../wiki/problems/additive_bases/E0354/_index|Problem 354]] at any such
  $\gamma$ follows with $h=0$, using just one of the two sequences.
