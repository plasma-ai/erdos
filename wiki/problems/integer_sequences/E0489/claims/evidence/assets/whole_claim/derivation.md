# Mean squared gaps in a sparse divisor sieve

## Source and statement

This is a mathematical reconstruction of Colin Snyder's
[Star Fleet Math argument for Problem 489](https://www.starfleetmath.com/solutions/e5d1c3ca-0e42-4e89-84cc-31a603f56468),
posted 15 July 2026, credited in his submission to GPT 5.6. The
[accompanying archive](https://www.starfleetmath.com/downloads/verify/erdos-489/erdos-489-solution.zip)
contains the F-061 source tree dated 12 July 2026. The target and
conventions come from F061/Erdos489.lean and ProblemDefinitions.lean.
The affine progression, distinct ranks, coprime witnesses and counting
by primitive directions are Snyder's method. In particular see
HighRankRepresentatives.lean, ProgressionCoprimePairs.lean and
PrimitiveRayPacking.lean. We give the deductions below directly, using
a strip in the original coordinates for the area estimate. No formal
result is assumed.

Write $A(t)=|A\cap[1,t]|$ and suppose $A(t)=o(\sqrt t)$. This condition
is equivalent for integer and real arguments by rounding down. A possible
zero in $A$ does not divide any positive integer, so discard it. If
$1\in A$ then the sifted set is empty and there is no infinite
enumeration. The empty sum convention would give zero. Otherwise write
$B$ for the positive integers divisible by no member of $A$. We will
prove that $B$ is infinite and that, writing $G_b$ for the distance from
$b\in B$ to its successor, the expression
$$
S(x)=\frac1x\sum_{\substack{b\in B\\b<x}}G_b^2
$$
has a finite limit as the positive real variable $x$ tends to infinity.
The successor may be beyond the cutoff.

For finite $A$, take as period $P$ the product of its elements, with
empty product one. The class of 1 modulo $P$ survives, so every positive
member has a successor within $P$. The function on positive integers
equal to $G_b^2$ at members and zero elsewhere is periodic, since the
forward membership pattern repeats. Its average with integer cutoff
$X$ tends to its one-period mean by dividing the first $X-1$ terms into
whole periods and a bounded remainder. The final real-cutoff argument
below applies also to this case.

## Two summable weights

For infinite $A$, list it as $a_1<a_2<\cdots$. Since
$r/\sqrt{a_r}=A(a_r)/\sqrt{a_r}\to0$, some constant $D$ satisfies
$1/a_r\le D/r^2$ for all $r\ge1$. Thus
$$
\tau_M=\sum_{r>M}\frac1{a_r}\longrightarrow0,\qquad
\delta=\prod_{r\ge1}(1-1/a_r)>0.
$$
Indeed $-\log(1-t)\le2t$ for $0\le t\le1/2$. Also
$$
\sum_{r,s\ge1}\frac{\min(r,s)}{a_ra_s}
\le 2D^2\sum_{r\ge1}\frac1r\sum_{s\ge r}s^{-2}
\le 4D^2\sum_{r\ge1}r^{-2}<\infty.                         \tag{1}
$$
Here the inner sum is bounded by $r^{-2}+1/r$. In particular the
sum restricted to $r,s\ge h$ tends to zero as $h\to\infty$.

## Periodic lower bounds

For a finite collection of moduli from $A$, the proportion of residues
avoiding their multiples modulo their least common multiple $P$ is at
least the product of their factors $1-1/a$, hence at least $\delta$.
To see this, choose a uniformly random residue modulo $P$. For every
prime power $p^e$ exactly dividing $P$, record the largest $j\le e$
such that the residue vanishes modulo $p^j$. These coordinates are
independent by the Chinese remainder theorem. Each avoidance indicator
is nonincreasing in all coordinates and has mean $1-1/a$.

Two coordinatewise nonincreasing functions of these independent
coordinates have nonnegative covariance. In one coordinate this follows
by averaging $(f(u)-f(v))(g(u)-g(v))\ge0$ over independent copies:
the mean is twice the covariance. For several coordinates apply the
induction hypothesis with the last coordinate fixed, then the
one-coordinate inequality to the two conditional means, which remain
nonincreasing. The product of any number of the indicators is still
nonincreasing, so iteration proves the bound. The empty collection has
proportion one.

Let $B_M$ be the sieve using $a_1,\ldots,a_M$. For each fixed integer
$Q\ge1$, the set
$$
\{n\in B_M:n\equiv1\pmod Q\}
$$
has period $QP'$ on the positive integers and proportion at least
$\delta/Q$, where $P'$ is the least common multiple of the prefix
moduli coprime to $Q$ (one if none). Moduli sharing a prime with $Q$
cannot divide such $n$. Among numbers $1+Qt$, as $t$ runs over a
period of length $P'$, the residues modulo $P'$ occur once each.
The preceding product bound applies. In any $L$ consecutive positive
integers the count is therefore at least $(\delta/Q)L-QP'$ by discarding
one incomplete period. This error is independent of the location.

Take $Q=1$ and a fixed $M$ with $\tau_M<\delta/4$. In $(X,2X]$ for
integer $X$ there are at least $\delta X-P'$ prefix survivors. At most
$\sum_{r>M}\lfloor2X/a_r\rfloor\le 2X\tau_M$ can be lost. Hence $B$
meets $(X,2X]$ for every sufficiently large $X$. This proves infinitude
and places every successor of a member below $X$ at or below $2X$,
since any survivor above $X$ is an upper bound for that successor.

## Many pairs in each long gap

Choose an integer $Y\ge256/\delta^2$ and fix $Q=Y!$. Now fix a prefix
length $M$ with $\tau_M\le\delta/(8Q)$. Put
$\eta=\delta/(8Q)$. All these quantities are fixed independently of
the gap and the cutoff.

For a gap $(b,b+G)$ between consecutive survivors let $S$ be the prefix
survivors in its interior congruent to 1 modulo $Q$. By the lower
bound with $L=G-1$, for all $G$ beyond a fixed threshold,
$$
|S|\ge \frac{\delta G}{2Q}=4\eta G.
$$
Every such point fails the full sieve. Label it with the least rank
$r>M$ such that $a_r$ divides it. If $I$ is the set of ranks used,
then
$$
4\eta G\le |S|\le\sum_{r\in I}(G/a_r+1)\le\eta G+|I|.
$$
The middle bound uses the spacing of multiples. Keep one point per
rank, discarding ranks $r<\eta G$ first. There are at most $\eta G$
discarded ranks, so the resulting set $T$ has at least $2\eta G$
points, all with distinct labels at least $\eta G$.

Increase the threshold to ensure $\eta G\ge1$. There are at least
$2\eta^2G^2$ ordered pairs of distinct points in $T$. If a prime $p$
divides both members of a pair, then $p>Y$, and all multiples of $p$
in $T$ lie in one class modulo $Qp$. If their number is $k\ge2$,
then $(k-1)Qp\le G$, so
$$
k(k-1)\le2(G/(Qp))^2.
$$
This bound holds also for $k<2$. Summing over primes, the number of
noncoprime ordered pairs is at most
$$
\frac{2G^2}{Q^2}\sum_{j>Y}j^{-2}
\le\frac{2G^2}{Q^2Y}\le\eta^2G^2.
$$
Thus every gap of length $G\ge H_0$ for a fixed integer $H_0$ supplies
at least $\eta^2G^2$ ordered coprime pairs. Both ranks are at least
$\eta G$. The order of choices matters: the common factor $Q^{-2}$
in the two counts permits $Y$ to be chosen before $Q$.

## A global count for each pair of ranks

Fix $H\ge H_0$ and a sufficiently large integer $X$. Use the preceding
pairs for all gaps with $b<X$ and $G_b\ge H$. For fixed ordered ranks
$(r,s)$, each occurrence gives a point $(n,m)$ with
$$
0<n,m\le2X,\qquad |n-m|\le W:=\min(r,s)/\eta,\qquad
a_r\mid n,\quad a_s\mid m,\quad \gcd(n,m)=1.
$$
No point occurs twice, since different gap interiors are disjoint and
each ordered pair in one gap is counted just once. No two points lie
on one ray from the origin, since the positive fraction $m/n$ is in
lowest terms.

If there are $t\ge2$ such points, sort them by increasing slope. Each
pair of consecutive points spans, together with the origin, a triangle
of area at least $a_ra_s/2$: the determinant is positive and divisible
by $a_ra_s$. The interiors of the $t-1$ triangles are disjoint because
their open slope ranges are disjoint. They lie in the convex intersection
of the square $[0,2X]^2$ and $|n-m|\le W$, including the origin.
Every vertical slice has length at most $2W$, so the area is at most
$4XW$. Consequently
$$
t\le 1+\frac{8X\min(r,s)}{\eta a_ra_s},
$$
also valid if $t\le1$.

The ranks used are at most $A(2X)$ and at least $\eta H$. Counting the
same ordered pairs first by gaps and then by ranks yields
$$
\frac1X\sum_{\substack{b\in B,\ b<X\\G_b\ge H}}G_b^2
\le \frac{A(2X)^2}{\eta^2 X}
   +\frac8{\eta^3}\sum_{r,s\ge\eta H}\frac{\min(r,s)}{a_ra_s}. \tag{2}
$$
The first term tends to zero by the given little-oh bound. The second
tends to zero as $H$ increases by (1). Thus for any tolerance one can
choose a fixed $H$ making the left side smaller than that tolerance
for every sufficiently large $X$.

## Bounded gaps and the limit

Fix an integer $H\ge2$. For any subset of positive integers define its
cost at $n\ge1$ to be $d^2$ if $n$ belongs and the first later member
is $n+d$ with $1\le d<H$, and zero otherwise. Only the membership
indicators at $n,\ldots,n+H-1$ enter. Let $U_H(X)$ be the sum of the
costs for $B$ at $1\le n<X$ divided by $X$. The same average for $B_M$,
now with $M$ free to increase, tends to a finite period mean for fixed
$M,H$.

There are at most $(X+H)\tau_M$ membership discrepancies up to $X+H$,
by counting positive multiples of the omitted moduli. Each can change
at most $H$ windows and each change costs at most $H^2$. The absolute
difference of the averages is therefore at most
$H^3(1+H/X)\tau_M$. For any $\varepsilon>0$, choose $M$ so that
$2H^3\tau_M<\varepsilon/3$. Once $X,X'\ge H$ are sufficiently large
the two prefix averages differ by less than $\varepsilon/3$ as well.
The triangle inequality gives $|U_H(X)-U_H(X')|<\varepsilon$.
Completeness of the reals gives a finite limit for each $H$.

The exact difference $S(X)-U_H(X)$ is the left side of (2).
Choose $H$ so it is eventually below $\varepsilon/3$. For sufficiently
large $X,X'$ the truncated averages differ by less than
$\varepsilon/3$, so $S(X)$ is Cauchy too. Write $L$ for its finite
limit along integers.

Finally for real $x>0$ let $X=\lceil x\rceil$. For integer $b$,
$b<x$ is equivalent to $b<X$, including when $x$ is an integer.
The numerator uses whole gaps and hence is unchanged. Thus
$S(x)=(X/x)S(X)\to L$ since $1\le X/x<1+1/x$. This proves the
assertion with the stated strict real cutoff.
