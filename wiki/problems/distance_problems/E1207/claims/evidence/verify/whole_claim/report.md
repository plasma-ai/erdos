---
name: problems/distance_problems/E1207/claims/evidence/verify/whole_claim/report
title: "Independent review of the planar power saving in Problem 1207"
desc: |
  Review for Problem 1207. The planar bound counts collinear midpoint triples.
created: 2026-12-22T04:28:29Z
updated: 2026-12-22T04:28:29Z
---

# Independent review of the planar power saving in Problem 1207

***

## Subject and independence

I am a fresh adversarial reviewer (GPT-6), independent of authorship and
grading. I received the isolated reading packet and a charge to refute the
result. I did not help construct the proof or rely on earlier assessments.

The freeze is dated 2026-12-22 04:18:11 UTC. I examined the supplied text on
2026-12-22, with this report dated 04:24 UTC. The native subject is the
Statement of `wiki/problems/distance_problems/E1207/_index.md` and the Claim
of
`wiki/problems/distance_problems/E1207/claims/2026_07_06_lee_pohoata_zhu.md`,
as extracted in `subject.md`. The scope is the planar upper bound with equally
spaced collinear triples forbidden, including the uniform repeated-distance
theorem and its proof.

I read only the authorized packet, in full. It contains `subject.md`,
`verification.md`, `lpz.pdf` (all eight pages), `alo.pdf` (pp. 5–7), `hmr.pdf`
(pp. 1–9), `mil.pdf` (the supplied three pages, printed 78–80) and `poh.pdf`
(pp. 5–7). I used these fixed copies as supplied. I made no changes to them
and saw no change during review. I had no author discussion, prior reports,
outside search, repository lookup or other excluded exposure. The independent
work below is mathematical. There is no computational claim, code or rerun
step.

## Restatement

Let $\mu(A)$ be the largest number of **ordered** pairs of distinct points in
$A$ at one positive Euclidean distance. There are absolute $b>0$ and
$0<\delta<1$ such that for every positive integer $n$ one can choose **one**
$n$-point planar set $P$ for which

$$
  \forall A\subseteq P,\quad m=|A|\ge2
  \quad\Longrightarrow\quad
  \mu(A)\ge b\,m^2/n^{1-\delta}.
$$

The distance may depend on $A$. The construction takes $n$ points from a grid
obtained by applying one real embedding to two copies of a symmetric box of
algebraic integers. The field degrees grow with $n$.

For all sufficiently large $n$, the same choice of $P$ forces each subset of
size at least $n^{1-\delta}$ to contain three distinct points with two equal
distances from one of them, allowing a smaller common positive $\delta$ if
needed. This includes a collinear midpoint and its two endpoints. Thus the
largest universally guaranteed size $P_2(n)$ of an isosceles-free subset
satisfies $P_2(n)\lesssim n^{1-\delta}$, and $P_2(n)<n^{1-c}$ eventually for
each fixed $0<c<\delta$.

## Weakest steps and independent derivations

### 1. The real tower and simultaneous splitting

There is a genuine notation issue in the opening of Proposition 4. In
`hmr.pdf` pp. 1, 3 the allowed ramification set consists of **finite** places.
Substituting the displayed set containing $\infty$ literally is outside that
convention. Even a convention allowing ramification at infinity would fail to
force reality. Here is the specialization of the cited proof with the required
real condition explicit.

Take $T=\{3,5,7,11,13,17\}$ and $G=G_T^{\{\infty\}}$ of `alo.pdf` p. 5. Its
field $M$ is the maximal pro-2 extension of $\mathbb Q$ unramified outside $T$
with the real place split. Every finite subfield is totally real. All places
in $T$ have odd norm and are tame for this pro-2 extension. The threshold in
`hmr.pdf` p. 3 for $\mathbb Q$ and this nonempty $T$ is $2+2\sqrt{1+0+0}=4$.

The quadratic subfields are $\mathbb Q(\sqrt a)$ with $a>1$ a squarefree
product of primes in $T$ and $a\equiv1\pmod4$, since ramification at 2 is
excluded. The parity of the number chosen from $3,7,11$ imposes exactly one
linear constraint on six binary choices. Hence $G$ has generator rank 5. The
relation bound on `alo.pdf` p. 5 with splitting set just $\{\infty\}$ gives at
most 5 relations. Even the weaker strict inequality $r<25/4$ would give
$r\le6$. This uses the group with the real place already split.

