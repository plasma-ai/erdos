# Problem 455

The combined subject was frozen on 22 December 2026 at 05:15 UTC.
In Lemma 6 of the Howe paper replace the appeal to [5, Theorem 1.1]
with the external premise below. Check the whole resulting proof,
including the deduction of that lemma and its subsequent application.
The original problem and claim excerpts were frozen on 22 December
2026 at 04:57:19 UTC. The contract is `docs/verification.md`.
No native L-claims are consumed. Formal replay is outside scope.

## wiki/problems/integer_sequences/E0455/_index.md

**Statement.** Let $q_1<q_2<\cdots$ be a sequence of primes such that

$$
q_{n+1}-q_n\geq q_n-q_{n-1}.
$$

Must

$$
\lim_n \frac{q_n}{n^2}=\infty?
$$

## wiki/problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer.md

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
claim that $q_N>N^2(\log\log N)^{1/16}$ for all sufficiently large $N$,
uniformly over all primes $q_0<\cdots<q_N$ with nondecreasing gaps.
Taking prefixes and shifting the index gives $q_n/n^2\to\infty$ in
[[problems/integer_sequences/E0455/_index|Problem 455]].

## Written scope and premises

Howe, Huffman, Kohlmeyer and Kruer, Superquadratic growth of sequences
of primes with nondecreasing gaps, 17 December 2026, Hexagon 2612.03252v1.
Use howe.pdf, full paper through the references excluding acknowledgments,
https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf.
Include the uniform finite bound of Theorem 1 and its application after
the index shift.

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
