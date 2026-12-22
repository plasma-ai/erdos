---
name: problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/grade
title: "Problem 456. Grade of the quantitative third answer"
desc: |
  PASS for the complete review of the quantitative third answer to
  Problem 456 and both parts of its reconstructed proof.
created: 2026-12-22T07:24:10Z
updated: 2026-12-22T07:24:10Z
---

# Problem 456. Grade of the quantitative third answer

***

**PASS.** I accept the report's verdict **refutation-failed** for this
reconstruction, including the full three-condition sieve estimate.
No correction to the reviewed statement or proof is needed.

## Record and independence

I am the independent mathematical grader (GPT-6). I examined the following
subject frozen at 2026-12-22T07:12:16Z, and the independent mathematical
reviewer's (GPT-6) report of 2026-12-22 UTC. I graded it on 2026-12-22T07:22:08Z.

- `wiki/problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/report.md`
  is the report graded here.
- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/subject.md`
  preserves the cuts of `wiki/problems/arithmetic_functions/E0456/_index.md`,
  Statement lines 26–31, third question,
  and `wiki/problems/arithmetic_functions/E0456/claims/2026_09_23_turturean.md`,
  third-question claim from lines 44–50.
- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/arithmetic.md`
  including the table and illustrative code,
  and `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/sieve.md`
  in full form the proof. The governing contract is `docs/verification.md`.

My assignment was fresh and isolated from construction, review and any
prior use of the result. I read only the supplied subject, both proof
snapshots, contract, four source pages and report. I saw no earlier
assessment beyond the report being graded, author working material,
private advocacy or outside mathematical communication. The reviewer
records an isolated refutation charge, no authorship, collaboration or
prior reliance, the precise allowed and actual reading set, unchanged
frozen inputs and no excluded exposure. Its mathematical content is
accounted for by those inputs and the reviewer's own checks. I find no
independence defect. Identification with the dated repository copies
rests on the supplied extraction. I did not inspect a live checkout or
certify filing.

## Contract and sources

The report fixes the positive-integer convention and the exact fiber.
For every sufficiently large real $Y$ the count of distinct primes
$p\le Y$ with $\{d\ge1:m_d=p\}=\{p-1\}$ is bounded below by a fixed
positive multiple of $Y/(\log Y)^{55}$. Its stronger intermediate claim
retains the open lower endpoint, strict power cutoff for all 55 forms,
two positive-index primes and composite auxiliary integer. I found no
local theorem consumed, pending standing question or batch dependency.
The invocation of the sieve in the arithmetic proof is internal.

All ten checklist findings are explicit and justified. The three
weakest-step derivations address the variational and Fourier estimates,
nonmonic moduli and multiplicities, and the signed sum after exclusions.
The strongest attack tests both normalization at powers of 2 and 3
and repeated uses of one modulus. Losing a fixed factor in either step
could destroy the small positive margin. The separate arithmetic section
checks the extrema, all differences, both directions of the criterion and
the transfer of counts. There is no assumed termination, circular use,
model substitution, statistical extrapolation or dropped exceptional set.
The independent finite evidence, adverse inputs, commands and verdict
limits are present. No numerical enclosures, cached gates or quotations
of earlier verdicts enter.

I checked the following **statements and applications** against the
supplied pages, without checking the external proofs or numerical
optimization.

- `library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/polymath_2014_variants_selberg_sieve_bounded_intervals_containing.pdf`,
  published 2014, article 12, p. 14 (31)–(33) and Theorem 23(vii).
  The quotient of the sum of squared coordinate-integral norms by the
  squared norm on the standard simplex has supremum $M_{54}>4.00238$
  over nonzero real $L^2$ functions. The separate distribution hypothesis
  in Theorem 22 is unnecessary. Page 78 before (149) gives
  $\pi(y)=y/\log y+O(y/\log^2 y)$, sufficient both for the two fixed
  dilations and for the dyadic upper bound.
- `library/primes/maynard_2015_small_gaps_between_primes/maynard_2015_small_gaps_between_primes.pdf`,
  arXiv:1311.4600v3, p. 1 (1.3) and p. 2 first sentence. I checked
  the absolute values in the rendered formula. The sum for
  $q\le y^\theta$ of the maximum over reduced residues of
  $|\pi(y;q,b)-\pi(y)/\varphi(q)|$ is $\ll_{\theta,A} y/\log^A y$
  for fixed $0<\theta<1/2$ and arbitrary fixed $A>0$. Two endpoint
  estimates suffice.

## Independent mathematical checks

1. On each simplex fiber the coordinate integral has squared norm
   bounded by the integral of the square, since length is at most one.
   The quotient is continuous off zero. The boundary has measure zero,
   so a smooth interior witness of quotient $>4.002$ exists by density.
   Its compact support leaves room for the extra bump derivative.
   The derivative has zero integral and positive squared norm. It
   preserves the old quotient, kills the auxiliary face and leaves
   relative surplus greater than $998/10^7$. The orthant tail integral
   admits the claimed smooth compact extension since the integrand is
   smooth and supported away from the faces. Lower-limit differentiation
   contributes one minus sign per differentiated coordinate. Squaring
   gives $I(F)$ and, on the other faces, $J_j(F)$.

