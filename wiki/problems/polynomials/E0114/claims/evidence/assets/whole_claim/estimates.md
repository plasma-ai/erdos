# Numerical witnesses for the all-degree argument

These are proposed deductions and finite calculations to test. The
witnesses are local mathematical implementations. The original external
supplement is not executable input. Its subdivision choices (the bits in
terminal/cover.txt) and trial contour values (descent/check.py) specify
where to try inequalities. Their validity must follow from recomputing
the inequalities. No scalar success flags, stored areas or hashes serve
as premises. Indices below start at zero. Use Zhang's notation within
each section.

## Reproduction

Use absolute paths D for this extraction and R for a fresh writable
scratch directory. Use Python 3.10 or newer with assertions, Apple
Clang with C++20, 64-bit signed arithmetic and signed __int128. The
quintic driver invokes /usr/bin/clang++ in a temporary directory next
to its sources. To keep the extraction unchanged, copy the two quintic
sources into R. The terminal driver takes the absolute executable path.
Only the local mathematical witnesses are intended for reproduction.
No optional comparison directory is needed. Inspect sources first.

~~~sh
nice -n 19 python3 -I -B -S "$D/interfaces.py"
nice -n 19 python3 -I -B -S "$D/scalar/bounds.py"
nice -n 19 python3 -I -B -S "$D/scalar/energy.py"
nice -n 19 python3 -I -B -S "$D/scalar/quartic.py"
nice -n 19 python3 -I -B -S "$D/scalar/shapes.py"
nice -n 19 cp "$D/quintic/check.py" "$D/quintic/area.cpp" "$R/"
nice -n 19 python3 -I -B -S "$R/check.py"
nice -n 19 /usr/bin/clang++ -std=c++20 -O3 -ftrapv "$D/terminal/count.cpp" -o "$R/count"
nice -n 19 python3 -I -B -S "$D/terminal/check.py" "$R/count"
nice -n 19 python3 -I -B -S "$D/descent/check.py"
~~~

Every program must finish, with its full domain accounted for. Check
the arithmetic against the actual mathematical quantities, including
transcription of constants and tables. In particular interfaces.py
compares literal inputs without importing the checkers. It cannot check
their correspondence to the paper, any terminal area or any descent.

## Shared real-slice calculation for degrees five to seven

Rotate the target line to the real axis with phase $\psi$ and use the
source angle $\theta+\arg c_{n-2}/2$. Write
$f=3|c_{n-2}|/\binom n2$, $g=|c_{n-3}|/\binom n3$,
$\alpha=n\arg c_{n-2}/2-\psi$ and
$\beta=\arg c_{n-3}-3\arg c_{n-2}/2$.
Undefined arguments may be chosen arbitrarily. Put
$$
 x+iu=e^{i(n\theta+\alpha)},\quad
 a+ip=f e^{i((n-2)\theta+\alpha)},\quad
 c=g\sin((n-3)\theta+\alpha+\beta),\quad
 e+iz=f e^{2i\theta}.
$$
Differentiating the slice in its real variable $n-3$ times and
multiplying by $6/n!$ yields the cubic with descending coefficients
$u,3hx,p-3h^2u,c+ha-h^3x$. Its discriminant is $-27D$, where
$$
 D=(hz+uc)^2+4up^3/27+4h^3xc-4h^2p^2/3+4h^4e-4h^6.
$$
Indeed $z=ua-xp$, $e=xa+up$ and $x^2+u^2=1$. For $u\ne0$, positivity
of $D$ gives one real root. By Rolle the original slice has at most
$n-2$ distinct real roots, so each unit of positive area contributes
at least one unit to (3.2). Exceptional angles have zero measure.

The replacements $\theta\mapsto\theta+\pi$ and $\beta\mapsto\beta+\pi$
each preserve $D$ upon reversing $h$. Shifting $\alpha$ by $\pi$
preserves it directly. Simultaneous negation of all angles and $h$
also preserves it. Thus use a full $\pi$ range in $\theta$ and the
phase rectangle $[0,\pi/2]\times[0,\pi]$, integrating both signs.
Scaling $(f,g,h)$ by $(s^2,s^3,s)$ scales $D$ by $s^6$ and the area
by $s$. The origin needs only nonnegativity.

