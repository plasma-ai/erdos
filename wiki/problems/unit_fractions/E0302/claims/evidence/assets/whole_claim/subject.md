# Mathematical subject for Problem 302

Frozen 2026-12-22 00:53 UTC.

## wiki/problems/unit_fractions/E0302/_index.md

**Statement.** Let $f(N)$ be the size of the largest $A\subseteq \{1,\ldots,N\}$
such that there are no solutions to

$$
\frac{1}{a}= \frac{1}{b}+\frac{1}{c}
$$

with distinct $a,b,c\in A$?

Estimate $f(N)$. In particular, is $f(N)=(\tfrac{1}{2}+o(1))N$?

## wiki/problems/unit_fractions/E0302/claims/2025_03_25_cambie.md

**Claim excerpt.** Let $f(N)$ be the extremal function of
[[problems/unit_fractions/E0302/_index|Problem 302]]. The set
$A_0=\{a\le N/4:a\text{ odd}\}\cup\{a:N/2\le a\le N\}$ has $5N/8+O(1)$
elements and contains no distinct $a,b,c$ with $1/a=1/b+1/c$, so

$$
f(N)\ge\Bigl(\frac58+o(1)\Bigr)N ,
$$

and the particular question of the problem, whether $f(N)=(1/2+o(1))N$, is
answered in the negative. The verification is elementary: a solution with
$a<b,c$ satisfies $(b-a)(c-a)=a^2$; for $a\ge N/2$ the left side is at most
$(N-a)^2\le a^2$ with equality only when $b=c=N$, which distinctness
excludes; for odd $a\le N/4$ the square $a^2$ is odd, so $b-a$ and $c-a$ are
odd, $b$ and $c$ are even and therefore lie in $[N/2,N]$, whence
$b-a,c-a\ge N/4\ge a$ and equality forces $b=c=2a$, again excluded. The
argument is written out on the problem page.