In a minimal free pro-2 presentation $F\to G$, every relator has depth at
least two because the generators are independent modulo the Frattini subgroup.
Thus the initial relation series at $t=2/5$ is bounded above by

$$
  1-5t+6t^2=-1/25.
$$

For $j=0,1,\ldots$ take $H_j$ to be the image of the Zassenhaus subgroup
$F_{5+j}$. It is open and normal. The fixed field $M^{H_j}$ is finite Galois
over $\mathbb Q$, as is its compositum with $\mathbb Q(i)$. Choose a new
rational prime $q_j$ splitting completely there, omitting $2,T$ and all
earlier choices. It is $1\bmod 4$, because $-1$ has a square root modulo it.
Its Frobenius in $G$ belongs to $H_j$, so a representative has a lift of depth
at least $5+j$ in $F$. Only the primes must be distinct. The auxiliary $i$
enters the prime selection and never enters the real tower.

Quotient by the closed normal subgroup generated by all these Frobenii. The
lifts add no degree-one relations, give only finitely many new relations at
any one depth, and increase the series at $t$ by at most

$$
   \sum_{j\ge0}t^{5+j}=\frac{32}{1875}<\frac1{25}.
$$

The resulting presentation still has negative value. By `hmr.pdf` Theorem 1.4
the quotient is infinite. This proves infinitude **after all cuts together**.
Each selected prime is unramified and has trivial Frobenius in the quotient,
hence splits completely at every finite level. The choice only needs
finite-extension splitting, never a density assertion for the infinite field.

Any finite subfield $K$ of $M$ lies in a finite Galois 2-extension therein. At
$\ell\in T$ the ramification indices are powers of 2 and tame. The
discriminant exponent is
$\sum_{\mathfrak p\mid\ell} f_{\mathfrak p}(e_{\mathfrak p}-1)\le[K:\mathbb Q]$.
Thus $D=\prod_{\ell\in T}\ell$ bounds every root discriminant independently of
the cuts. In the infinite quotient, each open subgroup remains infinite and
has a nontrivial finite 2-group quotient, hence an open subgroup of index two.
Iteration gives nested fixed fields $K_i$ of degrees $2^i$ starting with
$\mathbb Q$. Normality in the full group is unnecessary. Splitting descends
from each finite normal closure. This proves all three assertions of
Proposition 4 in a single tower.

### 2. From the lattice to a bound valid under maximal overlap

Write $d=[K:\mathbb Q]$, $\Delta=\Delta_K>0$, and $B(X)$ for the integers of
$K$ whose $d$ real conjugates all have absolute value at most $X$. The
embedding matrix of an integral basis has Gram matrix the trace pairing, hence
absolute determinant $\sqrt\Delta$. A nonzero integral ideal $I$ gives a
sublattice of index $N(I)$, so the covolume becomes $N(I)\sqrt\Delta$.

For $X>0$, average the lattice count in a translate of $[-X/2,X/2]^d$ over a
fundamental cell. The translates of the cell tile space up to null boundaries,
so the mean is $X^d/\sqrt\Delta$. Subtract one lattice point of a translate
attaining at least the mean from **all** its points, including itself. This
gives that many distinct points in $B(X)$. For $X=0$ the lower bound is zero.
Thus the proof also covers $0\le X<1$, beyond the stated $X\ge1$ range of
`poh.pdf` Lemma 3.2.

If $z\ne0$ is a difference of two elements of $I$, then $(z)\subseteq I$. Its
index in the ring is $|\prod_\sigma\sigma(z)|$, by the determinant of
multiplication, and is a multiple of $N(I)$. Some coordinate has absolute
value at least $N(I)^{1/d}$. Disjoint half-open cubes of that side around
points of $I\cap B(X)$ fit in a cube of side $2X+N(I)^{1/d}$. This proves both
bounds in Lemma 5, in particular

$$
 |I\cap B(X)|\le (1+2X/N(I)^{1/d})^d.
$$


