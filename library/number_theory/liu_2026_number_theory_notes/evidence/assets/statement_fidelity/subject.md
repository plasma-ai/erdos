# Mathematical subject for Problem 323

Frozen 2026-12-22T03:50:33Z. The verification guide is
`docs/verification.md`.

Source repository peilinliu66-dev/number-theory-notes at
`4806cba98f15e64781335a06422da12e14761411`.

The statement definitions are in `Erdos323/JSP269/Targets.lean`,
lines 20–21.

- `JSP269.erdos_323` in `Erdos323/JSP269/Solution.lean` (lines 32–36)

The source card is `library/number_theory/liu_2026_number_theory_notes/_index.md`.
The files for comparison are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` relative to the card.
The challenge imports Mathlib and uses placeholders for the proofs.

Source wiki/problems/diophantine_problems/E0323/_index.md lines 30–44

**Statement.** Let $1\leq m\leq k$ and $f_{k,m}(x)$ denote the number of
integers $\leq x$ which are the sum of $m$ many nonnegative $k$th powers. Is it
true that

$$
f_{k,k}(x) \gg_\epsilon x^{1-\epsilon}
$$

for all $\epsilon>0$? Is it true that if $m<k$ then

$$
f_{k,m}(x) \gg x^{m/k}
$$

for sufficiently large $x$?

Source wiki/problems/diophantine_problems/E0323/claims/2026_12_12_liu.md lines 33–37

**Claim.** Peilin Liu claims both answers to
[[problems/diophantine_problems/E0323/_index|Problem 323]] are yes.
For every integer $k\ge1$ and every $\epsilon>0$ he claims
$f_{k,k}(x)\gg_{k,\epsilon}x^{1-\epsilon}$. For $1\le m<k$ he claims
$f_{k,m}(x)\sim c_{k,m}x^{m/k}$ with $c_{k,m}>0$.

Source library/number_theory/liu_2026_number_theory_notes/erdos_323_lean.md lines 22–30

By `JSP269/Targets.lean`, lines 20–21, $f(k,m,x)$ counts the natural numbers
$n\le x$ for which some $v:\{1,\ldots,m\}\to\mathbb N$ gives
$n=\sum_i v(i)^k$, allowing zeros and repetitions. The theorem
`JSP269.erdos_323` states both of the following as $x$ tends to infinity
through the natural numbers, with no additional hypothesis.

- For every integer $k\ge1$ and real $\epsilon>0$,
  $x^{1-\epsilon}=O(f(k,k,x))$.
- For all integers $1\le m<k$, $x^{m/k}=O(f(k,m,x))$.
