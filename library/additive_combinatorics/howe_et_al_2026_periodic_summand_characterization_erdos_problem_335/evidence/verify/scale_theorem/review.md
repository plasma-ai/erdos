---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/review
title: "Independent review of Theorem 8.7 and the scale choice for Problem 335"
desc: |
  A counterexample to the printed scale ordering, an independent
  proof of Theorem 8.7 and a check of its use in Problem 335.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Independent review of Theorem 8.7 and the scale choice for Problem 335

***

## Subject and independence

Independent mathematical reviewer, GPT-6. Frozen 2026-12-22 04:58:18 UTC.
Examined 2026-12-22 UTC, with verdicts recorded at 05:05 UTC. The
subjects are all of Theorem 8.7 under Definition 8.6, including its
proof on pp. 56–60, and the scale argument for Problem 335 through common
starts and counts in moving windows. Positive integers start at 1. All
sequence averages below are ordinary limits of prefix averages, except
where a finite estimate or a limsup is explicitly indicated.

I worked in a fresh context in isolation from authorship, construction,
prior reliance on the result and grading. I read the unchanged supplied
extraction and its specified sources only. I saw no private mathematical
advocacy, other verdicts, prior attacks, excluded communications or search
results. I did not inspect a working tree, a live ledger or linked pages.
No other mathematical evidence was supplied. This is a written proof
review. The independent arguments and counterexamples are here in full.
There is no computational leg, program or generated input to rerun.

Allowed and actual readings, identified by the frozen labels and original
locators, were as follows.

- `../../assets/scale_theorem/subject.md` in full, including the Statement from
  `wiki/problems/additive_combinatorics/E0335/_index.md`,
  and `docs/verification.md` in full.
  The associated claim is identified by
  `wiki/problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md`.
  The claim card itself was outside the reading.
- Ackelsberg–Richter (AR), *An inverse theorem for sumsets of sets of
  positive density in the integers*, arXiv:2604.12864v1, version stamp
  14 April 2026, title page 15 April. I read the specified text of
  `ackelsberg-richter.pdf`, copy pp. 1–37, printed pp. 1, 4, 6–7,
  16–18, 30–32, 38–43, 45–50, 53–60, 62, 70–73, 116–117. Adjacent text
  is context only.
- Tao, *Higher Order Fourier Analysis*, 2012 preliminary text
  `tao-higher.pdf` (05 June 2012 file identified in the assignment),
  §1.2.2, printed pp. 33–39, copy pp. 41–47, including the proof of
  Theorem 1.2.11. The book page of Tao–Vu cited for comparison by AR
  was unavailable.
- Howe–Huffman–Kohlmeyer–Kruer, *A periodic-summand characterization
  for Erdős Problem 335*, hexagon:2611.00773v1, November 2026,
  `335-overview.pdf`, the supplied passages on pp. 1 and 3 including
  (1.1)–(1.2) and (4.1)–(4.2). I read all five passages of
  `335-scales.md` in order, from the external Ghuffy1/erdos-335
  [revision](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper).
  Their exact original paths are listed under Part II.

The file labels identify the private reading copies. No independent check
of their extraction against the original editions was possible. I make no
claim about the classification of profiles, the complete equality problem,
formal proofs or later versions.

## I. AR Theorem 8.7

### Restatement

For every $f:\mathbb N\to[0,1]$ and every triple of positive integer
sequences with $K^-\to\infty$, $K^-/K^+\to0$, $K^+\le N$ eventually,
one may restrict all three by the same strictly increasing index map.
On this restriction there are integer bounds
$K^-\le H^-\prec H^+\le K^+$ (inequalities eventual, $X\prec Y$ means
$X_s/Y_s\to0$). **Every** integer sequence $H$ with $H^-\prec H\prec H^+$
then admits a decomposition $f=g+z$ on the positive integers with the
following properties.

1. $0\le g\le1$ and $\lim_s N_s^{-1}\sum_{n\le N_s}z(n)=0$.
2. For every $\varepsilon>0$ one can choose finite $d\ge1$ and functions
   $c_i:\mathbb N\to\mathbb C$, $|c_i|\le1$, and
   $\alpha_i:\mathbb N\to\mathbb R$ so that
   $P(n)=\sum_{i=1}^d c_i(n)e(n\alpha_i(n))$, $e(x)=\exp(2\pi i x)$,
   has limiting root mean square error at most $\varepsilon$ against
   $g$ on $[N_s]$. Among $n\in[N_s-H_s+1]$, the proportions in each
   of the following three sets tend to 1. In $\Gamma_s^{(1)}$ each
   frequency is constant on $n+[H_s]$. In $\Gamma_s^{(2)}$ each
   coefficient is constant there. For every fixed real $C\ge1$ the
   set $W_{s,C}$ requires, simultaneously for all $w\in\mathbb Z^d$
   with $\max_i |w_i|\le C$,
   $\|w\cdot\alpha(n)\|_{\mathbb T}\le 1/(CH_s)$ or
   $\|w\cdot\alpha(n)\|_{\mathbb T}\ge C/H_s$.
   Here $\|x\|_{\mathbb T}$ is distance to the nearest integer. The
   frequencies in this test are evaluated at $n$.