In chart A fix $f=1$ and vary $g$, in B fix $g=1$ and vary $f$.
For $n=5$ choose $s=\sqrt f$ when $(7/4)\sqrt f\ge (5/2)g^{1/3}$
in original units, else $s=g^{1/3}$. The varying normalized coordinate
is then at most $11/32$ or $33/16$, respectively. The normalized
area targets are strictly above $7/4$ and $5/2$. For $n=6,7$ use
A up to $g/f^{3/2}=5/16$, then B up to $f/g^{2/3}=9/4$, including
the axes in the corresponding charts. The targets are Table 7 in
each of 32 equal bins. The resulting bound is $\Delta\ge s q_i$.

### Interpolation and signs

On a closed cell use upper shape endpoints, $v\le |h|\le r$,
$W=g^2+4f^3/27$, and $C_n=64,64,96$ for $n=5,6,7$. Proposed upper
bounds on the respective pure second derivatives are
$$
\begin{aligned}
 U_\theta &=(4n-6)^2(W+gr^3)+2(2n-1)^2fgr+C_nf^2r^2+16fr^4,\\
 U_\alpha &=16(W+gr^3)+8fgr+16f^2r^2/3,\\
 U_\beta &=4g^2+2fgr+4gr^3,\\
 U_{\rm shape}&=2\text{ in A},\qquad 2r^2+8f/9\text{ in B},\\
 U_h&=\max(0,48fr^2+24gr+2f^2-120v^4).
\end{aligned}
$$
For products use the square of the sum of absolute frequencies.
The coefficient of $h^2$ has angular bound
$f^2(8+8(n-2)^2/3)$ by expanding squared sines. Its upper value
is at most $f^2$. The negative term in $U_h$ must use the smallest
absolute height. On a segment of width $w$ subtract $Ut^2/2$ to
obtain concavity. Hence the chord exceeds the function by at most
$Uw^2/8$. Applying positive interpolation operators one at a time
adds these errors. It suffices that each of 32 vertices strictly
beats the allowance $\sum_j U_j w_j^2/8$. The vertex computation
enlarges the domain to all incident cells, using one step either
side of its height and one step above its shape, clipped at the
boundary. Its allowance dominates the common one for any such cell.

Both drivers enclose $\pi$ from $16\arctan(1/5)-4\arctan(1/239)$
by alternating series. The identity follows from the tangent addition
formula with the quadrant fixed by the small arguments. Sine values on
the 8192-point circle are generated by first-quadrant Taylor enclosures
and signed reflection. Check the axis entries separately. In the
24-bit calculations a signed right shift floors division by a power
of two. Upper endpoints use ceilings. Intervals crossing zero square
to intervals with lower endpoint zero. Horner evaluation in $|h|$
must negate the **upper** odd coefficients on the negative half.
The allowance uses $\pi^2<10$. The downward fourth power in the
subtracted height term is essential. With $f\le9/4$, $g\le1$,
$|h|\le7/4$, the coefficients through degree four are bounded by
16 even including rounding. Starting with $-4h^2$ and repeatedly
multiplying by at most two and adding at most 16 bounds Horner
intermediates by 1024. Products before shifting are bounded by
$2048\cdot2^{48}$ in magnitude. Large angular derivative coefficients
multiply single-scale integers. Check indexing, products and shifts
independently for both implementations.

### Quintic grid

In quintic/ the grid uses two successive angular faces. At each
height vertex intersect the flags at both angles and all eight
parameter corners. Count adjacent heights only after that intersection,
including the last bit of one word and first of the next. There is
no cyclic adjacency. A box with $b$ such rectangles and $K,M$ angular
and height subdivisions has area at least
$(333/106)2H_0 b/(KM)$ on $[-H_0,H_0]$. The first integer count
decides subdivision. All eight children of each failure must be
covered, with no missing finest triples. The two extra floating
calculations are redundant tests. For the mathematical implication
use the 24-bit directed count alone. Check that no floating decision
can cause an unverified box to be counted or omitted.

### Sextic and septic grids

