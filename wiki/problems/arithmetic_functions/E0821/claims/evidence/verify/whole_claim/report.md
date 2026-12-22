---
name: problems/arithmetic_functions/E0821/claims/evidence/verify/whole_claim/report
title: "Problem 821 · Review of the written proof"
desc: |
  The review of 22 December 2026 returned refutation-failed on OpenAI's
  smooth shifted prime count and the full answer to Problem 821.
created: 2026-12-22T04:01:09Z
updated: 2026-12-22T04:01:09Z
---

# Problem 821 · Review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer, GPT-6. I tried to refute the
full assertion by attacking the outside authors' proof, including its
arithmetic input. I did not construct the proof, advise its authors, or
previously use it in this review context. This was a fresh, isolated reading.
The independent mathematical checks are in this report. There is no numerical
computation or formal proof to replay.

**Subject.** Frozen 2026-12-22 03:45:09 UTC, examined 2026-12-22 UTC. The
problem is the Statement in
`wiki/problems/arithmetic_functions/E0821/_index.md`, lines 24–29. The claim
is in `wiki/problems/arithmetic_functions/E0821/claims/2026_10_06_openai.md`,
lines 28–48 through the supplied consequences. The source directory is
`library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/`.
In that directory I reviewed the mathematical text identified by
`theorem_1_1.md` lines 17–20 and `theorem_1_2.md` lines 19–26 against OpenAI,
*Weighted dilation graphs, smooth shifted primes and totient fibers*, 24
September 2026,
`openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers.pdf`.
Printed page and equation numbers below refer to that edition. Its same-stem
`.md` is an auxiliary transcription.

**Reading boundary.** I used only the supplied frozen extraction. I read the
problem, claim and result excerpts, the verification instructions, the
outside-estimates inventory, the PDF through pp. 1–68 including the proof in
§§2–8, selected transcription passages to disambiguate formulas, and the six
supplied source-page images for the estimates specified below. I took the PDF
as controlling. I did not change those inputs or consult the live repository,
other reviews, standing text, private explanations, the companion paper, or
any network source. I received no excluded material or mathematical guidance.
I have no independent evidence about other editions. The scope is the authors'
proof of Theorems 1.1 and 1.2, including the consequences in the supplied
claim. I do not evaluate their historical priority claims or the companion
paper.

## Restatement

For positive integral arguments let $g(n)$ count **all** positive integers $m$
whose Euler totient is $n$. For each real $\varepsilon>0$, the set of positive
$n$ with $g(n)>n^{1-\varepsilon}$ is infinite. Each fiber is finite and for
each $\eta>0$ there is a constant depending on $\eta$ giving
$g(n)\ll_\eta n^{1+\eta}$ for all $n$. Thus the supremum of the exponents
attained in strict inequalities infinitely often is 1. This says nothing about
attainment at 1.

The arithmetic assertion is that for each **fixed** $0<\delta<1/4$ and each
$\nu>0$, all sufficiently large real $x$ have at least $x^{1-\nu}$ primes in
$(2x,5x]$ with $P^+(p-1)\le x^\delta$. The threshold may depend on both
constants. The same bound extends to any fixed $\delta>0$ by decreasing the
exponent, and for each $\varepsilon>0$ infinitely many primes satisfy
$P^+(p-1)\le p^\varepsilon$. The exponent is fixed before the prime varies. I
use $P^+(1)=1$, $P^-(1)=\infty$, roughness with strict lower cutoff,
$L=\log x$, $T=\log L$, $W=\exp(\sqrt L)$, real frequencies,
$e(t)=\exp(2\pi it)$, and the falling factorial convention on p. 4. The proof
uses positive mark length $\ell$, ultimately 1. Fixed constants and asymptotic
thresholds have the order in Convention 2.1.

## Premises and their scope

No native L-claim, ledger row, conditional conjecture, numerical table,
batch-internal premise or pending local promotion enters. This is one written
argument. The order of implication is the elementary estimates, the
independent constructions in §§3 and 4, §5 combining them, §6 using §5, then
§7 with its separate mass, congruence, proxy and sieve estimates, and finally
§8. In particular the prediction for prime predecessors cited on p. 2 is never
assumed.

The original versions of [15] (Montgomery–Vaughan, undated draft accessed by
the authors 13 September 2026), [21] (Tao, Notes 1, 23 November 2014) and [22]
(Tao, Notes 2, 9 December 2014) were **unread**, as they were outside the
packet. The [21] summary excerpts were secondary. I cannot certify the
original reference numbers in those works. I checked the following separate
source statements directly on the supplied pages. **Claims checked** in each
case means the statement and the specialization below, without review of the
cited work's own proof. These suffice for the outside estimates actually
consumed.

* **Prime counts.** Benli, Cesana, Dartyge, Dombrowsky and Thompson,
  arXiv:2307.12859v1, p. 6, Lemma 3.1,
  `library/arithmetic_functions/benli_2023_sums_proper_divisors_missing_digits/benli_2023_sums_proper_divisors_missing_digits.pdf`.
  For fixed $A>0$, $y\ge3$, $q\le(\log y)^A$ and $(a,q)=1$, the sum of
  $\log p$ for $p\le y$ in that class is
  $y/\varphi(q)+O(y\exp(-c(A)\sqrt{\log y}))$, $c(A)>0$. To get p. 6, Theorem
  2.2, split off $t<\sqrt y$ trivially when partially summing with $1/\log t$.
  In the remaining integral the permitted modulus at $y$ fits a slightly
  larger fixed log power at $t$. This gives $\mathrm{Li}(y)/\varphi(q)$ with
  arbitrary negative log power error relative to $y$. The modulus 1 gives the
  prime number theorem used in §§7.1–7.5. Summation against a nonprincipal
  character costs at most $L^B$ classes. For $t\ge\exp(L^c)$ the modulus fits
  a power of $\log t$. A second partial summation with $t^{-1+iu}$,
  $|u|\le L^B$, costs at most $O_K(L^{2B}(\log t_{\min})^{1-K})$ including the
  ends, with $K$ arbitrary. This supplies Corollary 2.4, (4.9), the small
  conductors in Proposition 7.2 and the prime sums in Lemma 7.3 even on tiny
  intervals. No relative estimate in a tiny interval is used there.
* **Mertens.** Lichtman, arXiv:2202.02384v4, p. 6 just before and at (2.1),
  `library/divisors/lichtman_2022_proof_erdos_primitive_set_conjecture/_index.md`,
  gives $e^{\gamma_E}\log y\prod_{p<y}(1-1/p)\to1$. Including the endpoint
  changes this by $1+o(1)$. Taking logarithms and summing the absolutely
  convergent quadratic errors gives $\sum_{p\le y}1/p=\log\log y+c+o(1)$,
  sufficient for (2.2), the bounded sums on $w<p\le w^2$ in (2.4), and
  reciprocal masses. This independently covers the two relevant estimates
  summarized in
  `library/number_theory/tao_2014_254a_notes_1_elementary_multiplicative_number_theory/_index.md`
  lines 67–74 and 92–95. Where a fixed-width log interval at a large prime is
  required, §7 uses the stronger prime count above.
