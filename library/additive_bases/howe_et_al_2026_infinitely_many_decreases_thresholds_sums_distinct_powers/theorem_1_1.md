---
name: additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1
title: "Theorem 1.1 on infinitely many threshold decreases"
desc: |
  The authors prove that for infinitely many positive degrees the completeness
  threshold for distinct powers decreases strictly at the next degree.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/_index|Infinitely many decreases in the thresholds for sums of distinct powers]],
[8 November 2026 manuscript](https://github.com/Ghuffy1/erdos345/blob/78012848fd02d20ffd2d2dec70fdc7408483f201/paper/erdos345-proof.pdf),
Theorem 1.1, p. 1, proof completed on p. 14.

**Read status.** Proof verified for the written theorem with the
local correction to Lemma 2.1 below. The
[[../wiki/problems/additive_bases/E0345/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/additive_bases/E0345/claims/evidence/verify/whole_claim/grade|grade]]
cover the full argument in the pinned manuscript. The five outside
statements and their applications were checked. Their proofs were
outside scope.

**Statement.** Let $T_k$ be the least nonnegative integer such that every
integer at least $T_k$ is a sum of a finite subset of
$\{n^k:n=1,2,\ldots\}$, allowing the empty sum. Then $T_k>T_{k+1}$
for infinitely many positive integers $k$.

**Endpoints.** Theorem 1 and Definitions 2–4 of
[Kim](https://cs.uwaterloo.ca/journals/JIS/VOL20/Kim/kim6.pdf),
*Journal of Integer Sequences* 20 (2017), Article 17.7.5, pp. 1–2,
give finiteness of the largest exception for $k>1$. Kim requires
a nonempty subset. Adding the empty sum leaves the largest exception
unchanged since $2$ is absent. The threshold is one greater than that
exception. For $k=1$ it is zero.

**Proof.** Put $L(x)=\log x/\log\log x$ for $x>e$. Proposition 1.2
(p. 1, proof on pp. 2–14) gives degrees $k$ in every large enough dyadic interval
$[2^m,2^{m+1}]$ with $\log T_k\le(1+o(1))k\exp(2L(k)/5)$. Lemma 1.3
(p. 2) uses the unconditional bound in
[[integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/theorem_1_1|Fan and Pollack's shifted-prime theorem]]
to get $\log T_j\ge j\exp(9L(j)/20)$ for arbitrarily large $j$. Choose a
dyadic interval starting in $[j,2j)$ to find such a $k$ with $j\le k<4j$.
Since $L(k)=L(j)+o(1)$ and $9/20>2/5$, these bounds force $T_j>T_k$
for large $j$, hence a strict decrease at some step between them.

## The lower bound

The input from
[Fan and Pollack](https://math.colgate.edu/~integers/aap9/aap9.pdf),
*Integers* 26A (2026), A9, pp. 1–3, is only Theorem 1 (4). For
infinitely many positive $n$ there are more than
$\exp((0.6736\log 2)L(n))$ primes $p$ with $p-1\mid n$. Write $Q$
for their product and put $j=n+1$. Then $b^j\equiv b\bmod Q$ for
every integer $b$, including nonunits. With $H=\lfloor\sqrt Q\rfloor$
and $S=H(H+1)/2$ we have $S+1<Q$ for large $Q$. Among the $Q$
consecutive integers just below $(H+1)^j$ pick $M\equiv S+1\bmod Q$.
Larger bases overshoot, while distinct bases at most $H$ have sum
at most $S$. Thus $T_j\ge M+1$ and $M\ge Q^{j/2}-Q$. The strict
margin $0.6736\log 2>9/20$ absorbs the constant losses in Lemma 1.3.

## The correction in Lemma 2.1

For $J\ge3$, the definition on p. 628 and the upper bound in
[[analysis/belov_1996_estimate_free_term_nonnegative_trigonometric_polynomial/corollary_1|Belov and Konyagin's Corollary 1]]
on p. 629 give nonincreasing nonnegative integers $a_h$ of total
mass $J$ for $h\ge1$ with

$$
a_0+\sum_{h=1}^J a_h\cos(h\theta)\ge0,\qquad
a_0\ll(1+\log J)^3.
$$

The decreasing $K$ minimum imposes the prescribed mass. Monotonicity
and integrality force support in $[1,J]$. There are finitely many vectors, and
continuity on a period gives a least constant for each. For $J=1,2$
take $a_0=a_1=J$ with all higher terms zero. The readers used the
1996 *Mat. Zametki* note. The longer *Izvestiya* article cited as
[1] and the particular prefactor $2^{32}$ in (2.1) were outside
the review.

For $P_J(z)=\prod_h(1-z^h)^{a_h}$ the first equality in the proof
on p. 2 is false. Evaluating at $\rho e^{i\theta}$ gives weights
$\rho^{hm}$ in the log series. With $J=2$, $a_1=a_2=1$, $a_0=9/8$
the cosine polynomial is $2(\cos\theta+1/4)^2$. At $\rho=1/2$,
$\theta=0$, the radial product has modulus $3/8$ but the series
exponentiates to $1/4$.

The reviewer identified the correct left side. Put
$R_\rho(\theta)=\prod_h(1-\rho e^{ih\theta})^{a_h}$. For $0<\rho<1$
absolute convergence and the cosine bound at $m\theta$ give

$$
\log|R_\rho(\theta)|
=-\sum_{m\ge1}\frac{\rho^m}{m}\sum_h a_h\cos(hm\theta)
\le a_0\log\frac1{1-\rho}.
$$

The next comparison on p. 3 applies factor by factor because

$$
4|1-\rho e^{it}|^2-(1+\rho)^2|1-e^{it}|^2
=2(1-\rho)^2(1+\cos t)\ge0.
$$

Hence $|P_J(e^{i\theta})|\le (2/(1+\rho))^J|R_\rho(\theta)|$.
For $J\ge2$ take $\rho=1-1/J$. The log supremum is at most
$J/(2J-1)+a_0\log J$. Parseval and Cauchy–Schwarz add at most
$\tfrac12\log(J^2+1)$ for the coefficient norm since $\deg P_J\le J^2$.
This suffices for (2.2), with $J=1$ immediate.

Writing $P_J(z)=(1-z)^J Q_J(z)$ leaves a product of geometric sums
with nonnegative integer coefficients. For $1\le i\le a_1$ put
$\lambda_i=\#\{h:a_h\ge i\}$. Then $Q_J(1)=\prod_i\lambda_i!\mid J!$
because the levels are initial segments of total size $J$.
Disjoint blocks of $v$ indices
give $\sum_{v\mid h}a_h\le J/v$. These prove (2.3)–(2.4) without
any radial evaluation.

## The upper bound

**Recurrences (§§2–5).** A polynomial phase of small sine energy
rounds to an integer sequence with few nonzero residuals under the
shift polynomial $P_J$. Its two unit end coefficients extend a long
exact run in both directions. The review controls cancellation using
norms over each full orbit of primitive roots. At each prime power
in the denominator it removes the complementary cyclotomic factors
by inverting a polynomial in the nilpotent difference operator.
The remaining dilation bounds force divisibility of the high Newton
coefficients by the full modulus.

Repeated truncation then lowers the degree while preserving the phase
modulo one on the entire original interval. For (5.6) use Shiu's
estimate as stated in the introduction of
[Nair and Tenenbaum](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf),
*Acta Mathematica* 180 (1998), PDF pp. 1–2. For the divisor function,
modulus one, $x=k-d-1$, $y=d$ and fixed exponent $1/200$, it bounds
the sum over $k-d,\ldots,k-1$ by $O(d\log k)$ uniformly for
$k^{1/100}\le d\le k/3$. Shiu's original was outside the reading.
For smaller degrees a simultaneous divisor bound at the selected $k$
continues the contraction. Eventually the denominator is small enough
that inputs congruent to one contradict the assumed low energy.

**Distinct bases (§§6–7).** Put $N=\lceil\exp(\exp(2L(k)/5))\rceil$
and reserve the last $S=512\lfloor N/(512k)\rfloor$ bases up to $N$.
The frequency estimates separate arcs around noninteger rational
centers from those near integers. Both estimates hold uniformly for
the reserved bases. Fourier
orthogonality counts collisions of subset sums modulo a reserved
power. Cauchy–Schwarz, variance estimates and a union bound give
128 disjoint groups with enough occupied residues and small enough
span. Each group occupies at least $b^k/4$ residues modulo $b^k$
for at least $S/2$ reserved bases $b$. Assigning
$s=S/512$ distinct bases to each group uses only $S/4$ in all.
Adding a reserved power creates a new sum above the maximum in each
occupied residue. Each group also receives a separate coprime pair,
excluding containment in a progression of difference greater than one.

[Lev](https://arxiv.org/abs/0806.4580v1), pp. 1–4, Corollary 1, allows
different sets. Lemma 7.1 places each set in $[0,l]$ with at least
$n$ elements for $l=\lceil2sN^k\rceil$ and $n=\lfloor sN^k/16\rfloor$.
Eventually $n\ge3$, and the required group count
$2\lceil(l-1)/(n-2)\rceil$ is at most $66$ since the ratio tends
to $32$. The conclusion gives length $128(n-1)$, hence
$128(n-1)+1$ terms by the convention on p. 2. The interval is longer
than $(N+1)^k$. Translating by successive unused powers extends it
to a tail, with every integer represented at a finite stage. Its
start is at most $256N^{k+1}$, giving Proposition 1.2.

## Formalization

In `Erdos345/Statement.lean`, `IntendedStatement` asks for
infinitely many $k>0$ with least inclusive thresholds $a,b$ for degrees
$k,k+1$ satisfying $b<a$. In `Erdos345/Conclusion.lean`, `Erdos345.erdos_345`
uses `shifted_prime_abundance_proved`, derived from Bombieri–Vinogradov.
The repository's `PAPER_AND_FORMALIZATION.md` explains the differences in
the upper bound and the weaker prime estimate sufficient for this argument.

The two Lean statements and the authors' comparison were read
separately. The formal proof was neither replayed nor audited here.

## Bears on

- [[../wiki/problems/additive_bases/E0345/_index|Problem 345]] asks for exactly
  these strict decreases.