In terminal/ the shape and two phase counts at depth $d$ are
$(Q,2Q,4Q)$ for $Q=8\cdot 2^d$. The bits of cover.txt say which
live triples terminate in lexicographic order, padded on the left.
Subdivide the others in all three coordinates, with mandatory
termination at depth three. No areas are encoded. For a shape index
$i$ charge the largest goal in every bin $m$ with
$mQ<32(i+1)$ and $(m+1)Q>32i$. To get each bound at a shared face,
take a sequence in the required bin interior with phases fixed.
One of finitely many closed terminal cells occurs infinitely often
and contains the limit. With $T,J$ angular and height counts use
$(333/106)2R b/(TJ)$, $R=5/4$ in A or $7/4$ in B. Again the directed
24-bit calculation alone is proposed as sufficient. Check the mapping
from 46-bit lower endpoints to 24-bit intervals at all indices.

The extra integer counter uses coefficients of $27D+108h^6$ through
degree four. Rounding $(u,x,p,c,z,e)$ to the nearest 29-bit lattice
after using lower 46-bit sine entries costs less than $2^{-29}$
per input. On the segments joining the two sets of inputs use
$2,2,3,2,3,3$ as absolute bounds and $|h|\le2$. Bounding the sum
of first partials termwise gives
$54\cdot10\cdot6+4(27+54)+108\cdot8\cdot4+72\cdot4\cdot3+108\cdot16$.
The coefficient floors cost at most $31\cdot2^{-24}$, height powers
three and four cost at most $(109+244)2^{-26}$ together, and the
first two powers are exact. The total is below $27\cdot2^{-20}$.
Compare against the upward threshold with margin $27\cdot2^{-19}$.
The absolute coefficient bounds $74,123,321,109,244$ follow using
the tighter representable grid bounds $1,1,9/4,1,9/4,9/4$.
Check the wide products before shifting as well as the final sum.

## Descent and area comparison for Proposition 12.2

Normalize the line to the real axis and the critical-value diameter to
two. To contradict $\Delta\le L_n$ use $L_6=73/100$, $L_7=367/500$.
For every Table 7 bin the scale satisfies $0\le s\le L_n/q_i$.
The coefficient moduli come from $(f,g)=(s^2,ys^3)$ or $(ys^2,s^3)$.
Use lower endpoints for both variables when deriving lower bounds,
upper endpoints for both when deriving upper bounds.

For $m=n-k$ let $G=m! F^{(k)}/n!$, $D_G=U(G)/(2c_*)$,
$R$ its largest root modulus. At depth $j$ the coefficient
multiplier from $G$ back to $F$ is $r_j=\binom nj/\binom mj$.
For positive $R$, partition $R/D_G$ into 128 intervals $[a,b]$
except that the quadratic has just $\{1\}$. In the bounds (9.2)–(9.4)
and (10.4) take the previous uniform caps by maximizing over the
previous partition. A concave upper polygon of prefix caps bounds
all power sums of order $q\ge2$ of the sorted magnitudes, since
$\sum (x_i-t)_+$ is the maximum of prefix sums minus their lengths
times $t$. Integrate against $q(q-1)t^{q-2}$. Use the translation,
moment and elementary symmetric bounds in the paper. After marking
one root at most $b$, a remaining-root mean bound $v$ gives the
additional bound
$\binom{m-1}jv^j+b\binom{m-1}{j-1}v^{j-1}$.
Check each choice of $v$ against the marked-root inequalities.

Each suggested contour must have $T>1$, positive lower denominator
and $\rho<1$ in (10.5). Only positive gain gives a geometric cap.
With $a>0$, a cap $D_G\le A$ also follows from
$$
\sum_{j=2}^m\min\{e_j/a^j,M_{n-j}/(r_j(aA)^j)\}<1 .
$$
Otherwise divide the root equation at modulus $R$ by its leading
term and use $R\ge aD_G\ge aA$. Drop the second option if unknown.
The bisection in energy_cap needs a certified endpoint only. For
$A=h/P$, $P=10^{14}$, multiply term $j$ by $Ph^j$, using
$\lceil Pe_j/a^j\rceil h^j$ or
$\lceil P M_{n-j}/(r_j a^j)\rceil P^j$.
Never divide by $a=0$. Transfer $r_j e_j A^j$ outward.
Reject a radius interval only on strict incompatibility with a lower
bound. Take componentwise maxima over all survivors before intersecting
with old caps. The omitted $R=0$ gives the zero vector, so an empty
positive-radius family alone cannot exclude a coefficient box.