Choose distinct split primes $p_1,\ldots,p_k$ as above and put
$Q=\prod_i p_i$. The ideal $(Q)$ is squarefree with $d$ distinct factors of
norm $p_i$ for each $i$. For $A\subseteq B(X)^2$, suppose $X\ge Q$ and
$m=|A|\ge2Q^d$. Fix $\iota_i^2=-1$ in $\mathbb F_{p_i}$. At each of the $kd$
factors independently choose a sign $\epsilon_{ij}$. Each sign vector gives a
map on $\mathcal O_K^2$ by reducing $x-\epsilon_{ij}\iota_i y$ at all factors.
This map is onto by the Chinese remainder theorem already with $y=0$, so its
kernel has $Q^d$ cosets. If the cosets contain $n_s$ points of $A$, the number
of ordered distinct pairs in the same coset is

$$
   \sum_s n_s^2-m\ \ge\ m^2/Q^d-m\ \ge\ m^2/(2Q^d).
$$


Count incidences between pairs and sign vectors. A counted difference $(x,y)$
has $r=x^2+y^2\in Q\mathcal O_K\cap B(8X^2)$, by the congruences and the
coordinate bound $2X$. If both signs work at a factor $\mathfrak p$, odd
characteristic implies $x,y\in\mathfrak p$, hence $r\in\mathfrak p^2$. The
converse is unnecessary. Put
$w(r)=\#\{\mathfrak p\mid(Q):r\in\mathfrak p^2\}$. A pair costs at most
$2^{w(r)}$ incidences. Under any one real embedding, distinct points stay
distinct and $r$ becomes their positive squared distance. Injectivity and
uniqueness of the positive square root preserve the multiplicities exactly.
Thus

$$
 \frac{2^{kd}m^2}{2Q^d}
 \le \mu(A)\sum_{r\in Q\mathcal O_K\cap B(8X^2)}2^{w(r)}.
$$


The weight counts **ideal** divisors $\mathfrak a\mid(Q)$ for which
$r\in Q\mathfrak a$, since each factor of $(Q)$ occurs once. Even $r=0$ on the
upper side gives the correct $2^{kd}$ choices. The sum equals
$\sum_{\mathfrak a\mid(Q)}|Q\mathfrak a\cap B(8X^2)|$. Now
$N(Q\mathfrak a)=Q^dN(\mathfrak a)$ and $QN(\mathfrak a)^{1/d}\le Q^2\le X^2$.
Lemma 5 bounds the sum by

$$
 \left(\frac{17X^2}{Q}\right)^d
 \sum_{\mathfrak a\mid(Q)}N(\mathfrak a)^{-1}
 =\left(\frac{17X^2}{Q}\prod_i(1+1/p_i)\right)^d .
$$

Division gives $\mu(A)\ge(m^2/2)(\prod_i[2p_i/(p_i+1)]/(17X^2))^d$. Since
$d\ge1$, the factor $1/2$ outside is at least $2^{-d}$. The absolute constant
$1/34$ **inside** the power in Lemma 6 works.

### 3. All sizes, all subsets and the strict threshold

Fix the primes once so that $\prod_i[2p_i/(p_i+1)]/34\ge2D$. Every factor is
at least $5/3$, and $D$ is fixed before this choice. Write $C=100Q^2$. For
every $n\ge C$ there is exactly one power of two $d$ with $C^d\le n<C^{2d}$.
Consecutive intervals meet at their half-open endpoints. Set
$X=n^{1/(2d)}\sqrt D\ge10Q$. The lower bound gives
$|B(X)|\ge X^dD^{-d/2}=\sqrt n$, so **any** $n$ points of the embedded box
square work in what follows.

Set

$$
 u=\frac{\log 5}{\log C},\qquad v=\frac{\log 2}{2\log C},
 \qquad \delta=\min(2u,v)>0 .
$$

Here $1/2-u>0$ and $C^{1/2-u}=2Q$. If $m\ge n^{1/2-u}$, then
$m\ge(2Q)^d\ge2Q^d$. Lemma 6 gives

$$
 \mu(A)\ge m^2(2D/X^2)^d=m^2\,2^d/n
 > m^2/n^{1-v}\ge m^2/n^{1-\delta}.
$$

