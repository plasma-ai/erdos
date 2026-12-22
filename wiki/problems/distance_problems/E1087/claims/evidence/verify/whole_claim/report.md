---
name: problems/distance_problems/E1087/claims/evidence/verify/whole_claim/report
title: "Problem 1087 — independent review of the written proof"
desc: |
  Review for Problem 1087. The written proof covers Lemma 2.1, its grid
  estimate and Theorems 2 and 1. The review excludes the Lean development and
  the sharper logarithmic question.
created: 2026-12-22T04:01:42Z
updated: 2026-12-22T04:01:42Z
---

# Problem 1087 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), charged in a fresh,
isolated context to refute the entire argument. I had no role in constructing
the proof or preparing the extraction, and had not built on it. The frozen
subject is dated 2026-12-22 at 03:47:28 UTC. I examined it on 2026-12-22 UTC.

**Subject.** I checked the exponent question for unrestricted finite sets of
distinct planar points, with a repeated distance allowed on incident edges and
each qualifying four-set counted once. The scope includes both bounds of Lemma
2.1, its grid estimate, the marked-apex estimate of Theorem 2 and both
conclusions of Theorem 1. The local texts are the supplied sections of

- `wiki/problems/distance_problems/E1087/_index.md` (Statement) and
  `wiki/problems/distance_problems/E1087/claims/2026_12_12_howe_et_al.md` (Claim)
- `library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/`,
  the statements in `theorem_1.md`, `lemma_2_1.md` and `theorem_2.md`.

