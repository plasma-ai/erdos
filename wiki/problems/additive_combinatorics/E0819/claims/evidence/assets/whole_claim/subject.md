# Problems 819 and 840

Frozen 2026-12-22 at 04:35:35 UTC. The review used
`docs/verification.md` and no native L-claim premises.

## wiki/problems/additive_combinatorics/E0819/_index.md (lines 24–26)

**Statement.** Let $f(N)$ be maximal such that there exists $A\subseteq
\{1,\ldots,N\}$ with $\lvert A\rvert=\lfloor N^{1/2}\rfloor$ such that $\lvert
(A+A)\cap [1,N]\rvert=f(N)$. Estimate $f(N)$.

## wiki/problems/additive_combinatorics/E0819/claims/2026_12_11_davis.md (lines 31–35)

**Claim.** Davis claims $f(N)=(1/2+o(1))N$ in
[[problems/additive_combinatorics/E0819/_index|Problem 819]].
The set has exactly $\lfloor\sqrt N\rfloor$ elements and the count
includes doubles and sums equal to $N$. This gives the leading term
through all $N$, with no second term claimed.

## wiki/problems/additive_bases/E0840/_index.md (lines 25–32)

**Statement.** Let $f(N)$ be the size of the largest quasi-Sidon subset
$A\subset\{1,\ldots,N\}$, where we say that $A$ is quasi-Sidon if

$$
\lvert A+A\rvert=(1+o(1))\binom{\lvert A\rvert}{2}.
$$

How does $f(N)$ grow?

## wiki/problems/additive_bases/E0840/claims/2026_12_11_davis.md (lines 35–41)

**Claim.** Let $C$ be the infimum of $\|\rho*\rho\|_\infty$ for probability
densities on $[0,1]$ extended by zero. Cinna Davis claims that every
quasi-Sidon family $A_N\subseteq\{1,\ldots,N\}$ with $|A_N|\to\infty$
has $\limsup |A_N|/\sqrt N\le\sqrt{2/C}$, and some such family attains
this coefficient as a limit. This gives the asymptotic formula asked for in
[[problems/additive_bases/E0840/_index|Problem 840]], without evaluating
$C$ numerically.

## Joint written subject

Cinna Davis, [Sharp asymptotics for the Erdős–Freud sumset problems](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp),
11 December 2026, directory `research/erdos-819-quasi-sidon/sharp/`.
Read all four files. The heading and mathematical text of README.md
are supplied without the editorial paragraph on line 3.

- The shared assertion is realization of every finite probability vector
  w of length L with coefficient $\sqrt{2/(L\|w*w\|_\infty)}$ for
  discrete convolution. Use sparse.md (labelled cyclic sets and decoding),
  packing.md (placements, multiplicity and incident buckets), lifting.md
  (linear maps, moduli, assignments and recovery) and the final count
  in packing.md. The earlier digit construction linked from sparse.md
  is historical. The argument here supplies the construction.
- For 819 use the one-cell case at $M=\lfloor N/2\rfloor$, the adjustment
  to exact cardinality and the count with repetition in the final section
  of README.md. Keep both bounds and the inclusive cutoff in scope.
- For 840 use the family formulation in the claim. For sizes tending to
  infinity the stated equivalent of the binomial coefficient is $n^2/2$.
  Include the continuous approximation, the subsequential upper bound
  and attainment along all large lengths. No numerical determination
  of C, second term, or extremal set at each fixed length is requested.
  Keep the two applications distinct if a step uses a special vector.

## Literature and standard facts

`jy.pdf` is Johnston and Yang, [Some explicit estimates for the error
term in the prime number theorem](https://arxiv.org/pdf/2204.01980v2),
pp. 1–3, Corollary 1.3 (1.6). The only estimate needed in sparse.md
is $\pi(x)\sim x/\log x$, since $\operatorname{li}(x)\sim x/\log x$
and the displayed error is little-oh of this scale. Thus the dyadic
interval has asymptotically $H/\log H$ primes, with endpoint conventions
changing the count by at most two.

Use the usual elementary facts that a finite field's multiplicative
group is cyclic, that pairwise coprime moduli give a bijection from
residues modulo the product to tuples of residues, and that the image
of a nonsingular square integer matrix on the integer lattice has
index the absolute determinant. On a compact interval every sequence
of probability measures has a weakly convergent subsequence. Weak
convergence passes to product measures by uniform approximation on
the square by sums of products of one-variable continuous functions.
Inequalities on all continuous nonnegative tests imply domination of
finite measures by regularity.
