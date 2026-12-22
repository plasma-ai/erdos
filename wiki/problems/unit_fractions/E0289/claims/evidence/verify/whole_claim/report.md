---
name: problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/report
title: "Problem 289 · Independent review of Theorem 1"
desc: |
  Review for Problem 289. The proof gives separated intervals of two, three or
  four elements.
created: 2026-12-22T04:21:50Z
updated: 2026-12-22T04:21:50Z
---

# Problem 289 · Independent review of Theorem 1

***

## Subject and independence

I reviewed the entire joint theorem and its implication for the stated problem
as a fresh adversarial mathematical reviewer (GPT-6). The packet was frozen
2026-12-22 at 04:11:24 UTC and examined 2026-12-22 at 04:14 UTC. My charge
was to find a counterexample, a missing inference or a failed hypothesis,
including in the additional restrictions on interval lengths. The independent
derivations are below. This is a written proof with no computation to rerun.

The allowed mathematical material was the frozen packet. I read the following
unchanged texts and excerpts.

- `subject.md`, especially the Statement and Formulation extracted from
  `wiki/problems/unit_fractions/E0289/_index.md`, lines 25–38, and the full
  contract `verification.md` (`docs/verification.md`).
- Cambie, Land and Tang, *Separated intervals with reciprocal sum one*,
  [release v2.0-clt-certificate](https://doi.org/10.5281/zenodo.22731916),
  13 September 2026. I read `erdos_289_CLT_proof.pdf`, pp. 1–4, via text
  extraction and all of the release's `erdos_289_CLT_proof.tex`
  read as text. Line references below use that TeX. Theorem 1 and the
  configuration convention are at 37–49, its proof at 51–289.
- The five source images identified under Premises below. I used the excerpts
  as supplied, without checking any live editions.

I had no role in constructing the argument and no prior working context
using it. The credit to GPT-6 at line 293 is visible in the manuscript.
This review shares the model designation but none of that work's context.
I saw no private reasoning, standing, other assessments or substantive
communications about the proof. I used no outside files, searches or builds.
The review concerns this fixed version only.

## Restatement

There exist an integer threshold $k_0$ and one finite collection $S$ such
that for **every** integer $k\ge k_0$ one can choose $k$ blocks
$[a_i,b_i]\cap\mathbb Z$ in increasing order, with
$a_1\ge2$, $a_{i+1}\ge b_i+2$, $b_i-a_i+1\in\{2,3,4\}$ and every block of
size three or four in $S$, for which
$\sum_{i=1}^k\sum_{n=a_i}^{b_i}1/n=1$. The choices may change with $k$.
These are distinct finite intervals of positive integers with a missing
integer in each gap. Forgetting the stronger restrictions gives exactly the
existence required in the frozen question.

## Premises

I traced the dependencies through the conclusion, including the count
schedule. No native L-claim, pending standing, batch dependency or additional
conjectural hypothesis is used. The two external theorem statements below
are the literature inputs. I checked their statements and applications,
without reviewing their proofs.

- **Prime count, claims checked.** Dusart, *Estimates of Some Functions
  Over Primes without R.H.*, arXiv:1002.0442, supplied 2010 text,
  p. 2 and Theorem 6.9 (6.5) on p. 9. For $\pi(x)$ counting primes
  $\le x$, the lower bound is $(x/\ln x)(1+1/\ln x)$ for $x\ge599$
  and the upper bound is $(x/\ln x)(1+1.2762/\ln x)$ for $x>1$.
  This supplies both sides of the Chebyshev estimate at 79–81. I did
  not inspect Hardy and Wright [3]. The estimate follows independently
  from the displayed source inequalities.
- **Marriage theorem, claims checked.** Hall, *On Representatives of
  Subsets*, J. London Math. Soc. 10 (1935), §2 and Theorem 1, pp. 26–27.
  For a finite indexed family of subsets of a set, equal subsets allowed,
  if every choice of $j$ indices has union of size at least $j$ for each
  $1\le j\le m$ where $m$ is the family size, there are distinct
  representatives, one in each indexed subset. The repeated indices
  needed at 247–255 are covered explicitly.
- **Formulation checked.** The historical passage in
  Erdős and Graham (1980), printed
  p. 34, uses inclusive endpoints and $b_i>a_i$ for the large-$k$
  question. I take separation from the supplied Formulation. Neither the
  historical discussion nor [1], [4] or [5] supplies a proof premise.
  I did not consult the live problem page or the earlier individual proofs.

## Weakest steps

### 1. Producing enough usable pairs at every prime power (66–119)

One danger is that $T<q$ alone permits $dbT$ to have a large prime
power. I counted the bad carriers for either sign, including at powers of two.

For example fix $D=64$. At sufficiently large $q$ the prime bounds above
give the weaker constants $1,2$ in front of $x/\ln x$ at $q/16,q/D$.
Thus $\pi(q/16)-\pi(q/D)-2$ is bounded below by
$(1/16-2/D+o(1))q/\ln q$. This handles both the open upper endpoint and
the exclusion of $p$. Each remaining $b$ is odd. With $d=8$ for odd $p$
and $d=1$ for $p=2$, $r=db$ is a unit modulo $q$ with $1<r<q/2$.
Its inverse $1\le t<q$ gives integral coefficients
$(rt-1)/q$ and $(r(q-t)+1)/q$. Both are positive, sum to $r$, and
cannot both be multiples of $p$. The chosen unit coefficient $m$ yields
$q m+1=rt$ or $q m-1=r(q-t)$ respectively.

Only $2,b$ can contribute a prime power $\ge q$ to $dbT$, since all other
prime powers divide $T<q$. A bad $b$-power requires $b\mid T$, so
$T=jb$ with $1\le j<D$ and $djb^2\equiv\pm1\bmod q$. For each sign and
$j$, any solution forces $dj$ and the solution to be units. Dividing by
one solution reduces the possibilities to $z^2=1\bmod p^\alpha$.
For odd $p$, at most one of $z-1,z+1$ is divisible by $p$, so $z=\pm1$
modulo $q$. For $p=2$ and large $\alpha$, one factor is exactly divisible
by $2$ and the other is divisible by $2^{\alpha-1}$, giving at most four
classes modulo $q$. Since $b<q$, this excludes only boundedly many carriers.
For odd $p$ a bad two-power requires $T$ divisible by the least two-power
$\ge q/8$, leaving at most eight possibilities. For each, $8bT\equiv\pm1$
requires $8T$ invertible and fixes $b$ for each sign. When $p=2$, $b,T$
are both odd.

Three distinct carriers for the same $m$ and sign would have product
$>(q/D)^3>q^2$ for $q>D^3$, yet divide $qm\pm1<q^2$. There are at most
four carriers per coefficient. Among $H\gg q/\log q$ distinct surviving
positive integers, the upper half are each at least $H/2$. Thus the
centers $a=qm+\varepsilon$ for odd $p$ or $a=qm$ for $p=2$ lie in
$[cq^2/\log q,q^2]$ for an absolute $c>0$ and on $8\mathbb Z$.
Different $m$ give center differences at least $q-2$. Across stages,
$qm$ has largest prime-power divisor exactly $q$ because $m<q$ and
$p\nmid m$. For fixed $a$, each of $a-1,a,a+1$ can therefore specify
at most one stage, even if the sign changes.

### 2. From arbitrary selected pairs to a whole quotient (51–55, 121–155)

I tested the possibility of many coincidences for composite moduli.
For $A$ a set of $N$ distinct units mod $n$, expansion of the product
at 130 and summation of the geometric series give $n$ for each subset
of sum $b$ mod $n$ and zero otherwise. If $0<t<n$ and $g=(t,n)$,
multiplication by $t$ has fibers of size at most $g$ on $A$, since the
input is determined modulo $n/g$. No image is zero. The nonzero multiples
of $g$ strictly within $N/4$ of either endpoint $0,n$ number at most
$2N/(4g)$. Even with full fibers this accounts for at most $N/2$ inputs.
Equality at the distance threshold is harmless.

For $y=\|ta/n\|\le1/2$, $\sin(\pi y/2)\ge y$ by concavity, hence
$|\cos(\pi ta/n)|=1-2\sin^2(\pi y/2)\le e^{-2y^2}$.
The $N/2$ or more inputs with $y\ge N/(4n)$ bound each nontrivial product
in absolute value by $2^N\exp(-N^3/(16n^2))$. Relative to the constant
term the total error is at most $(n-1)e^{-n^{1/4}/16}=o(1)$ when
$N\ge n^{3/4}$. Every target therefore has a subset, uniformly in $A$.

For $D_n=\operatorname{lcm}(1,\ldots,n)$, a reciprocal lies in
$G_n=D_n^{-1}\mathbb Z/\mathbb Z$ modulo one exactly when its denominator
divides $D_n$. By prime factorization $D_q/D_{q-1}=p$ at $q=p^\alpha$
and the ratio is one off the prime powers. The companion reciprocal
is in $G_{q-1}$, and for $u=m^{-1}\bmod q$ the difference
$u/q-1/(qm)$ is an integer over $m$, also in $G_{q-1}$. In particular
the pair weight belongs to $G_q$. The inverses are distinct modulo
$q$ even if they coincide modulo $p$. The map $u\mapsto u/q+G_{q-1}$
from $\mathbb Z/q\mathbb Z$ is onto because $1/q$ is outside
$G_{q-1}$ and the quotient has prime order $p$. Applying the subset
result **before** this projection gives the required cover for any
$s(q)=\lceil q^{3/4}\rceil$ selected pairs.

### 3. Fixing the initial family without obstructing later stages (157–214, 236–246, 275–280)

Write $D_B=2^eM$ as in the text. For large dyadic $B$, $M$ is odd
and at least $15$. Fix $N\ge e$ with $2^{N-3}\ge M$.
The $2(N-2)$ starts $h=2^i,M2^i$ for $3\le i\le N$ are distinct
multiples of eight, since $M>1$ is odd. Each support is within $[h,h+2]$,
with size two before extension and three after. Extending retains the
count. The baseline sum satisfies
$$
\sigma<2(1+1/M)\sum_{i=3}^\infty 2^{-i}=(1+1/M)/2,
\qquad c_0=11/30+\sigma<9/10.
$$
For $K=M2^N$, the scaled increments $K/h$ give $M$ times the binary
places $0$ through $N-3$ and independently those same places unscaled.
For integer $0\le z<K/4$, the quotient and remainder on division by
$M$ satisfy $0\le u<2^{N-2}$ and $0\le v<M\le2^{N-3}$. Both fit.

The five coarse intervals at 181 have sums times $60$ of
$22,37,50,65,77$ and sizes $2,3,2,3,4$. Their offsets from $22$ give
successive gaps $15,13,15,12,5$ on including the terminal offset $60$.
For $0\le x<1$ in $G_B$, the greatest allowed offset $h\le60x$ gives
$0\le x-h/60<1/4$, **strictly** even at a gap of $15$, since equality
would select the next offset. The terminal offset cannot be selected.
As $60\mid D_B\mid K$, the scaled remainder is integral. Thus one
coarse interval plus the chains gives weight exactly $c_0+x$ at
count $u_B=2(N-2)+1$. The integer $7$ is always unused between the
coarse interval and the chains.

The size of $N$ could invalidate a crude bound by the total number of
chain intervals. Instead, if $[a-1,a+1]$ meets or is adjacent to
$[h,h+2]$, then $a-4\le h\le a+2$. Thus even after allowing boundary
conflicts, the relevant starts are in
$[cq^2/\log q-4,q^2+2]$. Its endpoint ratio is $O(\log q)$, so each
doubling sequence has $O(1+\log\log q)$ such starts regardless of its
length or multiplier. Each excludes boundedly many centers. The five
coarse choices cost $O(1)$. This leaves room at $B$ for $2s(B)$
separated pairs. For every $0\le r\le2s(B)$ fix any $r$ of these.
Their total residue lies in $G_B$, permuting the seed coset
$\beta+G_B$ with $\beta=c_0\bmod1$. This gives all residues at all
counts in (2), with one fixed finite union of possible supports.

For $q>B$ this last pool costs at most $O(B^{3/4})$ additional exclusions.
The ratio of $B^{3/4}+\log\log q+s(q)$ to $q/\log q$ tends to zero
uniformly there by $B^{3/4}\le q^{3/4}$ and $\log q/q^{1/4}\to0$.
Thus at least $9s(q)$ centers remain per stage. Each pair weighs at most
$2/(cq^2/\log q-1)$, so a pool of at most $3s(q)$ weighs at most
$C\log q/q^{5/4}$ with an absolute $C$. This is summable even over
all large integers by $\log q\le q^{1/8}$ eventually. Choose $B$ before
the chains, satisfying all size requirements and making both its own
pool bound and the entire later tail separately less than $1/20$.
Initial weights are below $19/10+1/20=39/20$, and all subsequent ones
are below $2$.

## Strongest attack

I tried to force a count gap by taking only some of the copies in Hall's
condition, allowing the quotient correction to use its full quota,
and making the matching change with the cutoff. A degree bound of three
on the **copied** graph would be false. The following checks rule out
this obstruction.

1. **Allocation (247–258).** At a finite cutoff, project any selection of
   copies to its set $S'$ of underlying stages. The union of neighbors
   is unchanged. Before copying, each center occurs at most three times,
   so the union has size at least
   $\sum_{q\in S'}\deg(q)/3\ge\sum_{q\in S'}3s(q)$, at least the
   number of selected copies. Hall now supplies all distinct centers.
   Two centers differ by at least eight, so their radius-one supports
   leave at least five integers between them. The exclusions above apply
   to every initial choice. No future choice of residue can force a clash.
2. **Exact count (218–234, 257–263).** At stage $q$ put $G=G_{q-1}$,
   $G'=G_q$, $s=s(q)$ and $m=2s$. Use any $s$ of the $3s$ pairs for
   the quotient and the rest for extra counts. Suppose the old family
   realizes $(\beta+G)\times[u,v]$ with $v-u\ge s$. For
   $z\in\beta+G'$ and $k\in[u+s,v+m]$ set $r=\max(0,k-v)$.
   Then $0\le r\le m$ and $k-r=\min(k,v)\in[u+s,v]$. After fixing $r$
   further pairs $A$, the residual $z-\beta-w(A)$ lies in $G'$.
   Cover its class modulo $G$ with a subset $C$ of the first $s$ pairs.
   The old residue $z-w(A)-w(C)$ belongs to $\beta+G$ and the old count
   $k-r-|C|$ belongs to $[u,v]$, including $|C|=0,s$. At $k=v+m$
   the formula uses all $m$ further pairs. At $k=u+s$, using all $s$
   correction pairs leaves exactly $u$. The old family realizes the
   residue and count together. Between stages the group stays unchanged,
   so the previous group is precisely $G_{q-1}$ at the next stage.
3. **Every large count (260–273, 282–289).** Write $q_i$ for successive
   prime powers after $B$ and $T_i=\sum_{j=1}^i s(q_j)$. At cutoff
   $q_i$ the endpoints are $L_i=u_B+T_i$ and
   $R_i=u_B+2s(B)+2T_i$, independent of all matchings.
   The next power of two strictly above $x\ge B$ is at most $2x$,
   so the next stage has quota at most
   $\lceil2^{3/4}x^{3/4}\rceil\le2s(x)$. Initial width $2s(B)$
   suffices. Each width $W\ge s(q)$ becomes $W+s(q)\ge2s(q)$,
   and the next left endpoint at that update is at most the old right
   endpoint, including equality. Powers of two alone ensure $R_i\to\infty$.

Choose $i$ so that $q_i$ exceeds the denominator of the fixed rational
$\beta$. Then $\beta\in G_{q_j}$ for all $j\ge i$. For any $k\ge L_i$
take the least $j\ge i$ with $k\le R_j$. If $j>i$, then
$k>R_{j-1}\ge L_j$. Thus $k$ is covered in either case. Only the
finite matching through $q_j$ is needed. Residue zero at that count
gives a positive integral weight strictly below two, hence one.
One may take $k_0=L_i$ and $S$ consisting of $[4,6],[2,4],[2,5]$
and all possible $[h,h+2]$ chain extensions. These are fixed before
$k$ is chosen. Every other selected interval has exactly two elements.

## Checklist

- **Quantifiers and scope — satisfied.** The least-cutoff argument covers
  every integer from $L_i$ onward. There is no density exception or
  assertion about smaller counts.
- **Circularity — absent.** The seed is explicit and each induction uses
  finitely many stages. Divergence of the right endpoints proves termination
  independently of the desired representation.
- **Model and convention changes — satisfied.** The quotient and lifted
  count calculations produce separated, inclusive integer blocks. The
  weight bound makes the modular conclusion exact. No relaxed limit or
  classification of axiom systems is used.
- **Finite and statistical overreach — absent.** The finite table serves
  only the seed. Character orthogonality gives exact counts, with a
  uniform analytic error bound. There is no sampling or averaging premise.
- **Uniformity — satisfied.** Carrier losses are bounded for fixed $D$.
  The support estimates and convergent majorant are independent of
  $M,N$, the matching, cutoff and $k$. No infinite matching is assumed.
- **Extremal conclusions — inapplicable to sharpness.** No optimum or
  least threshold is claimed. The attained count endpoints, sizes two
  through four and the strict weight bounds were checked directly.
- **Consequences and composition — satisfied.** The pool sizes, disjointness,
  quotient coverage, width and fixed inventory hold simultaneously.
  The theorem entails the full separated formulation.
- **Computation — inapplicable.** All arithmetic is given above. There is
  no numerical enclosure, iteration cap, test harness or exit status.
- **Reproduction — inapplicable.** No code, certificate, cached gate,
  rerun or computational coverage claim is used.
- **Source and verdict fidelity — satisfied within scope.** The two theorem
  interfaces match the excerpts. The historical text is contextual.
  Prior verifier quotations and standing were excluded from this review.

## Verdict and grading

**refutation-failed** for the full joint Theorem 1 and its affirmative
answer to the frozen Problem 289. I found no unsupported essential step.
This is mathematical review using the two literature statements above.
It does not certify their proofs, the earlier manuscripts or any formal
artifact. I assign no grade or tier.