3. There exists an integer sequence $1\prec H'\prec H$ for which the average
   over $n\in[N_s-H'_s+1]$ of the normalized interval $U^2$ norm of
   $z$ on $[n,n+H'_s)$ tends to zero.

The extra orthogonality on p. 55 is a consequence. In this range $H=o(N)$
one can average $Pz$ over length $H'$ windows at a cost $O_d(H'/N)$
at the ends. Except for $o(N)$ starts the coefficients and frequencies
are constant on that window, by shifting the start of the two $\Gamma$
tests by one and discarding $O(H)$ endpoints. Each of the $d$ terms
there costs at most the interval $u^2$ of $z$. The comparison below gives
zero in the limit. Cauchy–Schwarz and arbitrary accuracy give
$\langle g,z\rangle_{\mathbf N}=0$. No coefficient is discarded in this
argument.

### Strongest attack and verdict on the supplied proof

**proof defective; statement unresolved** by the frozen argument.
This verdict concerns the proof on pp. 56–60. I found no disproof of
the theorem. The independent proof below establishes its statement.

Take $N_s=K_s^+=2^{s^2}$ and $K_s^-=\lfloor N_s/\log N_s\rfloor$
on a tail. These sequences meet every hypothesis, already with rapid
growth. The scale on p. 56 is asymptotic to
$N_s(\log N_s)^{\lambda+\eta-1}$. In particular $(1/4,1)$ precedes
$(1/2,0)$ lexicographically, but the ratio of their scales tends to
infinity. For **every** interior $\lambda$, the proposed top scale
$H_{\lambda,1}$ exceeds $2N_s$ eventually. Even a single block of half
that length cannot fit. These failures survive every subsequence.
Equation (8.14), the partitions and the top-scale models used in (8.24)
therefore fail on admissible data. Narrowing after their construction
cannot supply missing models.

A separate obstruction is the change from bounds to limits. In
§§7.4–7.5 and (8.7)–(8.9), a bounded limsup is insufficient. For example,
on rapidly growing shells $(N_{s-1},N_s]$ put $f=1$ and $0$ alternately.
Take $g=f$, $z=0$, $P=f$ on each shell. All finite block requirements
hold, as do (8.19)–(8.21), but even $\langle g,g\rangle_{\mathbf N}$
does not exist. Nor is simultaneous convergence of the whole printed
family automatic. Take $K^-=\lfloor N^{1/4}\rfloor$,
$K^+=\lfloor N^{1/2}\rfloor$, and $f=g=z=0$. Assign distinct interior
$\lambda$ at $\eta=0$ to all subsets $S$ of the positive integers.
At one fixed accuracy choose the constant polynomial
$\min(\varepsilon_k,1)1_S(s)$ on shell $s$, padding by zero terms.
This satisfies (8.15)–(8.18). For any proposed common subsequence,
some $S$ contains exactly its alternate indices. The error in (8.19)
for that parameter has no limit. This example defeats an inference
from the stated choices. It does not rule out better choices.

### Proof audit and premises

**Finite model, AR §6 and Tao.** I checked the
statements and the steps in Tao's proofs used by the specialization
below. I do not rely on the strong form for arbitrary growth functions. Fourier
complexity on p. 34 already bounds individual
coefficients by 1. Definition 1.2.7 gives $L^1$ approximation at error
$1/K$ for each $K>1$. Lemma 1.2.8 turns correlation $\delta$ of a
1-bounded function with a character into correlation $\gg\delta$ with
a set of complexity controlled in this sense by $\delta$. For the real
residual used here one rotates the character and integrates its real
part by level sets. If the constant correlation is small, the integral
of absolute level correlations is at least $\delta/2$. Thresholds whose
radius-$r$ band has mass $>2r/\eta$ for some $r$ have total length
$O(\eta)$ by the interval covering bound (select disjoint such intervals
in decreasing lengths from a finite cover of a compact subset and triple
them). Thus for $\eta$ small compared to $\delta$ a good correlated
threshold exists. A ramp of width $O(\eta/K)$ has mean error $O(1/K)$.
Polynomial approximation on $[-1,1]$ is uniform in the threshold, for
example by Bernstein approximation with the common Lipschitz bound.
Rescale the accuracy for the implicit constant and split any large
coefficient into finitely many coefficients of modulus at most 1.
For a complex function the split into real and imaginary parts can cost
a factor two, which is harmless.

Corollary 1.2.9 joins this set to the old partition. Each old atom splits
in at most two. Bounded approximants to the indicators allow products
with controlled error, as in Exercises 1.2.9–10. Specifically, an
$L^1$ approximant of complexity $D$ has modulus at most $D$. Project its
real part onto $[0,1]$ and uniformly approximate this clipping map on
$[-D,D]$ by a polynomial, again splitting coefficients. This controls
both the sup norm and the mean error. The new conditional expectation
minus the old one still correlates with the added indicator. Its squared
norm, at least a constant times $\delta^2$, is the energy gain by
orthogonality. Energy is at most 1. Thus Proposition 1.2.10 gives, from
the trivial partition, a factor of bounded atom count and growth
depending only on $\delta$ whose residual has every character correlation
$<\delta$. Theorem 1.2.11 iterates with thresholds $1/M_k$,
$M_{k+1}>F(M_k)$, and finds a consecutive energy gap at most
$\varepsilon^2$ in $O(1/\varepsilon^2)$ steps. The two projections give
a coarse part, an $L^2$-small difference and a fine residual bounded in
$u^2$ by $1/F(M_k)$. In bounding the atom count at stage $k$ one must
allow dependence on the thresholds (controlled by $M_k$), not just $k$
uniformly in arbitrary $F$. I need no such stronger bound.

For AR Theorem 6.1 and Remark 6.2, Proposition 1.2.10 alone with
$\delta=\varepsilon$ suffices. Use the projection $g$ and residual
$z=f-g$. Then $g$ lies between the extrema of $f$, $z$ has zero mean
and $\langle g,z\rangle=0$. Approximate the weighted atom indicators
as above to get an $L^1$ approximant to $g$, clip and approximate again
to have modulus at most 2 and mean error at most $\varepsilon^2/3$.
Its squared error is at most three times its absolute error. Complexity
$d(\varepsilon)$ is independent of the interval, even after translating
from $[D]$ to a block of length $D$ (absorb the phase into the
coefficient). This proves the variant, including the sup bounds needed
for $g,z$ even if $\|f\|_\infty<1$. A bare three-term decomposition or an
uncontrolled $L^1$ approximation would not suffice.

**Norm comparison.** Tao–Vu, *Additive Combinatorics* (2006),
Eq. (11.9), p. 422, is unread and unused. For a 1-bounded sequence
$a$ on $[D]$ put $u=\sup_\theta |D^{-1}\sum a(n)e(n\theta)|$.
Zero extension in AR p. 31 has no wrap in equality of pair sums.
The normalized fourth power is

$$
U^4=\frac{\sum_l |(a*a)(l)|^2}{(2D^3+D)/3},
$$

where $U$ denotes the interval $U^2$ norm and convolution here is an
unnormalized sum. The denominator sums the squared triangular pair
counts. The numerator equals the integral of the fourth power of the
modulus of the Fourier sum on the circle and is at most
$(Du)^2D$ by orthogonality. Cauchy–Schwarz on the at most $2D-1$
pair sums bounds $(Du)^4$ by $(2D-1)$ times the numerator. Hence
$2^{-1/4}u\le U\le(3/2)^{1/4}\sqrt u$. This proves (6.2) in the
consumed range and (8.10)–(8.11) by averaging and Jensen, even when
one first knows only convergence to zero on one side. For arbitrary
amplitudes the upper estimate with an absolute constant fails by
scaling a constant function. The version for general bounded functions
needs a factor $\|a\|_\infty^{1/2}$. The end changes in (8.8) cost
$O(H/N)$ for 1-bounded functions.

**Passage from blocks to models, pp. 56–58.** The accuracy recursion
can be met by taking $\varepsilon_{k+1}\le
\varepsilon_k/(2d(\varepsilon_k))$. Wherever partitions exist,
(8.15)–(8.17) follow from the variant. Pair the error in (8.15) with
a bounded residual and pair its polynomial with (8.16) termwise.
This gives the absolute bound $\varepsilon_k+d_k\varepsilon_\ell$
in (8.18), at most $2\varepsilon_k$ if $\ell>k$. Summing whole blocks
gives (8.20) and the mean condition, and gives upper bounds on limsups
of errors and absolute pairings for (8.19), (8.21). It supplies no
missing existence of limits.

The monotonicity in (8.12), reading the arguments in the order of its
display, fails in the full range $H_2\preceq N$. On rapid shells take
the indicator of $[N_s/4,3N_s/4]$ on the last shell and take $N_s$
divisible by 4. Both $u^2$ and $U^1$ are the window mean for this
nonnegative input. With $H_1=\lfloor\sqrt N\rfloor$ its limiting average
is $1/2$. With $H_2=N/2$ the window means rise linearly from $1/2$
to 1 and fall to $1/2$, up to vanishing errors, giving $3/4$.
This also tests the corresponding part of (8.3). For $H_2=o(N)$
one may average over the $H_2-H_1+1$ short subwindows inside each
long window. At a fixed frequency the weight change at the edges
costs $O(H_1/H_2)$, and on averaging starts there is another
$O(H_2/N)$, for 1-bounded inputs. In (8.22) the given information
is on partition blocks. Directly covering long windows by complete
blocks plus two ends gives a limsup bound. An average over sliding
windows at the coarse length cannot simply be read as the average
on a specified partition of comparable lengths. The cross pairing
in (8.23) follows by covering each coarse block
by fine blocks plus two ends, as in the independent proof below.

Even with correct scale separation, (8.22) need not have a limit and
the last inequality of (8.23) needs $\ell>k$ or an equivalent accuracy
condition. To test both, let $f(n)=1/2+a(-1)^n$ with
$0<a\le\min(1/4,\varepsilon_1)$. Use even block lengths on even
rapid shells, possible by splitting the shell in units of two, and
allow at least two polynomial terms by padding. At index $\ell=1$ use
$g=1/2$ on alternate shells and $g=f$ elsewhere, both with exact
polynomials. The residual on the former shells has interval $u^2=a$
away from shell boundaries, and on the others it is zero. The long
window averages oscillate. If instead the fine model always uses
$g=1/2$ at index $\ell=1$ and the coarse model uses $f$ at sufficiently
high accuracy $k$, the cross pairing is $a^2>2\varepsilon_k$.
The restricted estimate with $\ell>k$ suffices if the limits exist.

**Lemma 7.12 and §8.2.** I read Lemma 7.12 and its proof on pp. 41–43.
It requires actual pairings of all components and
$\sup_{\ell\ge k}|\langle g_k,z_\ell\rangle|\to0$. Its energy argument
is valid for bounded functions with these pairings. Indeed
$\langle g_k,g_\ell\rangle=\|g_k\|^2+o_k(1)$ uniformly in $\ell\ge k$,
so comparing subsequential limits of the norms in both orders gives
a single limit, then the squared difference tends to zero. The proof's
schedule repeats indices, so it gives nondecreasing indices tending
to infinity. A strict interpretation fails even for rapid $N$.
Take $f=1$, $g_k=1_{[N_k]}$, $z_k=1-g_k$. All pairing hypotheses
hold, but $k_t\ge t$ would give glued $g=1$ everywhere, at distance
1 from every fixed $g_k$. Also $N_s\to\infty$ alone does not make
the shells a partition if the endpoints decrease. The displayed
gluing estimates primarily bound limsups. In the increasing rapid case
the diagonal below gives actual distance limits. The invocation on
p. 58 lacks the pairing hypotheses, even apart from these details.

I checked AR Definition 8.1, Theorem 8.2 and Corollaries 8.3–8.4
through their proofs on pp. 46–50 for the route to (8.26). At order
one, constant block means give the claimed zero cross pairing with
**coarse** structure and **fine** residual by discarding two end
blocks. This reverses the input order in Lemma 7.12 unless one
interchanges the two components. After extraction, current shells
must also be distinguished from original shells. The example
$H^*/\log K^-$ on p. 48 need not exceed even $K^-$ when
$K^+/K^-$ grows more slowly than $\log K^-$. On p. 49 growing
additive differences do not imply ratio separation (compare $k^2$
and $k^2+k$), and the selected original indices must increase.
One can require ratios and increasing indices as in Part II.
At p. 50 a threshold assertion $<1/C$ alone need not pass to arbitrary
linear combinations or through small errors on its boundary. The
underlying stronger assertion does follow for a good scale in the
interior. For fixed $C$, chain a bounded number of overlapping good
length-$H$ windows with starts spaced by at most $H/2$, discarding
$o(N)$ starts, to obtain constancy on $[n+1,n+CH]$. Both residual
averages tend to zero in mean absolute value by the short subwindow
bound above from the auxiliary scale. The difference of the two
structured averages is zero off the discarded set. This proves mean
absolute convergence, stable under finite linear combinations, and
gives Corollary 8.4 by Markov. Real and imaginary parts of each bounded
function can be shifted and scaled into $[0,1]$ separately. For
completeness, the independent proof below also proves the needed
existence at order one by using just block means and the constant
character, with exact polynomials and zero residual block sums.
For Definition 8.1, require also $T_{r_{m(s)},s}\ge m(s)H^+_s$
in the slow gluing schedule below. Each fixed $m$ eventually allows
this. The glued function itself is then constant off a vanishing
proportion of boundary-crossing windows. Countably many such families
fit the same diagonal by choosing a common continuity point for all
energies and using separate slow schedules. No unqualified appeal to these
printed proofs is needed.

**Final implications, pp. 58–60.** With all requisite limits, the
absolute cross bound for $\ell>k$ would imply limiting cross
orthogonality by first letting $\ell$ and then $k$ tend to infinity.
Consequently squared distance between the two limiting structures
equals the fine energy minus the coarse energy. This verifies the
monotonicity and equal-norm step, including zero energy. Lemma 8.8
on p. 56 is valid. Each strict drop on a vertical fiber contains a
rational strictly between endpoint values and these open intervals
are disjoint. Only countably many fibers can drop. The missing input
is the ordered family with well-defined energies. With it, (8.24)
would follow by a triangle inequality and (8.25) would give both
$\Gamma$ limits by counting boundaries, not by (8.27) alone.

For (8.26) one must use Corollary 8.4 on the countable functions
$n\mapsto e(n w\cdot\alpha_k(n))$ with parameter $C^2$. On windows
of length $C^2H=o(H_{\lambda,1})$ away from boundaries the frequency
is frozen, and the common unit factor cancels in the absolute
difference. The corollary allows further subsequence extraction.
The deduction of (8.27) as printed subtracts a lower bound from an
upper bound in the wrong direction. Also the floor expansion in
the last line of p. 59 gives $H_s-C^2$ in the numerator, not $H_s-C$.
For $1/(CH)<\|\beta\|<C/H$, $C\ge4$, the long mean has modulus
$<1/(2C)$, and $D=\lfloor H/C^2\rfloor$ gives $D\|\beta\|<1/C$.
The short mean has modulus at least $4D\|\beta\|/(2\pi D\|\beta\|)
=2/\pi$ by the sine bounds on p. 18. Thus the difference exceeds
$1/C^2$. Finite intersection over $w$ and increasing integer $C$
give all real $C\ge1$. Finally p. 60 shows uniformity at the
displayed $H$, whereas (iii) needs a smaller scale. Once the bound
holds for every intermediate sequence with the **same** residual,
one can use $\lfloor\sqrt{H^- H}\rfloor$ at the narrowed bounds.
The symbol for the old lower scale must be kept distinct from
the narrowed one. Mean zero follows from block means and $L^2$
approximation. These local corrections do not fix (8.14) or the
missing limits.

### Three weakest steps rederived in an independent proof

This proves Theorem 8.7 for its full input range. It uses the finite
variant and norm estimates proved above. Neither the lexicographic
scales nor the order-one results are assumptions.

**1. A countable family with limiting energies.** First restrict the
tuple to $N_{s-1}/N_s\to0$ with increasing $N_s$. Put
$R_s=K^+_s/K^-_s\to\infty$ and
$T_{q,s}=\lfloor K^-_sR_s^q\rfloor$ for rational $0<q<1$.
Then $K^-\prec T_q\prec T_r\prec K^+$ for $q<r$.
For each $q$ tile each original shell by intervals of lengths between
$T_{q,s}/2$ and $2T_{q,s}$ on a tail, merging a final short remainder.
At accuracy $\varepsilon_i=2^{-i}$ use the finite variant on each
interval, giving $g_{q,i}$, $z_{q,i}=f-g_{q,i}$ and $P_{q,i}$ with
$d_i=d(\varepsilon_i)$ terms and blockwise fixed frequencies and
coefficients, using real frequency representatives in $[0,1)$.
Fill finitely many early shells for each $q$ by zero structure,
coefficients and frequencies. These are fixed functions on the integers.

Thin the endpoints once so every prefix inner product among $1,f$ and
these countably many functions converges. Include finite products
of their integer translates and conjugates in this countable list,
using zero extension on nonpositive integers. Their complex linear
span then gives the separable algebra of §7.5 with averages, and
any function approximated in limiting mean square belongs to its
stated $L^2$ space. At the same time take the
limits, for each polynomial's frequency vector $\alpha$, each integer
vector $w$ of matching dimension and each rational $0<r<1$, of

$$
D_{\alpha,w}(r)=\lim_s \frac1{N_s}
\#\{n\in[N_s]:\|w\cdot\alpha(n)\|_{\mathbb T}\le 1/T_{r,s}\}.
$$

All are bounded sequences, with bounds allowed to depend on the fixed
indices. Keep the original tilings. At a retained endpoint the original
last shell still accounts for $1-o(1)$ of its prefix.

Write $E(q,i)=\|g_{q,i}\|_{2,\mathbf N}^2
=\langle g_{q,i},f\rangle_{\mathbf N}$ by block orthogonality.
For $q\le r$,

$$
|\langle g_{r,i},z_{q,j}\rangle_{\mathbf N}|
\le\varepsilon_i+d_i\varepsilon_j .
$$

Indeed replace $g_{r,i}$ by its approximant at cost $\varepsilon_i$.
For $q<r$, within each $r$ block use whole $q$ blocks for each
character, losing a fraction $O(T_q/T_r)$ at the ends, negligible
for each fixed $i$. For $q=r$ the partitions already agree.
Expanding the square now gives

$$
\|g_{r,i}-g_{q,j}\|_{2,\mathbf N}^2
\le E(q,j)-E(r,i)+2(\varepsilon_i+d_i\varepsilon_j). \tag{1}
$$

Take $q=r$, then a liminf in $j$ followed by a limsup in $i$ on
$E(r,i)\le E(q,j)+2(\varepsilon_i+d_i\varepsilon_j)$.
Thus $E(q)=\lim_i E(q,i)$ exists. For $q<r$ the same reasoning gives
$E(r)\le E(q)$.

**2. A single function realizing the energy at a cut.** Each $D$ and
$E$ is nonincreasing on the rational indices. Choose $x\in(0,1)$
irrational where every one has equal left and right limits. This is
possible by the disjoint open intervals argument of Lemma 8.8 applied
to each of countably many functions. Write $e_*$ for the energy limit.
Take rationals $r_m\downarrow x$ from above and choose $i_m\ge m$
with $|E(r_m,i_m)-E(r_m)|<1/m$. Write $v_m=g_{r_m,i_m}$.
In (1) with $v_m$ coarse and $v_l$ fine, first let $l\to\infty$ at
fixed $m$. The limsup of the squared distance is at most
$e_*-E(r_m,i_m)+2\varepsilon_{i_m}\to0$. Comparing any two late
terms through a third arbitrarily late one proves the Cauchy property.

At retained endpoints $N_s$ choose $m(s)\to\infty$ sufficiently
slowly that all prefix pairings of $v_1,\ldots,v_{m(s)}$ and the first
$m(s)$ functions in the preceding countable list are within $1/m(s)$
of their limits. On the interval between consecutive **retained**
endpoints set $g=v_{m(s)}$. Since the previous retained prefix is
negligible, prefix pairings of $g$ with each fixed test converge to
the limits of the pairings of $v_m$ with that test. These latter limits
exist by Cauchy–Schwarz and the Cauchy property. Likewise the mean
square of $g$ tends to $e_*$. Hence all distances used below exist,
$\|g-v_m\|_{2,\mathbf N}\to0$, $0\le g\le1$, and $z=f-g$ has zero
limiting mean and $\langle g,z\rangle_{\mathbf N}=0$.

**3. All intermediate scales and all frequency tests.** Take
$H^\pm_s=\lfloor K^-_sR_s^x(\log R_s)^{\pm1}\rfloor$ on a tail.
For fixed rational $q<x<r$,

$$
K^-\prec T_q\prec H^-\prec H^+\prec T_r\prec K^+ .
$$

Fix any intermediate $H$. For arbitrary accuracy choose $m$ large
enough that $\|g-v_m\|_{2,\mathbf N}+\varepsilon_{i_m}$ is below that
accuracy. Use $P_{r_m,i_m}$. Both $\Gamma$ tests hold off a proportion
$o(1)+O(H/T_{r_m})$, counting starts outside the last original shell
and starts whose $n+[H]$ crosses a block end, including the last
endpoint. For each fixed $w,C$, a forbidden distance necessarily lies
in $(1/T_r,1/T_q]$ eventually. Its upper limiting proportion is at most
$D_{\alpha,w}(q)-D_{\alpha,w}(r)$, since $N-H+1\sim N$.
Let $q,r$ approach $x$ on opposite sides. This gives zero, and a finite
union gives $W_{s,C}$ for the chosen polynomial.

Use **$H'=H^-$**. For fixed $q<x,j$, the limsup of the average of
interval $u^2$ norms of $z_{q,j}$ at $H'$ is at most $\varepsilon_j$
by complete $q$ blocks plus $O(T_q/H')$ end loss and negligible
starts outside the last original shell. Passing to $z$ adds at most
$\|g-g_{q,j}\|_{2,\mathbf N}$ by counting each site at most $H'$
times and using Cauchy–Schwarz. This cost can be made arbitrarily
small. At fixed $m,q$, (1) gives

$$
\limsup_{j\to\infty}\|v_m-g_{q,j}\|_{2,\mathbf N}^2
\le E(q)-E(r_m,i_m)+2\varepsilon_{i_m}.
$$

Take $m$ large, $q$ close to $x$ from below and then $j$ large.
This order controls $d_{i_m}\varepsilon_j$. The average for $z$
therefore tends to zero, and so does its averaged interval $U^2$ by
the proved comparison. This is (iii) on an actual auxiliary sequence.
The same bounds, decomposition and auxiliary sequence work for every
intermediate choice. No diagonal extraction over those choices occurs.

### Checklist verdicts and dependency reading for I

- **Quantifiers and scope.** Fails in the source at (8.14) for allowed
  slowly separated bounds. The independent proof retains all sequences,
  one common subsequence and every intermediate choice. No almost-all
  statement is upgraded to all. The three exceptional sets stay explicit.
- **Circularity and termination.** No use of the target or an equivalent
  statement. No induction assumes termination. The finite projection
  iteration has bounded increasing energy, and the countable extraction
  uses only finitely many conditions at each stage.
- **Model and convention changes.** Fails for the unsupported limits in
  (8.19)–(8.23). The independent argument realizes a function on the
  integers and gives actual limits and the auxiliary scale. There is no
  axiom-system classification or assertion of novelty requiring comparison
  of model classes. The relevant entailments from finite models are proved.
- **Finite and statistical overreach.** None. No probabilistic heuristic,
  correlated sample or finite test is used for a universal conclusion.
  The projection estimates are deterministic.
- **Uniformity.** Fails in the printed family, including the use of
  precision indices in (8.23). In (1) complexity depends only on accuracy.
  The two limit indices are ordered explicitly. The frequency tests are
  for fixed $C$ and the chosen finite dimension.
- **Extremal conclusions.** No sharp constant or attained scale optimum
  claimed. The Fourier supremum is over all real frequencies and the
  bounds hold in its normalized units. No interchange of a limit and
  that supremum is required.
- **Consequences and composition.** Fails in the printed proof at the
  scales, pairings and final geometric-sum inference. The replacement
  proves the boundedness and realization needed for the decomposition,
  all three structure tests, zero mean, orthogonality and smaller-scale
  uniformity. The finite inventory of terms is supplied by the projection
  construction.
- **Computation.** Inapplicable. There are no numerical enclosures, caps,
  phase windows or harness legs requiring failing inputs.
- **Reproduction.** Inapplicable. No rerun or coverage claim and no
  gate or cached generator is used.
- **Source and verdict fidelity.** The supplied transcription agrees
  with AR p. 55 and §8.1. The proof errors and source reading limits
  above apply. No verifier quotation was supplied. Verdict words are
  written in full.

No native claim or ledger row is consumed, including by the consequence
sentences. There is no pending standing to assume. I checked the finite
specialization of Tao by proof, proved the comparison independently,
and checked the intermediate AR arguments at the depth stated above.
The unrelated ergodic representation results are unused. The new proof
does not validate the printed proof.

## II. Scale choice and its applications to Problem 335

### Restatement

Let $A,B\subseteq\mathbb N$ have ordinary densities $\alpha,\beta>0$
and $C=A+B$ have ordinary density $s=\alpha+\beta<b^*(C)$.
Use actual residue supports $R_q(E)$ and
$b^*(E)=\inf_{q\ge1}|R_q(E)|/q$. Set $\delta_E=b^*(E)-d(E)$,
$\Delta=b^*(C)-s$. In the irrational passage assume both input
densities irrational. In the macroscopic passage assume
$0<\min(\delta_A,\delta_B)\le\Delta$ and fix the source's positive
integer $M$. These extra restrictions are unnecessary for the scale
and count deductions themselves. The target problem's full
characterization is outside this claim.

Every sequence of positive prefix lengths going to infinity has a
subsequence $N_k$ with $N_{k-1}/N_k\to0$ and a single integer sequence
$1\prec H\prec N$ dominating the ordinary prefix discrepancies of all
three sets through $2N_k$ or $3N_k$ by a factor tending to infinity.
It may be taken good for the required indicators, in fact for both at
every fixed positive integer ambient multiple $L N_k$. In the profile
case the same subsequence has locally uniform limits $F_{E,r}$ of

$$
F_{E,r,k}(t)=\frac M{N_k}
\#\{x\in E:x\le\lfloor tN_k\rfloor,\ x\equiv r\bmod M\}
$$

with $N_k\sup_{[0,T]}|F_{E,r,k}-F_{E,r}|=o(H_k)$ for each fixed
$T>0$, every $E=A,B,C$ and every residue $r$. The limits are
nondecreasing and 1-Lipschitz. Their derivatives lie in $[0,1]$
almost everywhere, vanish off the actual supports and average over
$r$ to $d(E)$ almost everywhere.

At each fixed $L$ both orientations have common good starts on
$[L N_k]$ except for $o(N_k)$ points. There are highly divisible
moduli $Q=(1+o(1))H_k$, with the trims, prefix augmentation and
one-sided modular containment error below. A good start and its modulus
can precede the choice of an external subset of $[H_k]$. The trimmed
sets may depend on that choice. After thinning, for almost every $t>0$
the central start $\lfloor tN_k\rfloor$ is eventually good on each
applicable fixed compact. At common positive Lebesgue points of the
derivatives the normalized residue counts in all windows of length
$(1+o(1))H_k$ with start $\lfloor tN_k\rfloor+O(H_k)$ converge to
the corresponding derivatives. For almost every pair $t,u>0$ the
pointwise conclusions hold at $t,u,t+u$.

### Premises and reading depth

I checked the following five supplied mathematical passages through
their count and common-start deductions, with the proof checks below.
The relative paths are in the external revision identified above.

1. `paper/notes/local_deficit_compensation_20261110T2246Z.md`, lines 5–13.
2. `paper/notes/local_inverse_gluing_20261110T2312Z.md`, lines 5–9.
3. `paper/notes/irrational_input_classification_20261110T2322Z.md`, lines 19–21.
4. `paper/notes/periodic_summand_global_gluing_20261111T0007Z.md`, lines 31–41.
5. `paper/gluing-details.md`, lines 11–15.

The overview agrees on ordinary densities, actual supports and the
error ratios. Indeed $R_q(C)=R_q(A)+R_q(B)$ in the cyclic group by
choosing the two representatives independently. Thus $\gamma=b^*(C)$
with no attainment needed. The supplied Problem Statement asks which
positive-density pairs have $d(A+B)=d(A)+d(B)$. No existence of the
density of an arbitrary sumset is assumed outside this hypothesis.

The scale input is precisely Theorem 8.7 as restated and independently
proved in Part I. The following AR v1 literature statements are taken
as external premises per the assignment. I checked their statements
and application, including the passage in §9.5. This is not a review
of the full proofs behind the cyclic inputs.

- AR (4.2), pp. 16–17, and Theorem 4.7. For every $\eta>0$ there is a
  $\delta(\eta)>0$ independent of the finite abelian group $G$ and
  $X,Y\subseteq G$. Removing fewer than $\eta|G|$ elements from each
  gives $X',Y'$ with fewer than $\eta|G|$ sums outside
  $X+_{\delta(\eta)}Y=\{h:|X\cap(h-Y)|>\delta(\eta)|G|\}$.
  I read the removal reduction, without verifying Green's lemma.
  Its solution count is initially only $\le\delta|G|^2$ where the
  quoted lemma requires strict inequality. Taking half the supplied
  threshold suffices.
- AR Theorem 9.1, p. 62. For $d(X)>0$, rapid ambient sequence $P$,
  $1\prec H\prec P$ and a good scale for $1_X$, there are vanishing
  errors and highly divisible $H_k\le Q_n\le(1+o(1))H_k$ for shell
  starts $P_{k-1}<n\le P_k$. For any $Y\subseteq[H_k]$ and all but
  $o(P_k)$ starts it gives trims from $(X-n)\cap[0,Q_n)$ and $Y$
  losing $o(Q_n)$ each, and at most $o(Q_n)$ modular sums outside
  $(X+Y-n)\cap[0,Q_n)$. Its further all-residues property requires
  a prefix of a set meeting every residue class. This extra premise
  is not used. I checked §9.5 from 9.9 and 4.7 for the consumed clauses.
- AR Theorem 9.9, pp. 70–71, under the same $X,P,H$ hypotheses,
  puts all but $o(P_k)$ starts and the choice of $Q_n$ **before**
  every $Y\subseteq[H_k]$. For some $\delta_k,\epsilon_k\to0$, the
  $\delta_k$-popular modular sums outside the indicated actual set
  number at most $\epsilon_k Q_n$ for each such $Y$. High divisibility
  means $\min\{m\ge1:m\nmid Q_n\}\to\infty$. I read the supplied proof
  for the quantifier interface only. I do not derive the uniform
  convolution premise of that proof. In particular, the printed
  $|G_s|\ge 1-o(N_s)$ on p. 71 alone would not furnish the required
  good set. The precise exceptional-set statement of 9.9 is assumed.

Ordinary real analysis used here consists of compact diagonal
extraction, absolute continuity and almost everywhere differentiation
of Lipschitz functions on intervals, Lebesgue differentiation for
locally integrable functions, countable subadditivity and Fubini on
bounded rectangles. These are standard mathematical inputs. No
separate literature proofs of them were inspected.

### Three weakest steps rederived

**1. Prefix control, profiles and simultaneous scales.** For each $E$
put $D_E(j)=|E\cap[j]|-jd(E)$ with $D_E(0)=0$. For fixed $T$,
$\max_{0\le j\le TN_k}|D_E(j)|=o(N_k)$ because for any $\epsilon>0$
the tail is bounded by $\epsilon j$ while the finite initial maximum
is fixed. A rapid subsequence always exists by demanding each next
length be at least $k$ times its predecessor. For the local versions
use the maximum of the three errors through $2N_k$ or $3N_k$.

For the macroscopic version the lattice count on an interval gives
$0\le F_{E,r,k}(t')-F_{E,r,k}(t)\le t'-t+2M/N_k$ for $t'\ge t$.
Since $F(0)=0$, extract common convergence at nonnegative rationals.
A finite rational mesh on each compact and this inequality give
uniform convergence there to nondecreasing 1-Lipschitz limits.
The mean over $r$ of the limits is $td(E)$ by the ordinary prefix
bound. Differentiate this finite sum on a common full-measure set.
A missing literal residue gives an identically zero profile.

For integer $j\ge3$ let $e_k(j)$ be the maximum of the ordinary
errors through $jN_k$ and the $N_k$-scaled uniform profile errors
on $[0,j]$. For each $j$ fix increasing thresholds beyond which
$e_k(j)\le N_k/j$. Take $j(k)\to\infty$ slowly enough to meet these
thresholds. With $e_k=e_k(j(k))$ (or only the local maximum),
$K^-_k=\lceil\sqrt{N_k(1+e_k)}\rceil$ gives
$1\prec K^-\prec N$, $e_k=o(K^-_k)$. Merely exceeding the errors
by an additive amount would be insufficient. The lower and upper
sequences in passage 1 are **input** bounds. The theorem can narrow
them.

Enumerate the required pairs $(X,L)$, $X=A,B$ and $L\ge1$. Start
with $(K^-,N)$ and apply Part I on the current subsequence with ambient
length $L N_k$, using the previous output bounds as the next input.
The upper bound is eventually at most $N_k\le L N_k$. At stage $j$
go far enough on its subsequence that all first $j$ pairs of bounds
are nested at that index, the original index exceeds the previous one,
and the innermost ratio exceeds $4(j+1)^2$. The floored geometric
mean then exceeds all corresponding lower bounds by a factor at least
$j$ and lies below each upper bound by at least that factor.
For each fixed stage the selected tail belongs to its subsequence.
Extend that tail of $H$ to the whole stage using floored geometric
means at omitted indices. Both ratios tend to zero in the required
directions. The universal property applies to this extension. Restrict
its decomposition, all its approximation and frequency tests and
its auxiliary scale to the selected tail. Finite initial indices do
not affect the limits. This proves common goodness without transporting
a single decomposition to a different ambient multiple. The one-
and two-indicator cases of passages 1–3 also follow from the finite
version. Irrationality plays no role here.

For every relevant window of integer length $Q\sim H_k$ with both
prefix endpoints controlled, subtraction costs at most twice the
maximum discrepancy, hence $o(Q)$ uniformly. This includes starts
up to $N_k$ with the $2N_k$ cutoff and up to $2N_k$ with $3N_k$,
and every fixed enlargement with the compact diagonal. Uniformity
is over lengths with a common vanishing relative tolerance.

**2. Common starts and the strongest attack.** I tried choosing an
external subset adversarially at each start. A statement with a bad
set depending on that subset would allow a different obstruction at
every start. A union bound over $2^{H_k}$ subsets would fail. Theorem
9.1 alone in its displayed order is insufficient for this inference.
Theorem 9.9 supplies just the stronger order in (9.5). For either
indicator $X$ the input $P_k=L N_k$ has the required rapid growth,
$H_k=o(P_k)$ and positive ordinary density for $X$. Fix a good $n$
and its $Q$ from 9.9. Write $U=(X-n)\cap[0,Q)$. If $H_k=Q$ and
$Q\in Y$, first delete this one endpoint from $Y$. The printed modular
notation has domain $[0,Q)$, while $[H_k]$ includes $H_k$. Apply
(9.5) to the reduced subset. The actual target only grows on restoring
the original $Y$, and the extra trim costs $1=o(Q)$. This avoids any
convention at the endpoint.

Choose $\eta_k=1/j$ with $j\to\infty$ so slowly that
$\delta_k\le\delta(1/j)$ and $\sqrt{H_k}\ge j$, using tail thresholds
for each $j$. No monotonicity in the removal theorem is needed.
Apply 4.7 in $\mathbb Z/Q\mathbb Z$ to $U$ and the reduced $Y$.
The higher-threshold popular set is contained in the lower-threshold
one, including at equality with the strict $>$ convention. Hence
at most $(\eta_k+\epsilon_k)Q$ trimmed sums miss the original actual
target. This proves the needed form of (9.6) with uniform tolerances.
Only the trims may depend on $Y$. For $Y=B\cap[H_k]$ the target lies
in $(C-n)\cap[0,Q)$. Counts for the trimmed sets are
$(\alpha+o(1))Q,(\beta+o(1))Q$ by step 1 and $H_k/Q\to1$.
The difference estimate is one-sided. It says nothing about whether
every point of the actual window has a modular representation.

For a shifted external $A$ window in the reverse orientation, use
$Y=(A-a)\cap[1,H_k]$. Dropping offset zero from a window starting
at $a$ loses at most one point. Changes of its upper endpoint by
$o(H_k)$ cost $o(H_k)$ input points. The target for these external
points is contained in $C-(a+n)$. No estimate for all sums created
by restoring an arbitrary dropped point is required. The trims can
be chosen afresh after the shift is selected.

For the ordinary prefix augmentation choose nondecreasing
$J_k\to\infty$ with $J_k\le\sqrt{H_k}$, for instance by taking tail
minima of the integer square roots. For each fixed cutoff on moduli
there are finitely many actual residues of $A,B$ with a fixed positive
representative each. Their maximum is finite. Take a cutoff $D_k$
increasing slowly enough that the representatives lie in $[J_k]$.
Adjoin the prefix side's representatives or its whole initial segment
through $J_k$. A new sum with offset $x\in[0,Q)$ and $1\le y\le J_k$
is either actual or has $0\le x+y-Q<J_k$. Thus the union of new
errors costs at most $J_k$, and the normalized count changes by at
most $J_k/Q$. This also justifies the error allowance in §9.5,
since $\eta_k Q\ge\sqrt{H_k}$ with the choice above. Every required
actual residue is now present, and there are no other residues. For
divisors of $Q$ the assertion survives reduction modulo $Q$. Each
fixed modulus divides $Q$ eventually by high divisibility.

Intersect the good starts for the two orientations, allowing different
moduli. Their two exceptional counts are $o(L N_k)=o(N_k)$ for fixed
$L$. The previous prefix of length $L N_{k-1}$ can all be charged
as bad. If moduli are desired even for the discarded shell starts
as in 9.1, take the least multiple of $j!$ at least $H_k$ with
$j\to\infty$ and $j!\le\sqrt{H_k}$. The extra length is $o(H_k)$
and the required divisibility holds. This gives the asserted coverage of
$[L N_k]$. No growing-$L$
uniform bound or common modulus across orientations is claimed.

**3. Almost every central start and all comparable nearby counts.**
For each fixed $L$ write $B_{k,L}$ for the discarded starts, including
the previous prefix. Thin again so that
$(|B_{k,L}|+1)/N_k\le2^{-k}$ for $L\le k$ on the relabeled indices.
Keep the old good sets on those indices. The preimage under
$t\mapsto\lfloor tN_k\rfloor$ of the bad starts and zero in $[0,L]$
has measure at most this ratio. The measure of any tail union is at
most the sum of its bounds, which tends to zero. Intersect over $L$.
This is the first Borel–Cantelli argument without independence.

At a common positive Lebesgue point $t$ put $p=\lfloor tN_k\rfloor+
O(H_k)$ and take integer $Q\sim H_k$. Let $I_k$ have endpoints
$(p-1)/N_k$ and $(p+Q-1)/N_k$. They lie in a fixed compact and give
the exact prefix subtraction for $[p,p+Q)$. For $v=F'_{E,r}$,
absolute continuity gives

$$
\frac{M}{Q}\#(E\cap[p,p+Q)\cap(r+M\mathbb Z))
=\frac{1}{|I_k|}\int_{I_k}v(y)\,dy+o(1).
$$

The error is at most $2N_k\sup|F_{E,r,k}-F_{E,r}|/Q$.
Enclose $I_k$ in a symmetric interval about $t$ of radius
$O(H_k/N_k)$ with length ratio bounded independently of $k$ for
each fixed offset bound. Its mean of $|v-v(t)|$ tends to zero,
so the same holds on $I_k$. The derivative is the density normalized
within a residue, with factor $M$. The count divided only by $Q$
converges to $v(t)/M$. Goodness of the shifted starts is unnecessary.
At a right Lebesgue point at zero the count proof also works for
positive starts with a one-sided enclosing interval. No good-start
claim at zero is needed. For a null exceptional set $Z$ and fixed $t$,
the set of $u$ with
$t+u\in Z$ is null by translation. Fubini on bounded rectangles and
a countable union prove the assertion for $t,u,t+u$, also excluding
the two coordinate exceptional sets. This says nothing about the
goodness of a neighboring integer in place of $\lfloor(t+u)N_k\rfloor$.

### Checklist verdicts and dependency reading for II

- **Quantifiers and scope.** Survives. The scales are shared for
  every fixed integer $L$. Starts have exceptional sets separately
  for each $L$. Almost every central point remains an almost-everywhere
  conclusion. Uniform counts for nearby shifts require no additional
  good starts. The density, gap, irrational and fixed-modulus assumptions
  are recorded above.
- **Circularity and termination.** Survives. No classification is used
  to obtain the profiles. Each nested stage is finite and uses a new
  instance of the scale theorem, with the previous bounds verified.
  Neither termination nor the desired diagonal is presumed.
- **Model and convention changes.** Survives. Actual sums give the
  target and residue supports. Endpoint removal, wrap errors, shifts
  and residue normalization are accounted for. No relaxed model replaces
  an integer conclusion. Classification by axiom-system model classes
  is inapplicable. The needed entailment uses (9.5) with its quantifiers.
- **Finite and statistical overreach.** None. No finite sampling,
  independence assumption or heuristic density argument occurs.
  Bad-set summability suffices even for correlated events.
- **Uniformity.** Survives. The compact cutoff and nested scales give
  fixed-compact and fixed-$L$ limits without a rate common to all $L$.
  Removal errors are uniform over external subsets, the divisor cutoff
  can grow slowly, and the differentiation bound depends on the fixed
  offset allowance.
- **Extremal conclusions.** No attainment or sharpness is asserted.
  The residue ratios agree separately for each modulus before taking
  infima. The count discrepancies are bounded in the exact units
  $N_k\sup |F_{E,r,k}-F_{E,r}|/H_k$ of the application.
- **Consequences and composition.** Survives for all five scale
  passages within scope. Finite representative sets are realizable,
  window counts use both endpoints, and common starts precede adaptive
  input choices. The claim of finite labels in the fourth passage
  requires subsequent classification and is expressly excluded.
- **Computation.** Inapplicable. No numerical bracket, cap, periodic
  sampling or harness with a potential failing input occurs.
- **Reproduction.** Inapplicable. No rerun command, coverage count,
  cached check or generator is used.
- **Source and verdict fidelity.** The overview and notes use the
  scale clauses checked in the printed Definition 8.6. I verified the
  mathematical content, not HTML line numbering. The displayed
  9.1 and the stronger input from 9.9 have been distinguished. No
  prior verdict is quoted. Verdict words are written in full.

No native ledger premise or pending local standing enters the
application. The logical order is the finite bounds, the independent
proof of I, then II with the specified external cyclic premises.
The arithmetic and measure arguments here do not imply those external
theorems.

### Verdict and grading boundary

**refutation-failed** for the stated scale selection, common-start
and moving-count application on the specified external premises.
Theorem 8.7 is supplied by the separate proof in Part I. If reliance
were confined to the printed proof of 8.7, the application would lack
that justification. For the adaptive-subset conclusion I specifically
rely on the common good set of Theorem 9.9 and uniform Theorem 4.7,
as in §9.5. No resolution of Problem 335 as a whole follows from
this review. These are mathematical findings only. Grading and any
acceptance of the separate proof require independent judgment.
