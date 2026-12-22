---
name: problems/additive_bases/E0336/claims/evidence/verify/whole_claim/grade
title: "Problem 336 — independent grade of the written proof review"
desc: |
  Grade of the whole written proof review for Problem 336.
created: 2026-12-22T06:05:09Z
updated: 2026-12-22T06:05:09Z
---

# Problem 336 — independent grade of the written proof review

***

**PASS.** I accept the **refutation-failed** verdict in [the complete
report](report.md) for the frozen mathematical argument.

**Grader.** Independent mathematical grader (GPT-6), examined on
2026-12-22 at 05:39:56 UTC. I had a fresh isolated assignment and no
role in writing the proof or the review. I read only the supplied
statement and inputs, proof, verification contract and report. The
independent reviewer (GPT-6) records a separate fresh context, no part
in constructing or previously using the proof, the exact allowed and
actual reading, and no excluded communication, search or observed
revision. The supplied extraction and attacks support that account. I
found no evidence of contamination.

## Subject and contract

The freeze is 2026-12-22 at 05:31:34 UTC. The review records examination
at 05:35:05 UTC that day. The assessed texts are

- `wiki/problems/additive_bases/E0336/_index.md`, Statement, lines 24–33.
- `wiki/problems/additive_bases/E0336/claims/2026_07_15_snyder.md`, Claim,
  lines 31–40.
- All 369 lines of the proposed snapshot
  `wiki/problems/additive_bases/E0336/claims/evidence/assets/whole_claim/derivation.md`.

The report preserves the two different quantifiers on length. Repetition
is allowed, variable length is at most $r$, and exact order is the least
positive fixed length that works eventually. Counting any successful
length would give unbounded values already for the positive integers.
The review covers existence and attainment for each integer $r\ge2$ and
the limit along all integers. It addresses all ten subject checks, the
seven general failure modes and twelve named patterns, with explicit
reasons for inapplicable checks. It rederives growth, lifting and the
weak-limit argument, tests a concrete potential failure, and checks the
other deductions and their composition. The mathematics is symbolic.
There is no computational evidence to reproduce or batch order to verify.

## Independent checks

**Growth and uniformity.** In a putative failure with $C=A+B$ proper,
every transformed second set has measure at least $|A|+b-|C|>b/2$.
The measures of overlaps at a fixed translation converge by nesting.
A limiting overlap strictly between zero and $v$ would allow a gain
bounded below at all late steps, contradicting summability of the
selected gains. Integrating the resulting zero-or-full alternatives
gives a stabilizer $H$ of measure at least $v$. Its finite index and
closedness make the cosets open. The conull cosets $P$ of the limiting
first set satisfy $P+y\subset C$ by closedness. The original generators
force some $P+z$ to contain a new coset, even if $z$ lies in a null
part of $B$. On it the loss from using $A+z$ is at most $b-v$.
Thus $|C|\ge |P|+|H|-(b-v)=|A|+|H|>|A|+b/2$. A null $A$ is already
handled by a single translate of $B$.

Nesting gives $|rD|\ge1/(r+1)$, so growth fills the compact group by
$r(2r+3)$ summands. In the large-$r$ branch with $4nD$ proper,
$2nD$ misses a translate of its negative and has measure at most half.
The telescoping choice has $j\ge r^2/40-1$, so for $r\ge100$ the
$\lfloor j/r\rfloor\ge r/80$ proper blocks give $\sigma\ge1/320$.
For $S=jD$, the fourth powers of nonconstant Fourier magnitudes sum
to at least $\sigma^4$ by the support bound on the convolution.
Their squares sum to $\sigma(1-\sigma)$. Thus some squared magnitude
exceeds $\sigma^3$. The symmetric difference bound $4/n$ for every
$d\in D$ gives $W\le2/(n\sigma^{3/2})\le C/r^2$ with the report's
$C=80\cdot320^{3/2}$. This is independent of dimension and basis.
The translation to an occupied endpoint preserves all differences,
the translated cover after compensation, and fullness at each length.

**Kernel and exact filling.** I checked the strongest attack separately.
For odd $u$, $M=(u+1)(3u+1)$ is even and $n/M\to3/20<1/6$.
Hence $4n+1<M$ eventually, and the rotated phases for the doubled
character on $0,\ldots,j$ have real parts above $1/2$ for all candidate
$j$. Its coefficient exceeds $\sigma^{3/2}$. The first filled length
is $M-1$ while $1/W=M/2$. The generator $(2/M,1)$ returns above zero
first at real coordinate $2$, so $\ell=2$ restores $1/w=M$.
All $r+1$ lifted points coincide in the quotient. The test genuinely
distinguishes both the kernel and multiplicity factors.

In general, positive overlap near zero and $rW<1/2$ put the central
local branch of the projection in $L$. Its open dense subgroup image is
all of $K$. A trivial kernel would make $L$ compact by the open bijection,
contradicting the unbounded multiples of $e$. Thus $\psi=t/\ell\bmod1$
is well defined and continuous.