Check both passes, the rounding to $10^{-4}$, the scale partitions
and all subdivisions of $|c_2|$. For 7B indices 26 and 27 check
the additional conditioned refinement with both lower monomial
bounds and the quarter interval. Exclusions must hold on closed
boxes. A diameter-two real critical-value multiset has centered sum
of squares at least two from its two extreme values. Test a proposed
upper value of $|c_1|$ at the negative coefficient corner by Lemma
9.3. To evaluate, at a critical point replace $F$ by $F-zF'/n$
and use Newton sums of $F'/n$ with multiplicities. A strict upper
bound below two forces the proposed value to be a lower bound.
This calculation needs Lemma 9.3 itself, including coefficient
positivity, not a sampling assertion.

For derivative order $d=1,2$, $m=n-d$, put $C=\binom nd$,
$B=\binom{n-2}d/C$, $x=|\sin n\theta|$. Divide the derivative
slice by $d!C$. At $|h|\le H$ put
$$
 V=\sum_{j=1}^m\binom{j+d}d M_{j+d}H^j/C,\quad W=V',\quad Z=V'',
 \quad D=vY/C-V,
$$
where $v\le |c_d|$ and $Y\le|\sin(d\theta+\arg c_d)|$ are nonnegative.
Thus the absolute constant term $q$ is at least $D$ and the first
two derivative bounds at zero are $W,Z$. For all roots real and
$D>0$, the reciprocal squared sum is at most $(W^2+qZ)/q^2$.
The forward squared sum times $x^2$ is at most
$T(x)=mH^2(m-x^2)+2BM_{n-2}x$ by the top three coefficients.
With $0<X\le x$ the three necessary inequalities are
$$
 m^m X^2 D^{2m-2}\le(W^2+DZ)^m,\qquad
 m^m X^{2m-2}D^2\le T(X)^m,\qquad
 m^2X^2D^2\le T(X)(W^2+DZ).
$$
Use AM–GM on reciprocal squares and squares with absolute product
$q/x$, and Cauchy on the two sums. Before substituting $D$ in the
first test divide through to get
$m x^{2/m}\le W^2/q^{2-2/m}+Z/q^{1-2/m}$. The relevant ratios
$T(x)/x^2$ and $T(x)/x^{2-2/m}$ decrease since $T(x)/x$ does.

For the signed version take $j_0$ a lower bound on
$\operatorname{sgn}(\sin n\theta)\sin((n-2)\theta+\arg c_{n-2})$.
Replace the unsigned offset in $T$ by $-2Bj_0 b_0 X$ for
$j_0\ge0$ and $-2Bj_0 b_1 X_1$ otherwise, where $b_0,b_1$
bracket the modulus and $X_1$ bounds $x$ above. Use the resulting
constant upper bound at $X$ in the forward test. Centering the
roots changes $mH^2(m-X^2)$ to $m(m-1)H^2$. A negative centered
bound alone suffices. In degree seven deleting odd powers in $V$
bounds the mean of the constant terms at opposite heights, so at
least one sign meets the corresponding absolute lower bound.
Count twice up to the two-sign height and once above it up to the
one-sign height, giving their sum. This uses no globally chosen sign.

The unsigned $d=1$ phase range is $[0,\pi/(2n)]$ by shifting the angle
by $\pi/n$ and reflecting. For signed tests the simultaneous increments
$(\pi/n,2\pi/n,-d\pi/n)$ in angle, top phase and low phase preserve
the product of top sines and the absolute low sine. Reflection and
periodicity therefore permit top phase $[0,\pi/n]$ and low phase
$[0,\pi]$. Include all extrema in each angular enclosure. Skip cells
where $X=0$. As $Y$ increases, any successful lower height remains
valid. Restore the original phase ordering before summing over angles.
For $t$ angular cells, height step $1/N$ and total credited units $b$
the lower area is $\pi b/(tN)$. Take minima over fixed phase boxes
and all retained coefficient boxes. Test the strict comparison to
$L_n$ throughout, including both conditioned bins.

## Other numerical interfaces

