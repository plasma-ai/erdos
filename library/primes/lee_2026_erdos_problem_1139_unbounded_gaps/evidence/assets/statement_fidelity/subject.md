# Mathematical subject for Problem 1139

Frozen Tue Dec 22 02:38:58 UTC 2026.

Registry PALOMAR-2026-11-24-000011-v1, BruceLoveLee000/erdos-lean-proofs at f63ced2fab6b2d90dd3cca59f0efad7f7208c702. Archive member palomar/erdos1139/Challenge.lean supplied as Challenge.lean.

Targets Erdos1139Proof.erdos_1139.

Source wiki/problems/primes/E1139/_index.md lines 24–29

**Statement.** Let $1\leq u_1<u_2<\cdots$ be the sequence of integers with at
most $2$ prime factors. Is it true that

$$
\limsup \frac{u_{k+1}-u_k}{\log k}=\infty?
$$

Source wiki/problems/primes/E1139/_index.md lines 31–33

**Formulation.** Prime factors are counted with multiplicity, so the
sequence consists of $1$, the primes and the products of two primes, equal
or not.

## Selected claim

Source wiki/problems/primes/E1139/claims/2026_11_24_lee.md lines 33–38

Bruce Lee claims the affirmative answer to
Problem 1139. For the increasing sequence
of positive integers with at most two prime factors counted with
multiplicity, the limsup of $(u_{k+1}-u_k)/\log k$ is infinite. The Lean
theorem takes no hypothesis. Its index starts at zero, so the denominator
there is $\log(k+1)$.

Source library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139.md lines 14–25

## Statement

In
Lee's development,
`Erdos1139/Proof.lean`, line 3880,
`Erdos1139Proof.erdos_1139` states the following without hypotheses.
Enumerate the positive integers $n$ with $\Omega(n)\le2$ in increasing
order from $v(0)=1$, counting prime factors with multiplicity. Then

$$
\limsup_{k\to\infty}\frac{v(k+1)-v(k)}{\log(k+1)}=+\infty.
$$