2. At a permitted prime the three nonempty allocations to one coordinate
   have signs $-,-,+$. With $A=p^{-s_i}, B=p^{-s'_i}$ the local change
   is $-(A+B-AB)/(p-\nu)$. Absolute summability for fixed $\ell$ follows
   from the extra $p^{-1/\ell}$. The zeta factor
   $(1-A/p)(1-B/p)/(1-AB/p)$ has the same first-order term and bounded
   inverse since $|A|,|B|\le1$. Hence the residual product has summable
   $O_m(p^{-2})$ errors, with bounded exceptions at $W$ and at most one
   moving prime. At zero frequencies in the limit, the included factors
   are positive since $p>55$, giving precisely (1). For
   $S=|\xi|+|\eta|\le\sqrt\ell$, the series-integral error for
   $\zeta(1+w)$ is at most $|1+w|/(1+\Re w)$ for $\Re w>0$.
   Extracting the poles gives normalized factors $zz'/(z+z')$
   with denominator of real part 2. Outside, the normalized product is
   $O(\ell^{4m})=O(S^{8m})$. Schwartz decay thus permits both the
   limit and the two extra factors $u|z_i|,u|z'_i|$ from translation,
   uniformly bounding (2). Integrating $e^{-(z+z')t}$ on $t\ge0$
   recovers the reciprocal and the two differentiated inversions
   give the square, with absolute integrability throughout.

3. Residue 1 handles 2 and 3. For larger primes the forbidden units
   lie in one square coset. Off $W$ the nonzero determinants and
   invertible coefficients give 55 different roots. Thus the starred
   squarefree pairs give exactly one progression modulo $WM$.
   Harmonic summation over the first 54 entries of each tuple bounds
   the total floor error by $O(R^2(1+\ell)^{108})=o(T)$, yielding (3).
   A prime value forces both divisors at its coordinate to be 1.
   The class of $an+1$ modulo $aWM$ is reduced by the root exclusions,
   and division of the value minus one by $a$ recovers exactly the
   intended class and interval. Since $\operatorname{rad}(a)\mid W$,
   the totient is $a\varphi(W)\varphi(M)$. The factor $a$ cancels the
   dilation. Off $W$, $(p-55)/(p-1)$ divided by $(1-1/p)^{54}$
   equals $(p-55)/p$ divided by $(1-1/p)^{55}$. On $W$ the ratio
   gives $\varphi(W)/W$ in total. Thus the normalized main term is
   $\ell J_j(F)/\log X$.

4. The fixed factors $aW$ fit in the gap between exponents 0.4998
   and 0.4999 at both endpoints. For fixed $j$ distinct $M$ give
   distinct moduli. At most $162^{\omega(M)}$ squarefree allocations
   share one. Bounding one discrepancy by $O(X2^{\omega(M)}/M)$
   and using Cauchy–Schwarz against the summed discrepancy gives a
   squared error $\ll X^2(\log X)^{52488-A}$. Indeed each prime of
   squarefree $M$ labels one of $2\cdot162^2$ ordered factors in the
   reciprocal sum, each costing at most $1+2\ell$. With $A=52600$
   the error is $o(T)$, proving (4).

5. Removing a specified prime from squarefree tuples is reversible
   before support restriction even at repeated factors. Only one root
   can use it. The translated difference stays within the product
   cutoff on the orthant. The independent extra congruence contributes
   $1/p$ and (2) contributes $(\log p/\ell)^2$ in (5).
   On $(2^{d-1},2^d]$ the sum of $(\log p)^2/p$ is $O(d)$.
   Thus the failed weight is $O(\epsilon^2 T)+o(T)$ uniformly since
   the floor errors cost at most $O(X^{3\rho}(1+\ell)^{108})$.
   The logarithmic cutoff alone costs $o(T)$ by the same calculation.
   The signed excess loses at most 53 times this bad weight. Fixing
   $\epsilon$ small first preserves half the surplus. Prime $n$
   forces the zero face. Each surviving value is eventually at most
   $X^2$ with at most $2/\epsilon$ prime factors, so positive summands
   are bounded by $53\|f\|_\infty^2 2^{220/\epsilon}$. This yields
   distinct composite integers in the claimed quantity. The strict
   power cutoff eventually exceeds $(\log X)^{60}$.

6. The identity $\varphi(d^2)=d\varphi(d)$ ensures existence.
   For odd $p$, $\varphi(u)<p-1$ for $1\le u<p$ and equality holds
   at $p$. Every other index in the fiber divides $p-1$ properly,
   hence divides some $(p-1)/r$ with prime $r\mid p-1$. Divisibility
   makes the minima monotone, and equality at any such maximal divisor
   itself violates uniqueness. The subset sums extend $[0,31]$ to
   endpoints $48,66,85,105$ without gaps. If $d,s$ are the exponent
   sums of a subset, $d=u-1$ and $s\le d\le v$ for the target
   $2^u3^v$. Thus $3^{1+v-s}\prod q$ has totient
   $2^{1+d}3^v=36^h/r$ and ratio to its totient strictly below 2
   as checked below. This gives $C<36^h$ even at $r=2$.
   For $X\ge36^{53}$, $a_i n>C$, so the smaller prime $q'$ is
   coprime to $C$ and $Cq'<p$ by the integral gap $36^h-C\ge1$.
   Its totient is $(p-1)/r$ for each construction at 2 and 3.

7. At most 54 selected integers share a larger prime because its
   coefficient determines the input. Any failed prime has a remaining
   prime divisor $r$ of $n$ witnessing $m_{(p-1)/r}=p$. These labels
   are injective across failed primes by single-valuedness. Their count
   is bounded by $2a_{54}X/(\log X)^{60}$, negligible relative to the
   distinct candidates. With $X=(Y-1)/(2a_{54})$ the upper endpoint
   is exactly $Y$, $X\gg Y$ and $\log X\le\log Y$ eventually. This
   proves the assertion for every sufficiently large real $Y$ and
   gives infinitude.

## Finite evidence and reproducibility

I inspected the supplied code as text, as instructed, and independently
recomputed the finite results and both controls. I did not execute the
supplied programs. The illustrative trial range is inclusive of the
integer square root with assertions enabled. The report's order test
forces order $q-1$ modulo each prime divisor of $q$, because every
proper divisor of $q-1$ divides one of the tested quotients. This
forces each such prime to be at least $q$. The search uses the same
test. The mask inversion gives exactly the target determined by $u$,
and the totient loop divides exactly once by each distinct prime
before multiplying by its predecessor. These checks support the
reported command and outputs without relying on any saved success.

My check instead uses a factorial gcd to detect any proper least
prime factor. Once primality is known, nonidentity at the two possible
maximal proper exponents checks the first order witnesses. I multiplied
$\prod(1+x^e y^f)$ by coefficient addition. Its degrees and every
nonzero coefficient's exponent pair test coverage and positivity of
the power of three independently of mask indexing. The full product
ratio bounds every subset. Pass this block on standard input to
`python3 -IB -` (Python 3.8 or later), then repeat with `bad-prime`
and `bad-cover` respectively appended as an argument.

```python
from math import gcd, factorial, isqrt
from fractions import Fraction
from collections import Counter
from sys import argv

Q = [7, 37, 433, 257, 65537, 1179649, 786433, 14155777, 28311553]
witness = [3, 2, 5, 3, 3, 19, 10, 7, 5]
if argv[1:] == ['bad-prime']:
    Q[3] = 513
if argv[1:] == ['bad-cover']:
    Q[-1] = 73

def require(ok, failure):
    if not ok:
        raise ValueError(failure)

require(len(set(Q)) == 9 and min(Q) > 3, 'basis')
full = Fraction(3,2)
coeff = Counter({(0,0): 1})
for q, a in zip(Q, witness):
    require(gcd(q, factorial(isqrt(q))) == 1, q)
    x = q-1
    e = (x & -x).bit_length()-1
    f = next((i for i in range(e+1) if 3**i == x >> e), None)
    require(e and f is not None, q)
    full *= Fraction(q, x)
    def primitive(b):
        return (pow(b, x//2, q) != 1 and (not f or pow(b, x//3, q) != 1))
    require(primitive(a) and pow(a, x, q) == 1, (q, a))
    if q != 73:
        require(not any(map(primitive, range(2,a))), q)
    print((e, f, q, a))
    new = Counter()
    for (i, j), count in coeff.items():
        new[i+e, j+f] += count
    coeff.update(new)

upper = Fraction(3*7*37*257**7, 2*6*36*256**7)
require(full <= upper < 2, 'ratio')
targets = {}
for h in range(1,54):
    targets[2*h-2] = (2*h, h, 2)
    targets[2*h-1] = (2*h-1, h, 3)
for d, s in coeff:
    v, h, r = targets[d]
    require(s <= v and (2**(d+1)*3**v)*r == 36**h, (d, s))
degree = {d for d,s in coeff}
print(sum(coeff.values()), len(degree), max(degree), upper, full)
require(degree == set(targets), 'coverage')
```

The nine printed tuples match the report. The last line begins
`512 106 105 19179250318664144387/10376293541461622784`.
The final fraction is
$702294519248477895414370490101572356371/
388040545518272905743826242144898646016$, smaller than that upper
bound, which is strictly below 2. The first altered input failed at 513
(status 1). The report's test must fail there too since $3^{512}$
is zero modulo 3. The second retained the prime and ratio tests but
covered 89 degrees through 88, failing coverage (status 1). Thus the
reported failure points are meaningful. No finite check is used to
infer the analytic estimates.

This grade covers only the specified reconstruction and external
statement interfaces. It does not assess historical attribution, a
different manuscript, questions one and two, any formalization or
the underlying numerical proof of the variational theorem.