* **Large sieve.** Li, arXiv:2606.24872v2, pp. 5–6, Theorem 2.6,
  `library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/_index.md`.
  For $N,Q\ge1$ and complex $a_n$,
  $\sum_{q\le Q}(q/\varphi(q))\sum_{\chi\bmod q}^*|\sum_{n\le N}a_n\chi(n)|^2\ll (N+Q^2)\sum_{n\le N}|a_n|^2$,
  with primitive characters extended by zero and an absolute constant. This is
  the positive-index version. The sole use of Theorem 2.3 on p. 56 takes
  $N=O(P)$ or $O(U)$ by padding the two positive dyads with zeros, and
  $Q=O(R)$. No assertion about arbitrary remote short intervals follows from
  padding, and none is needed.
* **First derivative.** Granville–Ramaré, *Explicit bounds on exponential sums
  and the scarcity of squarefree binomial coefficients*, author preprint, p.
  30, Lemma 8.4,
  `library/factorials_binomials/granville_1996_explicit_bounds_exponential_sums_scarcity_squarefree/_index.md`.
  For differentiable real $f$ with monotone $m\le f'\le1/2$, $m>0$, the sum of
  $e(\pm f(n))$ on $(A,B]$ is bounded in modulus by $2/(\pi m)$. Both uses on
  pp. 43–44 are in this range after a sign choice. To obtain the broader p. 7
  version, subtract the integral linear phase $jt$, split where the derivative
  crosses $1/2$, and use $t-(f(t)-jt)$ in the upper part. Endpoint terms cost
  $O(1)$.
* **Second derivative.** Bergelson–Richter, arXiv:1611.08044v2, p. 9, Theorem
  10,
  `library/integer_sequences/bergelson_2017_density_coprime_tuples_form_where_are/_index.md`.
  For real $C^2$ phase with $\lambda<|f''|\le\eta\lambda$, $\eta\ge1$, the
  bound is $O(|I|\eta\sqrt\lambda+\lambda^{-1/2})$. Use half the lower bound
  and double the ratio constant to allow equality. On intervals containing
  $H\ge1$ integers the length is at most $H+1$. Trivial estimates suffice for
  $H\le1$ or curvature at least one. This yields the required form of Lemma
  2.7(ii).

The other tools are elementary identities and standard analysis (character
orthogonality, partial summation, Fourier inversion and Plancherel,
Cauchy–Schwarz, Hölder, the positive-operator spectral inequality). Primitive
induction used here follows by factoring a character on prime-power unit
groups and taking the least power through which each component factors.
Equality on a common multiple forces equality at those least powers. The
product projections attributed to [5] are proved by multiplying commuting
projections below. I checked the actual arguments for [8]'s sieve form, [4]'s
integral identity and [19]'s transfer inside the paper. Those citations and
comparisons to previous methods do not supply additional unexamined results.

## Checks of the argument

### Auxiliary bounds, pp. 6–10

For fixed $k$, the local factor for the harmonic $\tau^k$ sum is
$1+2^k/p+O_k(p^{-2})$. Its product is a fixed log power. Multiplication by the
upper endpoint gives the counting version. With $b$ fixed convolution factors,
choosing the first $b-1$ divisors gives at most $\tau^{b-1}$ possibilities, so
the coefficient-square estimate in Lemma 2.5 still holds after arbitrary
restrictions or phases. This cannot be used with $b$ growing unchecked. In §5
the many marks have already been bounded pointwise and the growing prime
moment has a separate factorial estimate.