- scalar/bounds.py treats the cubic constants, uniform estimates,
  finite short arcs, complementary diameters and interpolation.
  For $0<x,y\le2$ the Euler product for $B(x,y)$ divides
  $(x+y)/(xy)$ by factors $1+xy/(j(j+x+y))$. The omitted log
  after $N$ lies in $[xy/(N+3),xy/N]$ by bounding $\log(1+a)$
  between $a/(1+a)$ and $a$ and comparing with integrals.
  Thus multiply the truncated result by a factor between
  $1-xy/N$ and $1/(1+xy/(N+3))$. In (3.30) each row has at most
  one term per total index $i$. After $32n$ use $3+2i/n$ for the
  kernel and geometric summation, also bounding the linear tail
  in one-norm. Use the lower radius at maximum curvature for negative
  powers and the upper radius for positive ones. For the rest of
  the diameter range use intervals in $\delta^{1/n}$ of width
  $1/1024$, with the line bound alone past the cutoff. Check the
  separate quartic comparison using the positive first coefficient
  contribution before the line bound alone suffices.
- For 28–255 use $\chi(x)=(2x/\pi)\int_0^1(1-v)/(1+x^2v^2)\,dv$.
  Factor out $1+x^2/2$ and expand in $q(1-2v^2)$ with
  $q=x^2/(2+x^2)$. The integrated remainder before prefactors
  is at most $q^{20}/(2(1-q))$. Use nonnegative upward Newton
  majorants. In the exponential lower estimate $d/A=(1000/433)/(m-1)<1$
  and $w<1$ ensure a positive denominator. Check $y\ge0$ before
  truncating. On $|z|=3/2$ the absolute tail of $\sin z/z$ after
  its constant is at most $(3/8)/(1-9/80)<1/2$, so the reciprocal
  coefficients are bounded by $2(2/3)^j$. The necessary tests are
  $c,Z>0$, $V<nr^{n-1}Z$ and $Y<1$. Check their sufficiency directly
  without assuming any stronger printed margins. For $n\ge256$
  verify the parameter inequalities and monotonicities in §§5–7,
  including $k^2\ge4n$, $k/n\le33/256$, $m\ge223$ and the decrease
  of $n(19/20)^n$. Scalar endpoint checks alone do not prove these.
- scalar/energy.py treats the line bounds for 8–27. Inspect the
  proposed envelopes, each radius cap and the terminal variance and
  large-linear-term alternatives. Floating contour selection merely
  proposes a rational value. Check that the rational test alone
  supplies the bound. For degrees eight and nine verify coverage
  of phase and angle, the reciprocal tests and the factor
  $2\pi/(720\cdot1000)$ in the height sum.
- scalar/quartic.py supplies the line calculation on all three
  parametrized branches including collisions. After centering use
  $U/2=-1-\zeta^2/3$, $V/4=2\zeta/3-2\zeta^3/27$ and target phase
  $\bar\zeta/|\zeta|$. Enclose the coefficients of the same sextic
  $D$ directly with the corresponding quartic slice phases. On each
  ray $h=\pm4t$ choose lower coefficients after fixing sign.
  For a polynomial $\sum a_j t^j$ of degree at most six the Bernstein
  coefficients are $\sum_{j\le i}\binom ij a_j/\binom6j$.
  Nonnegative entries with one positive give strict positivity for
  $0<t<1$. Midpoint subdivision scales both child vectors by 64.
  Count zero for undecided intervals. The critical-value diameter
  is $16|\zeta|/3$, so require $3A^4>8|\zeta|(29/20)^4$.
- scalar/shapes.py treats (13.6). Normalize the farthest critical
  pair to 0 and 1. Order the two remaining real parts, reversing
  endpoints when their sum exceeds one, then conjugate to put the
  first remaining point in the upper half-plane. For remaining
  points $u,v$, set $S=u+v-1,T=v-u$. Centering gives
  $f=|2+2T^2+S^2|/16$, $g=|S(1-T^2)|/32$. With integer coordinates
  of denominator $N$, put $d=z_j-z_i,M=z_i+z_j$ in numerator units.
  Integration of the factored derivative along the chord gives the
  value difference multiplied by $-24N^5$ as
  $d^3[5(M-2z_k)(M-2z_l)+d^2]$. Bounding both other distances by
  one also gives diameter at most $5/6$. Exclude only strict
  violations of the geometric constraints. Check that the subdivision
  exhausts both initial boxes and the factors $48^4,48^6$ refer
  to half the diameter.
