---
name: problems/integer_sequences/E0786/claims/evidence/verify/whole_claim/report
title: "Problem 786 — independent written proof review"
desc: |
  Independent review of Li's written proof for Problem 786.
created: 2026-12-22T05:15:52Z
updated: 2026-12-22T05:15:52Z
---

# Problem 786 — independent written proof review

***


## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context
separate from authorship, collaboration and grading. I had no prior work on
this argument in context. My charge was to find a counterexample, an invalid
deduction or an unsupported application to the problem.

**Subject.** Frozen 2026-12-22 05:02:09 UTC, examined 2026-12-22 at
05:04–05:07 UTC. I reviewed the following as supplied in the frozen extraction.

- `wiki/problems/integer_sequences/E0786/_index.md`, the two statements
  and formulation, with the **modified** statement as the target.
- `wiki/problems/integer_sequences/E0786/claims/2026_09_28_li.md`, the
  entire extracted Claim, including the finite gap, reciprocal sum, density
  consequences and both negative answers. Each side uses a finite subset of
  positive integers. The two sides may overlap.
- Shisheng Li, *A Negative Answer to Erdős's Problem #786*,
  [arXiv:2609.37471v1](https://arxiv.org/abs/2609.37471v1), pp. 1–5,
  property (P), Theorems 1–2, notation, Sections 2–3 and 4.2–4.9.
- J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions
  of prime numbers*, Illinois J. Math. 6 (1962), printed pp. 65 and 70
  of the [specified edition](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf),
  (2.7) and Theorem 5.

**Read set.** The allowed and actual contents read were the extraction
`subject.md`, the contract `verification.md`, and the supplied pages in
`li.pdf` and `rosser-schoenfeld.pdf`. These names identify private inputs.
The paths and bibliographic locators above identify their subjects. I used
only the unchanged extraction and those source pages. I saw no excluded
author material, prior verdict, unrelated research, communication about
the mathematics or external search results. I did not inspect a live
checkout, follow links or verify bibliographic dates, forum text or the
unseen portions of either paper. The problem wording is the supplied one.
All independent mathematical checks and the counterexample are below.
No part depends on a computation, code or a rerun.

## Restatement

Write $[N]=\{1,\ldots,N\}$. For $A\subseteq\mathbb N_{>0}$, whenever
$S,T\subseteq A$ are finite and $\prod S=\prod T$, require $|S|=|T|$.
Empty products have value 1. This is Li's (P). There are no repetitions on
either side and no disjointness assumption. In particular $1\notin A$,
and (P) passes to every subset. Even if one allowed only nonempty products,
a set containing 1 and $x\ne1$ would fail by comparing $\{x\}$ and
$\{1,x\}$. The exceptional singleton cannot affect either answer.

1. Some absolute $\eta>0$ and $N_0$ work for **all** integers $N\ge N_0$
   and every such $A\subseteq[N]$, giving $|A|/N<1-\eta$. Li gives
   $\eta=e^{-5000}$ and $N_0=\lceil e^{200000}\rceil$. Thus no choices of
   sets depending on $N$ can have relative sizes tending to 1.
2. Every such $A\subseteq\mathbb N_{>0}$ satisfies, for each integer
   $N\ge286$,
   \[
   H_A(N)=\sum_{a\in A\cap[N]}1/a
   \ \le\ \tfrac12\log N+(\log\log N+2)^2.
   \]
   This gives the stated absolute $O((\log\log N)^2)$ remainder as
   $N\to\infty$. Theorem 1 says **upper** logarithmic density at most
   $1/2$, hence the same bound for either ordinary logarithmic or natural
   density whenever it exists. In particular no $0<\epsilon<1/2$ admits a
   set of natural density $>1-\epsilon$. This disproves the universal
   assertion without deciding existence for each larger $\epsilon$.

The extracted Claim says “its logarithmic density” with an existence
qualification attached to natural density alone. I test the ordinary limit
reading separately below. Neither question asks that every admissible set
have a density. No claim of a best constant is included.

## Strongest attack

**Ordinary logarithmic density need not exist.** For $j\ge1$ take
$X_j=2^{j!}$ and let
\[
 A=\{n\equiv 2\pmod4:\ X_{2i-1}<n\le X_{2i}
                     \text{ for some }i\ge1\}.
\]
The exponent of 2 in any subset product is exactly the subset size, so (P)
holds. All integers $2\bmod4$ up to $x$ have total reciprocal mass
$\frac14\log x+O(1)$, by subtracting the multiples of 4 from the multiples
of 2 in the harmonic sum. At $X_{2i}$, the last included block alone
contributes $\frac14(\log X_{2i}-\log X_{2i-1})+O(1)$. The full progression
is an upper bound. Since $\log X_{j-1}/\log X_j=1/j$ for $j\ge2$,
$H_A(X_{2i})/\log X_{2i}\to1/4$. At $X_{2i+1}$ the numerator is unchanged
and the ratio tends to zero. This disproves any unconditional ordinary
logarithmic density assertion. It leaves Li's limsup bound intact.

**Attack on the proof itself.** I tried to concentrate missing integers on
values with many smooth divisors so that most substitutions in Lemma 10
would land outside $A$. Charging separately for every divisor $m$ of $b=mu$ could
introduce an unbounded multiplicity. I also tried dispersing successes
over many $m$ so that no fixed ratio had a large matching. The maximal
smooth divisor fixes $m$ even when $b$ has high prime powers. The weighted
count then averages over $m$ separately for each $k$. The derivation below
shows why neither obstruction works.

## Weakest steps and independent derivations

### 1. From available pairs to a harmonic bound

A $q$-pair is $(x,qx)$ with both endpoints in $A$. For a fixed rational
$q>1$, at a vertex $v$ a pair can enter only from
$v/q$ and leave only for $qv$. The smallest vertex of an undirected cycle
would have two larger neighbors, which is impossible. Thus $R$ distinct
pairs form paths and alternating edges give a matching of size at least
$R/2$ (Lemma 4). Reversing pairs handles the inverse. Given a factorization
$a=\prod_{j=1}^t q_j$ as in Lemma 3, a matching of size $2t$ for each
letter loses at most $1+2(j-1)$ edges to $a$ and previously used endpoints
at stage $j$. This works even for repeated letters or inverses sharing
the same matching. The chosen $(x_j,y_j)$ give
$a\prod x_j=\prod y_j$ with $t+1$ versus $t$ distinct elements, all in $A$.
The case $t=0$ would give $a=1$.

For Theorem 1 put $h=\lfloor\log_2 N\rfloor$ and let $P$ be the primes
$p\le N$ having fewer than $4h$ pairs. A product of primes equal to
$a\in A$ has at most $h$ letters, counted with multiplicity. If none
belonged to $P$, the matching argument would contradict (P). This checks
the floor in the proof even though the introductory sufficient condition
uses $4\log_2 N$. Remove from $A$ all upper endpoints $px$ of pairs for
$p\in P$, calling the removed set $E$ and the remainder $S$. Every
$s\in S$ has a divisor in $P$, but $S$ has no pair for those primes.

For any $m\le N$, group its divisors by their entire part outside $P$.
In each group the remaining exponents run through a box with coordinates
$0,\ldots,v_p(m)$ for $p\in P$ dividing $m$. No adjacent pair can belong
wholly to $S$. If an exponent maximum is odd, pair consecutive entries
starting at zero on that axis. If all are even, a full pairing fails.
The zero vector cannot occur in $S$, and on every other vector the first
positive coordinate pairs via $(1,2),(3,4),\ldots$. Its index stays the
same under the pairing. This covers even the empty prime list, when only
the excluded vector exists. Hence at most half the divisors lie in $S$.
Counting incidences with multiples and writing $r_d=\{N/d\}$ gives
\[
 \sum_{s\in S}\lfloor N/s\rfloor\le\tfrac12\sum_{d\le N}\lfloor N/d\rfloor,
 \qquad
 NH_S(N)\le\tfrac N2 H_N+
 \tfrac12\left(\sum_{s\in S} r_s-\sum_{d\in[N]\setminus S}r_d\right)
 \le\tfrac N2(H_N+1)
\]
with $H_n=\sum_{j\le n}1/j$. Thus rounding costs at most $1/2$ after
division. For each $p\in P$, the lower endpoints are distinct and number
at most $4h-1$. Charging an upper endpoint several times only increases
the bound
\[
 H_E(N)\le H_{4h-1}\sum_{p\le N}1/p.
\]
For $\ell=\log\log N$ the prime sum is at most $\ell+1$ by the premise
below. The integral comparison $H_n\le1+\log n$ gives
$H_{4h-1}\le1+\ell+\log(4/\log2)<\ell+3$ since $\log2>2/3$ and $e^2>6$.
Adding yields $\tfrac12\log N+1+(\ell+1)(\ell+3)$, as required.

For infinite $A$, apply this afresh to $A\cap[N]$, divide by $\log N$
and take the limsup. If $F(x)=|A\cap[1,x]|=dx+o(x)$, then
\[
 H_A(N)=F(N)/N+\int_1^N F(x)x^{-2}\,dx=d\log N+o(\log N).
\]
Indeed the error after a fixed cutoff is at most any prescribed positive
multiple of $\log N$ once the cutoff is large enough. Thus $d\le1/2$.
This step gives no bound of $1/2$ for an arbitrary upper natural density.
The finite question requires its own argument.

### 2. Uniform supply of smooth integers after exclusions

Reset notation for Theorem 2. Suppose $L=\log N\ge200000$,
$E=[N]\setminus A$, $D=|E|$ and $\delta=D/N\le\eta=e^{-5000}$.
Write $c_0=e^{-1400}$, $P=N^{1/32}$, $p_0=e^{3200}$,
$M=\lceil4L^2\rceil$. Call a prime $p\le N$ heavy if $E$ contains at least
$N/(16p)$ multiples of $p$. Let $\mathcal H$ be these primes and
$S=\sum_{p\in\mathcal H}1/p$.

To test whether $E$ can simultaneously remove many prime classes, count
heavy prime divisors $\omega$ of a uniform integer in $[N]$. Floors give
$\mathbb E\omega\ge S-|\mathcal H|/N$. Distinct $p,q$ divide the same
integer with probability at most $1/(pq)$, whence
$\mathbb E\omega^2\le S+S^2$ and
$\mathbb E(\omega-S)^2\le S+2S|\mathcal H|/N\le3S$. Cauchy–Schwarz gives
\[
 S/16 \le \mathbb E(1_E\omega)
 \le\delta S+\sqrt{3\delta S}.
\]
If $S=0$ the desired bound holds directly. Otherwise
$1/16-\delta\ge1/32$ gives $S\le3072\delta$ and
$S+\eta\le3073e^{-5000}<c_0/2$. No independence of divisibilities is
required (Lemma 7).

A $y$-smooth integer has all its prime factors at most $y$. For a set of
primes $\mathcal Q$, smoothness with respect to $\mathcal Q$ requires
membership of all prime factors in that set. For Lemma 8 let $y\ge e^{200}$ and $X=y^u$ with $16\le u\le56$.
For $\alpha=(u-1)/112$, $\beta=(u-1/2)/112$, one has
$1/8<\alpha<\beta<1/2$, and $\beta/\alpha$ is smallest at $u=56$,
where it equals $111/110$. Both prime-sum endpoints exceed $e^{25}>286$.
Subtracting the estimates in the premises section yields
\[
 \sum_{y^\alpha<q\le y^\beta}1/q
 \ge \log(111/110)-128/200^2
 >1/111-128/200^2>1/200.
\]
For each ordered 112-tuple of those primes, repetitions allowed, its
product $Q$ satisfies $X/y<Q\le X/\sqrt y$. Put $w=X/Q$. At least
$w/2-1\ge w/3$ integers lie in $[w/2,w]$ since $w\ge\sqrt y>6$.
Each is below $y$, so multiplying by $Q$ gives a $y$-smooth integer
in $[X/2,X]$. The number of representations exceeds
$X/(3\cdot200^{112})$. For a fixed output $\le y^{56}$ at most 448
prime factors exceed $y^{1/8}$ even counting multiplicity, and the
tuple determines the remaining integer. Thus at most $448^{112}$
representations give that output. The number of outputs exceeds
$X/(3\cdot89600^{112})>c_0X$, since $e>8/3$ gives $e^{12}>89600$
and $2+12\cdot112<1400$. In particular this works at both endpoints of
the whole range without an asymptotic approximation to smooth counts.

### 3. Rich ratios, termination and the final matching

A ratio other than 1 is rich when it has a matching of size $M$ in $A$.
For any prime $p\le p_0$, each missing integer eliminates at most two
pairs. There remain at least
$\lfloor N/p\rfloor-2D\ge N/(2p_0)$, since
$p_0/N+2p_0\delta\le e^{-196800}+2e^{-1800}<1/2$.
Lemma 4 applies. Here $P\ge p_0$ and both $N/(4p_0)$ and
$N^{57/64}/8$ dominate $e^{L/2}/8>L^3/384>5L^2\ge M$.
This checks the numerical threshold including the ceiling.

Fix any non-heavy prime $p_0<p\le P$, put $y=p^{1/16}$, and take
$\mathcal Q$ to be the non-heavy primes up to $y$. For each
$\mathcal Q$-smooth $k\le y^{40}$ the number $pk$ lies between
$y^{16}$ and $y^{56}$. Among the smooth integers given by Lemma 8
for $X=pk$, at most $pkS$ are divisible by a heavy prime, by the union
bound on multiples. Thus the $\mathcal Q$-smooth choices
$m\in[pk/2,pk]$ form a set $M_k$ of size at least $\gamma pk$ with
$\gamma=c_0/2$. The endpoint $pk$ is impossible since $p>y$.

For $T=\lfloor N/p\rfloor\ge N/(2p)$ choose $z$ uniformly in $[T]$.
Write $z=ku$ with $k=\prod_{q\in\mathcal Q}q^{v_q(z)}$. To check Lemma 9, every prime in $(n,2n]$ divides
$\binom{2n}n\le4^n$. Summing over consecutive powers of 2 up to
$2^j$, with $2^{j-1}<t\le2^j$, gives
$\vartheta(t)=\sum_{q\le t}\log q
\le2(2^j-1)\log2<3t$ for $t\ge2$. Partial summation gives
\[
 \mathbb E\log k
 =\sum_{q\in\mathcal Q}\log q\sum_{i\ge1}\frac{\lfloor T/q^i\rfloor}{T}
 \le\sum_{q\le y}\frac{\log q}{q-1}
 \le \frac{3y}{y-1}+\int_2^y\frac{3t}{(t-1)^2}\,dt
 =6+3\log(y-1)\le4\log y .
\]
By Markov, $k>y^{40}$ has probability at most $1/10$. Since $p$ is
non-heavy, the unconditional probability of $pz\in E$ is
$<N/(16pT)\le1/8$.

If the cutoff holds, select $m$ uniformly from $M_k$. Then
$1\le mu<pku=pz\le N$. For any fixed $b=mu$, the entire
$\mathcal Q$-part of $b$ is $m$, since $u$ contains no such prime.
Thus $b$ specifies $m,u$ and for each possible $k$ at most one input
$z=ku$. The probability of producing $b$, counted over the original
sample space with a cutoff failure producing no value, is at most
\[
 \frac1{T\gamma p}\sum_{m/p\le k\le2m/p}\frac1k
 \le\frac2{T\gamma p}\le\frac4{\gamma N}.
\]
The sum has at most $2m/p$ positive indices, each term at most $p/m$,
even for $m<p$. Hence the total probability lost to $mu\in E$ is at most
$4\delta/\gamma\le8e^{-3600}<1/8$. The union bound leaves success
probability greater than $1/2$.

For fixed $k,m$ let $s_{k,m}$ count those $u$ for which $ku\le T$ has
entire $\mathcal Q$-part $k$ and both endpoints are in $A$. Multiplying
the success probability by $T$ gives
\[
 T/2<\sum_k\frac{\sum_{m\in M_k}s_{k,m}}{|M_k|}
 \le \sum_k\max_{m\in M_k}s_{k,m}.
\]
There are at most $y^{40}=p^{5/2}$ possible $k$, so a fixed pair $k,m$
gives more than $T/(2y^{40})\ge N/(4p^{7/2})\ge N^{57/64}/4$
distinct edges, indexed injectively by $u$. The ratio $pk/m>1$ is
fixed on these edges even if $k,m$ have common factors. Lemma 4 gives
the needed matching, proving Lemma 10.

Induct over the non-heavy primes up to $P$ in increasing order.
For $p\le p_0$ one letter suffices and $1\le16(\log2)^2$.
Otherwise the auxiliary $m,k$ have only non-heavy prime factors
$q\le p^{1/16}<p$. For either $v=m$ or $v=k$ the inductive length is
at most
$16\sum_q v_q(v)(\log q)^2\le(\log p)\log v$, including length zero
for 1. Inverses preserve richness. Using $p=(pk/m)m/k$ costs at most
$1+(\log p)(\log m+\log k)\le1+6(\log p)^2\le16(\log p)^2$,
since $k\le p^{5/2}$ and $m\le pk$. This proves Lemma 11 without
inducting on $m$ or $k$, which could exceed $p$.

Finally, $N=P^{32}$ and $P\ge e^{200}$ allow a second application
of Lemma 8. At least $(c_0-S-\delta)N>0$ candidates in $[N/2,N]$
are in $A$, are $P$-smooth and avoid all heavy primes. For any such
$a$, concatenating words with multiplicity costs
$t\le16(\log P)\log a\le L^2/2$. Every letter has a matching of
size $M\ge2t$. Lemma 3 contradicts admissibility. This rules out even
$\delta=\eta$ and proves the strict bound on $|A|/N$ uniformly in $A$.

## Premises and coverage

**Native premises.** None. The problem supplies the definition and
question. I found no native claim used by the statement, proof or
consequences and therefore no standing, pending promotion or batch
ordering to check. There is no additional conjectural hypothesis.
All averages above are finite counts. The elementary ingredients are
prime factorization, integral and geometric sum bounds, partial summation,
Cauchy–Schwarz, Markov's inequality and counting. The needed Chebyshev
bound was derived above.

**Li, v1 — proof verified within the supplied scope.** I checked (P)
on p. 1, both theorem statements and Lemmas 3–4 on p. 2, the use of
prime pairs, Lemma 5 and Theorem 1 on p. 3, and the setup, Lemmas 7–11
and completion of Theorem 2 on pp. 4–5. This uses the source premises
below. I did not rely on the informal smooth-deficit comparison atop
p. 3, Remark 6, any omitted section or any extremal conjecture. In
particular, the harmonic estimate alone would allow the interval
$[N/\log N,N]$ by size and harmonic mass, so it could not substitute
for the finite proof.

**Rosser–Schoenfeld (1962) — claims checked.** From printed p. 65,
$B=\lim_{x\to\infty}(\sum_{p\le x}1/p-\log\log x)$.
Equation (2.7) gives
$B=C+\sum_p(\log(1-1/p)+1/p)$ with Euler's constant $C$.
On printed p. 70, Theorem 5, (3.17) and (3.18), for
$R(x)=\sum_{p\le x}1/p-\log\log x-B$, give respectively
\[
 R(x)>-1/(2\log^2 x)\quad(x>1),\qquad
 R(x)<1/(2\log^2 x)\quad(x\ge286).
\]
I accept these source statements as external results. The supplied
pages do not include their proofs. For Theorem 1 each summand in (2.7)
is negative and $C\le H_2-\log2<5/6$ by the decreasing sequence
$H_n-\log n$. Since $\log286>5$, (3.18) gives the required bound by
$\log\log N+1$ even at $N=286$. This avoids dependence on rounded
decimals. For Lemma 8 the same constant cancels. Both endpoints lie in
the common domain, and the two errors cost at most
$2\cdot8^2/(\log y)^2$ even using Li's looser $1/\log^2 x$.
These are the only outside theorem interfaces needed.

## Checklist

1. **Quantifiers and scope — verified for the two questions and Li's
   theorems.** Every large $N$ and every $A$ are covered. There is no
   almost-all upgrade. The finite contradiction includes equality at the
   threshold. The two exclusion counts retain the exceptional sets.
   **Fails for an unconditional ordinary logarithmic limit** by the
   alternating blocks above.
2. **Circularity — clear.** No equivalent density or matching conclusion
   is assumed. The induction strictly decreases the prime parameter.
3. **Model and convention changes — clear for (P).** Both uses of
   Lemma 3 produce actual forbidden subset products under their hypotheses. Rational
   factors only index integer pairs. No relaxed convergence is used.
   Axiom-system or certificate-class comparison is inapplicable.
   The limsup does not entail an ordinary limit.
4. **Finite and statistical overreach — clear.** The moment estimates,
   weighted sampling and extraction of one fixed ratio are deterministic
   counts in finite spaces. No independence of correlated events, finite
   test extrapolation or heuristic probability is used.
5. **Uniformity — verified.** Constants are absolute, including across
   all heavy sets, all admissible $A$ and both smooth ranges. The
   geometric series bound holds for every $T$. The limit argument uses
   a fixed $A$. The rate of convergence to an existing density may
   depend on $A$.
6. **Extremal conclusions — verified as bounds.** The ratio $|A|/N$ is
   separated from 1 by a fixed positive amount, so a subsequence tending
   to 1 is also impossible. The normalized reciprocal sum has limsup at
   most $1/2$. No attainment, optimal constant or extremizer is claimed.
7. **Consequences and composition — verified except the unqualified
   limit reading.** The smooth inventories have positive size after the
   exclusions, ratio and length requirements coexist, and the matching
   thresholds suffice. The reciprocal estimate and both negative answers
   follow independently of ordinary logarithmic density existence.
   The latter cannot be added as a consequence.
8. **Computation — inapplicable.** No numerical certification, brackets,
   capped routine, sampled check or executable test leg is used. All
   constant comparisons have analytic bounds.
9. **Reproduction — inapplicable.** There are no program outputs, rerun
   instructions, coverage counts, failure exits or cached gates to audit.
   The independent arguments use only the retained statements and
   inequalities above.
10. **Source and verdict fidelity — qualified.** The source specifies
    upper logarithmic density. An unconditional ordinary limit would
    strengthen it falsely. The remaining conclusions and prime-sum
    specializations match the supplied pages. No verifier quotations
    were supplied for audit. Verdicts are written in full.

## Verdict and grading

- **refutation-failed** for Li's Theorems 1 and 2, including the explicit
  reciprocal-sum bound, upper logarithmic density, natural density where
  it exists, and their application to both modified questions. Both
  answers are no. This verdict also covers the extracted Claim if its
  logarithmic density bound is understood only where the limit exists.
- **refuted-as-stated** for the extracted Claim read literally as saying
  every admissible set has an ordinary logarithmic density at most $1/2$.
  The alternating blocks refute existence alone. The exact source wording
  “upper logarithmic density” removes this ambiguity and requires no
  existence assumption.

This is a mathematical review only. A distinct grader must assess the
contract, independence and the wording of the filed claim.
