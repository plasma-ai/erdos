---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/written_proof
desc: |
  The computer-assisted proof claims the weak inequality for every
  exponent and strictness below the endpoint from exponent two. The
  general Lean reduction assumes four inputs.
created: 2026-12-17T08:50:21Z
updated: 2026-12-17T08:50:21Z
---

***

## Statement

For natural numbers $m,n$ let $g(n)$ count isomorphism classes of
groups of order $n$. Plasma AI gives a computer-assisted proof that

$$
1\le n\le 2^m\quad\Longrightarrow\quad g(n)\le g(2^m).
$$

It also claims strict inequality when $m\ge2$ and $1\le n<2^m$.
At $m=1$ the counts at orders 1 and 2 are equal. The written proof
uses the classification of finite simple groups and the presentation
estimates of Li and Qiao's unrefereed [version 3](https://arxiv.org/abs/2610.14509v3).

**Source.** Theorem 1.1 of *Group counts below powers of two*, in
`paper/group_counts_below_powers_of_two.pdf` in the
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/_index|held tree]]. The source's `blueprint/proof.md`
links the counting arguments to their integer calculations.

## Where the formalization stops

Write $G_m=g(2^m)$. For $m\ge16$ the formal reduction first eliminates
orders already covered by the development. `IntervalOrder m n` in
`Erdos1160/WrittenProofInputs.lean` restricts what remains to
$2^{m-1}<n<2^m$ with additional conditions. The theorem
`Erdos1160.erdos_1160_of_written_proof` in `Solution.lean` derives
the weak inequality for all positive orders in range from four inputs.

1. `PointwiseSixteenToEighteen` assumes the weak inequality itself
   for each remaining order at $16\le m\le18$.
2. `PointwiseNineteenToThirtyTwo` assumes the same at $19\le m\le32$.
   The paper uses a chief-factor count and treats 147 exceptions separately.
3. `MiddleBounds` covers remaining orders at $33\le m\le330$. For
   odd part at least five it bounds the solvable and nonsolvable counts
   by $5G_m/8$ and $G_m/2^{19}$ respectively. For odd part three it
   bounds the entire count by $G_m/256$.
4. `OddPartBounds 331` in `Erdos1160/Hypotheses.lean` gives five sums
   over families with odd part greater than one, together at most
   $7G_m/8$ from $m=331$. The paper combines the two contributions
   at odd parts 9 and 15 to get a sharper total of $129G_m/256$.

This implication is outside the 41 targets. The full strict result is
a claim of the written proof. A check of the implication alone would
still leave its four premises to be established.

**Read status.** Claims checked. The manuscript's statement and the
four hypotheses were compared with the reduction. The paper, including
the refinements of the presentation bounds in Section 5, has no
independent acceptance record here.

**Bears on.**

- [[../wiki/problems/group_theory/E1160/_index|Problem 1160]]: the first assertion is the whole
  question. The second strengthens it away from the endpoint.