The strict step follows from $n<C^{2d}$. For $2\le m<n^{1/2-u}$, already
$m^2/n^{1-\delta}<1\le\mu(A)$. For $1\le n<C$ take any $n$ points, for
instance from a sufficiently large grid. The single constant
$b=C^{-(1+\delta)}$ works for all orders since
$m^2/n^{1-\delta}\le n^{1+\delta}$ and the case $n=1$ is vacuous.

At any fixed positive distance the simple graph on an isosceles-free subset is
a matching. Two different neighbors of a vertex would witness the forbidden
triple, even when antipodal. Hence $\mu(A)\le2\lfloor m/2\rfloor\le m$. For
$n\ge C$ and $m\ge n^{1-\delta}$ the strict estimate above gives
$\mu(A)>m^2/n^{1-\delta}\ge m$, a contradiction. Even from only the bound with
constant $b$, one obtains $m\le b^{-1}n^{1-\delta}$ and can shrink the
exponent to force an exact threshold. Thus Corollary 3(2) does not require
rounding a hidden constant to one.

The minimum over planar $n$-point sets of their maximum free subset sizes
exists because the sizes belong to a finite nonempty set of integers. It is at
most the value on this $P$, giving the desired upper bound. For each
$0<c<\delta$, $n^{\delta-c}$ eventually exceeds any fixed multiplicative loss.

## Strongest attack

I tried to force complex embeddings or destroy infinitude by the simultaneous
splitting requirements. Choosing separate finite towers for longer lists would
not supply a common bound $D$ or the required degree sequence. The explicit
real group and convergent bound on the entire added relation series in step 1
defeat that attack. The literal place list in the citation still needs the
convention explained there.

I also tested the heuristic that the signs are nearly disjoint. Take $m=2Q^d$,
$X=(m-1)Q$ and $A=\{(jQ,0):0\le j<m\}$. All ordered distinct pairs lie in
**every** sign class. This disproves disjointness as a general premise. Every
resulting $r$ is divisible by $Q^2$, so step 2 charges the full $2^{kd}$
overlap. The proof uses that bound and survives this example.

## Checklist

1. **Quantifiers and scope — survives.** The intervals cover all large
   integers and the small ones have a uniform bound. A single $P$ handles all
   its subsets, including size two. No exceptional set or limit claim enters.
   Only the triangle threshold is eventual.
2. **Circularity — survives.** The group and lattice inputs are independent of
   planar multiplicities. At every prime-selection step only finitely many
   exclusions have accumulated. The series bound proves the final quotient
   infinite without assuming it.
3. **Model and conventions — survives with the stated readings.** The real
   splitting condition is explicit. A single embedding preserves equality of
   squared distances in both directions. Ordered counts, distinct points and
   collinear midpoints are accounted for. There is no classification of axioms
   or certificate systems to check.
4. **Finite and statistical overreach — survives.** Lattice averaging is an
   exact integral, and the coset estimate is deterministic. No sample,
   independence heuristic, limiting relaxation or finite experiment proves a
   universal claim.
5. **Uniformity — survives.** The tower and $D$ precede the primes. Then
   $Q,C,u,v,b$ are absolute and independent of $n,A$. The only infinite series
   used for the cuts has an explicit convergent majorant.
6. **Extremal conclusions — survives.** We bound the maximum free cardinality
   on a witness set in points, then take a minimum. Ordered counts cost two
   per edge. There is no assertion of sharpness.
7. **Consequences and composition — survives.** Steps 1–3 supply the degree,
   splitting, box capacity, multiplicity, threshold and strict eventual power
   bound in order. The source assumptions are given below. No inference uses
   the other two parts of Corollary 3.
8. **Computation — inapplicable.** All inequalities are symbolic. No numerical
   enclosure, cap, period window, test harness, failure exit or finite
   computational certificate is used.
9. **Reproduction — inapplicable.** There are no rerun claims, cached gates or
   generators. The derivations and counterexample to disjointness are included
   here.
10. **Source and verdict fidelity — survives within scope.** The source states
    the ordered convention, the collinear convention and the attribution on
    pp. 1–3. The precise grid and citation qualifications are recorded below.
    No other review was supplied or quoted. Verdict words are spelled out.

## Premises and reading depth

