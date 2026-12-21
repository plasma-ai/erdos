# Mathematical subject

Frozen 2026-12-20T03:57:58Z.

## wiki/problems/factorials_binomials/E0398/_index.md

**Statement.** Are the only solutions to

$$
n!=x^2-1
$$

when $n=4,5,7$?

## wiki/problems/factorials_binomials/E0398/claims/2026_12_18_hartley.md

**Claim.** Hartley claims that the answer to
[[problems/factorials_binomials/E0398/_index|Problem 398]] is yes. Theorem A of
Jonathan S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393: factorials
near squares and products of nearby integers* (preprint, dated 17 December
2026), states that the only solutions of $n!+1=m^2$ in integers $n,m\ge0$ are
$(n,m)=(4,5),(5,11),(7,71)$; the statement is recorded from the paper on the
library page
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|theorem_a]].
The argument writes $n!/4=X(X-1)$ with $X=(m+1)/2$, applies a height
inequality to the consecutive pair to get a bound that depends only on the
multiplicities of the primes of $n!$, states that this bound fails for every
$n\ge7{,}982$, and excludes the smaller $n$ other than $4$, $5$ and $7$ by
residues modulo primes above the range.

## library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a.md

## Statement

**Theorem A** (p. 3). In integers $n,m\ge0$, the equation $n!+1=m^2$ has
exactly three solutions: $(n,m)=(4,5)$, $(5,11)$ and $(7,71)$.

This is the statement of
[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] with the
answer yes. The paper does not present it as first: it says (p. 1) that
Berish, Hotta and Tariolle each derived it from the same inequality within a
day of OpenAI's release, and (p. 2) that its own argument differs in writing
the loss term exactly, which lowers the analytic cutoff to $7{,}981$.