I read the frozen extracts of these paths in `subject.md`. The mathematical
argument is W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer, *Repeated
distances in planar four-point sets*, 12 December 2026,
[paper/Proof.tex](https://github.com/Ghuffy1/erdos-1087/blob/f71c1c7f6772d55f3c9d67a0206aa3445d3d70fc/paper/Proof.tex),
with the
[corresponding PDF](https://github.com/Ghuffy1/erdos-1087/blob/f71c1c7f6772d55f3c9d67a0206aa3445d3d70fc/paper/Proof.pdf)
as the printed reference. I read the supplied TeX as text, original lines
8–25, 52–56, 58–72, 75–81, 90–94, 96–694 and 724–727. I use the source section
and equation numbers below. Printed page references for this paper follow the
supplied concordance.

**Reading and exclusions.** I was allowed only the frozen packet. I read
`verification.md`, `subject.md`, all of the proof extract `howe.tex`, the two
DLMF formulas and all pages supplied for the five PDF sources listed under
Premises. These short filenames identify the readings in the extraction. The
durable source identifiers and locators are given here. I used the texts as
supplied, with no change to any input and no consultation of the live
repository, earlier assessments, private work, other communications about the
mathematics or online material. I received no excluded content. I did not
check the extraction against a remote copy. All independent checks are
mathematical and recorded below. There is no computation, code, or rerun
dependency.

## Restatement

For each positive integer $n$, maximize over all $n$-element subsets $P$ of
$\mathbb R^2$. Write $f(n)$ for the largest number of four-subsets on which
two **different** unordered pairs have equal Euclidean length. Count the
subset once even for several equalities. The pairs may overlap. This maximum
is the least universal bound in the question. Write $M(n)$ for the largest
number of choices of an apex $x$ and an unordered two-element base $\{y,z\}$
disjoint from $x$, with equal legs to $x$. Equilateral triples count three
times and a collinear midpoint triple once. No separation or general position
hypothesis enters.

For every $n\ge4$ the claim is

$$
 \frac{n-3}{12}M(n)\le f(n)\le (n-3)M(n)+n(2M(n)+n(n-1)).
$$

There is an absolute $c_0>0$ with $M(n)\ge c_0 n^2\log n$ for all sufficiently
large $n$. For each real $\epsilon>0$ there is a configuration-independent
$C_\epsilon$ with $M(n)\le C_\epsilon n^{2+\epsilon}$, and an integer
$N(\epsilon)$ with $f(n)<n^{3+\epsilon}$ for **every** $n\ge N(\epsilon)$.
Finally $\log f(n)/\log n\to3$.

## Proof checks

### Counting, sharpness in the exponent and strictness

The two attainable count sets are nonempty subsets of finite sets of integers,
bounded by $\binom n4$ and $3\binom n3$ respectively. Thus maxima exist
without compactness of configurations. A shell of $k$ points contributes
$k(k-1)/2$ wedges, also half the sum of $k-1$ over its ordered legs (§1, pp.
1–2). This keeps the apex marked throughout.

In §2, Lemma 2.1 (pp. 2–3), I counted incidences of a wedge and a containing
four-set. Each wedge has $n-3$ extensions and each four-set has at most
$4\binom32=12$ such incidences. Using a wedge maximizer gives the lower bound,
while on an arbitrary set the extensions bound the incident-edge case from
above. For the remaining case, the four endpoints of disjoint equal-length
oriented segments determine the subset. Extra pairs, including a segment
paired with itself, only increase the upper count. For each positive distance
$d$, squaring $\sum_x r_x(d)$ and applying Cauchy–Schwarz gives at most
$n\sum_x r_x(d)^2$. Summing uses $\sum r_x(d)=n(n-1)$ and
$\sum r_x(d)(r_x(d)-1)\le 2M(n)$. This proves (1), including $n=4$, without
assuming the same set maximizes both quantities.

I tested the grid count against exchanging the legs. Their vector sum is
$2tw$, so the gcd of its coordinates gives $2t$ and then the positive
primitive $w$. The norm of the difference gives $2s|w|$ independent of order.
Orthogonality gives equal positive lengths, and $s>0$ prevents coincidence. At
an apex at least $m/4$ from the boundary, the maximum coordinate displacement
$(s+t)R\le m/4$ keeps both endpoints in the $m$ by $m$ grid. For dyadic
$2\le D\le m/16$, the shell $D/2<R\le D$ contains $3D^2/4$ positive integer
vectors before removing common divisors. A union bound over divisors costs at
most $D^2\sum_{d\ge2}d^{-2}$. Positivity of the remainder also follows
directly from

$$
 \sum_{d\ge2}d^{-2}<1/4+\sum_{d\ge3}1/(d(d-1))=3/4.
$$

Each survivor supplies at least $(m/(16D))^2$ choices by rounding down
$m/(8R)\ge2$. Disjoint ranges, $\gg m^2$ interior apices and
$m=\lfloor\sqrt n\rfloor$ give $\gg m^4\log m\gg n^2\log n$ for all large $n$.
Extra distinct points preserve existing choices.

With Theorem 2 at $\epsilon/2$, (1) yields
$f(n)\le(3C_{\epsilon/2}+1)n^{3+\epsilon/2}$ for $n\ge4$. Choose the threshold
so $n^{\epsilon/2}>3C_{\epsilon/2}+1$. The lower side of (1) gives
$f(n)\gg n^3\log n$, hence eventual positivity and a log-ratio inferior limit
at least 3. Taking all $\epsilon>0$ bounds the superior limit by 3. This
deduction needs only Theorem 2 and the counting lemma.

### From a counterexample sequence to the two laws

In §3, (2)–(5), failure of Theorem 2 gives an unbounded ratio at one fixed
$0<\delta<1$ since $3\binom n3$ handles larger exponents. Take successive
records above one. All subset sizes $m\le n$ then have count at most
$W_0(m/n)^{2+\delta}$, where $W_0=M(n)=hn^2$ and $h\ge n^\delta$. The
algebraic transfer preserves the record count, as checked below. For a fixed
$m$-set, union with a uniform $m$-subset of the entire configuration, allowing
overlap. For a wedge already meeting it, the worst case needs two prescribed
sites, of probability $m(m-1)/(n(n-1))$ for $m\ge2$. For two or more hits the
worst probability is $m/n$. The expected total is at most
$W_0(2m/n)^{2+\delta}$ even if $2m>n$. Division gives (2). Enlarge one site to
two for $m=1$, and the empty case costs zero.

Each base has one perpendicular bisector. Each reflected pair off that line
admits every center on it, including a midpoint. Thus the line contributes
$k_\ell b_\ell/2$ and $\sum b_\ell\le n(n-1)$. The ordered pairs of different
centers on lines with $k_\ell\ge2$ give
$\sum k_\ell\le\sum k_\ell(k_\ell-1)\le n(n-1)$ over those lines. Removing a
site preserves the product of the remaining centers and remaining complete
reflected pairs on each kept axis. Removing an axis never recurs. There are
finitely many sites and axes, so pruning terminates. The total incident degree
is $3W_0$. Thus the original high-degree sites number at most $3n/B$ and cost
$O(B^{-\delta})W_0$ by (2). When a group falls below $t=n^{\delta/2}$, charge
$t$ times the original opposite size. In the charge to centers, the current
center count is at least $t\ge2$ eventually. The total axis cost is
$O(tn^2)=o(W_0)$. If $s$ is the fraction deleted, the remaining wedges are at
least $(1-\zeta-s/4)W_0$ and at most $(1-s)W_0$. This forces $s\le4\zeta/3$
and $W_r\ge(1-2\zeta)W_0$, avoiding collapse of the retained configuration.

On $Q$, size $N\asymp n$, a uniform full wedge and a random endpoint induce
the shell law $q_0$ with shell weights $\binom{k_e}2/W_Q$. A retained wedge
gives the axis product in (3) because each reflected pair supplies two
endpoints. The support groups are disjoint. Restriction followed by
normalization gives $q\le2q_0$. Both marginals of each law are $O(\sigma)$ by
the degree cap, and retained minimum degree gives
$\xi=(q_X+q_Y)/2\asymp\sigma$ since every incidence contributes at least
$1/(4W_r)$. An internal leg requires two hits, giving
$q_0(C^2)\ll a^{1+\delta}$ for $a=|C|/N$. Squaring the endpoint fraction on
shells centered in $C$ counts internal wedges plus at most $|C|^2/2$ extra
under the numerator bound in (4). This gives $O(a^{2+\delta}+a^2/h)$ after
normalization.

For a cut with $a\le1/2$, put $s_C=|C|/n$. The retained degree sum is at least
$s_CW_0/4$, and internal wedges consume at most $3s_C^{2+\delta}W_0$. For
$a\le24^{-1/(1+\delta)}$ this leaves at least $s_CW_0/8$ incidences, at most
two per crossing wedge. For larger $a$, $1-a^{2+\delta}-(1-a)^{2+\delta}$ has
a positive minimum on the closed remaining interval. Choose $\zeta$ below one
quarter of that minimum before fixing $B$ and then large $n$. Each crossing
wedge contributes at least $1/(4W_r)$ in either direction after
symmetrization. This proves (5) with a uniform constant.

### Arithmetic and integrability

In §4, (6)–(8), real coordinates in the initial embedding make both $Z_j$
injective. Nonzero differences stay nonzero at every embedding. Factoring
squared distances gives the constant depth sum $h_e$ for each shell, also at
embeddings where the coordinates cease to be conjugates. Only finitely many
finite places matter. For each nonzero difference use an integer polynomial
with nonzero leading and constant coefficients. Outside primes dividing these
coefficients neither modulus above one nor below one is possible by the
ultrametric inequality. There are finitely many places over each excluded
prime.

At a complex place the shift construction is consistent under reduction modulo
each smaller side and uniform at every fixed side. For displacement
$(a_1,a_2)$ of length $R$, the two fractions of shifts giving sharing multiply
to $\prod_i(1-|a_i|/s)_+$. Coarsening eventually gives sharing almost surely
by the separation bound $\sqrt2R/s$. Side lengths below $R/\sqrt2$ cannot
share. For **any real** threshold $v$, the event $\Delta_j\ge v$ tests sharing
at the largest side at most $Re^{-v}$. Its ratio to $R$ has a common law by
uniform logarithmic phase, and the rotated direction is independently uniform.
This proves the common mean needed in (8). The upper error is bounded by
$\log\sqrt2$ and the lower tail at $-u$ costs at most $2\sqrt2 e^{-u}$ for
$u>0$. No pairwise independence across the configuration is needed.

A giant has giant ancestors. Below the minimum distinct depth the complement
is empty, above the maximum there are only singletons. For distinct points the
difference between the sharing and giant-ray indicators integrates to
$d_j-M_j$. Expanding $(1-\mathbf1_O(x))(1-\mathbf1_O(y))-1$ gives (7) with
**both** occurrences if the giant complement $O$ duplicates a cell. Finite
extrema have finite grid first moments for each configuration. The product
formula and common error mean make $L^*-S^*(x)-S^*(y)$ constant off the
diagonal, and its $\pi$-average is $W_2-2A$. Thus tests by fixed signed laws
of mass zero pair $S^*$ with their summed marginals. Averaging over $y\ne x$
gives $0\le W_2+(N-2)(S^*(x)-A)/(N-1)$, so $S^*(x)\ge A-2W_2$ for $N>2$. These
finite identities never subtract divergent diagonal integrals. For $|C|\ge2$
the exact ratio $\pi(C^2)/a^2=(1-1/|C|)/(1-1/N)$ lies in $[1/2,1]$.

## Weakest steps

### 1. Keeping the axis mark through a change of level

In §§5–6, Propositions 5.1 and 6.1 (pp. 7–10), I tried to concentrate the
weighted leg law on tiny cells, with a different reflected level for each
source. Fix the axis weights and tilt each conditional law before choosing a
hierarchy. Each atom is at most $3/t$. Conditioning two draws of weights $s_i$
to differ changes the marginal to $s_i(1-s_i)/(1-\sum s_i^2)$, a relative
$O(1/t)$ change. For cell masses $u,v$, the same-side probabilities differ
from $u^2,v^2$ by $O(u/t),O(v/t)$. The signed combination $R=D_1+D_2-2uv$ has
mass zero and after axis averaging has summed marginal $O(\sigma/t)$. Hence
$|\mathcal I\mathbb E_\ell R|\ll A/t$ and
$\mathcal I\mathbb E_\ell(D_1+D_2)\ll\mathcal W$ by (8). The pointwise error
$O((u+v)/t)$ alone would be unsafe on the infinite singleton rays.

For $a<\tau$, giant complements cost $O(\tau^\delta A)$ by (4). For shell mass
$p_e\ge\lambda$, $\widetilde q\le18q_0$ and $p_e\le p_e^2/\lambda$ give (11),
charging $a^2$ only for cells with at least two sites. For the remaining
actual cells $U$, fix the realized grids. For a shell point of depths $d,d'$
the two exceptional intervals in (12) have lengths

$$
 (h_e-H_\nu-d-d')_+,\qquad(d+d'-h_e-H_\nu)_+ .
$$

They vanish at finite places. Their summed mean is $O(e^{-H/2})$ by
integrating the grid tails. If $V_-$ is nongiant, its mass plus the missed
fraction exceeds $1/2$, so multiplying that sum by $2\lambda$ dominates $p_e$.
Reflecting $r$ at fixed shell charges the first term to
$O(\lambda\mathcal I q_0(C^2))=O(\lambda\mathcal W)$. If only $V_-$ is giant,
the two levels straddle the source's unique exit and cost $O(\lambda H)$ in
total. For $V_+$ giant with $y$ inside, the second exceptional interval
applies. Here the mark can always be discarded before using domination because
the retained events after dropping restrictions depend only on the leg and the
hierarchy.

For $V_+$ giant with $y$ outside, make $r'=h_e-r+H_\nu$ **per marked pair**.
With $\ell,y,r'$ fixed, each possible source counted with $u\le\varepsilon$
belongs to an actual original cell containing $y$ of tilted center mass at
most $\varepsilon$. Such cells form a chain with a largest member if nonempty.
Even though $r$ varies with $x$, all sources together therefore cost at most
$\varepsilon$ under $\alpha'_\ell$. The conditional product now gives at most
$\varepsilon\beta'_\ell(O)$ for the new giant complement $O$. Axis averaging
and integration cost $O(\varepsilon A)$. No uniform density bound relative to
$\pi$ was used.

For $m=\max(u,v)\ge\varepsilon$ and $\varepsilon t$ large, diagonal
subtraction leaves the corresponding $D_i\ge m^2/2$, so
$R_-\ll (D_1+D_2)/(\varepsilon t)$. On $a\ge\tau$ the integrated error costs
$O(W_2/(\tau t))$ by $\mathcal I\mathbf1_{a\ge\tau}a\le2W_2/\tau$ once
$\tau N\ge2$. Else use $R_-\le2uv$ and the preceding estimates. With
$\varepsilon=\tau=n^{-\delta/4}$, $\lambda=n^{-\delta^2/8}$,
$H=\lambda^{-1/2}$, both inverse size terms are $n^{-\delta/4}$,
$\tau^\delta/\lambda=n^{-\delta^2/8}$,
$1/(h\lambda)\le n^{-\delta+\delta^2/8}$ and $\lambda H=n^{-\delta^2/16}$.
This proves the power saving in (10) using $|R|=R+2R_-$. Restricting to
$a\ge\eta$ absorbs the pointwise error at cost $O(W_2/(\eta t))$.

For untilted $q$ it remains to control $u>\varepsilon$ for the outside
endpoint. On complements of mass at most $\eta$, replacing $\beta_\ell(O)^2$
by $D_2$ costs only $O(A/t)$. Then $D_2\le |R|+2uv$ gives (14) by (4) and
(10). At original levels the first $\lceil\rho b_\ell\rceil$ endpoints in
giant exit order contribute at most $2D_1(\rho+1/t)/\varepsilon$. The ordering
may depend on the hierarchy because we bound this part pointwise before
integrating $D_1$. A later endpoint outside at the new level implies
$\beta_\ell(O)\ge\rho$, including tied exits except at null threshold levels.
For small $O$ use $\beta_\ell(O)^2/\rho$ after dropping the center condition.
For larger $O$, the original common cell lies within a maximal actual cell
smaller than $\tau N$. These maximal cells are disjoint and independent of the
axis. Their total $q$-mass on internal pairs is $O(\tau^\delta)$ by (4), and
the new levels have integrated length at most $A/\eta$. Each level change has
unit absolute Jacobian with its pair fixed. After $n\to\infty$ the additional
normalized costs are $O(\rho/\varepsilon+\eta^\delta/\rho+\tau^\delta/\eta)$.
Sending $\tau,\eta,\rho,\varepsilon,\lambda$ to zero in that order with
$H=\lambda^{-1/2}$ makes all costs vanish. This proves (13).

### 2. From tests of individual cuts to the uniform pair law

In §7, (15)–(18), the danger is that a small bound for each fixed test might
leave a large total across $N$ independent directions. I checked both the gap
and the count of directions that matter.

For $P=Np$ and $L=D-P$ on the uniform space, the quadratic form of $L$ is half
the $p$-mean squared difference. Integrating (5) over level sets of $g^2$ for
nonnegative $g$ supported on at most half of $Q$ gives
$\mathbb E_p|g(i)^2-g(j)^2|\gg\|g\|_2^2$. The sum factor $g(i)+g(j)$ has
second moment $O(\|g\|_2^2)$ by the marginal bound. Cauchy–Schwarz yields the
gap on these functions. Subtract a median for a general real $g$. The two
parts have disjoint supports, the sum of their energies is at most the
original energy by the sign of the cross term, and the sum of squared norms is
at least the variance. This gives the required inverse on uniform mean-zero
functions.

For sets of masses $a\le b$, the rectangle mass is bounded by both $Ca$ and
$Cb^{1+\delta}$ using the marginals and (4) on the union. The two bounds meet
at $a=b^{1+\delta}$, so their minimum is at most $C(ab)^u$ for
$u=(1+\delta)/(2+\delta)>1/2$. For $1/u<p_0<2$, integrating two level
indicators costs at most a constant times the product of $L^{p_0}$ norms since
$\int_1^\infty s^{-p_0u}\,ds<\infty$. This gives $P:L^{p_0}\to L^{p_0'}$.
Symmetry and the row bound give $P:L^1\to L^1$. Interpolating as checked below
multiplies the deficit of the reciprocal input exponent from one by
$1/(p_0-1)>1$. Begin with $1+e$ for arbitrarily small fixed $e>0$. Iterate
only until the output reaches $p_0$ or higher, then use the $p_0$ endpoint and
probability-space inclusions to reach $L^2$. For a fixed resulting $k=k(e)$,

$$
 \sum_i\|P^k(\sqrt N\mathbf1_{\{i\}})\|_2^2
 \ll_e N\big(N^{1/2-1/(1+e)}\big)^2 .
$$

This sum is $\mathrm{tr}(P^{2k})$ by self-adjointness. For fixed $r>0$
division by $r^{2k}$ bounds the number of eigenvalues of modulus at least $r$
by an arbitrarily small power of $n$. No uniform bound as $r\downarrow0$ or
$e\downarrow0$ is inferred.

For fixed $|g|\le1$, tilting the first factor by $(2+g)/(2+\alpha_\ell g)$
respects $[1/3,3]$. Subtracting twice the untilted discrepancy after
multiplication by the denominator gives
$\alpha_\ell(gf_C)-(\alpha_\ell g)\beta_\ell f_C$. The other tilt supplies the
other half of $\langle g,Lf_C\rangle$. Jensen and (10) give (15). On the unit
$L^2$ ball, truncation at $n^{\omega/4}$ costs $O(n^{-\omega/4})$ in $L^1$ and
$Lf_C$ is uniformly bounded. The normalized measure of $a\ge\eta$ is
$O_\eta(1)$. Squaring the error and scaling the bounded part give
$O_\eta(n^{-\omega/2})$. For arbitrary unit $g$, $g-(\sigma g)D\mathbf1$ has
zero mean and bounded norm. Testing by its bounded $L$-inverse gives (16)
since $\langle D\mathbf1,f_C\rangle=\xi(C)$.

With $v=f_C-\xi(C)\mathbf1$, $\langle v,Pv\rangle=q(C^2)-\xi(C)^2$. The
eigenvectors are fixed before integrating over cells. The large eigenvalues
contribute $O_\eta(n^{-\omega/2})$ per direction times $n^{o(1)}$, with
uniformly bounded operator norm. The rest cost $O_\eta(r)$ altogether by
Parseval. Taking $n\to\infty$ before $r\downarrow0$ proves (17) without
interchanging supremum and integral.

Conditioning two independent $\xi$ draws to differ changes the marginal
relatively by $O(1/N)$ and every square probability absolutely by $O(1/N)$.
The conditioned law $\pi_\xi$ dominates a fixed multiple of $\pi$ because
$\xi\asymp\sigma$. Its difference from $q$ has summed marginal $O(\sigma/N)$
and hence integrated difference $O(A/N)$ by (8). Subtracting the large-cell
comparison introduces only $o_\eta(\mathcal W)$, since that region has measure
$O_\eta(W_2)$. The small-cell integral of $\pi$ is therefore controlled by
(13) in the successive limits, proving (18). Monotonicity extends it to any
vanishing cutoff. Unconditioned squared masses were used only on the
large-cell region.

### 3. The bounded scale and the singular limit of the maps

For §10, (25)–(27), use the two families and (19) verified below. The
nonnegative complex-place local scales have weighted mean bounded by a
constant $C$ when $\mathcal W$ is bounded. Their weights sum to one, so at
least half the weight has scale at most $2C$. On that set some place has total
local variance for both families at most twice its vanishing global weighted
sum. The place can change with $n$ and have tiny individual weight.

By (7), the expected $\pi$-mean of $|i_j-M_j|$ is bounded by the local
overlap, twice the local mean potential and the bounded grid error. Setting
$m_j=\mathbb E_\pi i_j$ costs at most twice this bound by averaging over pairs
for each grid. Thus $U_j=e^{m_j}Z_j+b_j$ satisfies (25). For independent sites
the chance of separation above $R>1$ is at most $C'/\log R$ by conditioning on
distinctness. Center a fixed radius $R_0$ disk carrying at least half the mass
by averaging over the first site. Pairing it with the exterior of a radius
$R>2R_0$ disk bounds exterior mass by $2C'/\log(R/2)$. A disk of radius
$s<1/2$ has squared mass at most $1/N+C'/\log(1/(2s))$, retaining the
diagonal. After taking a common weak subsequence on the sphere, the open-set
inequality bounds limiting mass by the same upper bounds for open
neighborhoods of infinity and finite points. Sending $R$ up and $s$ down
excludes all atoms.

Pushing through the deterministic normalization shifts grid levels by $-m_j$.
It need not reproduce the random grid law. The variance integral is over all
levels. On a unit interval starting at $-\log s$ in normalized coordinates,
sides are between $s/(2e)$ and $s$, so uniformly at most $K(R,s)$ squares meet
the fixed disk. The absolute discrepancy on a giant equals that on its
complement. Cauchy–Schwarz bounds the integrated sum over the large
transformed occurrences by $\sqrt{K(R,s)V}$ for local variance $V$. Small
occurrences cost at most $(M+1)K(R,s)N^{-c}$ by average marginal domination.
In a test integral these sums are multiplied by the test supremum norm. The
two approximation errors inside squares are controlled by uniform continuity
on the sphere, and discarded squares by the exterior mass times
$(M+1)\|\varphi\|_\infty$. Take $n\to\infty$ at fixed $R,s$ before enlarging
$R$ and shrinking $s$. This gives (26) for projected subshells and incoming
components. Convexity restores conditional source laws, with omitted targets
costing $o(1)$ for each bounded test.

The joint laws in §10.3 have a weak subsequence on $S^4\times\mathcal P(S)^2$.
A countable dense test family in $C(S)$ and the mean absolute convergence
force both limit measure entries to be deterministic $\beta_j$. Such a family
can be obtained by interpolation on finite nets with rational values using
normalized continuous weights supported on small balls. Sampling the target
from its subshell gives the target marginals $\beta_j$. Conditioning on the
entire target label bounds the factorization error for a product of a
source-coordinate test and a joint target test by the latter's supremum times
the incoming discrepancy. Finite sums of such products approximate continuous
functions by the same finite-net construction in the source variable. Thus
**each** source coordinate separately is independent of the target pair. This
excludes both same-coordinate diagonals under the nonatomic limits, without
asserting independence of the two source coordinates.

The normalized constant product on every subshell implies its projected laws
are related by the displayed map in (27). For $t'=(a'-a)(b'-b)$ its matrix has
rows $(b,t'-ab)$ and $(1,-a)$ with determinant $-t'$. On the open finite
nondegenerate domain, continuity on compact parameter neighborhoods times the
sphere includes the pole and yields continuity of pushforward under
simultaneous parameter and measure convergence. Failure of the identity there
is open in the joint space and has zero prelimit mass. Portmanteau gives zero
limit mass. The domain itself has full limiting probability by the preceding
paragraph.

I tried to invalidate the collapse by making $b$ depend on $a$ and grow as
$a'-a$ shrinks. Restrict the target pair to a fixed bounded region of positive
probability. Almost every first target lies in the support of $\beta_1$ since
the sphere has a countable base. Independence gives positive mass there with
$|a-a'|<1/k$ for every $k$, so one can choose nondegenerate parameters
satisfying (27) at each $k$. Pass to a subsequence with
$a,a'\to a_*\in\mathbb C$ and $b\to b_*$ on the sphere. At finite $z\ne a_*$
the quantity $\theta=(a'-a)/(z-a)$ tends to zero. The map has value
$b(1-\theta)+b'\theta$. Even if $b\to\infty$ its modulus is at least
$|b|(1-|\theta|)-R|\theta|$ and tends to infinity. Hence the pointwise limit
is $b_*$ off a $\beta_1$-null set. Bounded convergence against continuous
sphere tests forces $\beta_2=\delta_{b_*}$, impossible even at infinity. This
excludes the bounded regime.

## Remaining proof checks

### Uniform families and their variance

In §8, retaining levels of the endpoint multiplicity counts each ordered
retained leg once for each mate before truncation. Losing levels of size below
$t$ costs at most $t\sum_e k_e\le tN^2=o(W_r)$ out of $2W_r$ total. Hence
$q'\le2q$ eventually, all subshell laws exclude their center and each retains
the constant product. A leg has at most $n$ mates, so
$q'(x,y)\ll n^{-1-\delta}$. Deleting targets of probability below
$n^{-1-\delta/4}$ costs $O(n^{-\delta/4})$. For each other target, conditional
source atoms are $O(n^{-3\delta/4})\le1/k_0$ eventually for
$k_0=\lfloor n^{\delta/2}\rfloor$. A law with that cap is a mixture of uniform
$k_0$-sets. Split along two fractional entries in both directions until one
hits a boundary in each branch. Each split reduces the fractional count and
one fractional entry alone is impossible by the integer total after scaling by
$k_0$. This avoids assuming uniform incoming neighbors. Both fixed families
have weights of total at most one, mean bounded by $M\sigma$ and sizes at
least $N^\gamma$ for fixed $0<c<\gamma<\delta/2$. Only the outgoing family
needs the circle equation.

In Lemma 8.1 (p. 12), for a uniform $k$-set $B$, $R_B$ has second marginal
$\sigma$ because its inside and outside branches assign masses $k/N$ and
$1-k/N$ uniformly within each part. For $k=N$ take just the inside branch. The
summed marginals of $P_B-2R_B+\pi$ cancel. Writing $p_B=b/k$ and $m=|C|$, the
first two square probabilities are $b(b-1)/(k(k-1))$ and
$p_B[(k/N)(b-1)/(k-1)+(m-b)/N]$. Thus the signed expression is

$$
 (p_B-a)^2+(2k/N-1)p_B(1-p_B)/(k-1)-a(1-a)/(N-1).
$$

Its integral vanishes by (8). Above $a=N^{-c}$, the averaged error integrates
to $O_M(N^{c-\gamma}W_2)$. Below or at the cutoff with $m\ge2$, the first
probability is at least $p_B^2/2$ if $b\ge2$ and the averaged cross
probability at most $Ma^2\le2M\pi(C^2)$. Apply (18) there. For $m=0,1$ all
three probabilities and the requested small-cell term vanish. This gives (19)
while avoiding integration of separated diagonal corrections.

### Unbounded scale

In §9, Lemma 9.1 (p. 12), suppose $\mathcal W\to\infty$ but
$W_2=o(\mathcal W)$ on a further subsequence. By $q'\le2q$, (13) and the
$O_\eta(W_2)$ measure of $a\ge\eta$, one gets
$\mathcal I q'(C^2)=o(\mathcal W)$. The local quantity $S(Y)=S_1(Y)+S_2(Y)$ on
one subshell is constant plus $L(x,Y)-\Delta_1-\Delta_2$ by (6)–(7). Two
independent targets conditional on the subshell hence have integrated mean
absolute difference $o(\mathcal W)$, including an $O(1)$ complex grid
contribution. Each has integrated mean at least $A-2W_2$, so the mean of their
**local** minimum is at least $A-o(\mathcal W)$.

In the opposite direction, the minimum of the two sums is at most the sum of
the four pairwise minima, by distributing each term of the smaller list
against the other list's total. For $s>0$ the event $S_j>s$ is being outside
the giant at $M_j-s$, up to threshold ties. Conditional independence and
$2ab\le a^2+b^2$ bound the integrated minimum by
$2\mathcal I_{\rm comp}\mathbb E_F\mu_F(C)^2$. On large complements use
$p_B^2\le2(p_B-a)^2+2a^2$ and (19). On small complements use (19) for at least
two hits, otherwise $p_B^2\le2N^{-\gamma}p_B$ costs $O(N^{-\gamma}A)$ by the
mean marginal. This totals $O(W_2)+o(\mathcal W)$, contradicting
$A\sim\mathcal W$. Failure of a positive lower fraction would give just such a
subsequence. Consequently $W_2\gg\mathcal W$.

By (18) choose fixed $0<d<1/4$ leaving $\gg\mathcal W$ uniform overlap on
$a\ge d$. Symmetric Lipschitz weights as in §9.1 preserve each occurrence
under complementation. They give
$\operatorname{Av}(\ell_1+\ell_2)\asymp_d\mathcal W$ by the lower overlap and
the $O_d(W_2)$ measure of $a\ge d/2$. Both discrepancies in (21) are invariant
under complement. On $a\ge d/4$ Cauchy–Schwarz with (19) gives
$o(\mathcal W)$. Else the only possible contribution requires $\nu(C)>d/2$,
hence either a discrepancy above $d/4$ or a small-cell mass above $2/k$
eventually. This proves (21) for both families.

In §§9.2–9.3 the original cells form a finite laminar family. Full and
singleton rays have zero weight eventually. Each proper cell's edge length is
its weighted duration and the extra root edge has length zero. For distinct
$x,y$, if a third point shares with $y$ strictly beyond their mutual depth,
its depth with $x$ equals the mutual depth. Interchanging $x,y$ gives the
negative tail by complementation, proving (22) by symmetry of $w$. The root
uses a single depth. For $z\ne y$ on the same subshell, subtracting the
reciprocal identities gives

$$
 i_{j'}(y,z)=h_e+i_j(y,z)-i_j(x,z)-i_j(x,y).
$$

For $z=y$ both tail indicators are one at every finite threshold, and $z=x$ is
excluded. For finite values the integral of the absolute indicator difference
is the absolute difference of the thresholds. Thus passing to grid depths
costs at most three mean absolute errors. The common additive shift leaves the
tail integral invariant. After place averaging this costs $O_d(1)$, and
replacing both subshell weights by uniform cut weights costs $o(\mathcal W)$
by (21), uniformly in the endpoints of each distance. This gives (23).

In §9.4 every coupling must cross each tree edge by at least the absolute mass
imbalance of its subtree. Matching common mass at leaves and then opposite
imbalances at each parent attains the sum since the root has no imbalance.
This formula is convex in the first law. The second term of (21) therefore
controls transport of the target marginal and the conditional sources to
$\sigma$, with omitted targets charged at most their mass times $\ell_j$
before averaging. For fixed hierarchy and target $Y$, take two independent
source draws from $\rho_Y$. Their distances to $Y$ differ in mean by at most
twice the mean error in (23) via the same opposite-tree root distance. Two
independent conditional transport couplings leave the replacement sources with
conditional law $\sigma^2$, independent of $Y$. Coupling the target separately
now gives $\sigma^3$ at cost at most the two source costs plus twice the
target cost. This pointwise inequality needs no measurable choice of optimal
couplings across grids. Averaging gives (24).

Finally, expanding $|u-v|=u+v-2uv$ for bits and centering in both variables
gives $-2\sum_B l_B g_B(X)g_B(Y)$, with $g_B=\mathbf1_B-\sigma(B)$. The
averaged conditional variance given $Y$ dominates the squared norm of this
doubly centered component. In the norm expansion a disjoint pair contributes
squared covariance $(\sigma(B)\sigma(C))^2$, and a nested pair contributes the
square of the smaller mass times the larger complementary mass squared. Each
is at least $(d/2)^4$ for positive-length edges, including equal cells. Hence
the expected square of the two-source distance difference is at least
$8(d/2)^4\ell_j^2$. Its magnitude is at most $\ell_j$, so its mean absolute
value is at least $8(d/2)^4\ell_j$, trivially also at zero length. Summing
over the coordinates and averaging contradicts (24). An unbounded sequence has
a diverging subsequence, and the bounded case was excluded above. This
completes Theorem 2.

## Strongest attack

I tried to break the proof at the passage from complementary levels to the
weighted small-cell bound, where the earlier paper can bound a leg by a
constant times a uniform pair but the new law can put much more mass on a
single leg. A direct estimate from the number of possible sources would fail.
In particular a tiny actual cell could contain almost the whole center group
on one axis, and different source-dependent changes of level could send many
such legs to the same new level. I tested both concentrations together,
including multiple axes for the same leg and simultaneous exits from the
giant.

The attack fails for two separate reasons. With small conditional center mass,
the chain bound applies *within* each marked product and therefore survives
both the level shifts and the sum of all marks. With large conditional center
mass, the early endpoints are charged at the original level to an integrable
distinct-center probability. The remaining endpoints force a large conditional
fraction outside the new giant. Its square is controlled by the already
established discrepancy on small complements. Large complements instead permit
a charge to the disjoint maximal original cells. This order matters. The power
saving for the negative part uses only the small-center test and the
distinct-center bound. It is available before the estimate for the remaining
endpoints needs it. The argument in Weakest step 1 therefore closes without
assuming (13) or (18).

## Premises

I found **no native L-claim consumed** in the statements, proof or
consequences. No ledger row needs a standing check or a prospective reading.
This is one written proof. Its internal order is the counting and grid
estimates independently, then (2)–(19), then the two alternatives for Theorem
2, and finally Theorem 1 using Lemma 2.1 and Theorem 2. The conditional
deduction printed in §2 does not enter the proof of Theorem 2. There is no
unresolved conditional hypothesis. I rely on ordinary elementary algebra,
Euclidean geometry, finite-dimensional spectral theory and standard
integration facts such as Tonelli, Cauchy–Schwarz, Jensen and bounded
convergence. The following identifies the specific external results and their
use. Unpinned editions have the packet's retrieval date of 2026-12-22 UTC.

- **OpenAI,
  [*The weak pinned planar distance theorem*](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf),
  23 September 2026.** I read `openai.pdf`, identified as
  `library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/openai_2026_weak_pinned_planar_distance_theorem.pdf`.
  Reading depth is **claims checked, proof partially verified**. Theorem 1.1,
  p. 2, bounds the supremum over $n$-sets of the proportion of distinct
  ordered pairs with $r_x(|x-y|)\ge n^s$ by $o(1)$ for every fixed $s>0$. The
  count includes $y$. This covers the introductory description and gives no
  stated rate for the first moment. It is not a premise for Theorem 2. In
  particular a vanishing exceptional fraction by itself leaves the size of its
  contribution uncontrolled. I compared §§3–7, pp. 8–26, with the
  reconstructed deductions, specifically (3.1)–(3.6), Lemma 4.1, Lemma 5.1,
  (6.1)–(6.14) and (7.1)–(7.6). The original graph in Proposition 2.2, (2.2)
  and (2.4), supplies density and subset bounds unavailable for these wedge
  weights. I did not transfer those bounds, (4.5), or its proof of the
  terminal contradictions. The arithmetic and off-diagonal variance identities
  were checked directly, the new small-cell comparison proved above, and both
  tree fluctuations and the limiting obstruction checked in the form used by
  Howe et al. This does not certify the separate graph extraction or the
  earlier paper as a whole.
- **NIST Digital Library of Mathematical Functions,
  [25.2.1](https://dlmf.nist.gov/25.2.E1) and
  [25.6.1](https://dlmf.nist.gov/25.6.E1), second value.** Reading depth is
  **claims checked** from `25.2.E1.tex` and `25.6.E1b.tex`. The defining
  series $\zeta(s)=\sum_{n\ge1}n^{-s}$ at $s=2$ and $\zeta(2)=\pi^2/6$ give
  the exact sum in §2 after removing $n=1$. The first extract carries the
  formula alone. The packet specifies $\Re s>1$, and convergence at two and
  the needed strict inequality independently follow from the telescoping
  comparison above. No derivation of the exact Basel value was supplied or
  required.
- **S. Kuhlmann,
  [*Real Algebraic Geometry Lecture Notes*, lecture 09](https://www.math.uni-konstanz.de/algebra/WS0910/Notes09.pdf),
  17 November 2009, p. 3, Theorems 3.1 and 4.1.** Reading depth is **claims
  checked, proof partially verified** from `kuhlmann-3.pdf`. The reduction of
  4.1 to 3.1 is immediate, and 3.1 invokes an earlier transfer result outside
  the extract. For two real closed extensions of one ordered field, a finite
  system over that field with comparisons $\ge,>,=,\ne$ has a solution in
  either exactly when it does in the other. In §3 the common field is
  $\mathbb Q$ and the extensions are $\mathbb R$ and its real algebraic
  subfield. Both are real closed, since positives have square roots and odd
  degree polynomials have real roots, algebraic over $\mathbb Q$ for algebraic
  coefficients. Impose positive squared distances for distinct labels and the
  actual signs of differences of squared distances between unordered pairs.
  Reversing a sign uses negation of the polynomial. No nonalgebraic threshold
  is transferred. The resulting finite list of algebraic coordinates and $i$
  generate a number field.
- **J. S. Milne,
  [*Algebraic Number Theory*](https://www.jmilne.org/math/CourseNotes/ANTc.pdf),
  version 3.08, 19 July 2020.** Reading depth is **claims checked, proof
  partially verified** from `milne.pdf`, printed pp. 111–112 and 137–138.
  Theorems 7.14–7.15 identify the places (one per prime ideal, real embedding
  or conjugate pair of nonreal embeddings) and give $\prod_v\|z\|_v=1$ for
  $z\in K^\times$. Lemma 7.16(a) gives finiteness over a fixed rational prime.
  Lemma 8.6 raises the extension of the base normalized modulus to the local
  degree to obtain the normalized value for a finite separable local
  extension. At $v\mid p$ the extension is of $|p|_p=p^{-1}$, and
  characteristic zero gives separability. At a complex place the normalized
  value is the squared modulus. Taking logs in Theorem 8.8 and dividing by
  $[K:\mathbb Q]$ yields exactly the weights of §4. Since $i\in K$ all
  embeddings occur in nonreal conjugate pairs, giving archimedean weight one.
  I checked this conversion and the reduction of 8.8 through Proposition 8.7
  to the rational formula 7.13. I rely on the stated place and local-field
  results where their proofs reach beyond these pages.
- **O. Tamuz et al.,
  [*Graduate Real Analysis A Lecture Notes*](https://www.tamuz.caltech.edu/teaching/ma110a/lecture_notes.pdf),
  Caltech, 2023, §5.3 by E. Ma and Z. Chen, Theorem 5.13, p. 71.** Reading
  depth is **claims checked** from `tamuz-71.pdf`, which includes only the
  start of the proof. On sigma-finite spaces a linear map bounded at ordered
  exponent pairs has norm at most $M_0^{1-v}M_1^v$ at reciprocal exponents
  interpolated with parameter $0<v<1$. The finite uniform spaces and the same
  matrix at both endpoints satisfy the hypotheses. Positivity gives
  $|Pf|\le P|f|$ also for complex tests. With endpoints $(1,1)$ and
  $(p_0,p_0')$ in §7.1, input reciprocal $1-b$ means $b=v(1-1/p_0)$, and
  output reciprocal is $1-v/p_0=1-b/(p_0-1)$ as used above.
- **O. van Gaans,
  [*Probability measures on metric spaces*](https://pub.math.leidenuniv.nl/~gaansowvan/jancol1.pdf),
  Delft seminar notes, winter 2002–2003.** Reading depth is **claims checked,
  proof partially verified** from `van-gaans.pdf`, pp. 7, 9, 10 and 15.
  Theorem 3.2(d) gives $\mu(U)\le\liminf_i\mu_i(U)$ on open sets for weakly
  converging Borel probabilities. This also follows by increasing continuous
  lower approximants to $\mathbf1_U$ using distance to the complement.
  Theorems 4.1–4.2 give the Prokhorov metric and equivalence of its
  convergence with weak convergence on separable metric spaces. Proposition
  5.3 gives compactness of the probability space over compact metric $X$.
  These apply first to the sphere and then to the finite product with its
  probability spaces, again compact metric and separable. The extract does not
  contain the complete compactness or metrization proofs. In the proof of 4.1
  on pp. 9–10, shrinking open enlargements of a Borel set intersect in its
  **closure**. For example $(0,1)$ in $\mathbb R$ gives $[0,1]$. The printed
  general-set equality needs restriction to closed sets. Closed sets suffice
  both to determine equality of probabilities and for the closed-set
  convergence inequality there. No general-set equality enters §10.

## Checklist

| Audit item | Finding for the lemma, Theorem 2 and Theorem 1 |
| --- | --- |
| Quantifiers and scope | Survives. All configurations are covered by the extremal reduction. The counting inequalities hold from four, the lower construction for all large orders, the strict upper bound eventually for each fixed exponent. Both sides of the limit were checked. The almost-all assertion in the earlier paper is only context. |
| Circularity and termination | Survives. The record property concerns actual maxima, without any assumed rate. Pruning, component splitting, norm iteration and tree matching have finite decreasing inventories or explicit growth to a fixed threshold. Neither alternative assumes the four-set upper bound. |
| Model and convention changes | Survives. The apex, unordered base and distinct-label requirements persist through the segment counts, transfer and sampling. Conditioning excludes infinite diagonal contributions. Coupling and the open-set argument justify the transitions from averaged objects. No axiom-system classification or claim of a new model-class extension is involved. |
| Finite and statistical overreach | Survives. The grid gives an explicit lower construction. No finite trial supplies an upper bound. Probabilities are exact finite laws or specified grid expectations. Independence is conditional where needed, and correlated grid errors require only their separate tails. |
| Exceptional sets and uniformity | Survives. Deletions, discarded levels, incoming exceptions, threshold ties, null grid events, diagonals, poles and mass at infinity were accounted for. Constants may depend on fixed $\delta$, pruning choices and indicated cutoffs. They are independent of the configurations and field degrees. The limits in (13), (17), (18) and (26) are taken in the stated order. |
| Extremal conclusions | Survives. Both maxima exist as integers, possibly on different configurations. I checked wedge counts, four-set counts, strict absorption and the logarithmic ratio in their own units. No matching logarithmic upper bound follows. |
| Consequences and composition | Survives. The retained axis products, actual shell containment, size bounds and mean marginals needed by later steps are proved before use. The weighted comparison does not assume the earlier theorem's graph bounds. Both alternatives contradict the same putative record sequence. |
| Computation, numerical brackets and failing inputs | Inapplicable. There is no numerical routine, certificate, phase window, computational search, harness leg or stopping cap on which a mathematical conclusion rests. |
| Reproduction and caches | Inapplicable. There is no rerun instruction, computed coverage claim, stored gate output or generator to verify. The derivations are given directly here. |
| Source and verdict fidelity | The mathematical statements match the supplied definitions and theorem text. The cited earlier theorem is used only at its actual frequency strength. The local remark about the sharper open question is outside the supplied proof's conclusions. I did not verify its historical attribution or current research status. Verifier quotations and standing text are excluded from this review. Verdict words are written in full. |

## Verdict and limits

**refutation-failed** for the supplied written proof of Lemma 2.1 including
the grid estimate, Theorem 2 and both conclusions of Theorem 1. The exponent
question in Problem 1087 is answered affirmatively under the stated
repeated-distance convention. The warranted bounds are $n^3\log n\ll f(n)$
and, for each $\epsilon>0$, $f(n)<n^{3+\epsilon}$ eventually, with logarithmic
limit 3. This review supplies no $O(n^3\log n)$ upper bound. It is a
mathematical assessment of the specified text using the external results at
the depths above. It makes no formal verification, publication-status, grade
or tier assertion.
