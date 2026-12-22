# Mathematical subject for Problem 887

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-18-000167-v1, hyperchris8887/887 at 689062ee98787b58794919a1f8debb9df083c0ac, archive member Challenge.lean.

Targets Erdos887.sharp, Erdos887.erdos_887.parts.i, Erdos887.erdos_887.parts.ii.

**Statement.** Is there an absolute constant $K$ such that, for every $C>0$, if
$n$ is sufficiently large then $n$ has at most $K$ divisors in
$(n^{1/2},n^{1/2}+C n^{1/4})$.

**Claim.** Christopher Bowes claims that for every fixed $C>0$ all large
$n$ have at most five divisors in $(\sqrt n,\sqrt n+Cn^{1/4})$. For each
$C>2\sqrt3$ he claims equality for arbitrarily large nonsquares. Thus
five would be the least $K$ in
Problem 887.

# theorem_1

**Statement.** Let $D_C(n)$ count the divisors $d$ of a positive integer
$n$ with $\sqrt n<d<\sqrt n+Cn^{1/4}$. Bowes claims that for every $C>0$
there is an $N(C)$ such that $D_C(n)\le5$ for $n\ge N(C)$. For each
$C>2\sqrt3$ he claims arbitrarily large nonsquares $n$ with $D_C(n)=5$.
In particular, the least universal eventual bound would be five.