For Lemma 2.6 the off-diagonal integral costs at most $2Y/|n-m|$, giving
$O(Y\log(2Y))$ per coefficient square. The separated-point bound follows by
integrating the function and its derivative on unit neighborhoods, at cost
$O(\log^2(2Y))$. There is no dependence on the number of factors represented
by a coefficient. For Lemma 2.8, integration by parts in a largest frequency
component gives tail $O_j(L^{C(j+1)-C'(j-b)})$ in dimension $b$. Thus a single
$C'>C$ works for arbitrary later accuracy. The growing-dimension split of §6
is treated separately.

For Lemma 2.9 a block with $t>0$ hits has upper polynomial $\binom{t-1}{h_j}$,
bounded by $\binom{t}{h_j+1}$, while at $t=0$ the overcount vanishes. The
product difference telescopes against nonnegative upper factors. A correction
has exactly one block exceeding its usual degree, so all supports are disjoint
and coefficient moduli are at most one. The log level is at most
$h\sum_{j\ge0}(j+1)2^{-j}+1=4h+1$. The independent lower avoidance per block
is at least $\exp(-C/\eta_0)$ and the expected correction is at most
$C^{h_j+1}/(h_j+1)!$. The sum of their ratios is $O(e^{-h})$ for large even
$h$ and bounded for $h=2$. Multiplying the upper expectations and bounding the
one-block correction proves (2.5). The actual dependence of divisibility
events is retained through the remainder sum. For ordinary multiples on any
interval each remainder is $O(1)$, and applying the bound to the positive
overcount gives (2.7). The product of $1+1/p$ bounds (2.8).

### Weak step 1 · Return walks and repeated labels, pp. 10–26

I tried to make the transference lose an entire reciprocal factor or a
factorial on a recurrent visit. I also checked whether an error per walk could
survive after summation over the signed family.

1. **Root average.** For $y=M+z$ labels at the target the new slot count is
   $(z+t_g)_{t_g}$. Multiplying by $q^{z/2}V_g^{-t_g}$ bounds each group
   uniformly in $J$ because $t_g\le\ell+m$. Reversing the two lists preserves
   $V_g^{-M-t_g}$ and all free laws. This proves both absolute bounds,
   including on residue coordinates. The expected initial mass is at most one
   by (3.10). Fixing every active congruence requires a modulus with log
   $O_J(NTL^d)=o(L)$ as $.52+d<1$. Inconsistent constraints give zero.
   Active-prime damping, however small, is deterministic on that class and can
   be removed first. For the remaining primes the hit losses lie in $[0,1]$,
   have total expectation $O(NT)$ and maximum $o(1)$. The independent product
   is at least $e^{-O(NT)}$. At Bonferroni order $h\asymp_A NT$ the gap is at
   most $(O(NT)/h)^h$ with an arbitrarily large exponential saving by
   increasing the constant. The residue terms number
   $\exp(O(h(L^d+\log N+\log s)))=e^{o(L)}$, each with normalized CRT error
   $O(1/X)$. Dividing by the active density and independent product still
   leaves $e^{-\gamma L+o(L)}$. Thus the relative error in Lemma 3.6 can pay
   the entire $L^{O(N)}$ absolute walk bound. The return is equality of
   offsets only, imposed by (3.11).
2. **One prime.** For an active prime, all required offsets must agree. Before
   the first and after the last active visit the two telescoping expansions
   select at most one extra hit on each side with factor $-\eta_i$. For a
   never-active prime the constant and singleton terms give $b_p$ and each
   higher term has unique first and last chosen hits. Summing over interior
   choices gives (3.14) even for identical offsets. Once $b_p$ is extracted,
   an active birth costs $(V_gpb_p)^{-1}$ and a ghost birth costs
   $(pb_p)^{-1}$ apart from its sign and damping. A prime active at both ends
   of an edge must be shared since $p>|k|$ and free labels are banned there.
   An unshared departure or arrival has $p\nmid D$. Thus a prime active in $r$
   runs needs $V_g^{-r}/(pb_p)$ exactly, also for $r=0$ in a two-ghost
   interval. Storing at residue zero, translating and retrieving at zero does
   this because the residue measure is counting measure. Every later promotion
   costs $1/V_g$. A pending intermediate hit contributes
   $\rho(q_i/\rho^2)\rho=q_i$ and each ghost endpoint contributes $-\eta_i$.
   Empty boundary memories handle $q_0=q_N=\sqrt q$. No new birth may reuse
   the prime. Under that restriction every lifespan has a unique history up to
   the ordered ghost batches counted with $1/b!$. This proves the identity
   (3.17) with its actual boundaries.
3. **Adjoints and truncation.** Selecting $t$ zeros to delete among $k+t$
   particles gives $1/(k!t!)$ after the state measure, then an independent
   factor $1/b!$ for births. On reversal the birth and termination constants
   interchange. With $w=v^{j_{\rm tot}}$ and $\rho^2>\sqrt q$, (3.21) makes
   the weighted zero factor at most one in both directions even for doubled
   births. The exponential cost per group in (3.20) is fixed independently of
   $J,m,C_1$. For $a$ ordered promotions and $b$ stores, the initial and
   reversed selection weights are $(j)_a/j!=(j-a+b)_b/(j-a+b)!=1/(j-a)!$. Each
   specified displacement picks one residue. The reverse coefficient differs
   from the reversed promotion convention only by $V_g^{b-a}$, bounded per
   group. This holds with repeated numerical labels because it counts indices.
   The remaining translated zeros cost $(Z')_a\rho^{Z'-a}$, bounded since
   $a\le\ell+m$. The weighted row and column inequalities therefore yield the
   absolute operator bounds by Schur. Exceeding $B=\lceil L^2\rceil$ particles
   needs at least $B-O((\ell+m)sN)$ ghost births. Doubling those birth
   coefficients bounds the discarded absolute mass by $2^{-B+O(sN)}L^{O(N)}$,
   negligible. The empty boundary's big-coordinate mass is $1+O_J(sN/P_*)$.
4. **Transfer and signed norm.** Conditional on big labels and free choices,
   each eligible pending particle fixes at most one omitted small product $U$
   via $rU=-\sigma kD_{\mathcal B}F\bmod p$. For $r=0$ the right side is a
   unit so there is none. The products are distinct by unique factorization
   and less than $p$ since $\ell|\mathcal S|L^b<L^c$. The row improvement is
   $B/\binom{J+\ell}{\ell}^{|\mathcal S|}$ for promotions. Reversing a store
   uses the same argument on the other side. Schur takes a square root, as in
   (3.30). On clean edges one can put both zero dampings and permutations into
   the tests. For each fixed shared small tuple, (3.34) squares to the
   required joint normalization. Cauchy on the omitted slots loses at most
   $\sup_{z\ge M}q^{z-M}(z-M+\ell)_\ell/V_g^\ell$ per group, independent of
   $J$. Fourier transformation on all remaining small and pending residues at
   fixed memory primes contributes a frequency times $D_{\mathcal B}$
   independent of the variable big labels. This really gives the symmetric
   ideal form or its adjoint. The replacement density differs by $O_J(sN/P_*)$
   and free-label collisions cost $O_{J,m}(s/P_*)$ in both directions before
   the $L^{C_1}$ cost. Both are negligible. Hence $G>E+C_v+3$ and
   $E_{\rm id}>G+C_s+2$ can be chosen before complexity. Only then is $J$
   enlarged to make dirty and clean norms sum to at most $L^{-G}$.
5. **Restoring distinctness.** In the truncated process a performed address is
   local to an initial slot, fresh edge slot or ordered ghost batch. The
   signed permutation sum on equal-value classes gives exactly the indicator
   in (3.41). A rank $r$ term touches at most $2r$ addresses and has total
   absolute coefficient over such choices at most $A_*^{2r}=L^{O(r)}$ by the
   cycle polynomial. Chronological conditioning on each block's first value
   leaves genuinely fresh integrations at the other addresses. Edge steps are
   already fixed before fresh fills. A forced fresh atom therefore costs
   $O(P_*^{-1})$ each, preserving the ghost factorial. Even a dead pivot can
   be retained as a conditioning value for the subsequent uniform absolute row
   bound. Thus for $r\ge r_0=\lceil C''NT/L^c\rceil$ the sum is at most
   $L^{C_h(N+1)}\sum_{r\ge r_0}(L^{O(1)}/P_*)^r=o(L^{-EN})$ for large fixed
   $C''$. For smaller ranks, Fourier equality phases occur only at the births,
   with a local indicator that the address was used. Within a ghost batch one
   can symmetrize the multiplier since the rest is symmetric. No phase tracks
   a particle later. At most $2r$ edges lose their signed bound. Including all
   ghost operations and the cycle count gives $L^{(-G+C_v)N+O(1)+O(r)}$ per
   rank, and $r_0/N=o(1)$. The sum, truncation tail and CRT error fit (3.7),
   since the baseline is at most one.
6. **Pairing.** The positive matrix on a displacement-length block with
   entries $\langle u_n,(AA^*)^R u_m\rangle$ has norm at most its trace even
   for unequal fiber masses. Mark independence of the input is precisely what
   allows scalar coefficients $f_n$ in that matrix. The loss from block length
   and the input supremum after taking the $2R$-th root is
   $\exp(O_J((TL^d+\sqrt L)/L^{.52}))=O(1)$. Spectral Hölder and then Hölder
   over blocks with bounded target overlap give (3.48). This establishes a
   pairing estimate for the specified inputs. It does not require a small full
   physical operator norm.

### Ideal norm, pp. 27–34

The dangerous case is a test concentrated on one tiny log cell or depending on
the entire ordered tuple. I checked the two estimates separately. For a
selected product $n$, each group with $k_g\le m$ factors contributes at most
$k_g! V_g^{-k_g}$ beyond $1/n$. Hence the probability is bounded by
$L^\kappa/n$ as in (4.3). Conditional Cauchy–Schwarz gives the square-sum
bound $O(L^\kappa/U)\|f\|_2^2$ on a size-$U$ dyad even with repeated primes.
In Lemma 4.2, expanding the square over the entire first interval produces the
geometric kernel $\min(U,\|\alpha h\|^{-1})$. In a block of diameter $r/2$
distinct phases are separated by at least $1/(2r)$, so the cost is
$O(U+r\log(2r))$ per block. The trivial bound suffices for $r=1$. These
arguments give (4.6), with no dependence on the location of the intervals.

For (4.7)–(4.11) fix all but one big prime in the product. An interval group
intersected with the cell leaves a prime interval. Different primitive
characters have nonprincipal quotient on the common modulus at most $Q^2$.
Thus the absolute estimate in Corollary 2.4 gives arbitrary log saving before
dividing by cell mass. All selected labels are units. On a retained cell the
frame has diagonal 1 and off-diagonal $O(\xi^{-1}L^{-D_*})$ in its Gram matrix
of size at most $Q^2$, giving norm at most 2. Passing to the unconditional
space weights both sides by the same cell mass. There is no summation loss in
the norm across the orthogonal cells.

For scales $U,V$ Dirichlet approximation gives $r\le UV/S$,
$|\beta|UV\le2S/r$. When $r>Q$ the two kernel operations cost at most 2 each,
preserving support on fixed enlargements of the dyads. Both raw and comparison
forms save by (4.6), since $U,V$ exceed any log power and
$\log(2r)\le L^{d+1}$. When $r\le Q$, the comparison vanishes on discarded
cells. The raw cost there is at most $\sqrt{(N_A+N_B)\xi}\|f\|_2\|g\|_2$ by
independence, even for concentrated tests. For retained cells the multiplier
in log size has derivative $O(S+L^{C_4})$. Integrating its change costs
$O(Q^4h(S+L^{C_4}))$ by (4.8). On units modulo $r$ the rational phase has
character coefficient sum at most $\sqrt Q$. The inducing primitive character
reproduces each character exactly in its diagonal term because (4.7)
conjugates the **drawn** character. The other terms cost
$O(Q^2\xi^{-1}L^{-D_*})$ per character. The total error in (4.19) follows. The
exponents in (4.20) beat respectively the dyad count, large-denominator bound,
derivative loss, discarded mass after its square root, and character losses.
In particular increased precision in the last estimate does not require a
finer cell.

For the cancellation in (4.21)–(4.26), the product expansion of
$\prod_i(E_i+(1-E_i))$ consists of mutually orthogonal projections because the
coordinate averages commute and are orthogonal projections. After averaging
away the last $\ell$ labels, symmetry of the original list implies that at
degree $j$ the fraction requiring all $m$ probes and none of those $\ell$
labels is

$$
\frac{(j)_m(M-j)_\ell}{(M)_{m+\ell}}\le 2\ell^\ell m^{-\ell}.
$$

The denominator bound follows from $\sum_{i<m+\ell}i/M\le1/2$. The maximum in
the numerator occurs at fraction $m/(m+\ell)$ in the upper bound obtained by
replacing falling factorials with ordinary powers. Conditioning on the tuple
of degrees gives the product of fractions across groups by independent
permutation invariance, without a product-vector assumption. Each block has at
least $c_0T/3$ groups. For unit tests one can therefore choose $m$ to make
both full-probe norms smaller than $L^{-E_{\rm id}-3}$.

A freed first-block slot absent from the multiplier on the input side kills an
indicated input probe. The opposite holds for the second block and target. For
each surviving pair the remaining conditional tests are on independent tuples,
so (4.12) applies at the rescaled frequency and Cauchy over the shared labels
gives (4.25). If both sets of missing probes are nonempty the two alternating
subset sums multiply to 1 and the overall minus sign cancels the raw term. The
exceptional raw terms are summed before taking norms, so only the two
full-probe norms are lost. Approximation errors have at most $3^P$ terms for
$P\le mC_0T$. Taking $A_0>E_{\rm id}+mC_0\log3+10$ pays that cost. There are
at most $2^P$ comparisons, each bounded by $Q^4\xi^{-2}$. These determine
$C_1$ before $J$, closing the interface to §3.

### Weak step 2 · From the signed pairing to uniform shift cancellation, pp. 35–45

**Recovering the raw sum.** In (5.6), for fixed list product $P$,
$n_*\mid n/P$. Summing $\tau(n_*)^4$ over these multiples costs
$O((X/P)L^{O(1)})$. The normalized reciprocal list sum is at most 1. Hence the
norm exponent for both tests is independent of $J$ and $m_{\rm probe}$. Only
$O(\sqrt L)$ factors with multiplicity can be above $W$, giving the required
pointwise $\exp(O(\sqrt L))$ bound. The conjugate input supplies
$n^{ia_1}\overline{F_0(n)}$. Separating the cutoff uses $\zeta=-a_1-a_2-v$ and
a fixed log-power frequency limit independent of the family. One can pay the
$O(L)$ dyads and integral cost in the target of Corollary 3.11. The absolute
bound of Lemma 3.4 pays for the remaining tails after the family has been
chosen.

For fixed free product $D_C$ substitute $n=D_Rw$. The joint group
normalization is $V_g^{-s_{R,g}-2t_g}$ and $1/D_R$ supplies reciprocal shared
laws. With no overlap the two half dampings at each endpoint combine to the
full marked weight and $w'=w+kD_C$. Shared draws hitting an endpoint divisor,
earlier shared draw, or free label have total probability
$L^{O_J(1)}e^{-L^a}$. A real shared overlap loses at most
$q^{-2Ms}=L^{O_J(1)}$. The unrestricted sums of unshared marks are bounded by
(5.2), and the absolute endpoint product has polylogarithmic harmonic mean by
divisor moments. A banned free label $p'$ hitting an unshared mark divides
both $w,w'$ since $p'\mid D_C$. Dividing both by $p'$ preserves the cores and
gives average $O(L^{O(1)}/p')$ by two fourth divisor moments on scales
$ZD_C/p'=x^{1+o(1)}$. This justifies removing the exclusions even for
coefficients concentrated at special multiples. No shared labels enter the
comparison kernel. The raw member of (5.7) has $D_C=1$ and all $t_g=\ell$.

**Fourier arcs.** Each comparison separates by the two cells and characters
with a fixed power of $L$ in total cost. After the smooth separation, the
sequences in (5.9) do not depend on the two free products. Their squared norms
are $O(YL^{C_8})$. Both products contain a big prime. The coefficient bound
(4.4) and denominator cutoff $\lfloor H'/L^{C'}\rfloor$ for $k\theta$ give
arbitrary log saving from (4.6) if the approximating denominator exceeds
$L^{C'}$. Otherwise $\theta$ is within $O(L^{C'}/H')$ of a rational of
denominator at most $|k|L^{C'}$, including negative $k$. Choosing the arc
exponent larger accommodates both. Parseval bounds the first part. On each
remaining arc Cauchy requires just (5.11) from the first endpoint, with saving
chosen after counting the arcs.

**Local energy.** Removing one fixed small slot lowers both the group count
and the required length by one unless the prime occurs with multiplicity. The
error on square multiples has squared norm at most
$YL^{O(1)}\sum_{p_s\ge e^{L^a}}p_s^{-2}$ by $w_*\mid w/p_s^2$, negligible. In
(5.13) the residual coefficient is a function of $r$ alone because $m,p$ are
group-free. I tested arc denominators sharing factors with $r$. Splitting by
$d_0=(r,r_0)$ leaves $r/d_0$ a unit modulo $r_0/d_0$, and $m,p_s,p$ are
already units. The exact expansion therefore keeps even principal and
imprimitive characters. The modulus and twist attached to $\alpha$ remain
fixed log powers.

Here $H=H'/L^{C_{\rm arc}}$, $h=H/Y$. Convolving with the local kernel and
applying Plancherel gives the $H^{-2}$ in (5.14). On $v\asymp Y$ the linear
and log kernel arguments differ by $O(H/Y)$. Cauchy on $O(H)$ terms and
integration over a length $O(H)$ per term give the error in (5.15). For the
log kernel the substitution $v=Ye^u$ gives a factor $he^{-u}$ and Fourier
transform at $he^{-u}t/(2\pi)$. With compact $u$ support, two $u$ derivatives
cost only Schwartz factors. Fourier expansion in $u$, Minkowski and Plancherel
thus give $H^{-2}Yh^2=Y^{-1}$ times the weighted Mellin square, exactly
(5.16). At $|t|>L/h$, Lemma 2.6 gives a dyadic normalized cost
$O((1+|t|/Y)L^{C_9})$ before arbitrary decay. On the retained range the
separated cutoff's tails are harmless also after frequency shifts, since Lemma
2.6 is uniform in the interval location. Each box has $PM_0P'R_0\asymp Y$, and
any collapsed subproduct has squared coefficient mass $O(L^{C_{10}}/U)$ at
scale $U$ by the fixed divisor estimate.

I checked all three regimes of (5.17).

* Outside $\mathcal E$, $Y/P$ exceeds the time range by $H/(2LP)\to\infty$
  because $b<c$. Lemma 2.6 on $P_l\mathcal R$ then costs only a log power
  against $L^{-2A_s}$.
* With $j_0=\lfloor\log Y/\log(2P)\rfloor$, the coefficient square sum of
  $P_s^{j_0}$ is at most $j_0!(C/P)^{j_0}$ by unique factorization and Cauchy
  on ordered representations. Applying (2.3) in three separated classes gives
  at most $YL^{O(1)}j_0!(CL^{2A_s}/P)^{j_0}$ occupied unit intervals. The log
  of this bound is $O(L^b+L^{1-a}\log L)=o(L)$. For the residual,
  $U\asymp Y/(PP')\ge Y^{1-\eta-o(1)}>Y^{.6}$. On a full containing interval
  the Gram kernel for difference $z$ is bounded by $O(U/(1+|z|)+\sqrt Y)$ for
  $|z|\ll Y$. Indeed, for $1\le |z|\le cU$ the first derivative has size
  $|z|/U$ below $1/2$ after a sign choice. Above that the second derivative
  has size $|z|/U^2$ and costs $O(\sqrt{|z|}+U/\sqrt{|z|})$. The trivial
  estimate handles smaller $z$. At the maximum point of each occupied
  interval, splitting into three classes again gives row sum
  $O(U\log Y+Y^{1/2+o(1)})$. Schur with the coefficient-square bound proves
  Lemma 5.3 even for the suprema.
* On the large-time exceptional set, Lemma 5.4 is indispensable. The
  nonnegative sieve overcount costs $O(e^{-h_s}+D/P')$ even on a very short
  subinterval. Here $h_s=2\lceil T^2\rceil$ and $D=W^{4h_s+2}=x^{o(1)}$. After
  $n=d(q'y+a)$ the scale $N=P'/(dq')$ is at least $x^{\tau/2}$. With
  $u=t+\sigma$ the first derivative works up to $cN$. Beyond that the
  overlapping ranges $N^{k-2+.1}\le |u|\le N^{k-.1}$ with
  $k\le K=\lceil4/\tau\rceil+3$ reach $x^2$. Differencing $k-2$ times with
  shifts at most $N^{.1/(2k)}$ leaves curvature comparable, for the given
  shifts, to $|u|N^{-k}\prod h_i$, between constant multiples of $N^{-2+.1}$
  and $N^{-.05}$. Its sign is fixed by the integral formula for differences.
  The second derivative bound is $O(N^{1-.025})$ on every surviving
  intersection. Normalizing by $N$ and averaging translates gives
  $B_j^2\ll H_0^{-1}+B_{j+1}$, including for intervals shorter than $H_0$ by
  zero extension. This permits $\delta=.1/(K2^{K-1})$ in (5.22). Partial
  summation costs $O(1/P')$, so summing the $q'$ classes costs
  $(|u|^{-1}+x^{-\tau\delta/2})/d$. The total harmonic coefficient cost is
  $O(\sqrt L)$ by (5.21). Hence large enough $B_0$ supplies the saving needed
  after Lemma 5.3. The actual time ceiling is $o(Y)$, well inside the allowed
  range.
* At $|t|\le L^{B_0}$ the $m$ dyad is within $[1,x^2]$. Choose $B$ last to
  cover the combined characters, $t+\sigma_0$, and the cost of interval length
  $2L^{B_0}$. This gives $L^{-2B+B_0+O(1)}$ and proves (5.17). All comparison
  contributions are now small individually. Subtracting them from the small
  signed pairing proves (5.5).

### Type II reduction, pp. 45–53

The marked harmonic tilt $\theta=L^{-d}$ has
$a_p=(p^{1-\theta}-1)^{-1}\le 2e/p$. Summing prime powers over the selected
$\ell$ distinct labels and all unselected primes gives the displayed product
on p. 47 bounded per group, hence (6.6). The $Q$ harmonic mass is a log power
as there are $O(T)$ slots and just one ordinary integer slot. The discarded
cost is at most $xL^{O(1)}\exp(-b_*L^{1-d}/4+O(\sqrt L))$, using the count of
rough divisors of $2u+1$. The negative term dominates.

On a good tuple the factors preassigned to $h$ have product at most
$x^{b_*/2}$. The available log size exceeds $\log E$ for $E=UL^{-K_0}$. Taking
a slot preserves nonnegative residual and subtracts the same amount from
availability. Skipping forces residual below $(c_2+1)s_j$, covered by the next
band's $(r_0-1)c_1s_{j+1}$ or by the final allowance. Every branch of positive
probability thus ends in (6.7), with $C_s$ independent of $K_0$. A geometric
sum bounds the normalized residual throughout. Compactifying both transition
functions preserves the branch mass on good tuples and gives total mass at
most one elsewhere. Extending back costs only the discarded tail.

The variable dimension matters here. For $N=O(T)$ slots, summing over branches
costs $(2C_F)^N=L^{O(1)}$ in Fourier mass. A single omitted tail costs
$O_M(L^{-M})$ with at most $N$ choices. The coefficient frequency in (6.9) is
$O(L/T)$ since $\sum_i1/s_{j(i)}\ll1/T$. Dependence on $\log E$ occurs only in
a scalar phase. Before Cauchy the total absolute convolution is bounded by
(6.10) since $mn\asymp x$ still holds after separating the cutoff. Counting
permutations band by band for a fixed product costs at most $(r_0!)^{j_x+1}$,
a log power. This gives (6.11)–(6.12), with the group part and the compulsory
rough factor both in $h$.

Cauchy in $(e,n)$ leaves the outside factor $EVL^{C_3}\asymp xL^{-K_0+C_3}$.
On the diagonal each possible $e$ divides $(mn-1)/2$ and the sum of squared
divisor costs is bounded by $\tau(mn-1)^3$. Summing $\tau(v)\tau(v-1)^3$ costs
$xL^{C_5}$ by fixed moments. The exponents and pre-Cauchy integration cost do
not use $K_0$, so it can now pay the diagonal after taking the square root.

Off the diagonal $n$ is invertible modulo $2e$. The difference $m'-m=2ek$ has
$0<|k|\ll L^{K_0+C_s}$, and $z=m'h$, $z+k=mh'$. Conversely the congruence
modulo $2|k|$ and positive $e=(m'-m)/(2k)$ give $m(h'-h)=k(2eh+1)$. Roughness
gives $(m,k)=1$ for both signs. Thus $n=(2eh+1)/m$ is a positive integer and
the second equation follows. Without that coprimality the converse would be
unjustified. Both factors are units for (6.19).

In (6.20), the normalized derivative sizes are $O_j(U/(|k|E))$ and
$O_j(Z/(|k|UV)+1/(UV))$ on fixed log boxes. They are polylogarithmic, since
$Z=xL^{O(1)}$. A frequency cutoff $PL$ with derivative scale $P=L^{C_8}$ has
tail $O_j(P^3 L^{3-j})$. The absolute correlations even with congruence
dropped are $O(ZL^{O(1)})$ by the fourth divisor moment, so all such tails can
be paid. I checked the conjugations in (6.22)–(6.23). On the first endpoint
$\overline{F_0(z)}$ supplies
$\overline{\alpha_{m'}\chi(m')}(m')^{i(\xi_2-\varrho)}$, with the unconjugated
residual from $h$. On the other, $G_0(z+k)$ supplies
$\alpha_m\chi(m)m^{i(\xi_1+\varrho)}$ and the conjugated residual from $h'$.
The outside powers recover $h^{i\varrho}(h')^{-i\varrho}z^{i\xi_3}$. Since
$m,m'$ are group-free, both marked weights agree with the required ones.
Multiplying the smooth cutoff by its argument and restoring $Z$ matches the
harmonic normalization. Choosing the shift saving after $K_0$ and then
discrepancy $B$ handles all $k$, dyads and character sums, proving Theorem 6.1
for the original restricted $\alpha$.

### Candidate mass and congruence distribution, pp. 53–57

The choices $c_1=1,c_2=6/5,c_3=3/2,c_4=9/5$ separate the intervals inside one
scale and satisfy $c_4<2c_1$ across consecutive scales. For
$s'=1/(r_0(c_1+c_2))$ sufficiently small, (7.1) gives both the factor cap and
the next-band capacity in (6.1). The bottom scale lies between $20T$ and
$40T$. The two group ranges each contain $\asymp T$ scales by taking logs of
their endpoints. The prime harmonic masses tend to positive constants by
partial summation. In particular every prime factor on the support is at least
$L^{20}$ and at most $x^\delta$ eventually. For the exceptional integer slot
its value itself is at most $x^{c_2s'}$ and its prime divisors exceed $W$.
Fixing that divisor leaves only normalized permutations, so
$a_Q(v)\le\tau(v)$. On $u\asymp x$ there are $\exp(O(\sqrt L))$ possible such
rough divisors and $W_1(u)$ is polylogarithmically bounded. This proves (7.2).

The harmonic $Q$ mass lies between fixed log powers because each pure slot has
bounded positive mass and there are $O(T)$ slots. The exceptional slot has
mass $O(L)$ and at least the mass of primes in its band once $j_{**}$ is fixed
and $x$ large. In the $P$ part differentiating the product over $1+q/(p-1)$
selects one distinct divisor per group. The extra factor
$\sum_{p\in\mathcal P_g}(p-1+q)^{-1}/V_g$ is at least 1, with relative excess
$O(\sum_{p\in\mathcal P_g}p^{-2}/v_-)$. This proves both the asymptotic and
the lower bound (7.6). The tilt in (7.7) is the earlier argument with $d=2/5$.

Under the normalized harmonic law the sum of all the infinite-band slot
midpoints is $L$. With $\Delta=(c_2-c_1)s'L$, the omitted tail and the
restricted-prefix deviation each cost at most $\Delta/24$ and the $P$ cutoff
costs $\Delta/12$. The free largest-band slot can therefore reach a fixed
positive log interval inside the support with margin at least $\Delta/4$. The
prefix event has probability bounded below since it uses only finitely many
prime slots chosen before $j_{**}$. Conditioning on the others gives
probability $\gg1/L$ by the prime number theorem, while an arbitrary bounded
target log interval has probability $O(1/L)$ by the same endpoint estimates.
This gives $X_A\asymp xH_PH_Q/L$ with comparison constants independent of the
later $j_{**}$, though the threshold can depend on it.

For Proposition 7.2, the principal loss per $u$ is bounded by
$\sum_{p\mid u}1/(p-1)$ times $O(L)$ from the squarefree Euler product. At
most $O(L/\log L)$ primes, each $\ge L^{20}$, yield $O(L^{-18})$. One labelled
$Q_0$ prime can be extracted with no multiplicity loss because its position is
specified and all original normalizations stay. The two dyads then have
$PU\asymp x$ and $P,U\gg x^a$ for fixed $a>0$. A squarefree modulus splits as
conductor $f$ times coprime $h$ and the latter only imposes coprimality. For
$f\asymp R>L^{C'}$, Cauchy and the primitive large sieve for fixed $h$ give

$$
\frac{L^{O(1)}}R\sqrt{(P+R^2)(U+R^2)PU}
\ll xL^{O(1)}(R^{-1}+P^{-1/2}+U^{-1/2}+R/\sqrt x).
$$

The $h$ sum weighted by $1/\varphi(h)$ and the dyads add fixed log powers.
Since $R\le x^\vartheta$, $\vartheta<1/2$, increasing $C'$ suffices. For
smaller $f>1$ the nonprincipal prime sum saves any fixed log power. Omitting
primes dividing $h$ costs $O(1)$ terms for each $h$, since $p\gg x^a$ and
$h\le x^\vartheta$. After weighting and summing this contributes
$x^{1-a}L^{O(1)}$. Thus (7.8) has both stated errors.

For odd primes the density $1/(p-1)$ meets (2.4) and $V_1(y)/V(y)$ tends to
$\mathfrak S=2\prod_{p\ge3}(1-(p-1)^{-2})>0$. For
$h=2\lfloor1/(40b_1)\rfloor$, $b_1(4h+2)\le1/5+2b_1<1/2-\kappa/2$ for
sufficiently small $b_1$. The error from (7.8) with $D>C_A+10$ is $o(X_A/L)$,
and the block error is $O(e^{-c/b_1})$ relative to the product. This gives
(7.11), including the factor of 2 from omitting the prime 2.

### Weak step 3 · Replacing and subtracting composites, pp. 57–65

**Proxy discrepancy before using Type II.** On each full log cell of width
$\Delta_L=L^{-S}$ the sieve with $h=2\lceil T^2\rceil$ and level
$D_W=\exp(O(\sqrt L T^2))$ gives (7.13) because $Y\gg x^{b_1/4}$. Both tests
select subsets of the $W$-rough integers. Thus $0\le B_I\le1$ independently of
$S$. Principal characters are one on the support. Full-cell cancellation
leaves only the variation of $m^{iv-1}$, hence $O(L^{B-S})$ per dyad in total.
At most two partial cells add $O(L^{-S}+x^{-b_1/4})$. Taking $S>2B+3$
suffices. For the nonprincipal character estimate, each admitted rough integer
has a unique nondecreasing prime factor list of bounded length. After fixing
all but the last prime, its allowed values form a single interval and the
character estimate applies. The other harmonic factors have bounded mass at
fixed $b_1$. The prime case uses just one factor. On any cell subinterval the
unit residue classes each have main term $|J'|V(W)/\varphi(r)$ from CRT and
sieving away primes outside $r$. After cancellation the error is
$O(|J'|V(W)e^{-T^2}+\varphi(r)D_W)$. Even after partial summation and
$O(L^{S+1})$ cells this saves every fixed log power because the scales have
fixed positive exponent. This proves Lemma 7.3 with the actual interval cuts.
In particular there is no appeal to Type II to establish its own input.

**Density and subtraction.** At $w=\log Y/L$ bounded away from $\gamma$,
repetitions in the rough test cost at most $O(Yx^{-b_1})=o(\Delta_LY/L)$. For
each remaining ordered list of length $l$ one divides by $l!$. Given the
product $Q$ of the first $l-1$ primes, the last prime requires
$Y/Q\ge x^\gamma e^{-\Delta_L}$. Dropping its cutoff gives at most
$(1+o(1))\Delta_LY/(LQ(w-\sum t_i))$ by the prime theorem at precision greater
than $S+3$. The log-prime reciprocal measures tend to $dt/t$ on compact
positive ranges. Approximating by a fixed grid, the boundary strips of width
proportional to mesh have uniformly vanishing limiting mass since the
densities and denominators are bounded and $l$ is bounded. This justifies the
uniform upper integral (7.20) also where a term first appears. Here
$w-\gamma\ge2\kappa+o(1)$. Dividing by (7.13) gives (7.17). For the prime
proxy $w\ge.46+o(1)$, so the same division gives (7.16) with an absolute
eventual constant.

On the simplex of sum 1 the density $\prod_i t_i^{-1}$ in $l-1$ free
coordinates is permutation invariant because exchanging the dependent
coordinate has absolute Jacobian 1. The unique minimum almost everywhere can
be chosen in $l$ ways. The factor $l/l!$ gives the remaining $(l-1)$-prime
density, including the one-prime case. This yields
$\int_{b_1}^{1/2}D_\alpha(1-\alpha)d\alpha/\alpha=D_{b_1}(1)-1$. To check the
direction of (7.19), weighted ordered lists for $(x,2x]$ give mass at most 1
to each integer including repetitions. Restricting the first $l-1$ logs to sum
below $1-b_1-\eta$ keeps the entire last interval rough. The resulting lower
bound on the scaled ordinary count tends to $D_{b_1}(1)$ as $\eta\downarrow0$
by null boundaries. The upper block sieve has remainder
$O(x^{b_1(4h+2)})=o(x/L)$. This indeed bounds the density **above** by
$(e^{-\gamma_E}/b_1)(1+O(e^{-c/b_1}))$.

For a least prime in $(x^\gamma,x^{\gamma'}]$ the remaining factor satisfies
the strict threshold $x^\gamma$ even if that prime repeats. Summing over all
such divisors only overcounts. All relevant dyads have slack for $b_*=b_1/3$
and the long factor meets (7.10). Replacing $I_\gamma$ by $B_\gamma$ costs
$o(X_A/L)$ after dyadic summation by taking the Type II target sufficiently
large. Since $p>W$, the remaining rough condition is exactly that on $N_u$.
The sieve now uses remainders $r(pd)$ with $pd\le x^{1/2-\kappa+o(1)}$ and $p$
the unique factor above $W$. The sum has no divisor multiplicity and (7.8) is
$o(X_AV(W))$. Hence the normalized bin bound is the supremum in (7.21) times
$\log(\gamma'/\gamma)$ plus $o(1)$, using $V_1(W)/V(W)\to\mathfrak S$. Joint
continuity at fixed $\kappa,b_1$ permits a finite mesh of total excess below
$1/10$. The integral identity leaves at least
$1-1/10-O(b_1^{-1}e^{-c/b_1})+o(1)$ in units $\mathfrak S X_A/L$, giving
(7.22).

**Balanced range.** I tried to force the constant here to grow as $\kappa$
shrinks or as the rough slot moves to later bands. Three prime factors above
$x^{1/2-\kappa}$ are impossible, and both factors of a remaining composite lie
in $\mathcal B_\kappa$ eventually. Applying Theorem 6.1 twice, with the second
application reversing the roles and the first proxy bounded by 1, costs
$o(X_A/L)$ and gives (7.23). Prime squares are included.

Fix $j'$ and $\theta$ before $\kappa$, with the tail-size bound and gap in
(7.24), and require $j_{**}\ge j'$. The omitted bands are finitely many
pure-prime bands with harmonic masses bounded below. The remaining assignment
product satisfies $D_1\le x^{1/25+o(1)}\le x^{1/20}$ and the one normalized
mark in each group has harmonic mass exactly 1. Thus
$\sum\lambda/D_1=H_Q^{\rm mic}\ll H_Q$ and
$\sum\lambda\le x^{1/20}H_Q^{\rm mic}$. Every genuine tuple has all non-group
prime factors below $x^\theta$ in the assignment. For fixed assignment the
normalized count of omitted lists is at most one by uniqueness of band
multiplicities, and each extra distinct group prime is allowed with
probability $q$. This recovers exactly the damping and proves the pointwise
inequality (7.27).

Dropping parity only enlarges the count. The base condition has $\varphi(D_1)$
residue pairs modulo $D_1$, even for powers. For odd $l\nmid D_1$ the disjoint
forbidden sets have $2l-1$ or $l-1$ pairs as applicable. Their combined
density is at most $7/9$ at 3 and at most $3/l$ generally. Multiplying the
area error per class by $\varphi(D_1)\nu(d)$ and summing to $D=x^{10\theta}$
gives $L^{O(1)}((M_1+M_2)D+D_1D^2)$ since $\nu(d)\le d3^{\omega(d)}$. With
$M_i\ll x^{.54}$, $D\le x^{.05}$, the assignment sum costs at most
$x^{.64}L^{O(1)}H_Q^{\rm mic}=o(X_AV(W)^2)$.

The product for a banned prime is $1-3/l+2/l^2$ below $W$ and $1-1/l+1/l^2$
above. This gives the two roughness factors $V(W)^2$ and $V(x^\theta)$ up to
summable corrections. Primes of $D_1$ need at most three compensating factors
each, bounded in product since each prime is at least $L^{20}$. Each other
allowed group prime needs one. Their expected joint correction is
$\prod_{p\nmid D_1,\ p\in\mathcal P}(1+q/(p-1))\le H_P$ by (7.6). Thus the
main bound per dyadic pair is $O(xV(W)^2H_QH_P/L)=O(X_AV(W)^2)$ since $\theta$
is fixed early. There are $O(\kappa L+1)$ pairs, giving (7.31) after (7.23).
Only thresholds and lower order errors can depend on the subsequent choices.
This defeats the attempted loss of uniformity.

It follows that $\kappa$ can be fixed so $C_{\rm bal}\kappa<\mathfrak S/4$,
then $b_1$ small, $j_{**}$ large, and the mesh fine, all before Type II
accuracy and discrepancy, with $S$ last. The positive remainder is
$\gg X_A/L$. Dividing by the pointwise bound in (7.2) yields at least
$xL^{-C_A-1}\exp(-O(\sqrt L))=x^{1-o(1)}$ distinct primes by injectivity. The
range is $(2x,4x+1]\subset(2x,5x]$ eventually and $P^+(2u)\le x^\delta$. This
proves the supplied Theorem 1.2, with its exact dependence on $\delta$.

### Passage to totients, pp. 65–66

If $p^a\parallel m$, then $p-1\mid n$ and $p^{a-1}\mid n$ for $n=\varphi(m)$.
Each fiber is finite. For $0<\theta<1$ the inequality $1-1/p\ge p^{-\theta}$
holds outside a finite set, giving $\varphi(m)\ge c_\theta m^{1-\theta}$.
Taking $1/(1-\theta)\le1+\eta$ gives the asserted uniform upper bound.

For $0<\varepsilon<1$ take $4\delta<\varepsilon$ and apply Theorem 1.2 at
$X/5$. Its count exceeds $X^{1-\delta}$ eventually, with predecessors
$X^\delta$-smooth. For $k=\lfloor X^{2\delta}\rfloor$ there are more than
$X^{(1-3\delta)k}$ distinct squarefree products since each factor of the
binomial product is at least $M/k$ and $3\delta<1$. Their totients are
products of the predecessors, at most $X^k$, using at most $X^\delta$ primes
with exponents at most $k\log X/\log2$. The log of the number of possible
values is $O_\delta(X^\delta\log X)=o(k\log X)$. Pigeonholing gives
$g(n)\ge X^{(1-3\delta-o(1))k}>n^{1-\varepsilon}$. This lower bound diverges,
forcing unbounded $n$ by finiteness. Larger $\varepsilon$ follow by
monotonicity. For any exponent $c>1$ use $\eta<c-1$ to rule out infinitely
many strict exceedances. This proves the exact supremum claim.

## Strongest attack

A return walk can use the same prime at the beginning and end, leave it
unmarked through many intervening hits, and have the corresponding birth
address far from the next attempted use. Simply treating the two appearances
as independent would charge $1/p^2$ instead of $1/p$. Conversely, discarding
all coincident histories by an absolute union bound loses $L^{O(N)}/P_*$,
which need not be small because $c<.47<.52$. This is a concrete obstruction to
a simpler transference. I checked (3.13)–(3.25) and (3.39)–(3.47) against
precisely this history. A single stored particle has one reciprocal cost and
all subsequent hits are counting-measure tests. Two purported births of the
same value are removed by exact permutation cancellation. Even distant
equality phases affect only the birth operations, while many equalities force
correspondingly many fresh integrations. The two rank bounds above cover the
intermediate range as well. I found no surviving overcount, sign error or loss
at the boundary.

## Audit checklist

* **Quantifiers and scope — satisfied.** The prime count is eventual for all
  large $x$ at fixed $\delta$. No almost-all statement is strengthened to all.
  The actual exceptional times, overlap, square and large-group tails are
  bounded, with no discarded density exceptions.
* **Circularity — none found.** The only inductions here are finite (slots,
  walks, derivative differences). None assumes termination of an unbounded
  procedure or the target. Proxy discrepancy uses ordinary prime and sieve
  estimates independently of Type II.
* **Model and convention changes — justified.** The CRT, lifespan, rank,
  kernel comparison and harmonic removal steps give a transfer to the physical
  integers. The independent mask gives a pointwise majorant. The determinant
  map has a checked converse. No classification of axiom systems or
  certificate classes occurs, so that model-class test is inapplicable. The
  mathematical entailments are checked above.
* **Finite and statistical overreach — absent.** No inference from finite
  verification or empirical samples. Random choices implement exact sums,
  independent laws where constructed, and inequalities for actual dependent
  counts. Repeated prime events are explicitly correlated.
* **Uniformity and carried hypotheses — satisfied.** The thresholds may depend
  on all fixed choices. The group counts, mass bounds, interval structure,
  rough factor, support, ordered slots and discrepancy on actual ranges were
  checked at use. Neither $J$ nor proxy precision feeds back into an earlier
  required exponent. The balanced constant is independent of the choices made
  after its geometry. The infinite-family estimates follow analytically.
* **Extremal conclusions — satisfied.** Both sides are checked in exponents of
  $n$, including strictness and the proof of unbounded distinct fiber values.
  There is no inference of attainment from a supremum.
* **Consequences and composition — satisfied.** Theorem 1.2 supplies exactly
  what (8.1) requires. Its fixed-exponent extension and prime consequence
  follow by taking a smaller exponent and $p>2x$. Each intervening estimate
  and premise used is addressed above. No conjectural density, positive
  limiting proportion or uniform limit as $\delta\downarrow0$ is used.
* **Computation — inapplicable.** The proof is analytic. There are no
  numerical brackets, precision caps, phase windows, search coverage claims,
  or computational harness legs requiring failing inputs.
* **Reproduction — inapplicable.** There are no rerun, cache, gate or
  independent-enumeration claims. The independent derivations are recorded
  here.
* **Source and verdict fidelity — satisfied within the stated boundary.** The
  supplied statements match p. 1. The outside estimates were checked in the
  separate identified versions to the extent stated. Original citation
  accuracy where editions were absent is outside this verdict. Prior verifier
  wording was excluded, so verification of such quotations is inapplicable
  here. The verdict is spelled out in full.

## Verdict and limitations

**refutation-failed.** I find the outside authors' written argument sufficient
for Theorems 1.2 and 1.1 and the supplied consequences. No essential
replacement argument or new assumption is needed. Some internal references use
“Theorem” for a numbered definition, lemma, proposition or corollary. I
followed the numbers, for example Definition 3.1 and Corollary 3.11. On p. 14
the small modulus product bound is per truncated term. On p. 45 the large-time
supremum has the explicit time restriction in the next sentence. These are
reading clarifications with no effect on the estimates.

This is an independent mathematical review of that source proof, relying on
the identified classical estimates at statement level. It gives no verdict on
other results of the authors, on the original editions missing from the
packet, or on a formal encoding. It assigns no grade, tier or public status.
