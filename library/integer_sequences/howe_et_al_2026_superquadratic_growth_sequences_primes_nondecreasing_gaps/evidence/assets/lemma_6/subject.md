# Problem 455, Lemma 6 only

Frozen 2026-12-22 05:07:24 UTC for a focused mathematical
examination under `docs/verification.md`. No native L-claim
is consumed.

## Scope

Assess Lemma 6 in §4.1 of Will Howe, Grant Huffman, Jensen Kohlmeyer
and Liam Kruer, Superquadratic growth of sequences of primes with
nondecreasing gaps, 17 December 2026, p. 9 of
[Erdos455.pdf](https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf).
Use lemma.pdf. It reproduces the whole proof as printed. At the appeal
to [5, Theorem 1.1] substitute the precise external Dirichlet theorem
below. Establish the full deduction from that theorem. The proof of the
external theorem, the original reference [5], Lemma 7 and the general
solution to Problem 455 are outside scope. Report the premise and the
depth of reliance explicitly. No formal execution is requested.

Use natural logarithms and \(N\to\infty\). Set \(M=\log N\),
\(L=\log M\), \(y=M^{100}\), \(z=\exp(L^{24})\). For each fixed
\(C>0\) the required estimate is uniform over nonsquare integers
\(\Delta\) with \(|\Delta|\le N^C\), including negative integers and
integers with square factors. The symbol in Lemma 6 is the Legendre
symbol and is zero for primes dividing the discriminant.

## External premise

Levent Alpöge, 20 November 2026, original release,
[src/Main.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean)
and [src/Statements.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean).
Use only the following source-owned theorem at statement depth.
The mathematical reading below is from
library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re.md.

For every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ with
complex values and every complex $s$ with $\operatorname{Re}s>1/2$,
$L(s,\chi)\ne0$ unless $\chi$ is the trivial character and $s=1$. Here
$L(s,\chi)$ is Mathlib's `DirichletCharacter.LFunction χ s`, the function on
$\mathbb C$ that equals $\sum_{n\ge1}\chi(n)n^{-s}$ for
$\operatorname{Re}s>1$ and continues it elsewhere: for an imprimitive $\chi$
it is the $L$-function of $\chi$ itself, and for $N=1$ it is the Riemann
zeta function. In particular no Dirichlet $L$-function has a real zero in
$(1/2,1)$.

The declaration's header, quoted from `src/Main.lean`, and the header of the
definition its type names, quoted from `src/Statements.lean`, read as follows;
the statement above gives the definition's body in mathematical words.

```lean
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf

def DirichletLNonvanishingRightOfHalf : Prop
```

Item 3 of the Mathlib-only challenge in
[Andrew Sutherland's record](https://math.mit.edu/~drew/grh/),
27 November 2026 edition, supplies the expansion of
`LFunction_ne_zero_of_half_lt_re`. Read its full text there.
For every natural $N$ with $N\ne0$, every complex Dirichlet
character $\chi$ modulo $N$ and every $s\in\mathbb C$, it states

$$
\Re s>1/2\ \land\ (\chi\ne1\ \lor\ s\ne1)
\quad\Longrightarrow\quad L(s,\chi)\ne0.
$$

The analytic interface is Mathlib v4.33.1,
[DirichletContinuation.lean](https://github.com/leanprover-community/mathlib4/blob/v4.33.1/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean).
The definition at line 61 is the continuation via ZMod.LFunction.
LFunction_eq_LSeries identifies it with the Dirichlet series on
$\Re s>1$. The lemma differentiableAt_LFunction asserts complex
differentiability at $s$ if $s\ne1$ or $\chi\ne1$.
The series convention outside its convergence range is not the
continuation.

## Analytic conventions

For holomorphic $f$ on a neighborhood of the closed disk centered at
$a$ of radius $R$, Borel–Carathéodory bounds
$\max_{|s-a|\le r}|f(s)-f(a)|$ by
$2r(\max_{|s-a|\le R}\Re f(s)-\Re f(a))/(R-r)$ for $0<r<R$.
Hadamard's three-circles theorem makes the logarithm of the maximum
modulus convex in the logarithm of the radius. Cauchy's derivative
estimate at a disk center is the maximum modulus on its boundary
divided by its radius. Include the branch choice, character hypotheses,
uniform dependence of bounds, endpoint comparison and all prime-power
and tail estimates in the examination.
