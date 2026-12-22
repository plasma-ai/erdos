---
name: primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/review
title: "Problem 1059 — independent review of the written proof"
desc: |
  Independent examination of 22 December 2026 with verdict
  refutation-failed for both the sparse shifts and the factorials.
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

# Problem 1059 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6) in a fresh, isolated
context, with a charge to refute the entire argument and its application. I had
no role in writing the proof, preparing the extraction or developing a result
using it. I have no grading role.

**Subject.** Frozen 2026-12-22 04:57:24 UTC. Examination on 2026-12-22 UTC,
including inspection of the proof at 05:00 UTC. I reviewed the supplied frozen
text of the following sections.

- *Statement* in `wiki/problems/primes/E1059/_index.md`.
- *Claim* in `wiki/problems/primes/E1059/claims/2026_09_05_land.md`, including
  the quantifiers of Theorem 1, Corollary 1 and the asserted scope of the
  conclusion.
- [A proposed solution to Erdős Problem 1059, Prime avoidance for a sparse set of shifts](https://github.com/beetree/math_erdos_1059/blob/fc55de6105bbfc6108e8e40aa784950d54c7c079/erdos_1059_full_proof.pdf),
  5 September 2026, sections 1–5, pp. 1–7, including Lemmas 1–4. The local
  reading copy was `land.pdf`. The question concerns positive integer factorial
  values strictly below the prime and actual compositeness, so 1 is excluded as
  a difference. All logarithms are natural.
- [A variant of the Bombieri-Vinogradov theorem with explicit constants and applications](https://arxiv.org/abs/1309.2730v2),
  version 2, 4 December 2013, pp. 1–2 through the conventions of Theorem 1.2,
  local reading copy `akbary-hambrook.pdf`. The exact use is given under
  Premises.

**Read set and exclusions.** The assignment allowed only
`../../assets/whole_claim/subject.md`, `docs/verification.md` and the two frozen
sources. I read both text files, the seven specified proof pages and pp. 1–2 of
the second source. The links above identify the editions from the extraction. I
did not follow them. I used the supplied copies as frozen, without changing the
inputs or reading the live repository. No outside search, author discussion,
other assessment, private reasoning about the result from a contributor, or
other excluded content reached the review. The mathematical checks are analytic
and recorded below. There is no computational leg, executable evidence or rerun
requirement.

## Restatement

For every fixed function $K$ with $K(X)/\log X\to0$ there exists $X_0(K)$ such
that for every real $X\ge X_0(K)$ and every integer $0\le k\le K(X)$, each list
$h_1,\ldots,h_k$ of distinct integers in $[1,X]$ admits at least one prime
$2X<p\le3X$ making all $p-h_i$ composite simultaneously. The prime can depend on
the whole list. The threshold cannot depend on its entries.

For each sufficiently large integer $m$ there must therefore be a prime in
$(2m!,3m!]$ for which every $p-i!$ with $1\le i!<p$ is composite. This must give
infinitely many different primes. The assertion is existence in each stated
interval, with no density claim or uniqueness condition.

## Checklist

These checks apply to the full theorem and to its factorial specialization. The
general failure modes and named patterns are included in their corresponding
entries.

1. **Quantifiers and scope — survives.** No almost-all step or exceptional set.
   The average ranges over primes for each list, never over lists or over $X$.
   The only eventual choices depending on $K$ come from its little-oh
   hypothesis. The empty list, either shift endpoint, $m!$ itself, and the
   strict lower and weak upper prime endpoints work. No limit inferior or
   superior is substituted for eventual existence.
2. **Circularity — survives.** The arithmetic estimates concern auxiliary
   divisors and all primitive characters, with no presumption of an avoiding
   prime. The factorial implication is one-way from the proved theorem. No
   induction or termination assumption occurs.
3. **Model and convention changes — survives.** A complete average on units
   alone would be inadequate. The finite expansion, conductor support and a
   bound on the sum of absolute prime errors supply the transfer to the actual
   weighted primes. The final inequality is pointwise on the relevant residues.
   No classification of axiom systems or model classes is involved. The
   factorial convention adds no new residue condition.
4. **Finite and statistical overreach — survives.** The probability bound is a
   deterministic inequality for finite sums. Product independence comes from an
   Euler product or the Chinese remainder theorem. Prime samples and shifted
   residues are never assumed independent. There is no finite extrapolation,
   simulation or heuristic inference for large $m$.
5. **Uniformity — survives.** The bounds below allow adversarial lists and
   $j\le k$, with absolute constants for the fixed exponents. The little-oh
   margins use $K(X)/\log X$, with no finite-family inference. Sums over
   divisors and characters are finite for each $X$. The infinite integral and
   geometric tail are controlled explicitly. One function $K$ covers the full
   factorial sequence.
6. **Extremal conclusions — inapplicable to the conclusions.** Neither result
   claims a sharp bound, optimal number of shifts, minimum prime or density. The
   auxiliary maximum in (22) controls both interval endpoints in the same units
   as the cited theorem.
7. **Consequences and composition — survives.** The inventory of admissible
   divisors retains a normalizer bounded away from zero despite exclusions. The
   polynomial for each uncovered shift meets the same coefficient bound. Strict
   positivity then gives a prime and a proper divisor for each difference. The
   factorial inventory is exact and the primes unbounded. No unproved clause of
   a construction from another paper is used.
8. **Computation — inapplicable.** The proof and this review need no data-driven
   tests, numerical enclosures, iteration limits, harness legs, failure exits or
   phase windows. All exponent comparisons below are symbolic.
9. **Reproduction — inapplicable.** No rerun instructions, coverage counts,
   passing summaries, generators or cache-based gates carry a conclusion.
10. **Source and verdict fidelity — survives.** The frozen claim agrees with
    Theorem 1 and Corollary 1 on p. 1. The source for (22) has the required
    absolute values, primitive summation and maximum. There are no verifier
    quotations in scope. Standing text and its comparison with any other report
    are excluded. Verdicts below are written in full.

## Weakest steps and independent derivations

### 1. Uniform normalizer and moments, (1)–(7)

Write $x=\log X$, $z=x^{100}$, $\log y=x/(\log x)^5$, $D=X^{1/100}$,
$\beta=1/\log y$ and $u=\beta\log D=(\log x)^5/100$. Eventually $z<y<X$ and
$k\le x$. For $k\ge1$ the product $\Delta$ of shifts and positive pairwise
distances is nonzero and has log at most $(k+\binom k2)x$. At most
$\log\Delta/\log z$ distinct primes above $z$ divide $\Delta$. Their total
weight $\eta$ at $1/(q-2)$ is $O(x^3/(z\log z))$. This includes $\Delta=1$. Thus
every retained prime has distinct, nonzero shift residues and the weight loss
can be estimated uniformly.

First give all primes in $(z,y]$ the local divisor weight $1/(q-1)$. For
$z\le w\le y$ the unrestricted mass on divisors using primes through $w$ is

$$
 L(w)=\prod_{z<q\le w}(1-1/q)^{-1}\asymp\log w/\log z.
$$

The two-sided estimate is uniform by taking the ratio of Mertens products with
both endpoints large. For $v\ge z$, the mass $M(v)$ on divisors $d\le v$ is at
most $L(\min(v,y))$. For a lower bound normalize the weights through $w$ to
total one. Each $q$ occurs with probability $1/q$, so the mean log of a divisor
is at most $\log w+O(1)$. The proportion with log above $4\log w$ is at most
this mean divided by $4\log w$, hence at most half eventually. Take $w=v^{1/4}$.
On $z^{C_1}\le v\le y$ for a sufficiently large fixed $C_1$, $M(v)\ge L(w)/2$
and even $M(v)-1\gg\log v/\log z$.

Summing $1/\log d=\int_d^\infty dv/(v\log^2 v)$ over the nonunit divisors with
weights $1/\varphi(d)$ gives (7) with the unit mass removed. The tail from $y$
is $O(1/\log z)$. The upper and lower bounds below $y$ differ in their
integration ranges only by an initial segment contributing $O(\log C_1/\log z)$.
Their common scale is

$$
 \frac{\log(\log y/\log z)}{\log z}
 =\frac{\log x-6\log\log x-\log 100}{100\log x}\longrightarrow 1/100.
$$

In particular one cannot replace the needed lower bound by the mere presence of
some auxiliary primes.

The weight change follows prime by prime from $1/(q-2)=1/(q-1)+1/((q-1)(q-2))$.
Expanding over squarefree factors $d=ef$ gives the stated $H(e)/\varphi(f)$ sum.
The mass of $e>1$ in $H$ is $O(1/z)$ by summing $O(q^{-2})$. For $f>1$ use
$1/\log(ef)\le1/\log f$, and for $f=1$ use $1/\log z$ when $e>1$. This bounds
$B_0$ between $B_\varphi$ and $(1+O(1/z))B_\varphi+O(1/(z\log z))$. Deleting all
multiples of any omitted $q$ costs at most $(B_0+1/\log z)/(q-2)$ by separating
the divisor $q$ itself. Summing gives $B\asymp1$.

Consequently $|a|$ decreases under multiplication by further prime factors,
including from $1$ since $B\log z\to\infty$. The negative terms have absolute
$\rho$-mass one by the definition of $B$, proving cancellation and $1\le A\le2$.
Factoring out a specified prime as in the deletion estimate gives (6), bounded
by $(B+1/\log q)/(B(q-2))$.

For $0\le\gamma\le2\beta$, applying $q^\gamma-1\le e^2\gamma\log q$ to the
**local primes** bounds $\log(U_\gamma/U_0)$ by $O(\gamma\log y)$. Also
$U_0\ll L(y)$ since the local product ratio for retained primes is
$1+O(q^{-2})$. The same exponential bound on $d^\gamma$ would fail for
unrestricted $d$. Instead the weighted $|a|$ sum through $y$ is at most $1+e^2$,
and above $y$ it is at most $U_\gamma/(B\log y)\ll1/\log z$. Now
$d^\gamma-1\le\gamma d^\gamma\log d$ cancels one reciprocal logarithm in
$a(d)^2$ for $d>1$, giving $A_\gamma-A\ll\gamma$. This is the additive bound
required before taking growing powers.

### 2. Absolute pairings, truncation and uncovered shifts, (8)–(16)

On units modulo $q$, $\psi_{i,q}$ is $-1$ at $h_i$ and $\rho(q)=1/(q-2)$
elsewhere. Its mean is zero and second moment $\rho(q)$. For different labels
the product has two values $-\rho(q)$ and $q-3$ values $\rho(q)^2$ in its sum
over residues, giving mean $-\rho(q)^2$. Independence across primes follows by
the Chinese remainder theorem since $P$ is squarefree. A prime appearing in only
one tuple forces zero pairing.

In each common product $m\le D$ block, a tuple amounts to assigning each prime
of $m$ one of $j$ labels. Divide the Gram entries by $\rho(m)$. A matching label
contributes 1 and a mismatch contributes $-\rho(q)$. Thus the absolute row sum
is

$$
 \prod_{q\mid m}(1+(j-1)\rho(q))
 \le \exp(2k\log D/z).
$$

Here $\omega(m)\le\log D$ since each prime dividing $m$ exceeds $z>e$. The
diagonal is 1, so the off-diagonal row sum is $O(k\log D/z)=o(1)$. By symmetry
and $2|ab|\le a^2+b^2$ the same factor bounds the absolute off-diagonal
contribution relative to the weighted diagonal, proving both versions of (11).
This also covers a restricted set of rows and columns, and $j=0$ has just the
empty tuple.

For $R$ the unrestricted diagonal mass is $A^k$. The mass above the product
cutoff is at most

$$
 D^{-\beta}A_\beta^k\le A^k\exp(-u+Ck\beta).
$$

For a collision of one prime in two specified coordinates, (6) and $a^2\le |a|$
give $O(A^{k-2}/q^2)$ for $k\ge2$. Summing over primes above $z$ and pairs costs
$O(k^2A^k/z)$. Both losses are negligible since $k\beta/u=k/\log D=o(1)$ and
$k^2/z\le x^{-98}$. This proves (12).

Hold the other coordinates fixed with product $m\le D$. The divisor 1 is always
permitted in coordinate $i$, so the signed mass retained there equals precisely
the absolute mass discarded, in $[0,1]$. The tail $d>D/m$ costs $O((m/D)^\beta)$
by (5) and the overlap $(d,m)>1$ costs $O(\sum_{q\mid m}1/q)=O(\log D/z)$ by
(6). When $(n-h_i,P)=1$, every local factor for that coordinate equals its
$\rho$ weight. Summing over the allowed divisors therefore gives exactly the
reduced polynomial with coefficient multiplier $\varepsilon(m)$. Elsewhere its
square is nonnegative. This proves (14) even for signed $R$ and the coefficient
bound (16) after relabeling.

Squaring the two loss bounds with $(a+b)^2\le2(a^2+b^2)$, applying (11), and
enlarging the resulting nonnegative diagonal sums gives

$$
 \mathbb E R_i^2\ll
 D^{-2\beta}A_{2\beta}^{k-1}+(\log D/z)^2 A^{k-1}
 \ll A^k(e^{-u}+(\log D/z)^2).
$$

The first exponent is $-2u+O(k\beta)\le-u$ eventually. This margin would be
suspect if $k$ were merely bounded by a large constant times $\log X$. The given
little-oh hypothesis supplies it, including when $k=1$ and the reduced
polynomial is constant.

### 3. From primitive conductors to prime sums, (17)–(23)

A character of the product of the local unit groups is the product of its
restrictions. Its least supporting modulus is the product $r$ of primes at which
the restriction is nontrivial. Omitting any such factor would identify two units
on which the character differs. Thus each character comes from exactly one
primitive character modulo its conductor. The local character sums vanish for a
nonprincipal character by multiplying all residues by a unit with character
value different from 1. Orthogonality and completeness follow, for instance, by
the geometric sums on the cyclic unit groups modulo primes and taking products.
The coefficient uses $\overline\chi$ and inversion uses $\chi$. The constant
term is the complete second moment.

In a term of $F^2$, both tuples together see primes of product at most $D^2$
when counted once. A nontrivial local character at any unseen prime kills the
term. For $q\mid r$ write $v_i=\overline{\chi_q(h_i)}$ and $t=1/(q-2)$. On
subtracting the baseline constant at ordinary residues, the local expectations
for one occurrence, a doubled label and two distinct labels respectively are

$$
 \frac{(-1-t)v_i}{q-1}=-tv_i,\qquad
 \frac{(1-t^2)v_i}{q-1}=(q-3)t^2v_i,\qquad
 \frac{(-t-t^2)(v_i+v_\ell)}{q-1}=-t^2(v_i+v_\ell).
$$

Each is bounded by $2/q$ in absolute value eventually. The assignment count,
deletion and absolute pairing argument in Strongest attack below give

$$
 |b_F(r,\chi)|\le 2A^j\prod_{q\mid r}(6k^2/q)\le2A^j r^{-9/10},
$$

since $6k^2\le6x^2\le q^{1/10}$ for all retained primes eventually. For $j=0$
the coefficient vanishes at every nontrivial character.

Apply the mean value theorem stated under Premises at $3X$. The mixed term is
exactly the geometric mean of $(3X)^{5/6}Q$ and $(3X)^{1/2}Q^2$. Dropping the
weights at least one and enlarging the logarithmic exponent to 4 proves (22).
Prime powers with exponent at least two have at most $\sqrt{3X}$ possible bases
per exponent and $O(\log X)$ exponents. Removing them costs $O(\sqrt X\log^2 X)$
per character, hence $O(Q^2\sqrt X\log^2 X)$ in total by
$\sum_{r\le Q}\varphi(r)\le Q^2$ for $Q\ge1$. Taking the difference of the sums
at $3X$ and $2X$ costs at most twice the maximum. For $Q\le D^2=X^{1/50}$ the
powers of $X$ in the two remaining $Q$ terms are at most $64/75$ and $27/50$, so
(23) follows.

Every prime in the interval is above $y$ and is a unit modulo $P$. For
$T=2^\ell z<D^2$, bound the character sums in $(T,2T]$ by the absolute sum
through $\min(2T,D^2)$. All nonprincipal terms lie in these blocks. Their total
contribution is

$$
 \ll A^j Xx^4\sum_{\ell\ge0}(2^\ell z)^{-9/10}
 \ll A^j Xx^{-86}.
$$

The geometric decay precludes loss of a factor counting the blocks. This proves
(21) uniformly, even if some individual characters exhibit large prime bias.

## Strongest attack

I tried to invalidate (17) by forcing many different original tuple pairs to
give the same reduced pair after removing the conductor. Merely showing that
each local term is small would not control the number of such pairs. In
particular, a prime can be assigned to different coordinates on the two sides,
and several conductor primes can land in one coordinate, so the coefficients
need not factor over primes.

Fix the reduced ordered pair and attach to each $q\mid r$ its ordered pair of
labels with zero indicating absence. The case $(0,0)$ gives zero. Pairwise
coprimality within each tuple and squarefreeness make reconstruction unique by
multiplying the primes assigned to each coordinate. There are $j^2+2j$
possibilities per prime, including all mismatches. The coefficient bound (16)
followed by divisibility monotonicity bounds both coefficients by products of
$|a|$ on the reduced coordinates alone. Dropping the original size constraints
after taking absolute values costs at most $(j^2+2j)2/q\le6k^2/q$ per prime. For
reduced tuples avoiding $r$, the remaining absolute expectations equal the
absolute Gram entries from step 2. Summing over all such pairs with both
coefficient majorants gives at most

$$
 \exp(2k\log D/z)\sum_{\mathbf e\in\mathcal R_j}\prod_i a(e_i)^2\rho(e_i)
 \le2A^j.
$$

Enlarging to all tuples in the last diagonal sum is safe. This rules out an
extra multiplicity factor and avoids assuming cancellation between terms with
different assignments.

I also tried to destroy the final estimate by taking $k$ arbitrarily close to
logarithmic order, so that $k\beta$ itself can diverge. The required comparison
is against $u$, and $k\beta/u\le100K(X)/\log X\to0$ whenever the list exists. No
chosen rate of approach is needed.

## Completion and separate consequence checks

The prime number theorem gives $\theta(3X)-\theta(2X)=X+o(X)$, proving the
empty-list case. For positive $k$, (12) and (21) give the total nonnegative
weight $S_1=\sum_{2X<p\le3X}(\log p)R(p)^2\sim XA^k$. The sum $S_2$ of this
weight times the number of uncovered shifts is at most the sum of the prime sums
with weights $(\log p)R_i(p)^2$ by (14). Equations (13) and (21) with $j=k-1$
give

$$
 S_2/(XA^k)\ll k(e^{-u}+(\log D/z)^2+x^{-86})=o(1)
$$

because $k\le x$, $u/\log x\to\infty$, $(\log D/z)^2=O(x^{-198})$ and $A\ge1$.
Thus $S_2<S_1$. If every prime of positive weight missed even one shift, its
integer count would be at least one and summation would reverse this strict
inequality. At a prime with count zero each difference has a prime divisor
$q\mid P$ with $q\le y<X<p-h_i$. In particular the difference cannot equal that
divisor or 1. This proves Theorem 1 for every allowed list.

To test whether the specialization really uses a **fixed** function, take
$K(X)=\max\{i\ge1:i!\le X\}$ for $X\ge1$. With $m=K(X)$ we have
$\log X\ge\log(m!)\ge\lfloor m/2\rfloor\log(m/2)$ for $m\ge2$, so
$K(X)=o(\log X)$ on the whole range. At $X=m!$, the shifts from $1!$ through
$m!$ are distinct and include both endpoints. For $m\ge3$,

$$
 m!<2m!<p\le3m!<(m+1)! .
$$

The positive-index factorials below this $p$ are exactly those listed. If the
index 0 is allowed, $0!=1!$ duplicates a covered value. All the differences
exceed $m!$. The lower bounds $2m!$ tend to infinity, excluding any finite set
of witness primes. This proves Corollary 1 and answers the exact problem
affirmatively. The argument does not count a positive proportion.

## Premises

- **Local dependencies.** I found no native L-claim used by the statement, proof
  or consequence sentences. There are no standing rows, pending readings or
  batch ordering conditions to apply. The proof order is Lemma 1, the unit-group
  estimates and Lemma 2, Lemmas 3–4 using the earlier coefficient and pairing
  bounds, Theorem 1, then Corollary 1 and infinitude.
- **Primary proof.** Reading depth **proof verified** for the argument in
  sections 1–5, pp. 1–7 of the 5 September 2026 manuscript identified above, on
  the external inputs specified here. I checked the mathematical deductions
  including the construction attributed to [3]. That attribution supplies no
  unproved theorem. References [1]–[2] identify the question, which I compared
  with the frozen Statement. I did not investigate historical priority, public
  acceptance or the texts of [1]–[3].
- **Primitive-character mean value inequality.** Reading depth **claims
  checked** for Akbary and Hambrook, arXiv:1309.2730v2, pp. 1–2, Theorem 1.2,
  equation (1.1) and the definitions immediately around it. For $s\ge4$ and any
  real $Q>0$ their statement gives

$$
 \sum_{r\le Q}\frac r{\varphi(r)}
 \sum_{\chi\bmod r}^{*}\max_{v\le s}
 \left|\sum_{n\le v}\Lambda(n)\chi(n)\right|
 <c_0(4s+2s^{1/2}Q^2+6s^{2/3}Q^{3/2}+5s^{5/6}Q)(\log s)^{7/2}.
$$

Here $c_0$ is their absolute constant, the star ranges over all primitive
characters, and $\Lambda(p^a)=\log p$ for prime powers with $a\ge1$, vanishing
otherwise. Only finiteness of the constant matters. I relied on the stated
literature theorem for $s=3X$, $1\le Q\le X^{1/50}$ as detailed in step 3. I did
not review its proof or certify its numerical constants. No cancellation
estimate for individual prime character sums, progression error theorem or
exceptional-zero hypothesis enters.

- **Standard inputs.** Reading depth **claims checked** against the frozen
  *External premises* and their uses on pp. 2–3 and 7. I rely on the ordinary
  prime number theorem $\theta(t)=\sum_{p\le t}\log p\sim t$ and Mertens
  estimates $\prod_{p\le t}(1-1/p)^{-1}\sim e^{\gamma_{\rm E}}\log t$ and
  $\sum_{p\le t}(\log p)/p=\log t+O(1)$ as $t\to\infty$ over real endpoints,
  with $\gamma_{\rm E}$ Euler's constant. These are standard theorem inputs
  supplied in the assignment. I did not inspect independent proofs of them. Step
  1 gives their precise uniform uses and the completion uses the prime number
  theorem only at fixed multiples of $X$. The elementary factorial estimate
  above supplies the sole consequence of Stirling's formula used on p. 1. Other
  background is elementary finite sums and inequalities, unique prime
  factorization, the Chinese remainder theorem and character orthogonality on
  finite abelian groups. No unproved hypothesis about primes is assumed.

## Verdict and grading

**Theorem 1 — refutation-failed.** The proof survives for the full sparse-shift
statement, including its uniform threshold.

**Corollary 1 and the affirmative answer to Problem 1059 — refutation-failed.**
The specialization covers every required factorial and yields unboundedly many
primes.

These are mathematical verdicts on the frozen written argument, with the
external proof-reading limits above. I make no formal verification claim. A
distinct grader must assess the report and independence.
