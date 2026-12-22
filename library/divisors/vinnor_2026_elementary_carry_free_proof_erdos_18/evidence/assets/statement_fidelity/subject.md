# Mathematical subject for Problem 18

Frozen 2026-12-22T03:53:26Z. The verification guide is
`docs/verification.md`.

Source repository vinnor/erdos-18 at
`92de2ab5d5025fc5bb20edaa04705f958e517d11`.

- `Erdos18.erdos18_alpha3_loglog1` in `erdos18_lean/Erdos18/PrimeFieldMain.lean` (lines 894–898)
- `Erdos18.erdos18_alpha5` in `erdos18_lean/Erdos18/MainTheorem.lean` (lines 1259–1262)

The comparison files relative to the formalization card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge imports Mathlib modules and replaces proofs with placeholders.

Source wiki/problems/divisors/E0018/_index.md lines 28–38

**Statement.** We call $m$ practical if every integer $1\leq n<m$ is the sum of
distinct divisors of $m$. If $m$ is practical then let $h(m)$ be such that
$h(m)$ many divisors always suffice.

Are there infinitely many practical $m$ such that

$$
h(m) < (\log\log m)^{O(1)}?
$$

Is it true that $h(n!)<n^{o(1)}$? Or perhaps even $h(n!)<(\log n)^{O(1)}$?

Source wiki/problems/divisors/E0018/_index.md lines 94–95 (Formal Conjectures convention)

There `practicalH n` is the supremum over $1\le m\le n$ of the least size of a
set of divisors of $n$ with $m$ among its subset sums, a fresh set for each $m$.

Source wiki/problems/divisors/E0018/claims/2026_11_26_vinnor.md lines 30–32 (first sentence)

**Claim.** The account vinnor claims that for every $n\ge2$ every
$1\le t\le n!$ is a sum of at most $C(\log n)^3\log\log(n+16)$ distinct
positive divisors of $n!$, for one absolute $C$.

Source library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1.md lines 20–26

**Statement.** The manuscript claims an absolute $C>0$ such that for
every integer $n\ge2$ and every integer $1\le t\le n!$ a set $S$ of
positive divisors of $n!$ satisfies

$$
\sum_{d\in S}d=t,\qquad |S|\le C(\log n)^3\log\log(n+16).
$$

Source library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5.md lines 18–20

**Statement.** The theorem claims a real constant $C$ such that for every
integer $n\ge2$ and every $1\le t\le n!$ there is a set $S$ of positive
divisors of $n!$ with $\sum_{d\in S}d=t$ and $|S|\le C(\log n)^5$.

Scope from wiki/problems/divisors/E0018/claims/2026_11_26_vinnor.md lines 32–36 and 38–40

Assess parts (a), (b) and (c) separately for each bound. For the
quantitative estimate in Theorem 1.1 also check the claimed strict
bounds with exponent 4 in parts (a) and (c).