As a separate normalization check, the strip $0\le t<W$ projects
bijectively to $\psi^{-1}([0,w))$. Haar probability pushes forward to
Haar on $\psi(K)$. If that group has order $q$, the strip counts exactly
$qw$ of the $q$ points because $w$ is attained. On the full circle its
mass is also $w$. Therefore integrated fibre counting gives the strip
mass $w$ even in the atomic case. Reducing translations back into this
half-open domain preserves its measure, so the normalized image on $J$
is Haar. The compact metric quotient is legitimate since the $W$ step
makes the translates discrete and the closed strip surjects onto $J$.
Injectivity on $rT$ and the possible top endpoint give
$|rD|\le(r+1)w|B|_J$. Hence $|B|_J\ge 1/(4C)$, and $c=\lceil8C\rceil+1$
suffices by growth and dense generation. With $s=cr$, the chosen lift
in $[sW,sW+\ell)$ minus a representative from $sT$ is $ie$ with
$0\le i<s+1/w$. Padding gives one length $2s+\lceil1/w\rceil$.

**Area and arcs.** The lexicographic rule selects exactly one point per
coset, so its measurable region has the lattice covolume. Inside the
axis cutoffs, incomparable positive cuts would by subtraction shorten
one cutoff, including equal-sum ties. A rectangle has area at most
$H^2/4$. For a removed corner at $(p,q)$ the deficit from $H^2/3$ is
$$
\tfrac34(p+q-2H/3)^2+\tfrac14(p-q)^2 + q(H-a-q)+p(H-b-p)\ge0.
$$
Both linear slack terms are nonnegative by approaching the exposed
corners. Extending the arcs by $w$ covers finite gaps since the spacing
is at most $w$. The map $(x,y)\mapsto(x+y,\alpha(x+y)+wy)$ has
determinant $w$. For fractional first output $f$, the shifted arc
choice gives a representative with sum $f+1+k$ and second coordinate
at most $k+1$. It stays in the quadrant and has sum below $r+2$.
The resulting covolume bound applies to $1/w=\ell/W$.

**Spectral argument and application.** The density subsequence gives
an invariant probability by endpoint cancellation. The invertible
shift gives a unitary. For every finite set of active eigenvalues the
limiting mean squared residual is $\delta-\sum |c_\lambda|^2\ge0$.
Orthogonality thus bounds $\sum |c_\lambda|\|f_\lambda\|_1$ by
$\sqrt\delta\|f\|_2$. For the remainder every scalar spectral measure
has zero singleton mass. Its product with its conjugate has zero total
variation on the diagonal. Off the diagonal the bounded geometric
averages tend to zero, giving vanishing mean squares and hence vanishing
weighted means by Cauchy–Schwarz. These steps require no ergodicity.

The weak limit is nonnegative of integral $\delta^2$. For each $n$
its translate integrates to zero on the event that all $x(n-s)$ vanish
for $s\in S$. Countably many such tests and shifted series identities
allow one positive point. Two tails and the finite phase error cost
less than $3g(x)/4$. Thus every return to the phase neighborhood gives
$n=s+p$. Cylinder membership moves any finite collection of the same
$p$ values together into $S$.

Equal-length representations of consecutive integers give generation
by $D-D$. The interval $[N-ra,N]$ meets $S=rD$ for large $N$, giving
the required positive density. Positive orbit tails are dense by taking
differences of well-separated terms of a convergent subsequence.
The finite compact cover follows by closedness. Density of $\phi(mD)$
then covers $K$ by translates of the open patch. The common shift puts
an interval of $ra+1$ consecutive integers inside $(m+2r)D$.
Subtracting this fixed interval from a large integer gives a hit in
$rD$. Translation back to $A$ costs no extra terms. The finite bound
$r(2r+3)+3r$ and the example of order one ensure attainment even at
$r=2$.

**Lower bound and limit.** For $x=3u+3$ the modulus $M=ux+u+1$ gives
residue zero with $2u+1$ terms. If $qx+t$ below $M$ costs too many
terms then $q\le u-1$ and $2u+2\le t\le3u+2$. Adding $M$ gives at
most $2u$ copies of $x$ and $u$ ones. All covers use positive lengths
and lift by increasing one term. The step $x-1$ is a unit modulo both
factors of $M$, so the first exact length is $M-1$. For $r=3u+b$,
$b=0,1,2$, I obtain for large $r$
$$
\frac{3u^2+4u}{(3u+b)^2}
\le\frac{h(r)}{r^2}
\le\frac{(r+2)^2}{3r^2}+\frac{2c+3}{r}+\frac1{r^2}.
$$
The right side covers the early $4n$ case as well. Both limits are
$1/3$.

## Premise boundaries and limits

I checked each allowed statement in the frozen extraction, “Standard
analysis inputs,” lines 51–64, at statement depth. Haar regularity,
positivity and translation continuity apply to the compact metric
groups above. Probability compactness applies to the compact metric
bilateral orbit closure. The restricted characters separate points and
their span contains constants and is closed under conjugation and
multiplication. Translation gives orthogonality after duplicates are
removed, so the two density facts and Parseval apply. The unitary
spectral theorem supplies negative powers, finite matrix measures and
the singleton projections used above. These facts and ordinary measure
theory were assumed as authorized. No native claim or specialized
additive theorem enters the proof, including its final consequence.

This judgment covers the supplied written mathematics only. I did not
check filing, other versions, external source descriptions, priority,
code or formal verification.
