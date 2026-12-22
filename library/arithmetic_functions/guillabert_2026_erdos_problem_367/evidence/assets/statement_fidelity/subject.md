# Mathematical subject for Problem 367

Frozen 2026-12-22T02:51:25Z.

Registry PALOMAR-2026-12-08-000078-v2. Repository max-otc/crx-erdos-367 at aac0884771179a23cea6d36ba14e283c34ec3229. Archive member Challenge.lean.

Targets Erdos367.erdos_367.parts.i.

Source wiki/problems/arithmetic_functions/E0367/_index.md lines 26–34

**Statement.** Let $B_2(n)$ be the $2$-full part of $n$ (that is, $B_2(n)=n/n'$
where $n'$ is the product of all primes that divide $n$ exactly once). Is it
true that, for every fixed $k\geq 1$,

$$
\prod_{n\leq m<n+k}B_2(m) \ll n^{2+o(1)}?
$$

Or perhaps even $\ll_k n^2$?

Source wiki/problems/arithmetic_functions/E0367/claims/2026_12_12_guillabert.md lines 37–40

**Claim.** Max Guillabert claims that for every fixed integer $k\ge1$,
some real sequence $e(n)\to0$ gives
$\prod_{n\le m<n+k}B_2(m)\le n^{2+e(n)}$ for all large $n$. The Lean
theorem `Erdos367.erdos_367.parts.i` in version 2 takes no hypothesis.

Source library/arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i.md lines 14–24

## Statement

For each integer $k\ge1$ there is a real sequence $e(n)\to0$ such that
for all sufficiently large integers $n$,

$$
\prod_{n\le m<n+k} B_2(m)\le n^{2+e(n)}.
$$

Here $B_2(m)$ multiplies the prime powers exactly dividing $m$ with
exponent at least two.

Source library/diophantine_problems/openai_2026_abc_conjecture_lean/abc.md lines 17–18

Write $\operatorname{rad}(n)$ for the product of the distinct primes dividing
$n$ (`radical n := n.primeFactors.prod id`).

Source library/diophantine_problems/openai_2026_abc_conjecture_lean/abc.md lines 22–28

In each, $(a,b,c)$ runs over triples of
positive integers with $a+b=c$ that are pairwise coprime, and $\varepsilon$ is
a positive real number.

- `abc.variants.lt_constant_mul`: for every $\varepsilon>0$ there is a real
  $K$ with $c<K\operatorname{rad}(abc)^{1+\varepsilon}$ for every such
  triple.
