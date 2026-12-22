# Mathematical subject for Problem 936

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-15-000038-v1, max-otc/crx-erdos-936 at bc8f84e5f5aa38826af2c1759cad6a37704e4c2f, archive member Challenge.lean.

Targets Erdos936.erdos_936.variants.two_pow_add_one, Erdos936.erdos_936.variants.two_pow_sub_one, Erdos936.erdos_936.variants.factorial_add_one, Erdos936.erdos_936.variants.factorial_sub_one.

**Statement.** Are

$$
2^n\pm 1
$$

and

$$
n!\pm 1
$$

powerful (i.e. if $p\mid m$ then $p^2\mid m$) for only finitely many $n$?

**Claim.** Max Guillabert claims an affirmative answer to
Problem 936.
Each of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ is claimed to have a prime
divisor of multiplicity one for all sufficiently large $n$.

# erdos_936

## Statement

Guillabert's version 2,
`Solution.lean`, lines 27–51, namespace `Erdos936.erdos_936.variants`.
The theorems `two_pow_add_one`, `two_pow_sub_one`, `factorial_add_one` and
`factorial_sub_one` assert, respectively, that $2^n+1$, $2^n-1$, $n!+1$
and $n!-1$ are eventually nonpowerful. In each case this means that for
all sufficiently large $n\in\mathbb N$ some prime divides the term to
exponent one, as required by
Problem 936.
