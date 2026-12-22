# Written subject for Problem 267

Frozen 2026-12-22 00:54:48 UTC.

## Statement

wiki/problems/irrationality/E0267/_index.md (Statement)

Let $F_1=F_2=1$ and $F_{n+1}=F_n+F_{n-1}$ be the Fibonacci
sequence. Let $n_1<n_2<\cdots $ be an infinite sequence with $n_{k+1}/n_k \geq
c>1$. Must

$$
\sum_k\frac{1}{F_{n_k}}
$$

be irrational?

## Claim and scope

wiki/problems/irrationality/E0267/claims/2026_12_17_an.md (Claim)

Xiru An's Theorem 1 states that $\sum_i1/F_{n_i}$ is
irrational for any increasing sequence of positive integers satisfying
$n_{i+1}\ge c n_i$ for every $i$ and some real $c>1$. This covers all of
[[problems/irrationality/E0267/_index|Problem 267]], including $1<c<2$.

Review Theorem 1 for all real $c>1$, including the deductions used from the structural result. Snyder is credited for the signed expansion and norm argument.

## Proof source

The supplied text consisted of lines 6–17, 35–44, 47–49 and 54–250 of
[Xiru An, `Erdos267.tex`](https://github.com/dawncx0825/jsp-000230-erdos-267/blob/9d132a24bbcba79abcd94dad715edd1ee8cae14c/paper/Erdos267.tex).
These are the definitions and Sections 1–4. The extract excluded the
background, formal claims, bibliography and Section 5.
Line references in the report are to the complete review extract.
Its lines 180–182 correspond to TeX lines 176–178.
