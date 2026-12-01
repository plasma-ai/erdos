---
name: research/erdos_470/excess630
title: Five prime bases cannot realize the excess-630 construction
desc: An exhaustive exact calculation rules out multipliers with at most five distinct prime factors, with all exponents unrestricted.
created: 2026-12-01T18:31:14Z
updated: 2026-12-01T18:31:14Z
---

# Five prime bases cannot realize the excess-630 construction

***

**Proposition.** Let every prime divisor of the positive integer $t$ exceed
630. If $32656\sigma(t)-32865t=105$, then $t$ has at least six distinct prime
divisors. Exponents are unrestricted.

The proposed construction takes $n=98595t$. Since $98595=3^2\cdot5\cdot7\cdot313$
and $\sigma(98595)=195936$, multiplicativity gives
$\sigma(n)-2n=6(32656\sigma(t)-32865t)$. Every divisor of $n$ at most 630
divides $98595$. The two largest of these are 313 and 315. All the
others sum to 309. Using neither or only one gives less than 630. Using
both leaves 2, which the remaining divisors cannot represent. Thus a
multiplier satisfying the equation would give an odd weird number. The
proposition excludes only the indicated supports. The construction and the
five- and six-base question are recorded by [ProofAtlas](https://www.proofatlas.ai/collaboration/odd-weird-numbers/).

## Proof

Put $A=32656$, $B=32865$, and $C=105$. A solution has $\sigma(t)/t>B/A$.
For each prime power the ratio $\sigma(p^e)/p^e$ increases strictly with $e$
to $p/(p-1)$. Put $U/V=\prod_{p\in\{631,641,643,647\}}p/(p-1)$, using the
four smallest primes greater than 630. Exact comparison gives $AU<BV$, which
rules out every support of size at most four. With five bases the largest
prime $q$ has to satisfy $A(U/V)q/(q-1)>B$. Hence

$$
q<\frac{BV}{BV-AU}=\frac{343480212936000}{44347528469}<7746.
$$

The finite calculation traverses these supports in increasing order. At a
prefix, let $u/v$ be its product of limiting ratios. If there are $r$ bases
left and the next candidate is $p$, their combined limiting ratio is at most
$(p/(p-1))^r$. A prefix with $A(u/v)(p/(p-1))^r\le B$ permits no completion
from that $p$ onward. For a prefix of four primes, also set
$l=\prod(p+1)$ and $d=\prod p$. For the fifth prime $q$, monotonicity at
the all-exponents-one point and the strict upper limit give the bounds

$$
\frac{Al-C}{Bd-Al}\le q<\frac{Bv}{Bv-Au}.
$$

Both denominators are positive by the four-base bound. Exactly 130,580
ordered-increasing supports survive these necessary tests.

On each support, write $F(t)=(A\sigma(t)-C)/t$. Increasing any exponent
strictly increases both $A\sigma(t)/t$ and $-C/t$. The verification starts
with every exponent in $[1,\infty)$. Each search region fixes some exponents
and gives a lower bound for each remaining exponent. The lower corner is
attained, so a value greater than $B$ excludes the region and equality would
give a witness. At a single point the lower-corner test suffices. Otherwise
an upper bound is $A$ times the product of the fixed prime-power ratios and
the limiting ratios $p/(p-1)$ for the free exponents. This bound is strict
because the free exponents are finite and $C/t>0$. An upper bound at most
$B$ therefore also excludes the region.

For every remaining region, split one free exponent $e\ge h$ into $e=h$
and $e\ge h+1$. These two cases partition the region. The verifier completes
1,014,631 such splits and checks all 2,159,842 visited regions, including the
130,580 roots. It finds no equality. The largest lower exponent reached is
four. Every free exponent remains unbounded until its region is excluded or split. This
exhausts all five-base supports and proves the proposition.

The [[research/erdos_470/evidence/_index|executable evidence]] checks the
construction coefficients, the missing subset sum, and the calculation above
using exact integer arithmetic. The six-base nonsquarefree case remains open.

This author-recorded computational proof was prepared by pilum with OpenAI
Codex (GPT-6). It concerns the specified construction for
[[problems/divisors/E0470/_index|Problem 470(i)]].