There are no consumed native L-claims, pending ledger dependencies or batch
citations in the supplied mathematics. No live ledger access was needed or
made. The proof uses ordinary number-field, ideal, finite-field and Galois
theory. The following are the external boundaries.

- `lpz.pdf`, arXiv:2607.05374v1, pp. 1–3, Theorem 2 and Corollary 3(2), pp.
  4–7, Proposition 4, Lemmas 5–6 and the proof of Theorem 2. Read completely.
  I verified the assigned proof and deduction at the interfaces above. Other
  applications and historical claims have no role in the proof.
- `alo.pdf`, arXiv:2605.20695v1, pp. 5–6. Proposition 2.3 supplies a totally
  real tower with bounded root discriminant and infinitely many common
  completely split $1\bmod4$ primes. I checked its proof by the modified
  cutting argument, including the degree refinement. On p. 5 the generator and
  relation statements concern the maximal pro-2 extension split at infinity
  with ramification allowed only at the indicated odd primes. I checked the
  rank calculation and tame discriminant bound. I use the displayed
  relation-rank bound with no extra finite splitting conditions as a
  **statement checked** external input. The underlying relation theorem cited
  there is not in the packet and its proof was not checked.
- `hmr.pdf`, arXiv:1901.04354v1, pp. 3–6, 8–9. Theorem 2.8 gives an infinite
  pro-$p$ subextension with infinitely many completely split primes in the
  tame setting when the generator rank exceeds $\alpha_{K,S}$. The
  correspondence with print Theorem 4 comes from `alo.pdf` p. 6. I checked the
  proof in the required specialization using the open normal filtration, the
  image of its free-group terms and the additional-relations argument of
  Proposition 1.10(ii). The openness statement on p. 4 and Theorem 1.4 there
  are **statements checked**. The latter requires positivity on $0<t<1$ of the
  relation series for a finite group with a minimal generator presentation and
  finite counts per depth. I did not verify their cited background proofs or
  inspect the print edition. No conditional density bound on p. 9 is used.
- The identity-class case of Chebotarev is expressly supplied in `subject.md`.
  Only infinitely many completely split primes in each finite Galois
  compositum are needed. Independently, take an integral primitive element of
  that compositum with minimal polynomial $f$. Infinitely many primes divide
  some nonzero value of $f$. Otherwise, for their product $R$ and
  $B=f(a)\ne0$, the nonconstant integral polynomial $f(a+BRt)/B$ is $1\bmod R$
  and has values of absolute value greater than one, impossible. Outside the
  discriminant, a root modulo such a prime forces Frobenius to fix one
  conjugate since the conjugates reduce distinctly. That conjugate generates
  the Galois field, giving complete splitting. This verifies the needed
  existence statement without assuming a density in the infinite extension.
- `mil.pdf`, Algebraic Number Theory v3.08 as supplied, Proposition 4.26,
  printed pp. 79–80. I verified the full-lattice and covolume argument for
  nonzero integral ideals in the totally real case. The complex-place factor
  is absent. `poh.pdf`, arXiv:2606.13619v1, pp. 5–6, Lemma 3.2, bounds
  $|B(X)|$ between $X^d/\sqrt\Delta$ and $(2X+1)^d$ for $X\ge1$. I verified
  its proof and derived the extension in step 2. No other box estimate is
  assumed.

## Verdict and grading

**refutation-failed** for Theorem 2, the assigned supporting results and the
planar power saving under the specified convention. The real place must be
imposed as a split place separately from the finite tame set in the cited
argument. The supplied sources suffice for that specialization.

The word “grid” describes the ambient construction. Page 7 takes an arbitrary
$n$-point subset. A literal requirement that the set be the entire symmetric
box square would be false already at $n=2$, since zero and the pairs $\pm z$
make the box size odd, and the square has that size squared. Similarly,
“repeated” here measures multiplicity and does not require two distinct
unordered pairs in a two-point subset.

The paper explicitly makes the attribution to the 1980 conjecture on p. 3. The
original text and the website’s own wording were unavailable and are not
certified here. On a line, equality of distances to two distinct neighbors is
exactly the midpoint condition. This review makes no determination of the
general-dimensional estimate, other applications or independent grading.
